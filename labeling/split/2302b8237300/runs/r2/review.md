# Split extraction, a trial — AI as a cognitive collaborator: Assimilation and accommodation in human–machine teaming for innovation (2302b8237300)

Four passes run 2026-11-17 05:07 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 96,507 input and 74,786 output tokens, about $1.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-ended innovation challenge | Participants completed a 90-minute open-ended innovation challenge, such as developing a novel digital product or reimagining customer service, working either individually or in dyads. | 371 mid-career professionals from various industries in South Korea | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | Completed the open-ended innovation challenge individually without GenAI support | Mid-career professionals | 92 | p. 6 ✓ “Individual No AI 92 6.2 / 0.8 5.8 / 0.9 6.4 / 0.7” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| C2 | T1 | yes | no_ai_concurrent | Team No AI | Completed the open-ended innovation challenge in teams (dyads) without GenAI support | Mid-career professionals | 95 | p. 6 ✓ “Team No AI 95 6.5 / 0.9 6.1 / 1.0 6.7 / 0.8” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T1 | T1 |  |  | Individual AI | Completed the open-ended innovation challenge individually using GenAI (GPT-4) after a 45-minute training module | Mid-career professionals | 90 | p. 6 ✓ “Individual AI 90 7.3 / 0.7 7.1 / 0.8 7.1 / 0.6” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |
| T2 | T1 |  |  | Team AI | Completed the open-ended innovation challenge in teams (dyads) using GenAI (GPT-4) after a 45-minute training module | Mid-career professionals | 94 | p. 6 ✓ “Team AI 94 7.5 / 0.6 7.4 / 0.7 7.3 / 0.5” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Solution quality | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters who were blind to participant conditions and identity. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O2 | Solution novelty | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters who were blind to participant conditions and identity. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O3 | Solution feasibility | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters who were blind to participant conditions and identity. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O4 | Cross-functional knowledge integration | 1 to 7 index | up | performance | rating | productivity_quality | output | Evaluated by experts using a balance index ranging from 1 to 7. | p. 5 ✓ “Cross-functional knowledge integration was also evaluated by experts, who judged the extent to which technical and commercial perspectives were jointly represented.” |
| O5 | Positive emotion change | 7-point Likert scale change score | up | subjective |  | secondary_outcome | worker | Computed by comparing participants' pre- and post-task self-reports of positive affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |
| O6 | Negative emotion change | 7-point Likert scale change score | down | subjective |  | secondary_outcome | worker | Computed by comparing participants' pre- and post-task self-reports of negative affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for full sample. | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01)” |
| E2 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 6 | In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution quality, for full sample. | p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it (β = 0.11, n.s.)” |
| E3 | T1 | T2 vs C2 | O1 | Team vs Individual |  | interaction |  | Table 3, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for Team vs Individual. | p. 6 ✓ “teams using GenAI achieved the strongest results overall (β = 0.58, p < .001)” |
| E4 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for full sample. | p. 6 ✓ “participants using GenAI (whether individually or in teams) produced solutions that were higher in quality, novelty, and feasibility than those in non-AI conditions.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E6 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution novelty, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E7 | T1 | T2 vs C2 | O2 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for Team vs Individual. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E8 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E9 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E10 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution feasibility, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E11 | T1 | T2 vs C2 | O3 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for Team vs Individual. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E12 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E13 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E14 | T1 | C2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 6 | In Open-ended innovation challenge, Team No AI versus Individual No AI on Cross-functional knowledge integration, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E15 | T1 | T2 vs C2 | O4 | Team vs Individual |  | interaction |  | Table 3, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for Team vs Individual. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E16 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for full sample. | p. 6 ✓ “participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotion change, for full sample. | p. 6 ✓ “individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E18 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Positive emotion change, for full sample. | p. 6 ✓ “individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E19 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Negative emotion change, for full sample. | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline” |
| E20 | T1 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Negative emotion change, for full sample. | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline” |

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
| Post-task | Cognitive Strategy | “ GenAI helped me rethink the nature of the task. ” | 7-point Likert | Mediator (Accommodation) |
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

A conceptual diagram showing how GenAI Use and Collaboration Structure influence Innovation Outcomes.

### Numbers stated in the text

