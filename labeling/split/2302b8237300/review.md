# Split extraction, a trial — AI as a cognitive collaborator: Assimilation and accommodation in human–machine teaming for innovation (2302b8237300)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 97,342 input and 74,153 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-ended innovation challenge | Participants completed a 90-minute open-ended innovation challenge (e.g., developing a novel digital product, reimagining customer service processes) either individually or in teams of two, with or without GPT-4 support. | 371 mid-career professionals in South Korea | p. 5 ✓ “Participants engaged in a complex, open-ended innovation challenge intended to mirror the ambiguity and multidimensionality of real-world organizational problems.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | Participants worked individually without GenAI support. | Mid-career professionals working individually | 92 | p. 6 ✓ “Individual No AI 92” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support” |
| C2 | T1 | yes | no_ai_concurrent | Team No AI | Participants worked in dyads without GenAI support. | Mid-career professionals working in dyads | 95 | p. 6 ✓ “Team No AI 95” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support” |
| T1 | T1 |  |  | Individual AI | Participants received a 45-minute training module on prompt engineering and worked individually with hands-on interaction with GPT-4. | Mid-career professionals working individually | 90 | p. 6 ✓ “Individual AI 90” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |
| T2 | T1 |  |  | Team AI | Participants received a 45-minute training module on prompt engineering and worked in dyads with hands-on interaction with GPT-4. | Mid-career professionals working in dyads | 94 | p. 6 ✓ “Team AI 94” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Solution quality | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O2 | Solution novelty | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O3 | Solution feasibility | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O4 | Cross-functional knowledge integration | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by experts using a balance index from 1 (functionally skewed) to 7 (fully integrated). | p. 5 ✓ “Cross-functional knowledge integration was also evaluated by experts, who judged the extent to which technical and commercial perspectives were jointly represented.” |
| O5 | Positive emotional engagement | Change score on a 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Computed from pre- and post-task self-reports of affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |
| O6 | Negative emotional engagement | Change score on a 7-point Likert scale | down | subjective |  | secondary_outcome | worker | Computed from pre- and post-task self-reports of affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E1_2 | T1 | T2 vs C2 | O1 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for Full sample | p. 6 ✓ “Table 2 summarizes the descriptive results across the four experimental conditions. Notably, participants using GenAI consistently outperformed those in non-AI conditions” |
| E1_3 | T1 | T1 vs C | O1 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Team vs Individual | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E1_4 | T1 | T1 vs C | O1 | Indirect effect via Accommodation |  | ai_vs_no_ai |  | Table 4, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Indirect effect via Accommodation | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E1_5 | T1 | T1 vs C | O1 | Direct effect of GenAI |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Direct effect of GenAI | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E1_6 | T1 | T1 vs C | O1 | Moderated indirect effect by positive emotional engagement |  | interaction |  | Table 5 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Moderated indirect effect by positive emotional engagement | p. 7 ✓ “Moderated mediation analysis showed that positive emotional engagement amplified the effects of accommodation (see Table 5).” |
| E2_1 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E2_2 | T1 | T2 vs C2 | O2 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for Full sample | p. 6 ✓ “Table 2 summarizes the descriptive results across the four experimental conditions. Notably, participants using GenAI consistently outperformed those in non-AI conditions” |
| E2_3 | T1 | T1 vs C | O2 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Team vs Individual | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E2_4 | T1 | T1 vs C | O2 | Indirect effect via Accommodation |  | ai_vs_no_ai |  | Table 4, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Indirect effect via Accommodation | p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” |
| E2_5 | T1 | T1 vs C | O2 | Direct effect of GenAI |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Direct effect of GenAI | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E2_6 | T1 | T1 vs C | O2 | Moderated indirect effect by positive emotional engagement |  | interaction |  | Table 5 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Moderated indirect effect by positive emotional engagement | p. 7 ✓ “Moderated mediation analysis showed that positive emotional engagement amplified the effects of accommodation (see Table 5).” |
| E3_1 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E3_2 | T1 | T2 vs C2 | O3 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for Full sample | p. 6 ✓ “Table 2 summarizes the descriptive results across the four experimental conditions. Notably, participants using GenAI consistently outperformed those in non-AI conditions” |
| E3_3 | T1 | T1 vs C | O3 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Team vs Individual | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E3_4 | T1 | T1 vs C | O3 | Indirect effect via Accommodation |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Indirect effect via Accommodation | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E3_5 | T1 | T1 vs C | O3 | Direct effect of GenAI |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Direct effect of GenAI | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E3_6 | T1 | T1 vs C | O3 | Moderated indirect effect by positive emotional engagement |  | interaction |  | Table 5 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Moderated indirect effect by positive emotional engagement | p. 7 ✓ “Moderated mediation analysis showed that positive emotional engagement amplified the effects of accommodation (see Table 5).” |
| E3_7 | T1 | T1 vs C | O3 | Indirect effect via Assimilation |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Indirect effect via Assimilation | p. 6 ✓ “In contrast, assimilation did not significantly mediate novelty but was linked to feasibility.” |
| E4_1 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E4_2 | T1 | T2 vs C2 | O4 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for Full sample | p. 6 ✓ “Table 2 summarizes the descriptive results across the four experimental conditions. Notably, participants using GenAI consistently outperformed those in non-AI conditions” |
| E4_3 | T1 | T1 vs C | O4 | Team vs Individual |  | interaction |  | Table 3 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Team vs Individual | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E4_4 | T1 | T1 vs C | O4 | Indirect effect via Accommodation |  | ai_vs_no_ai |  | Table 4, Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Indirect effect via Accommodation | p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” |
| E4_5 | T1 | T1 vs C | O4 | Direct effect of GenAI |  | ai_vs_no_ai |  | Table 4 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Direct effect of GenAI | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E4_6 | T1 | T1 vs C | O4 | Moderated indirect effect by positive emotional engagement |  | interaction |  | Table 5 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Moderated indirect effect by positive emotional engagement | p. 7 ✓ “Moderated mediation analysis showed that positive emotional engagement amplified the effects of accommodation (see Table 5).” |
| E4_7 | T1 | T2 vs T1 | O4 | Accommodative users |  | other |  | Table 6 | In Open-ended innovation challenge, Team AI versus Individual AI on Cross-functional knowledge integration, for Accommodative users | p. 7 ✓ “Contrary to our expectations, H2 – 3 was not supported, as team accommodation did not produce significantly higher levels of cross-functional knowledge integration than individual accommodation.” |
| E5_1 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotional engagement, for Full sample | p. 6 ✓ “Emotional engagement also systematically differed, as individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E5_2 | T1 | T2 vs C2 | O5 | Full sample |  | ai_vs_no_ai |  | Table 2, Table 6 | In Open-ended innovation challenge, Team AI versus Team No AI on Positive emotional engagement, for Full sample | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution... with the largest positive emotional shift” |
| E5_3 | T1 | T1 vs C | O5 | Accommodative vs Assimilative strategies |  | interaction |  | Table 6 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotional engagement, for Accommodative vs Assimilative strategies | p. 6 ✓ “These emotional shifts were analyzed as both outcomes and moderators of cognitive strategies. Consistent with theory, we anticipated that accommodation would produce more emotionally activating experiences than assimilation.” |
| E6_1 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Individual AI versus Individual No AI on Negative emotional engagement, for Full sample | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline, reflecting the emotionally complex nature of accommodation.” |
| E6_2 | T1 | T2 vs C2 | O6 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Open-ended innovation challenge, Team AI versus Team No AI on Negative emotional engagement, for Full sample | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline, reflecting the emotionally complex nature of accommodation.” |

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

