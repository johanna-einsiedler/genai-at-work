# Split extraction, a trial — Innovation Flow: A Human–AI Collaborative Framework for Managing Innovation with Generative Artificial Intelligence (345a22429fbc)

Four passes run 2026-11-04 01:12 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 38,436 input and 5,198 output tokens, about $0.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation projects | Application of innovation techniques in innovation projects across healthcare, manufacturing, and education. | Multidisciplinary teams of professionals, students, and educators | p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Standardised techniques | Innovation techniques selected by human facilitators from standardised catalogues. | Multidisciplinary teams of professionals, students, and educators | 317 | p. 17 ✓ “Non-Personalised” | p. 11 ✓ “In baseline (control) conditions, innovation techniques were selected by human facilitators from standardised catalogues.” |
| T1 | T1 |  |  | Personalised Innovation Techniques (PInnTs) | Personalised Innovation Techniques (PInnTs) generated and adapted by the IF GenAI system. | Multidisciplinary teams of professionals, students, and educators | 412 | p. 17 ✓ “Personalised” | p. 11 ✓ “In experimental conditions, techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs) aligned with PG and TP.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Application level | Classes | up | performance | rating | productivity_quality | output | Scored by application quality as basic, correct, or advanced. | p. 12 ✓ “Application level: scored as basic, correct, or advanced.” |
| O2 | Efficacy of technique | Classes | up | performance | rating | productivity_quality | output | Rated as high, medium, or low by facilitators and external experts based on achieving intended objectives. | p. 12 ✓ “Efficacy: rated as high, medium, or low by facilitators and external experts.” |
| O3 | Motivation and engagement | 1-5 scale | up | subjective |  | secondary_outcome | worker | Assessed via post-session surveys measuring sustained participation, enjoyment, and willingness to continue. | p. 12 ✓ “Measured via post-session surveys on a 5-point Likert scale (1 = very low, 5 = very high).” |
| O4 | Autonomy | 1-3 scale | up | behaviour |  | other | worker | Teams' dependency on external experts was rated on a 3-point scale. | p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale: 1 = required significant facilitator input; 2 = partial autonomy (occasional facilitator support); 3 = full autonomy (independently applied techniques).” |
| O5 | Preparation time | hours | down | performance | duration | productivity_time | worker | Measured in hours comparing GenAI-enabled versus facilitator-led processes. | p. 12 ✓ “Time-to-completion: measured in hours/days for ideation and prototyping tasks.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on application level, for full sample. | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 2 | In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on efficacy of technique, for full sample. | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on motivation and engagement, for full sample. | p. 17 ✓ “Table 3: Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 4 | In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on autonomy, for full sample. | p. 18 ✓ “Table 4: Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 5 | In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on preparation time, for full sample. | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

## b. The exhibits as printed

### Table 1 (p. 10) — Distribution of pilot projects.

Cells found on the page: 6/6 (table_cells).

| Sector | Number of Projects | Team Size (Range) | Representative Contexts |
|---|---|---|---|
| Healthcare | 13 | 5–12 | Hospital teams, nurse-led initiatives, and patient service redesign |
| Manufacturing | 9 | 4–10 | Safety equipment, production workflows, and product redesign |
| Education | 6 | 4–8 | University innovation sprints, and classroom-based innovation training |

### Table 2 (p. 17) — Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.

Cells found on the page: 16/16 (table_cells).

**Panel Application Level**

**Application Level**
|  | n (Techniques) | Basic (%) | Correct (%) | Advanced (%) |
|---|---|---|---|---|
| Non-Personalised | 317 | 29% | 47% | 24% |
| Personalised | 412 | 0% | 17% | 83% |

**Panel Efficacy of technique**

**Efficacy of technique**
|  | n (Techniques) | Low (%) | Medium (%) | High (%) |
|---|---|---|---|---|
| Non-Personalised | 317 | 12% | 63% | 25% |
| Personalised | 412 | 0% | 13% | 87% |

### Table 3 (p. 17) — Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.