- p. 2 ✓ “To test our hypotheses, we conducted a randomized 2 × 2 factorial field experiment with 371 professionals working in technology, marketing, and R & D in South Korea.” — study sample size
- p. 5 ✓ “The study recruited 371 mid-career professionals from various industries, including information technology, manufacturing, consumer goods, healthcare, finance, and digital services.” — study sample size
- p. 5 ✓ “Functional representation was balanced across research and development (32 %), marketing (28 %), planning and strategy (25 %), and other roles like operations and consulting (15 %).” — sample roles breakdown
- p. 5 ✓ “The sample included male and female professionals, with a median of 12 years of work experience, capturing perspectives across career stages.” — sample median experience
- p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” — task training duration
- p. 5 ✓ “Subsequently, all participants entered a 90-minute problem-solving phase, either working alone or in dyads.” — task duration
- p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell ’ Acqua et al. (2025) .” — outcome evaluation scale
- p. 5 ✓ “Raters were blind to participant conditions and identity, and inter-rater reliability was acceptable (ICC2 = 0.51).” — inter-rater reliability
- p. 6 ✓ “Independent coders achieved 89 % inter-rater reliability, with discrepancies resolved through consensus.” — coding reliability
- p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” — descriptive outcomes for an arm
- p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” — effect size on quality
- p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” — effect size of collaboration
- p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” — mediation percentages
- p. 8 ✓ “Across a randomized 2 × 2 field experiment involving 371 professionals, our findings demonstrate that GenAI consistently enhances innovation outcomes, but its transformative potential is primarily realized through cognitive accommodation.” — study sample size
- p. 9 ✓ “Building on Piaget ’ s framework of assimilation and accommodation, we conducted a randomized 2 × 2 field experiment with 371 professionals.” — study sample size

## c. The estimates mapped to the estimands

### E1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | supporting | Table 2, col Quality M/SD, row Individual AI | Unadjusted means | 92 | 6.2 | 0.8 | 90 | 7.3 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |
| E1_est2 | main | Table 3, panel Quality, col β, row GenAI (vs. no AI) | OLS regression of Quality on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .41 | 0.41 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Quality \| GenAI (vs. no AI) \| .41 \| .12 \| < 0.01” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |

*Why E1_est2 is the main estimate:* Main regression results presented in Table 3.

### E2 — In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | supporting | Table 2, col Quality M/SD, row Team No AI | Unadjusted means | 92 | 6.2 | 0.8 | 95 | 6.5 | 0.9 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| 6.5 / 0.9 \| 6.1 / 1.0 \| 6.7 / 0.8 \| 4.5 / 0.7 \| + 0.3 \| 0.3” |  |
| E2_est2 | main | Table 3, panel Quality, col β, row Collaboration (team) | OLS regression of Quality on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .11 | 0.11 | regression_coefficient |  | 0.1 |  |  | n.s. |  |  | p. 6 ✓ “ \| Collaboration (team) \| .11 \| .10 \| n.s.” | p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” |

*Why E2_est2 is the main estimate:* Main regression results presented in Table 3.

### E3 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for Team vs Individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 3, panel Quality, col β, row GenAI × Team | OLS regression of Quality on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .58 | 0.58 | interaction |  | 0.15 |  |  | < 0.001 |  |  | p. 6 ✓ “ \| GenAI × Team \| .58 \| .15 \| < 0.001” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |

*Why E3_est1 is the main estimate:* Main regression results presented in Table 3.

### E4 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 2, col Quality M/SD, row Team AI | Unadjusted means | 95 | 6.5 | 0.9 | 94 | 7.5 | 0.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why E4_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E5 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | supporting | Table 2, col Novelty M/SD, row Individual AI | Unadjusted means | 92 | 5.8 | 0.9 | 90 | 7.1 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |
| E5_est2 | main | Table 3, panel Novelty, col β, row GenAI (vs. no AI) | OLS regression of Novelty on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .44 | 0.44 | regression_coefficient |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “Novelty \| GenAI (vs. no AI) \| .44 \| .13 \| < 0.01” |  |

*Why E5_est2 is the main estimate:* Main regression results presented in Table 3.

### E6 — In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | supporting | Table 2, col Novelty M/SD, row Team No AI | Unadjusted means | 92 | 5.8 | 0.9 | 95 | 6.1 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| 6.5 / 0.9 \| 6.1 / 1.0 \| 6.7 / 0.8 \| 4.5 / 0.7 \| + 0.3 \| 0.3” |  |
| E6_est2 | main | Table 3, panel Novelty, col β, row Collaboration (team) | OLS regression of Novelty on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .14 | 0.14 | regression_coefficient |  | 0.11 |  |  | n.s. |  |  | p. 6 ✓ “ \| Collaboration (team) \| .14 \| .11 \| n.s.” |  |

