# Split extraction, a trial — Innovation Flow: A Human–AI Collaborative Framework for Managing Innovation with Generative Artificial Intelligence (345a22429fbc)

Four passes run 2026-11-02 07:00 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 99,579 input and 51,842 output tokens, about $0.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation project tasks | Applying innovation techniques during workshops, project phases, or university sprints to solve project challenges in various sectors. | Multidisciplinary teams across 28 projects in healthcare, manufacturing, and education | p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-Personalised | Standardised innovation techniques selected by human facilitators from catalogues. | Technique applications in baseline (control) conditions. | 317 | p. 17 ✓ “Non-Personalised 317” | p. 11 ✓ “In baseline (control) conditions, innovation techniques were selected by human facilitators from standardised catalogues.” |
| T1 | T1 |  |  | Personalised | Personalised Innovation Techniques (PInnTs) generated and adapted by the IF GenAI system. | Technique applications in experimental conditions. | 412 | p. 17 ✓ “Personalised 412” | p. 11 ✓ “In experimental conditions, techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs) aligned with PG and TP.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Application Level | Percentage of applications | up | performance | rating | productivity_quality | output | Scored as basic, correct, or advanced. | p. 12 ✓ “Application level: scored as basic, correct, or advanced.” |
| O2 | Efficacy of technique | Percentage of applications | up | performance | rating | productivity_quality | output | Rated as high, medium, or low by facilitators and external experts. | p. 12 ✓ “Efficacy: rated as high, medium, or low by facilitators and external experts.” |
| O3 | Motivation and Engagement | Percentage of applications | up | subjective |  | secondary_outcome | worker | Measured via post-session surveys on a 5-point Likert scale. | p. 12 ✓ “Measured via post-session surveys on a 5-point Likert scale (1 = very low, 5 = very high).” |
| O4 | Autonomy | Percentage of applications | up | behaviour |  | other | worker | Teams' dependency on external experts was rated on a 3-point scale. | p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale: 1 = required significant facilitator input; 2 = partial autonomy (occasional facilitator support); 3 = full autonomy (independently applied techniques).” |
| O5 | Preparation time | hours | down | performance | duration | productivity_time | worker | Comparison of hours required between conventional and IF-assisted workshops. | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In innovation project tasks, Personalised versus Non-Personalised on Application Level, for full sample | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 2 | In innovation project tasks, Personalised versus Non-Personalised on Efficacy of technique, for full sample | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In innovation project tasks, Personalised versus Non-Personalised on Motivation and Engagement, for full sample | p. 17 ✓ “Table 3: Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 4 | In innovation project tasks, Personalised versus Non-Personalised on Autonomy, for full sample | p. 18 ✓ “Table 4: Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 5 | In innovation project tasks, Personalised versus Non-Personalised on Preparation time, for full sample | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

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

A diagram mapping Flow Theory dimensions, project genetics, team profiles, and Personalised Innovation Techniques without specific numeric estimates.

### Figure 2 (p. 5) — Project genetics framework.

A multidimensional map showing project genetics dimensions and parameters without specific numeric estimates.

### Figure 3 (p. 7) — Team profile framework.

A radar map illustrating team equilibrium dimensions without specific numeric estimates.

### Figure 4 (p. 9) — Theoretical and technological integration model of Innovation Flow (IF).

A conceptual synthesis linking human and AI layers without specific numeric estimates.

### Figure 5 (p. 15) — Architecture and workflow of the PInnT GenAI multi-agent generation process.

A diagram depicting the system components and multi-agent workflow without specific numeric estimates.

### Figure 6 (p. 20) — Human and genAI collaboration in Innovation Sprints.

A flow diagram illustrating collaborative interaction without specific numeric estimates.

### Numbers stated in the text