Cells found on the page: 12/12 (table_cells).

**Panel Motivation and Engagement**

**Motivation and Engagement**
|  | n (Techniques) | 1 = very low (%) | 2 (%) | 3 (%) | 4 (%) | 5 = very high (%) |
|---|---|---|---|---|---|---|
| Non-Personalised | 317 | 3% | 23% | 47% | 22% | 5% |
| Personalised | 412 | 0% | 1% | 29% | 49% | 21% |

### Table 4 (p. 18) — Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.

Cells found on the page: 8/8 (table_cells).

**Panel Autonomy**

**Autonomy**
|  | n (Techniques) | 1 = significant facilitator input (%) | 2 = partial autonomy (%) | 3 = full autonomy (%) |
|---|---|---|---|---|
| Non-Personalised | 317 | 77% | 21% | 2% |
| Personalised | 412 | 5% | 37% | 58% |

### Table 5 (p. 19) — Quantitative performance summary of the Innovation Flow (IF) GenAI system across pilot projects (n = 142 participants).

Cells found on the page: 9/9 (table_cells).

| Metric | Description/Measurement Basis | Mean (±SD) | Result/Impact |
|---|---|---|---|
| Generation latency (s) | Average time for GenAI to produce a PInnT output | 63.4 s (±5.9) | Strong validity of AI-generated content |
| Iterations to approval | Mean number of user refinement cycles before acceptance | 2.6 | Confirms efficient human–AI co-editing loop |
| Expert contextual-fit rating (%) | Expert panel assessment of relevance and coherence | 92 ± 6.3% | Strong validity of AI-generated content |
| Preparation time (h) | Comparison between conventional vs. IF-assisted workshops | Baseline = 3.9 h → IF = 1.5 h | ≈60% reduction (p < 0.05) |
| Participant clarity (%) | Survey item: “The session objectives were clear.” | 87% | Improved cognitive alignment |
| Participant motivation (%) | Survey item: “I felt motivated and engaged.” | 79% | Higher sustained engagement |
| Autonomy increase (%) | Shift from facilitator-led to team-led execution | +56% | Greater self-direction and confidence |
| Overall expert validation (%) | Proportion of projects rated successful | 92% | Consistent expert confirmation of efficacy |

### Figure 1 (p. 2) — Flow Theory and its extension to Innovation Flow and Personalised Innovation Techniques (PInnTs).

A conceptual diagram showing Flow Theory models. No numbers related to arms or effects are printed.

### Figure 2 (p. 5) — Project genetics framework.

A conceptual diagnostic model with no numeric effect sizes or sample sizes.

### Figure 3 (p. 7) — Team profile framework.

Illustrates the team profile construct; contains no specific numbers estimating outcomes or describing study samples.

### Figure 4 (p. 9) — Theoretical and technological integration model of Innovation Flow (IF).

A structural overview diagram connecting theories and constructs, with no numerical findings.

### Figure 5 (p. 15) — Architecture and workflow of the PInnT GenAI multi-agent generation process.

Shows a workflow pipeline. No printed numbers on sample sizes or results.

### Figure 6 (p. 20) — Human and genAI collaboration in Innovation Sprints.

A structural diagram representing the innovation sprint process.

### Numbers stated in the text