*Why E6_est2 is the main estimate:* Main regression results presented in Table 3.

### E7 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for Team vs Individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 3, panel Novelty, col β, row GenAI × Team | OLS regression of Novelty on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .52 | 0.52 | interaction |  | 0.14 |  |  | < 0.001 |  |  | p. 6 ✓ “ \| GenAI × Team \| .52 \| .14 \| < 0.001” |  |

*Why E7_est1 is the main estimate:* Main regression results presented in Table 3.

### E8 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | Table 2, col Novelty M/SD, row Team AI | Unadjusted means | 95 | 6.1 | 1.0 | 94 | 7.4 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” |  |

*Why E8_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E9 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | supporting | Table 2, col Feasibility M/SD, row Individual AI | Unadjusted means | 92 | 6.4 | 0.7 | 90 | 7.1 | 0.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |
| E9_est2 | main | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) | OLS regression of Feasibility on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .38 | 0.38 | regression_coefficient |  | 0.11 |  |  | < 0.01 |  |  | p. 6 ✓ “Feasibility \| GenAI (vs. no AI) \| .38 \| .11 \| < 0.01” |  |

*Why E9_est2 is the main estimate:* Main regression results presented in Table 3.

### E10 — In Open-ended innovation challenge, Team No AI versus Individual No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | supporting | Table 2, col Feasibility M/SD, row Team No AI | Unadjusted means | 92 | 6.4 | 0.7 | 95 | 6.7 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| 6.5 / 0.9 \| 6.1 / 1.0 \| 6.7 / 0.8 \| 4.5 / 0.7 \| + 0.3 \| 0.3” |  |
| E10_est2 | main | Table 3, panel Feasibility, col β, row Collaboration (team) | OLS regression of Feasibility on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .09 | 0.09 | regression_coefficient |  | 0.12 |  |  | n.s. |  |  | p. 6 ✓ “ \| Collaboration (team) \| .09 \| .12 \| n.s.” |  |

*Why E10_est2 is the main estimate:* Main regression results presented in Table 3.

### E11 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for Team vs Individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 3, panel Feasibility, col β, row GenAI × Team | OLS regression of Feasibility on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .49 | 0.49 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “ \| GenAI × Team \| .49 \| .13 \| < 0.01” |  |

*Why E11_est1 is the main estimate:* Main regression results presented in Table 3.

### E12 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 2, col Feasibility M/SD, row Team AI | Unadjusted means | 95 | 6.7 | 0.8 | 94 | 7.3 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” |  |

*Why E12_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E13 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | supporting | Table 2, col Integration M/SD, row Individual AI | Unadjusted means | 92 | 4.2 | 0.6 | 90 | 5.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |
| E13_est2 | main | Table 3, panel Integration, col β, row GenAI (vs. no AI) | OLS regression of Integration on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .46 | 0.46 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Integration \| GenAI (vs. no AI) \| .46 \| .12 \| < 0.01” |  |

*Why E13_est2 is the main estimate:* Main regression results presented in Table 3.

### E14 — In Open-ended innovation challenge, Team No AI versus Individual No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | supporting | Table 2, col Integration M/SD, row Team No AI | Unadjusted means | 92 | 4.2 | 0.6 | 95 | 4.5 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| 6.5 / 0.9 \| 6.1 / 1.0 \| 6.7 / 0.8 \| 4.5 / 0.7 \| + 0.3 \| 0.3” |  |
| E14_est2 | main | Table 3, panel Integration, col β, row Collaboration (team) | OLS regression of Integration on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .10 | 0.1 | regression_coefficient |  | 0.1 |  |  | n.s. |  |  | p. 6 ✓ “ \| Collaboration (team) \| .10 \| .10 \| n.s.” |  |

*Why E14_est2 is the main estimate:* Main regression results presented in Table 3.

### E15 — In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for Team vs Individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 3, panel Integration, col β, row GenAI × Team | OLS regression of Integration on GenAI, Collaboration, and their interaction |  |  |  |  |  |  |  | .50 | 0.5 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “ \| GenAI × Team \| .50 \| .13 \| < 0.01” |  |

*Why E15_est1 is the main estimate:* Main regression results presented in Table 3.