- p. 3 ✓ “Through a mixed-methods research design, this paper validates the IF framework across 28 projects spanning healthcare, manufacturing, and education.” — Sample size of projects validated.
- p. 6 ✓ “The IF system encodes these elements numerically (0–1 continuum) to feed the GenAI reasoning layer, which then selects or adapts techniques according to the project’s “genetic profile.”” — Numeric encoding scale for project elements.
- p. 7 ✓ “Each dimension is converted into a normalised index (0–100) and stored as part of the team’s digital profile.” — Team profile index scale.
- p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” — Number of pilot projects.
- p. 10 ✓ “Each project was carried out by multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators.” — Range of team sizes.
- p. 10 ✓ “In total, more than 250 participants contributed to the dataset.” — Total participant sample size.
- p. 12 ✓ “Independent innovation experts (n = 5) reviewed a sample of GenAI-generated techniques for clarity, relevance, and expected effectiveness.” — Number of expert reviewers.
- p. 12 ✓ “Measured via post-session surveys on a 5-point Likert scale (1 = very low, 5 = very high).” — Likert scale range.
- p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale: 1 = required significant facilitator input; 2 = partial autonomy (occasional facilitator support); 3 = full autonomy (independently applied techniques).” — Scale for measuring team autonomy.
- p. 16 ✓ “The system achieved an average generation latency of 63.4 s (±5.9), required 2.6 iterations per technique before acceptance, and obtained 92% expert-rated alignment between generated PInnT and project needs.” — System latency, iterations, and contextual fit.
- p. 17 ✓ “Data from 28 innovation projects and 729 technique applications confirmed that personalisation plays a critical role in the efficacy of innovation processes.” — Total projects and technique applications.
- p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication.” — Application quality for personalized techniques.
- p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes.” — Efficacy rate of personalized applications.
- p. 17 ✓ “Only 13% fell into medium or partial efficacy categories, typically in teams that were either inexperienced with innovation processes or faced significant external constraints (e.g., limited time or conflicting organisational priorities).” — Rate of medium or partial efficacy.
- p. 18 ✓ “System performance: across 28 pilot projects, the average PInnT generation latency was 63.4 s (±5.9), with an average of 2.6 iterations before facilitator approval.” — System performance metrics across pilot projects.
- p. 18 ✓ “Expert reviewers rated the contextual relevance of generated techniques at 92% (±6.3) agreement.” — Expert rating of contextual relevance.
- p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” — Reduction in workshop preparation time.
- p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” — Participant engagement and motivation metrics.
- p. 20 ✓ “The clearest demonstration of the potential of generative AI within Innovation Flow emerged from two intensive innovation sprints conducted with ten university teams in Spain and Germany, these sprints followed the process of Figure 6.” — Number of university teams in sprints.
- p. 20 ✓ “Each sprint lasted five hours and involved multidisciplinary groups of master’s students working on real-world challenges provided by partner organisations.” — Duration of innovation sprints.
- p. 20 ✓ “Sprint design: six existing innovation techniques were adapted into GenAI-enhanced versions.” — Number of innovation techniques adapted.
- p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” — Time reduction for workshop tasks.
- p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” — Inclusivity improvement reported by participants.
- p. 21 ✓ “All personalised techniques were executed correctly or at an advanced level, and 87% achieved high efficacy, reinforcing the central role of personalisation in sustaining flow and creative performance.” — Execution quality and efficacy of personalized techniques.
- p. 21 ✓ “Across projects, the average generation latency was 8.4 s (±1.9) with 2.6 iterations per technique and 92% expert-rated contextual fit.” — Latency and fit of generated techniques.
- p. 21 ✓ “Preparation time for workshops was reduced by approximately 60%, compressing multi-day ideation and prototyping tasks into a few hours.” — Percentage reduction in workshop preparation time.
- p. 21 ✓ “Reduces time-to-innovation by roughly 60%, compressing multi-day cycles into hours.” — Time-to-innovation reduction percentage.
- p. 22 ✓ “The approach halved time-to-innovation without compromising quality, while participants described AI as a co-creator that sustained momentum and widened participation.” — Description of time-to-innovation impact.
- p. 23 ✓ “Appl. Sci. 2025, 15, 11951 23 of 25 cations, teams achieved an average 58–62% reduction in preparation time while maintaining 92% expert-rated contextual fit and 87% high efficacy outcomes” — Summary of preparation time reduction and efficacy.
- p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” — Motivation and autonomy improvements.
- p. 23 ✓ “From an operational standpoint, GenAI acted as a co-creator, accelerating ideation and enabling teams to complete multi-day innovation sprints within 6–8 h without loss of quality.” — Completion time of innovation sprints.