### E1_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1_means | supporting | Table 2, col Quality M/SD, row Individual AI | Descriptive statistics by experimental condition | 92 | 6.2 | 0.8 | 90 | 7.3 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7” |  |
| est_E1_1_reg | main | Table 3, panel Quality, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI and collaboration |  |  |  |  |  |  |  | .41 | 0.41 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Quality \| GenAI (vs. no AI) \| .41 \| .12 \| < 0.01” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01)” |

*Why est_E1_1_reg is the main estimate:* This is the primary regression estimate evaluating the main effect of GenAI vs. no AI quoted in the text.

### E1_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution quality, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_2_means | main | Table 2, col Quality M/SD, row Team AI | Descriptive statistics by experimental condition | 95 | 6.5 | 0.9 | 94 | 7.5 | 0.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6)” |

*Why est_E1_2_means is the main estimate:* Only estimate provided for the Team AI vs Team No AI descriptive comparison on Quality.

### E1_3 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Team vs Individual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_3 | main | Table 3, panel Quality, col β, row GenAI × Team | OLS regression interaction effect |  |  |  |  |  |  |  | .58 | 0.58 | interaction |  | 0.15 |  |  | < 0.001 |  |  | p. 6 ✓ “GenAI × Team \| .58 \| .15 \| < 0.001” | p. 6 ✓ “teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |

*Why est_E1_3 is the main estimate:* Primary estimate of the interaction effect between GenAI and collaboration.

### E1_4 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Indirect effect via Accommodation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_4 | main | Table 4, col Indirect Effect via Accommodation, row Quality | Mediation analysis using PROCESS macro with bootstrapping |  |  |  |  |  |  |  | .12* | 0.12 | other |  |  | [0.05, 0.21] |  | * |  |  | p. 7 ✓ “Quality \| .28** \| .12* \| 30 % \| [.05, 0.21]” |  |

*Why est_E1_4 is the main estimate:* Primary estimate of the indirect effect for Quality via Accommodation.

### E1_5 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Direct effect of GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_5 | main | Table 4, col Direct Effect of GenAI, row Quality | Mediation analysis direct effect |  |  |  |  |  |  |  | .28** | 0.28 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Quality \| .28** \| .12* \| 30 % \| [.05, 0.21]” |  |

*Why est_E1_5 is the main estimate:* Primary estimate of the direct effect of GenAI in the mediation model for Quality.

### E1_6 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution quality, for Moderated indirect effect by positive emotional engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_6 | main | Table 5, panel Quality, col Interaction β, row Accommodation → Quality | Moderated mediation model testing emotional engagement as a moderator |  |  |  |  |  |  |  | .22 | 0.22 | interaction |  | 0.09 |  |  | < 0.05 |  |  | p. 8 ✓ “Quality \| Accommodation → Quality \| .22 \| .09 \| < 0.05 \| Positive emotions amplified accommodation ’ s effect” |  |

*Why est_E1_6 is the main estimate:* Primary estimate of the moderated mediation interaction for Quality.

### E2_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1_means | supporting | Table 2, col Novelty M/SD, row Individual AI | Descriptive statistics by experimental condition | 92 | 5.8 | 0.9 | 90 | 7.1 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8” |  |
| est_E2_1_reg | main | Table 3, panel Novelty, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI and collaboration |  |  |  |  |  |  |  | .44 | 0.44 | regression_coefficient |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “Novelty \| GenAI (vs. no AI) \| .44 \| .13 \| < 0.01” |  |

*Why est_E2_1_reg is the main estimate:* Primary regression estimate for GenAI main effect on Novelty.

### E2_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution novelty, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_2_means | main | Table 2, col Novelty M/SD, row Team AI | Descriptive statistics by experimental condition | 95 | 6.1 | 1.0 | 94 | 7.4 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7” |  |

*Why est_E2_2_means is the main estimate:* Only estimate of the Team AI vs Team No AI contrast on Novelty.

### E2_3 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Team vs Individual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_3 | main | Table 3, panel Novelty, col β, row GenAI × Team | OLS regression interaction effect |  |  |  |  |  |  |  | .52 | 0.52 | interaction |  | 0.14 |  |  | < 0.001 |  |  | p. 6 ✓ “GenAI × Team \| .52 \| .14 \| < 0.001” |  |

*Why est_E2_3 is the main estimate:* Primary estimate of the interaction effect for Novelty.