### E16 — In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 2, col Integration M/SD, row Team AI | Unadjusted means | 95 | 4.5 | 0.7 | 94 | 6.1 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why E16_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E17 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotion change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Table 2, col Positive Emotion Δ, row Individual AI | Unadjusted means | 92 | 0.1 |  | 90 | 0.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |

*Why E17_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E18 — In Open-ended innovation challenge, Team AI versus Team No AI on Positive emotion change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_est1 | main | Table 2, col Positive Emotion Δ, row Team AI | Unadjusted means | 95 | 0.3 |  | 94 | 1.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why E18_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E19 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Negative emotion change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_est1 | main | Table 2, col Negative Emotion Δ, row Individual AI | Unadjusted means | 92 | 0.2 |  | 90 | 0.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |

*Why E19_est1 is the main estimate:* Only estimate provided for this specific contrast.

### E20 — In Open-ended innovation challenge, Team AI versus Team No AI on Negative emotion change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_est1 | main | Table 2, col Negative Emotion Δ, row Team AI | Unadjusted means | 95 | 0.3 |  | 94 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” |  |

*Why E20_est1 is the main estimate:* Only estimate provided for this specific contrast.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row Quality: Main effect of GenAI and mediation via accommodation on Quality across full sample
- Table 4, Row Novelty: Main effect of GenAI and mediation via accommodation on Novelty across full sample
- Table 4, Row Feasibility: Main effect of GenAI and mediation via accommodation on Feasibility across full sample
- Table 4, Row Integration: Main effect of GenAI and mediation via accommodation on Integration across full sample
- Table 5, Row Quality: Moderation effect of positive emotion on the relationship between accommodation and Quality
- Table 5, Row Novelty: Moderation effect of positive emotion on the relationship between accommodation and Novelty
- Table 5, Row Feasibility: Moderation effect of positive emotion on the relationship between accommodation and Feasibility
- Table 5, Row Integration: Moderation effect of positive emotion on the relationship between accommodation and Integration
- Table 6, Row H1-2: Main effect of Team on Quality across the full sample
- Table 6, Row H1-3: Main effect of Accommodation on Quality
- Table 6, Row H2-2: Effect of Accommodation on Knowledge Integration
- Table 6, Row H3-2: Effect of Accommodation on Emotional Engagement

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 371 (p. 5 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: innovation and collaboration] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "Online RCT (controlled virtual environment) with 371 mid-career professionals in South Korea. The study uses a 2x2 design (Individual vs Team x AI vs No AI)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-ended innovation challenge" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants completed a 90-minute task. Measured on quality, novelty, feasibility, and cross-functional integration." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Individual No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Completed the open-ended innovation challenge individually without GenAI support" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Team No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 95 (p. 6 ✓) |
| arm_description | "Completed the open-ended innovation challenge in teams (dyads) without GenAI support" (p. 2 ✓) |
| arm_notes | "Teams are composed of dyads." |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Individual AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 90 (p. 6 ✓) |
| arm_description | "Completed the open-ended innovation challenge individually using GenAI (GPT-4) after a 45-minute training module" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Completed the open-ended innovation challenge in teams (dyads) using GenAI (GPT-4) after a 45-minute training module" (p. 5 ✓) |
| arm_notes | "Teams are composed of dyads." |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 44 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 131/131.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Solution quality | full sample |  | reference |  | 92 | 6.2 | 0.8 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | full sample |  | supporting |  | 90 | 7.3 | 0.7 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | full sample |  | main | ✓ |  |  |  | .41 | 0.12 | < 0.01 | Table 3, panel Quality, col β, row GenAI (vs. no AI) |
| T1 | C2 | C | Solution quality | full sample |  | supporting |  | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team No AI |
| T1 | C2 | C | Solution quality | full sample |  | main | ✓ |  |  |  | .11 | 0.1 | n.s. | Table 3, panel Quality, col β, row Collaboration (team) |
| T1 | C2 |  | Solution quality | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | T2 | C2 | Solution quality | Team vs Individual |  | main | ✓ |  |  |  | .58 | 0.15 | < 0.001 | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | C2 |  | Solution quality | full sample |  | reference | ✓ | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | T2 | C2 | Solution quality | full sample |  | main | ✓ | 94 | 7.5 | 0.6 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | C |  | Solution novelty | full sample |  | reference |  | 92 | 5.8 | 0.9 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | full sample |  | supporting |  | 90 | 7.1 | 0.8 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | full sample |  | main | ✓ |  |  |  | .44 | 0.13 | < 0.01 | Table 3, panel Novelty, col β, row GenAI (vs. no AI) |
| T1 | C2 | C | Solution novelty | full sample |  | supporting |  | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team No AI |
| T1 | C2 | C | Solution novelty | full sample |  | main | ✓ |  |  |  | .14 | 0.11 | n.s. | Table 3, panel Novelty, col β, row Collaboration (team) |
| T1 | C2 |  | Solution novelty | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | T2 | C2 | Solution novelty | Team vs Individual |  | main | ✓ |  |  |  | .52 | 0.14 | < 0.001 | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | C2 |  | Solution novelty | full sample |  | reference | ✓ | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | T2 | C2 | Solution novelty | full sample |  | main | ✓ | 94 | 7.4 | 0.7 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | C |  | Solution feasibility | full sample |  | reference |  | 92 | 6.4 | 0.7 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | full sample |  | supporting |  | 90 | 7.1 | 0.6 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | full sample |  | main | ✓ |  |  |  | .38 | 0.11 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) |
| T1 | C2 | C | Solution feasibility | full sample |  | supporting |  | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team No AI |
| T1 | C2 | C | Solution feasibility | full sample |  | main | ✓ |  |  |  | .09 | 0.12 | n.s. | Table 3, panel Feasibility, col β, row Collaboration (team) |
| T1 | C2 |  | Solution feasibility | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | T2 | C2 | Solution feasibility | Team vs Individual |  | main | ✓ |  |  |  | .49 | 0.13 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | C2 |  | Solution feasibility | full sample |  | reference | ✓ | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | T2 | C2 | Solution feasibility | full sample |  | main | ✓ | 94 | 7.3 | 0.5 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | C |  | Cross-functional knowledge integration | full sample |  | reference |  | 92 | 4.2 | 0.6 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | full sample |  | supporting |  | 90 | 5.8 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | full sample |  | main | ✓ |  |  |  | .46 | 0.12 | < 0.01 | Table 3, panel Integration, col β, row GenAI (vs. no AI) |
| T1 | C2 | C | Cross-functional knowledge integration | full sample |  | supporting |  | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team No AI |
| T1 | C2 | C | Cross-functional knowledge integration | full sample |  | main | ✓ |  |  |  | .10 | 0.1 | n.s. | Table 3, panel Integration, col β, row Collaboration (team) |
| T1 | C2 |  | Cross-functional knowledge integration | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | T2 | C2 | Cross-functional knowledge integration | Team vs Individual |  | main | ✓ |  |  |  | .50 | 0.13 | < 0.01 | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | C2 |  | Cross-functional knowledge integration | full sample |  | reference | ✓ | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | T2 | C2 | Cross-functional knowledge integration | full sample |  | main | ✓ | 94 | 6.1 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | C |  | Positive emotion change | full sample |  | reference | ✓ | 92 | 0.1 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | T1 | C | Positive emotion change | full sample |  | main | ✓ | 90 | 0.9 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | C2 |  | Positive emotion change | full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | T2 | C2 | Positive emotion change | full sample |  | main | ✓ | 94 | 1.2 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | C |  | Negative emotion change | full sample |  | reference | ✓ | 92 | 0.2 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | T1 | C | Negative emotion change | full sample |  | main | ✓ | 90 | 0.6 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | C2 |  | Negative emotion change | full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |
| T1 | T2 | C2 | Negative emotion change | full sample |  | main | ✓ | 94 | 0.8 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |

### Checks: 11 failing, 53 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 6.2 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 6.5 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 6.4 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 6.7 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 4.2 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 4.5 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 0.1 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 0.2 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `estimates[E1_est1]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[E1_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[E2_est1]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[E2_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[E3_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[E4_est1]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[E4_est1]` number_not_in_source_row: sd_ref = 0.9 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[E5_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[E6_est1]` number_not_in_source_row: mean_ref = 5.8 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[E6_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[E7_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[E9_est1]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[E9_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[E10_est1]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[E10_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[E11_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[E12_est1]` number_not_in_source_row: mean_ref = 6.7 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[E13_est1]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[E13_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[E14_est1]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[E14_est1]` number_not_in_source_row: sd_ref = 0.6 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[E14_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[E15_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[E16_est1]` number_not_in_source_row: mean_ref = 4.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[E17_est1]` number_not_in_source_row: mean_ref = 0.1 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[E18_est1]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[E19_est1]` number_not_in_source_row: mean_ref = 0.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[E20_est1]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual No AI” of Table 2 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