## c. The estimates mapped to the estimands

### E1 — In innovation project tasks, Personalised versus Non-Personalised on Application Level, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, panel Application Level, col Advanced (%), row Personalised | Outcome category: Advanced | 317 | 24 |  | 412 | 83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% ; Personalised \| 412 \| 0% \| 17% \| 83%” | p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level” |
| E1_2 | supporting | Table 2, panel Application Level, col Correct (%), row Personalised | Outcome category: Correct | 317 | 47 |  | 412 | 17 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% ; Personalised \| 412 \| 0% \| 17% \| 83%” |  |
| E1_3 | supporting | Table 2, panel Application Level, col Basic (%), row Personalised | Outcome category: Basic | 317 | 29 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24% ; Personalised \| 412 \| 0% \| 17% \| 83%” |  |

*Why E1_1 is the main estimate:* The text explicitly highlights that personalised techniques achieved correct or advanced execution levels, with advanced being the highest category and prominently featured.

### E2 — In innovation project tasks, Personalised versus Non-Personalised on Efficacy of technique, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, panel Efficacy of technique, col High (%), row Personalised | Outcome category: High | 317 | 25 |  | 412 | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% ; Personalised \| 412 \| 0% \| 13% \| 87%” | p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives” |
| E2_2 | supporting | Table 2, panel Efficacy of technique, col Medium (%), row Personalised | Outcome category: Medium | 317 | 63 |  | 412 | 13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% ; Personalised \| 412 \| 0% \| 13% \| 87%” |  |
| E2_3 | supporting | Table 2, panel Efficacy of technique, col Low (%), row Personalised | Outcome category: Low | 317 | 12 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 12% \| 63% \| 25% ; Personalised \| 412 \| 0% \| 13% \| 87%” |  |

*Why E2_1 is the main estimate:* The text features the 87% high efficacy rate prominently as a key indicator of success.

### E3 — In innovation project tasks, Personalised versus Non-Personalised on Motivation and Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 5, col Mean (±SD), row Participant motivation (%) | Percentage reporting higher motivation |  |  |  |  | 79 |  | 142 |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Participant motivation (%) \| Survey item: “I felt motivated and engaged.” \| 79% \| Higher sustained engagement” | p. 23 ✓ “participants reported higher motivation (79%)” |
| E3_2 | supporting | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Personalised | Outcome category: 5 = very high | 317 | 5 |  | 412 | 21 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% ; Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_3 | supporting | Table 3, panel Motivation and Engagement, col 4 (%), row Personalised | Outcome category: 4 | 317 | 22 |  | 412 | 49 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% ; Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_4 | supporting | Table 3, panel Motivation and Engagement, col 3 (%), row Personalised | Outcome category: 3 | 317 | 47 |  | 412 | 29 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% ; Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_5 | supporting | Table 3, panel Motivation and Engagement, col 2 (%), row Personalised | Outcome category: 2 | 317 | 23 |  | 412 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% ; Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| E3_6 | supporting | Table 3, panel Motivation and Engagement, col 1 = very low (%), row Personalised | Outcome category: 1 = very low | 317 | 3 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% ; Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |

*Why E3_1 is the main estimate:* The text summarizes the results by directly quoting the 79% higher motivation figure derived from Table 5.