### E2_4 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Indirect effect via Accommodation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_4 | main | Table 4, col Indirect Effect via Accommodation, row Novelty | Mediation analysis using PROCESS macro with bootstrapping |  |  |  |  |  |  |  | .19** | 0.19 | other |  |  | [0.1, 0.28] |  | ** |  |  | p. 7 ✓ “Novelty \| .32** \| .19** \| 37 % \| [.10, 0.28]” | p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty” |

*Why est_E2_4 is the main estimate:* Primary estimate of the indirect effect on Novelty via Accommodation.

### E2_5 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Direct effect of GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_5 | main | Table 4, col Direct Effect of GenAI, row Novelty | Mediation analysis direct effect |  |  |  |  |  |  |  | .32** | 0.32 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Novelty \| .32** \| .19** \| 37 % \| [.10, 0.28]” |  |

*Why est_E2_5 is the main estimate:* Primary estimate of the direct effect of GenAI on Novelty in the mediation model.

### E2_6 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution novelty, for Moderated indirect effect by positive emotional engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_6 | main | Table 5, panel Novelty, col Interaction β, row Accommodation → Novelty | Moderated mediation model testing emotional engagement as a moderator |  |  |  |  |  |  |  | .19 | 0.19 | interaction |  | 0.08 |  |  | < 0.05 |  |  | p. 8 ✓ “Novelty \| Accommodation → Novelty \| .19 \| .08 \| < 0.05 \| Higher positive emotions strengthened novelty outcomes” |  |

*Why est_E2_6 is the main estimate:* Primary estimate of the moderated mediation interaction for Novelty.

### E3_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1_means | supporting | Table 2, col Feasibility M/SD, row Individual AI | Descriptive statistics by experimental condition | 92 | 6.4 | 0.7 | 90 | 7.1 | 0.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6” |  |
| est_E3_1_reg | main | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI and collaboration |  |  |  |  |  |  |  | .38 | 0.38 | regression_coefficient |  | 0.11 |  |  | < 0.01 |  |  | p. 6 ✓ “Feasibility \| GenAI (vs. no AI) \| .38 \| .11 \| < 0.01” |  |

*Why est_E3_1_reg is the main estimate:* Primary regression estimate for GenAI main effect on Feasibility.

### E3_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Solution feasibility, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_2_means | main | Table 2, col Feasibility M/SD, row Team AI | Descriptive statistics by experimental condition | 95 | 6.7 | 0.8 | 94 | 7.3 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5” |  |

*Why est_E3_2_means is the main estimate:* Only estimate of the Team AI vs Team No AI contrast on Feasibility.

### E3_3 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Team vs Individual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_3 | main | Table 3, panel Feasibility, col β, row GenAI × Team | OLS regression interaction effect |  |  |  |  |  |  |  | .49 | 0.49 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI × Team \| .49 \| .13 \| < 0.01” |  |

*Why est_E3_3 is the main estimate:* Primary estimate of the interaction effect for Feasibility.

### E3_4 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Indirect effect via Accommodation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_4 | main | Table 4, col Indirect Effect via Accommodation, row Feasibility | Mediation analysis using PROCESS macro with bootstrapping |  |  |  |  |  |  |  | .08 | 0.08 | other |  |  | [0.01, 0.16] |  |  |  |  | p. 7 ✓ “Feasibility \| .26** \| .08 \| 24 % \| [.01, 0.16]” |  |

*Why est_E3_4 is the main estimate:* Primary estimate of the indirect effect on Feasibility via Accommodation.

### E3_5 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Direct effect of GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_5 | main | Table 4, col Direct Effect of GenAI, row Feasibility | Mediation analysis direct effect |  |  |  |  |  |  |  | .26** | 0.26 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Feasibility \| .26** \| .08 \| 24 % \| [.01, 0.16]” |  |

*Why est_E3_5 is the main estimate:* Primary estimate of the direct effect of GenAI on Feasibility.

### E3_6 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Moderated indirect effect by positive emotional engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_6 | main | Table 5, panel Feasibility, col Interaction β, row Accommodation → Feasibility | Moderated mediation model testing emotional engagement as a moderator |  |  |  |  |  |  |  | .07 | 0.07 | interaction |  | 0.1 |  |  | n.s. |  |  | p. 8 ✓ “Feasibility \| Accommodation → Feasibility \| .07 \| .10 \| n.s. \| No significant moderation effect” |  |