- p. 3 ✓ “(3) Empirical validation: to test the IF framework across 28 innovation projects in healthcare, manufacturing, and education using a mixed-methods design combining grounded theory and quasi-experimental approaches.” — Study sample of projects for empirical validation.
- p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” — Project sample size and context.
- p. 10 ✓ “Each project was carried out by multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators.” — Team size and composition.
- p. 10 ✓ “In total, more than 250 participants contributed to the dataset.” — Total participant sample size.
- p. 16 ✓ “The system achieved an average generation latency of 63.4 s (±5.9), required 2.6 iterations per technique before acceptance, and obtained 92% expert-rated alignment between generated PInnT and project needs.” — System performance metrics (latency, iterations, alignment).
- p. 17 ✓ “Data from 28 innovation projects and 729 technique applications confirmed that personalisation plays a critical role in the efficacy of innovation processes.” — Total sample of projects and technique applications.
- p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” — Efficacy of personalized techniques execution.
- p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” — Proportion of personalized applications rated highly effective.
- p. 17 ✓ “Only 13% fell into medium or partial efficacy categories, typically in teams that were either inexperienced with innovation processes or faced significant external constraints (e.g., limited time or conflicting organisational priorities).” — Proportion of personalized applications rated as medium or partial efficacy.
- p. 18 ✓ “System performance: across 28 pilot projects, the average PInnT generation latency was 63.4 s (±5.9), with an average of 2.6 iterations before facilitator approval.” — AI generation latency and iterations.
- p. 18 ✓ “Expert reviewers rated the contextual relevance of generated techniques at 92% (±6.3) agreement.” — Expert rating of contextual relevance.
- p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” — Reduction in preparation time with the IF system.
- p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” — Survey results on engagement and clarity.
- p. 20 ✓ “The clearest demonstration of the potential of generative AI within Innovation Flow emerged from two intensive innovation sprints conducted with ten university teams in Spain and Germany, these sprints followed the process of Figure 6.” — Sample for the intensive innovation sprints.
- p. 20 ✓ “Each sprint lasted five hours and involved multidisciplinary groups of master’s students working on real-world challenges provided by partner organisations.” — Duration and participants of the sprints.
- p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” — Time reduction for completing innovation tasks.
- p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” — Perceived improvement in discussion inclusivity.
- p. 21 ✓ “All personalised techniques were executed correctly or at an advanced level, and 87% achieved high efficacy, reinforcing the central role of personalisation in sustaining flow and creative performance.” — Performance and efficacy of personalized techniques.
- p. 21 ✓ “Across projects, the average generation latency was 8.4 s (±1.9) with 2.6 iterations per technique and 92% expert-rated contextual fit.” — System metrics including latency, iterations, and contextual fit.
- p. 21 ✓ “Preparation time for workshops was reduced by approximately 60%, compressing multi-day ideation and prototyping tasks into a few hours.” — Reduction in workshop preparation time.
- p. 23 ✓ “Appl. Sci. 2025, 15, 11951 23 of 25 cations, teams achieved an average 58–62% reduction in preparation time while maintaining 92% expert-rated contextual fit and 87% high efficacy outcomes” — Summary of key quantitative improvements.
- p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” — Summary of motivation and autonomy outcomes.
- p. 23 ✓ “From an operational standpoint, GenAI acted as a co-creator, accelerating ideation and enabling teams to complete multi-day innovation sprints within 6–8 h without loss of quality.” — Speed and duration of GenAI-enabled sprints.

## c. The estimates mapped to the estimands

### E1 — In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on application level, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_adv | main | Table 2, panel Application Level, col Advanced (%), row Personalised | Full sample, Advanced application level | 317 | 24 |  | 412 | 83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% Personalised \| 412 \| 0% \| 17% \| 83%” | p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” |
| E1_corr | supporting | Table 2, panel Application Level, col Correct (%), row Personalised | Full sample, Correct application level | 317 | 47 |  | 412 | 17 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% Personalised \| 412 \| 0% \| 17% \| 83%” |  |
| E1_bas | supporting | Table 2, panel Application Level, col Basic (%), row Personalised | Full sample, Basic application level | 317 | 29 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% Personalised \| 412 \| 0% \| 17% \| 83%” |  |

*Why E1_adv is the main estimate:* Highest level of application (advanced), explicitly highlighted in the text as a marker of the personalized approach's success.