### E4 — In innovation project tasks, Personalised versus Non-Personalised on Autonomy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised | Outcome category: 3 = full autonomy | 317 | 2 |  | 412 | 58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% ; Personalised \| 412 \| 5% \| 37% \| 58%” | p. 23 ✓ “autonomy (58% full self-direction)” |
| E4_2 | supporting | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Personalised | Outcome category: 2 = partial autonomy | 317 | 21 |  | 412 | 37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% ; Personalised \| 412 \| 5% \| 37% \| 58%” |  |
| E4_3 | supporting | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Personalised | Outcome category: 1 = significant facilitator input | 317 | 77 |  | 412 | 5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Non-Personalised \| 317 \| 77% \| 21% \| 2% ; Personalised \| 412 \| 5% \| 37% \| 58%” |  |
| E4_4 | supporting | Table 5, col Mean (±SD), row Autonomy increase (%) | Shift from facilitator-led to team-led execution |  |  |  |  |  |  |  | +56% | 56 | mean_difference | percent |  |  |  |  |  |  | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution \| +56% \| Greater self-direction and confidence” |  |

*Why E4_1 is the main estimate:* The text cites '58% full self-direction' as the primary finding for autonomy in the results summary.

### E5 — In innovation project tasks, Personalised versus Non-Personalised on Preparation time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 5, col Mean (±SD), row Preparation time (h) | Comparison between conventional vs. IF-assisted workshops |  | 3.9 |  |  | 1.5 |  |  | ≈60% reduction | -60 | percent_change | percent |  |  | 0.05 | p < 0.05 |  |  | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h \| ≈60% reduction (p < 0.05)” | p. 18 ✓ “teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