*Why est_E3_6 is the main estimate:* Primary estimate of the moderated mediation interaction for Feasibility.

### E3_7 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for Indirect effect via Assimilation

*No estimate mapped.*

### E4_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1_means | supporting | Table 2, col Integration M/SD, row Individual AI | Descriptive statistics by experimental condition | 92 | 4.2 | 0.6 | 90 | 5.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5” |  |
| est_E4_1_reg | main | Table 3, panel Integration, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI and collaboration |  |  |  |  |  |  |  | .46 | 0.46 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Integration \| GenAI (vs. no AI) \| .46 \| .12 \| < 0.01” |  |

*Why est_E4_1_reg is the main estimate:* Primary regression estimate for GenAI main effect on Integration.

### E4_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_2_means | main | Table 2, col Integration M/SD, row Team AI | Descriptive statistics by experimental condition | 95 | 4.5 | 0.7 | 94 | 6.1 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5” | p. 6 ✓ “and integration ( M = 6.1, SD = 0.5)” |

*Why est_E4_2_means is the main estimate:* Only estimate of the Team AI vs Team No AI contrast on Integration.

### E4_3 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Team vs Individual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_3 | main | Table 3, panel Integration, col β, row GenAI × Team | OLS regression interaction effect |  |  |  |  |  |  |  | .50 | 0.5 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI × Team \| .50 \| .13 \| < 0.01” |  |

*Why est_E4_3 is the main estimate:* Primary estimate of the interaction effect for Integration.

### E4_4 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Indirect effect via Accommodation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_4 | main | Table 4, col Indirect Effect via Accommodation, row Integration | Mediation analysis using PROCESS macro with bootstrapping |  |  |  |  |  |  |  | .13* | 0.13 | other |  |  | [0.06, 0.22] |  | * |  |  | p. 7 ✓ “Integration \| .31** \| .13* \| 29 % \| [.06, 0.22]” | p. 6 ✓ “and 29 % of its effect on integration.” |

*Why est_E4_4 is the main estimate:* Primary estimate of the indirect effect on Integration via Accommodation.

### E4_5 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Direct effect of GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_5 | main | Table 4, col Direct Effect of GenAI, row Integration | Mediation analysis direct effect |  |  |  |  |  |  |  | .31** | 0.31 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Integration \| .31** \| .13* \| 29 % \| [.06, 0.22]” |  |

*Why est_E4_5 is the main estimate:* Primary estimate of the direct effect of GenAI on Integration.

### E4_6 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for Moderated indirect effect by positive emotional engagement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_6 | main | Table 5, panel Integration, col Interaction β, row Accommodation → Integration | Moderated mediation model testing emotional engagement as a moderator |  |  |  |  |  |  |  | .11 | 0.11 | interaction |  | 0.09 |  |  | n.s. |  |  | p. 8 ✓ “Integration \| Accommodation → Integration \| .11 \| .09 \| n.s. \| Moderation effects are weaker for integration outcomes” |  |

*Why est_E4_6 is the main estimate:* Primary estimate of the moderated mediation interaction for Integration.

### E4_7 — In Open-ended innovation challenge, Team AI versus Individual AI on Cross-functional knowledge integration, for Accommodative users

*No estimate mapped.*

### E5_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotional engagement, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 2, col Positive Emotion Δ, row Individual AI | Descriptive statistics by experimental condition | 92 | 0.1 |  | 90 | 0.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9” |  |

*Why est_E5_1 is the main estimate:* Only estimate of GenAI vs No AI for positive emotion in the individual condition.

### E5_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Positive emotional engagement, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_2 | main | Table 2, col Positive Emotion Δ, row Team AI | Descriptive statistics by experimental condition | 95 | 0.3 |  | 94 | 1.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2” | p. 6 ✓ “with the largest positive emotional shift ( + 1.2).” |