### E2 — In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on efficacy of technique, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_high | main | Table 2, panel Efficacy of technique, col High (%), row Personalised | Full sample, High efficacy | 317 | 25 |  | 412 | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% Personalised \| 412 \| 0% \| 13% \| 87%” | p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” |
| E2_med | supporting | Table 2, panel Efficacy of technique, col Medium (%), row Personalised | Full sample, Medium efficacy | 317 | 63 |  | 412 | 13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% Personalised \| 412 \| 0% \| 13% \| 87%” |  |
| E2_low | supporting | Table 2, panel Efficacy of technique, col Low (%), row Personalised | Full sample, Low efficacy | 317 | 12 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% Personalised \| 412 \| 0% \| 13% \| 87%” |  |

*Why E2_high is the main estimate:* The text explicitly highlights the 87% high efficacy rate for personalized techniques.

### E3 — In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on motivation and engagement, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_5 | main | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Personalised | Full sample, Motivation level 5 (very high) | 317 | 5 |  | 412 | 21 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_4 | supporting | Table 3, panel Motivation and Engagement, col 4 (%), row Personalised | Full sample, Motivation level 4 | 317 | 22 |  | 412 | 49 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_3 | supporting | Table 3, panel Motivation and Engagement, col 3 (%), row Personalised | Full sample, Motivation level 3 | 317 | 47 |  | 412 | 29 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |

*Why E3_5 is the main estimate:* Represents the highest level of motivation.

### E4 — In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on autonomy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_3 | main | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised | Full sample, full autonomy | 317 | 2 |  | 412 | 58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% Personalised \| 412 \| 5% \| 37% \| 58%” | p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” |
| E4_2 | supporting | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Personalised | Full sample, partial autonomy | 317 | 21 |  | 412 | 37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% Personalised \| 412 \| 5% \| 37% \| 58%” |  |
| E4_1 | supporting | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Personalised | Full sample, significant facilitator input | 317 | 77 |  | 412 | 5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% Personalised \| 412 \| 5% \| 37% \| 58%” |  |
| E4_tab5 | supporting | Table 5, col Mean (±SD), row Autonomy increase (%) | Summary metric for autonomy shift |  |  |  |  |  |  | 142 | +56% | 56 | mean_difference | percent |  |  |  |  |  |  | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution \| +56%” |  |

*Why E4_3 is the main estimate:* Full autonomy, highlighted in the text.

### E5 — In innovation projects, Personalised Innovation Techniques (PInnTs) versus Standardised techniques on preparation time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 5, col Result/Impact, row Preparation time (h) | Comparison between conventional vs. IF-assisted workshops |  | 3.9 |  |  | 1.5 |  | 142 | ≈60% reduction | 60 | percent_change | percent |  |  |  | < 0.05 |  |  | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h \| ≈60% reduction (p < 0.05)” | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