*Why E5_1 is the main estimate:* This is the primary estimate for preparation time reduction reported in Table 5 and cited multiple times in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Row: Generation latency (s), Column: Mean (±SD): Average time for GenAI to produce output
- Table 5, Row: Iterations to approval, Column: Mean (±SD): Mean number of user refinement cycles before acceptance
- Table 5, Row: Expert contextual-fit rating (%), Column: Mean (±SD): Expert panel assessment of relevance and coherence
- Table 5, Row: Participant clarity (%), Column: Mean (±SD): Clarity of session objectives for participants
- Table 5, Row: Overall expert validation (%), Column: Mean (±SD): Proportion of projects rated successful by experts

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "observational" [proposed: quasi-experimental] (p. 10 ✓) |
| experimental_design | "across_person" (p. 17 ✓) |
| unit_of_analysis | "other" [proposed: technique applications] (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 10 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 10 ✓) |
| period_end_month | null |
| sample_size | 250 (p. 10 ✓) |
| preregistered | "not_stated" (p. 10 ✓) |
| incentivized | "not_stated" (p. 10 ✓) |
| focus_topic | ["productivity"] (p. 18 ✓) |
| focus_dimension | ["supply"] (p. 17 ✓) |
| study_notes | "The study employs a mixed-methods, quasi-experimental design across 28 projects. The main unit of analysis for the quantitative efficacy outcomes is 'technique applications' (n=317 for baseline, n=412 for personalized)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Applying innovation techniques to project challenges" |
| task_label | "ideation" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "The task encompasses diverse innovation activities like brainstorming, clustering ideas, and sketching prototypes within workshops or sprints." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-Personalised" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 317 (p. 17 ✓) |
| arm_description | "Standardised innovation techniques selected by human facilitators from catalogues." (p. 11 ✓) |
| arm_notes | "The paper does not state the exact number of participants in this arm, only the number of technique applications (n=317)." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Personalised" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 412 (p. 17 ✓) |
| arm_description | "Personalised Innovation Techniques (PInnTs) generated and adapted by the IF GenAI system." (p. 11 ✓) |
| arm_notes | "The paper does not state the exact number of participants in this arm, only the number of technique applications (n=412)." |
| ai_model | "GPT-type (GPT 4.5, OpenAI Inc., San Francisco, CA, USA) architectures" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | true (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 22 result row(s) (5 reference-arm rows, 10 marked main). Quotes found: 83/83.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Application Level | full sample |  | reference | ✓ | 317 | 24 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | T1 | C | Application Level | full sample |  | main | ✓ | 412 | 83 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | T1 | C | Application Level | full sample |  | supporting |  | 412 | 17 |  |  |  |  | Table 2, panel Application Level, col Correct (%), row Personalised |
| T1 | T1 | C | Application Level | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Application Level, col Basic (%), row Personalised |
| T1 | C |  | Efficacy of technique | full sample |  | reference | ✓ | 317 | 25 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | main | ✓ | 412 | 87 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 13 |  |  |  |  | Table 2, panel Efficacy of technique, col Medium (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Efficacy of technique, col Low (%), row Personalised |
| T1 | C |  | Motivation and Engagement | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | T1 | C | Motivation and Engagement | full sample |  | main | ✓ |  | 79 |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | T1 | C | Motivation and Engagement | full sample |  | supporting |  | 412 | 21 |  |  |  |  | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and Engagement | full sample |  | supporting |  | 412 | 49 |  |  |  |  | Table 3, panel Motivation and Engagement, col 4 (%), row Personalised |
| T1 | T1 | C | Motivation and Engagement | full sample |  | supporting |  | 412 | 29 |  |  |  |  | Table 3, panel Motivation and Engagement, col 3 (%), row Personalised |
| T1 | T1 | C | Motivation and Engagement | full sample |  | supporting |  | 412 | 1 |  |  |  |  | Table 3, panel Motivation and Engagement, col 2 (%), row Personalised |
| T1 | T1 | C | Motivation and Engagement | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 3, panel Motivation and Engagement, col 1 = very low (%), row Personalised |
| T1 | C |  | Autonomy | full sample |  | reference | ✓ | 317 | 2 |  |  |  |  | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | main | ✓ | 412 | 58 |  |  |  |  | Table 4, panel Autonomy, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 37 |  |  |  |  | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 5 |  |  |  |  | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  |  |  |  | +56% |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | C |  | Preparation time | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 5, col Mean (±SD), row Preparation time (h) |
| T1 | T1 | C | Preparation time | full sample |  | main | ✓ |  | 1.5 |  | ≈60% reduction |  | p < 0.05 | Table 5, col Mean (±SD), row Preparation time (h) |

### Checks: 2 failing, 26 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 729 exceeds sample_size 250
- **fail** `estimates[E5_1]` source_cell_mismatch: effect -60 is not printed in the cited cell “Baseline = 3.9 h → IF = 1.5 h” (Table 5, row “Preparation time (h)”, column “Mean (±SD)”)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[16].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[17].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[18].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[19].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 24 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E1_2]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E1_3]` number_not_in_source_row: mean_ref = 29 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: mean_ref = 25 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_2]` number_not_in_source_row: mean_ref = 63 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_3]` number_not_in_source_row: mean_ref = 12 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_2]` number_not_in_source_row: mean_ref = 5 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_3]` number_not_in_source_row: mean_ref = 22 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_4]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_5]` number_not_in_source_row: mean_ref = 23 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_6]` number_not_in_source_row: mean_ref = 3 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 2 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_2]` number_not_in_source_row: mean_ref = 21 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_3]` number_not_in_source_row: mean_ref = 77 is not in the cited row “Personalised” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Application Level carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Efficacy of technique carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 3 Motivation and Engagement carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 4 Autonomy carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Description/Measurement Basis” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Result/Impact” of Table 5 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 5 of 5
- estimands: 5 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 3 with a differing field, 3 without a counterpart in r2, 0 extra in r2
- design cells equal: study 7/12, tasks 4/4, arms 15/16

Disagreements:

- `study.research_design`: the runs give 'observational' and 'other'
- `study.experimental_design`: the runs give 'across_person' and None
- `study.unit_of_analysis`: the runs give 'other' and 'team'
- `study.focus_topic`: the runs give ('productivity',) and ('other', 'productivity')
- `study.focus_dimension`: the runs give ('supply',) and ('demand',)
- `tasks[0].arms[1].ai_model`: the runs give 'GPT-type (GPT 4.5, OpenAI Inc., San Francisco, CA, USA) architectures' and 'GPT 4.5'
- `tasks[0].results[10]`: estimate E3_2: run r2 gives role=main
- `tasks[0].results[19]`: estimate E4_4: run r2 gives n_obs=142
- `tasks[0].results[21]`: estimate E5_1: run r2 gives n_obs=142, effect_value=60, p_value=None