*Why est_E5_2 is the main estimate:* Only estimate of GenAI vs No AI for positive emotion in the team condition.

### E5_3 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Positive emotional engagement, for Accommodative vs Assimilative strategies

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_3 | main | Table 6, col Key Evidence, row H3 – 2 | Test of hypothesis comparing accommodation vs assimilation on emotional engagement |  |  |  |  |  |  |  | 0.520 | 0.52 | regression_coefficient |  |  |  |  | < .001 |  |  | p. 8 ✓ “β = 0.520, p < .001” |  |

*Why est_E5_3 is the main estimate:* The only numeric estimate provided for the effect of accommodation vs assimilation on emotional engagement.

### E6_1 — In Open-ended innovation challenge, Individual AI versus Individual No AI on Negative emotional engagement, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 2, col Negative Emotion Δ, row Individual AI | Descriptive statistics by experimental condition | 92 | 0.2 |  | 90 | 0.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual AI \| 90 \| 7.3 / 0.7 \| 7.1 / 0.8 \| 7.1 / 0.6 \| 5.8 / 0.5 \| + 0.9 \| 0.6” |  |

*Why est_E6_1 is the main estimate:* Only estimate of GenAI vs No AI for negative emotion in the individual condition.

### E6_2 — In Open-ended innovation challenge, Team AI versus Team No AI on Negative emotional engagement, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_2 | main | Table 2, col Negative Emotion Δ, row Team AI | Descriptive statistics by experimental condition | 95 | 0.3 |  | 94 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team AI \| 94 \| 7.5 / 0.6 \| 7.4 / 0.7 \| 7.3 / 0.5 \| 6.1 / 0.5 \| + 1.2 \| 0.8” |  |

*Why est_E6_2 is the main estimate:* Only estimate of GenAI vs No AI for negative emotion in the team condition.

### Estimands without a number