*Why E5_main is the main estimate:* The main table for IF system performance showing preparation time reduction.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Row 'Generation latency (s)', column 'Mean (±SD)': Average time for GenAI to produce a PInnT output.
- Table 5, Row 'Iterations to approval', column 'Mean (±SD)': Mean number of user refinement cycles before acceptance.
- Table 5, Row 'Expert contextual-fit rating (%)', column 'Mean (±SD)': Expert panel assessment of relevance and coherence.
- Table 5, Row 'Participant clarity (%)', column 'Mean (±SD)': Participant survey rating on session objectives clarity.
- Table 5, Row 'Participant motivation (%)', column 'Mean (±SD)': Participant survey rating on feeling motivated and engaged (different metric than Table 3).
- Table 5, Row 'Overall expert validation (%)', column 'Mean (±SD)': Proportion of projects rated successful.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "other" [proposed: quasi-experimental] (p. 10 ✓) |
| identification_strategy | "other" [proposed: quasi-experimental comparison] (p. 11 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "team" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 10 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 10 ✓) |
| period_end_month | null |
| sample_size | 250 (p. 10 ✓) |
| preregistered | "not_stated" (p. 10 ✓) |
| incentivized | "not_stated" (p. 10 ✓) |
| focus_topic | ["productivity", "other"] [proposed: innovation outcomes] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study evaluates a methodology across 28 projects. Participants count is \"more than 250\", but survey results say N=142. The number 317 and 412 in the provided arm samples correspond to the number of technique applications, not the number of participants." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Innovation projects" |
| task_label | "ideation" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✗) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "Tasks involve applying innovation techniques to address real-world problems in different domains." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Standardised techniques" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "Multidisciplinary teams of professionals, students, and educators" (p. 10 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 317 (p. 17 ✓) |
| arm_description | "Innovation techniques selected by human facilitators from standardised catalogues." (p. 11 ✓) |
| arm_notes | "The 317 count is for technique applications, not the number of participants." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Personalised Innovation Techniques (PInnTs)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "Multidisciplinary teams of professionals, students, and educators" (p. 10 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 412 (p. 17 ✓) |
| arm_description | "Personalised Innovation Techniques (PInnTs) generated and adapted by the IF GenAI system." (p. 11 ✓) |
| arm_notes | "The 412 count is for technique applications, not the number of participants." |
| ai_model | "GPT 4.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | true (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 19 result row(s) (5 reference-arm rows, 10 marked main). Quotes found: 75/78.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Application level | full sample |  | reference | ✓ | 317 | 24 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | T1 | C | Application level | full sample |  | main | ✓ | 412 | 83 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | T1 | C | Application level | full sample |  | supporting |  | 412 | 17 |  |  |  |  | Table 2, panel Application Level, col Correct (%), row Personalised |
| T1 | T1 | C | Application level | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Application Level, col Basic (%), row Personalised |
| T1 | C |  | Efficacy of technique | full sample |  | reference | ✓ | 317 | 25 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | main | ✓ | 412 | 87 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 13 |  |  |  |  | Table 2, panel Efficacy of technique, col Medium (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Efficacy of technique, col Low (%), row Personalised |
| T1 | C |  | Motivation and engagement | full sample |  | reference | ✓ | 317 | 5 |  |  |  |  | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | main | ✓ | 412 | 21 |  |  |  |  | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 49 |  |  |  |  | Table 3, panel Motivation and Engagement, col 4 (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 29 |  |  |  |  | Table 3, panel Motivation and Engagement, col 3 (%), row Personalised |
| T1 | C |  | Autonomy | full sample |  | reference | ✓ | 317 | 2 |  |  |  |  | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | main | ✓ | 412 | 58 |  |  |  |  | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 37 |  |  |  |  | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 5 |  |  |  |  | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  |  |  |  | +56% |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | C |  | Preparation time | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 5, col Result/Impact, row Preparation time (h) |
| T1 | T1 | C | Preparation time | full sample |  | main | ✓ |  | 1.5 |  | ≈60% reduction |  | < 0.05 | Table 5, col Result/Impact, row Preparation time (h) |

### Checks: 6 failing, 26 warnings

- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 10): "Multidisciplinary teams of professionals, students, and educators"
- **fail** `tasks[0].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 10): "Multidisciplinary teams of professionals, students, and educators"
- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 10): "Multidisciplinary teams of professionals, students, and educators"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 317 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 412 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 729 exceeds sample_size 250
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[13].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[14].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[15].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[16].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `estimates[E1_adv]` number_not_in_source_row: mean_ref = 24 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E1_corr]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E1_bas]` number_not_in_source_row: mean_ref = 29 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_high]` number_not_in_source_row: mean_ref = 25 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_med]` number_not_in_source_row: mean_ref = 63 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_low]` number_not_in_source_row: mean_ref = 12 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_5]` number_not_in_source_row: mean_ref = 5 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_4]` number_not_in_source_row: mean_ref = 22 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_3]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_3]` number_not_in_source_row: mean_ref = 2 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_2]` number_not_in_source_row: mean_ref = 21 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 77 is not in the cited row “Personalised” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Application Level carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Efficacy of technique carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 3 Motivation and Engagement carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “1 = very low (%)” of Table 3 Motivation and Engagement is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “2 (%)” of Table 3 Motivation and Engagement is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 4 Autonomy carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Description/Measurement Basis” of Table 5 is never cited although the panel is in use