- E3_7: The text states that assimilation was linked to feasibility, but does not report a numerical estimate for the indirect effect via Assimilation.
- E4_7: The text discusses that team accommodation did not produce significantly higher integration levels compared to individual accommodation but provides no numerical estimates for this contrast.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Collaboration (team) rows for Quality, Novelty, Feasibility, Integration: Main effect of team collaboration without AI
- Table 6, H1-2 Key Evidence: Main effect of team on innovation quality
- Table 6, H1-3 Key Evidence: Main effect of accommodation vs assimilation on innovation quality
- Table 6, H2-2 Key Evidence: Main effect of accommodation vs assimilation on knowledge integration

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 371 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: innovation] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The paper examines how generative AI serves as a cognitive collaborator for individuals and teams, exploring assimilation and accommodation pathways." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-ended innovation challenge" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants completed the task either individually or in dyads." |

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
| arm_description | "Participants worked individually without GenAI support." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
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
| arm_description | "Participants worked in dyads without GenAI support." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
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
| arm_description | "Participants received a 45-minute training module on prompt engineering and worked individually with hands-on interaction with GPT-4." (p. 5 ✓) |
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
| arm_description | "Participants received a 45-minute training module on prompt engineering and worked in dyads with hands-on interaction with GPT-4." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 62 result row(s) (29 reference-arm rows, 54 marked main). Quotes found: 152/152.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Solution quality | Full sample |  | reference |  | 92 | 6.2 | 0.8 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | Full sample |  | supporting |  | 90 | 7.3 | 0.7 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | Full sample |  | main | ✓ |  |  |  | .41 | 0.12 | < 0.01 | Table 3, panel Quality, col β, row GenAI (vs. no AI) |
| T1 | C2 |  | Solution quality | Full sample |  | reference | ✓ | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | T2 | C2 | Solution quality | Full sample |  | main | ✓ | 94 | 7.5 | 0.6 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | C |  | Solution quality | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | T1 | C | Solution quality | Team vs Individual |  | main | ✓ |  |  |  | .58 | 0.15 | < 0.001 | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | C |  | Solution quality | Indirect effect via Accommodation |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Indirect Effect via Accommodation, row Quality |
| T1 | T1 | C | Solution quality | Indirect effect via Accommodation |  | main | ✓ |  |  |  | .12* |  | * | Table 4, col Indirect Effect via Accommodation, row Quality |
| T1 | C |  | Solution quality | Direct effect of GenAI |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | T1 | C | Solution quality | Direct effect of GenAI |  | main | ✓ |  |  |  | .28** |  | ** | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | C |  | Solution quality | Moderated indirect effect by positive emotional engagement |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Quality, col Interaction β, row Accommodation → Quality |
| T1 | T1 | C | Solution quality | Moderated indirect effect by positive emotional engagement |  | main | ✓ |  |  |  | .22 | 0.09 | < 0.05 | Table 5, panel Quality, col Interaction β, row Accommodation → Quality |
| T1 | C |  | Solution novelty | Full sample |  | reference |  | 92 | 5.8 | 0.9 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | Full sample |  | supporting |  | 90 | 7.1 | 0.8 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | Full sample |  | main | ✓ |  |  |  | .44 | 0.13 | < 0.01 | Table 3, panel Novelty, col β, row GenAI (vs. no AI) |
| T1 | C2 |  | Solution novelty | Full sample |  | reference | ✓ | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | T2 | C2 | Solution novelty | Full sample |  | main | ✓ | 94 | 7.4 | 0.7 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | C |  | Solution novelty | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | T1 | C | Solution novelty | Team vs Individual |  | main | ✓ |  |  |  | .52 | 0.14 | < 0.001 | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | C |  | Solution novelty | Indirect effect via Accommodation |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Indirect Effect via Accommodation, row Novelty |
| T1 | T1 | C | Solution novelty | Indirect effect via Accommodation |  | main | ✓ |  |  |  | .19** |  | ** | Table 4, col Indirect Effect via Accommodation, row Novelty |
| T1 | C |  | Solution novelty | Direct effect of GenAI |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | T1 | C | Solution novelty | Direct effect of GenAI |  | main | ✓ |  |  |  | .32** |  | ** | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | C |  | Solution novelty | Moderated indirect effect by positive emotional engagement |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Novelty, col Interaction β, row Accommodation → Novelty |
| T1 | T1 | C | Solution novelty | Moderated indirect effect by positive emotional engagement |  | main | ✓ |  |  |  | .19 | 0.08 | < 0.05 | Table 5, panel Novelty, col Interaction β, row Accommodation → Novelty |
| T1 | C |  | Solution feasibility | Full sample |  | reference |  | 92 | 6.4 | 0.7 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | Full sample |  | supporting |  | 90 | 7.1 | 0.6 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | Full sample |  | main | ✓ |  |  |  | .38 | 0.11 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) |
| T1 | C2 |  | Solution feasibility | Full sample |  | reference | ✓ | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | T2 | C2 | Solution feasibility | Full sample |  | main | ✓ | 94 | 7.3 | 0.5 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | C |  | Solution feasibility | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | T1 | C | Solution feasibility | Team vs Individual |  | main | ✓ |  |  |  | .49 | 0.13 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | C |  | Solution feasibility | Indirect effect via Accommodation |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Indirect Effect via Accommodation, row Feasibility |
| T1 | T1 | C | Solution feasibility | Indirect effect via Accommodation |  | main | ✓ |  |  |  | .08 |  |  | Table 4, col Indirect Effect via Accommodation, row Feasibility |
| T1 | C |  | Solution feasibility | Direct effect of GenAI |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | T1 | C | Solution feasibility | Direct effect of GenAI |  | main | ✓ |  |  |  | .26** |  | ** | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | C |  | Solution feasibility | Moderated indirect effect by positive emotional engagement |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Feasibility, col Interaction β, row Accommodation → Feasibility |
| T1 | T1 | C | Solution feasibility | Moderated indirect effect by positive emotional engagement |  | main | ✓ |  |  |  | .07 | 0.1 | n.s. | Table 5, panel Feasibility, col Interaction β, row Accommodation → Feasibility |
| T1 | C |  | Cross-functional knowledge integration | Full sample |  | reference |  | 92 | 4.2 | 0.6 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | Full sample |  | supporting |  | 90 | 5.8 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | Full sample |  | main | ✓ |  |  |  | .46 | 0.12 | < 0.01 | Table 3, panel Integration, col β, row GenAI (vs. no AI) |
| T1 | C2 |  | Cross-functional knowledge integration | Full sample |  | reference | ✓ | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | T2 | C2 | Cross-functional knowledge integration | Full sample |  | main | ✓ | 94 | 6.1 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | C |  | Cross-functional knowledge integration | Team vs Individual |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | T1 | C | Cross-functional knowledge integration | Team vs Individual |  | main | ✓ |  |  |  | .50 | 0.13 | < 0.01 | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | C |  | Cross-functional knowledge integration | Indirect effect via Accommodation |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Indirect Effect via Accommodation, row Integration |
| T1 | T1 | C | Cross-functional knowledge integration | Indirect effect via Accommodation |  | main | ✓ |  |  |  | .13* |  | * | Table 4, col Indirect Effect via Accommodation, row Integration |
| T1 | C |  | Cross-functional knowledge integration | Direct effect of GenAI |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Integration |
| T1 | T1 | C | Cross-functional knowledge integration | Direct effect of GenAI |  | main | ✓ |  |  |  | .31** |  | ** | Table 4, col Direct Effect of GenAI, row Integration |
| T1 | C |  | Cross-functional knowledge integration | Moderated indirect effect by positive emotional engagement |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Integration, col Interaction β, row Accommodation → Integration |
| T1 | T1 | C | Cross-functional knowledge integration | Moderated indirect effect by positive emotional engagement |  | main | ✓ |  |  |  | .11 | 0.09 | n.s. | Table 5, panel Integration, col Interaction β, row Accommodation → Integration |
| T1 | C |  | Positive emotional engagement | Full sample |  | reference | ✓ | 92 | 0.1 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | T1 | C | Positive emotional engagement | Full sample |  | main | ✓ | 90 | 0.9 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | C2 |  | Positive emotional engagement | Full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | T2 | C2 | Positive emotional engagement | Full sample |  | main | ✓ | 94 | 1.2 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | C |  | Positive emotional engagement | Accommodative vs Assimilative strategies |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Key Evidence, row H3 – 2 |
| T1 | T1 | C | Positive emotional engagement | Accommodative vs Assimilative strategies |  | main | ✓ |  |  |  | 0.520 |  | < .001 | Table 6, col Key Evidence, row H3 – 2 |
| T1 | C |  | Negative emotional engagement | Full sample |  | reference | ✓ | 92 | 0.2 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | T1 | C | Negative emotional engagement | Full sample |  | main | ✓ | 90 | 0.6 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | C2 |  | Negative emotional engagement | Full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |
| T1 | T2 | C2 | Negative emotional engagement | Full sample |  | main | ✓ | 94 | 0.8 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |

### Checks: 16 failing, 49 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 6.2 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 6.5 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 5.8 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 6.1 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 6.4 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 6.7 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 4.2 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 4.5 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 0.1 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 0.2 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `estimates[est_E1_1_means]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E1_1_reg]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E1_2_means]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E1_2_means]` number_not_in_source_row: sd_ref = 0.9 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E1_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E2_1_reg]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E2_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E3_1_means]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E3_1_reg]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E3_2_means]` number_not_in_source_row: mean_ref = 6.7 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E3_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E4_1_means]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E4_1_reg]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E4_2_means]` number_not_in_source_row: mean_ref = 4.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E4_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E5_1]` number_not_in_source_row: mean_ref = 0.1 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E5_2]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E6_1]` number_not_in_source_row: mean_ref = 0.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E6_2]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual No AI” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “Team No AI” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “% Mediated” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “Bootstrapped 95 % CI” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Pathway” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[5]` exhibit_column_unreferenced: column “Interpretation” of Table 5 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 12 in both runs, 19 only here, 8 only in r2
- estimates: 20 stable, 0 with a differing field, 13 without a counterpart in r2, 0 extra in r2 (4 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'online_rct' by 2 of 3 readings; also field_rct (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
