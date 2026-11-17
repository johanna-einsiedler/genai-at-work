# Split extraction, a trial — Innovation Flow: A Human–AI Collaborative Framework for Managing Innovation with Generative Artificial Intelligence (345a22429fbc)

Four passes run 2026-11-17 23:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 96,295 input and 52,211 output tokens, about $0.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation technique application in pilot projects | Multidisciplinary teams applied innovation techniques to real-world challenges across healthcare, manufacturing, and education sectors, using either standardised methods or GenAI-personalised techniques. | multidisciplinary teams ranging from 4 to 12 members | p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-Personalised | innovation techniques were selected by human facilitators from standardised catalogues | multidisciplinary teams ranging from 4 to 12 members | 317 | p. 17 ✓ “Non-Personalised 317” | p. 11 ✓ “In baseline (control) conditions, innovation techniques were selected by human facilitators from standardised catalogues.” |
| T1 | T1 |  |  | Personalised | techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques | multidisciplinary teams ranging from 4 to 12 members | 412 | p. 17 ✓ “Personalised 412” | p. 11 ✓ “In experimental conditions, techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs) aligned with PG and TP.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Application level | Classes | up | performance | rating | productivity_quality | output | scored as basic, correct, or advanced | p. 12 ✓ “Application level: scored as basic, correct, or advanced.” |
| O2 | Efficacy of technique | Classes | up | performance | rating | productivity_quality | output | rated as high, medium, or low by facilitators and external experts | p. 12 ✓ “Efficacy: rated as high, medium, or low by facilitators and external experts.” |
| O3 | Motivation and engagement | 5-point scale | up | subjective |  | secondary_outcome | worker | assessed via post-session Likert-scale surveys | p. 12 ✓ “Motivation and engagement: assessed via post-session Likert-scale surveys.” |
| O4 | Autonomy | 3-point scale | up | behaviour |  | secondary_outcome | worker | rated on a 3-point scale by dependency on external experts | p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale” |
| O5 | Preparation time | hours | down | performance | duration | productivity_time | worker | comparison between conventional vs IF-assisted workshops | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |
| O6 | Time-to-completion | hours | down | performance | duration | productivity_time | worker | measured in hours or days for ideation and prototyping tasks | p. 12 ✓ “Time-to-completion: measured in hours/days for ideation and prototyping tasks.” |
| O7 | Participant clarity | % | up | subjective |  | secondary_outcome | worker | post-session surveys | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |
| O8 | Autonomy increase | % | up | behaviour |  | secondary_outcome | worker | shift from facilitator-led to team-led execution | p. 19 ✓ “Autonomy increase (%) Shift from facilitator-led to team-led execution +56% Greater self-direction and confidence” |
| O9 | Participant motivation | % | up | subjective |  | secondary_outcome | worker | post-session surveys | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |
| O10 | Inclusivity of discussions | % | up | subjective |  | secondary_outcome | worker | post-sprint surveys | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Application level. | p. 17 ✓ “Table 2. Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Efficacy of technique. | p. 17 ✓ “Table 2. Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Motivation and engagement. | p. 17 ✓ “Table 3. Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on Autonomy. | p. 18 ✓ “Table 4. Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Preparation time. | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Time-to-completion. | p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Participant clarity. | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Autonomy increase. | p. 19 ✓ “Autonomy increase (%) Shift from facilitator-led to team-led execution +56% Greater self-direction and confidence” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Participant motivation. | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Inclusivity of discussions. | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |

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

|  | n (Techniques) | 1 = very low (%) | 2 (%) | 3 (%) | 4 (%) | 5 = very high (%) |
|---|---|---|---|---|---|---|
| Non-Personalised | 317 | 3% | 23% | 47% | 22% | 5% |
| Personalised | 412 | 0% | 1% | 29% | 49% | 21% |

### Table 4 (p. 18) — Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.

Cells found on the page: 8/8 (table_cells).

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

### Figure 1 (p. 2) — Figure 1. Flow Theory and its extension to Innovation Flow and Personalised Innovation Techniques (PInnTs).

Conceptual diagram of Flow Theory and project genetics mapping, without extracted numerical estimates.

### Figure 2 (p. 5) — Figure 2. Project genetics framework.

A multi-dimensional grid showing a project's composition across object, people, method, and business, without numerical data.

### Figure 3 (p. 7) — Figure 3. Team profile framework.

A radar map illustrating team capabilities across six core dimensions, without numerical data.

### Figure 4 (p. 9) — Figure 4. Theoretical and technological integration model of Innovation Flow (IF).

A continuous feedback system diagram linking theories and variables, without numerical data.

### Figure 5 (p. 15) — Figure 5. Architecture and workflow of the PInnT GenAI multi-agent generation process.

A workflow diagram showing step-by-step processing of PInnT Generation via LLMs, without numerical data.

### Figure 6 (p. 20) — Figure 6. Human and genAI collaboration in Innovation Sprints.

A diagram describing the collaboration process between humans and GenAI in sprints, without numerical data.

### Numbers stated in the text

- p. 3 ✓ “Through a mixed-methods research design, this paper validates the IF framework across 28 projects spanning healthcare, manufacturing, and education.” — Number of validation projects.
- p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” — Total number of innovation projects in empirical phase.
- p. 10 ✓ “Each project was carried out by multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators.” — Size range of multidisciplinary teams.
- p. 10 ✓ “In total, more than 250 participants contributed to the dataset.” — Total number of participants.
- p. 12 ✓ “Number of applications: 729 total applications across 28 projects.” — Total number of technique applications.
- p. 12 ✓ “Independent innovation experts (n = 5) reviewed a sample of GenAI-generated techniques for clarity, relevance, and expected effectiveness.” — Number of independent innovation experts.
- p. 16 ✓ “The system achieved an average generation latency of 63.4 s ( ±5.9), required 2.6 iterations per technique before acceptance, and obtained 92% expert-rated alignment between generated PInnT and project needs.” — System generation latency, iteration count, and expert alignment.
- p. 17 ✓ “Data from 28 innovation projects and 729 technique applications confirmed that personalisation plays a critical role in the efficacy of innovation processes.” — Total projects and technique applications analyzed.
- p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” — Percentage of correctly applied adapted techniques.
- p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” — Percentage of highly effective personalised applications.
- p. 17 ✓ “Only 13% fell into medium or partial efficacy categories, typically in teams that were either inexperienced with innovation processes or faced significant external constraints (e.g., limited time or conflicting organisational priorities).” — Percentage of medium or partial efficacy applications.
- p. 18 ✓ “System performance: across 28 pilot projects, the average PInnT generation latency was 63.4 s ( ±5.9), with an average of 2.6 iterations before facilitator approval.” — System performance latency and iteration averages.
- p. 18 ✓ “Expert reviewers rated the contextual relevance of generated techniques at 92% (±6.3) agreement.” — Expert rating for contextual relevance of generated techniques.
- p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” — Reduction in preparation time.
- p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” — Post-session engagement metrics from participants.
- p. 20 ✓ “The clearest demonstration of the potential of generative AI within Innovation Flow emerged from two intensive innovation sprints conducted with ten university teams in Spain and Germany, these sprints followed the process of Figure 6.” — Number of intensive innovation sprints and university teams.
- p. 20 ✓ “Each sprint lasted five hours and involved multidisciplinary groups of master’s students working on real-world challenges provided by partner organisations.” — Duration of each innovation sprint.
- p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” — Time compression of innovation tasks.
- p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” — Percentage of participants finding discussions more inclusive.
- p. 21 ✓ “Across projects, the average generation latency was 8.4 s ( ±1.9) with 2.6 iterations per technique and 92% expert-rated contextual fit.” — Average latency, iterations, and contextual fit across projects.
- p. 21 ✓ “Preparation time for workshops was reduced by approximately 60%, compressing multi-day ideation and prototyping tasks into a few hours.” — Percentage reduction in workshop preparation time.
- p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” — Motivation and autonomy outcomes resulting from personalised techniques.
- p. 23 ✓ “From an operational standpoint, GenAI acted as a co-creator, accelerating ideation and enabling teams to complete multi-day innovation sprints within 6–8 h without loss of quality.” — Accelerated time to complete multi-day innovation sprints.

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Application level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 2, panel Application Level, col Advanced (%), row Personalised | Advanced application level | 317 | 24 |  | 412 | 83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 17% \| 83%” | p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” |
| est_E1_supp1 | supporting | Table 2, panel Application Level, col Correct (%), row Personalised | Correct application level | 317 | 47 |  | 412 | 17 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 17% \| 83%” |  |
| est_E1_supp2 | supporting | Table 2, panel Application Level, col Basic (%), row Personalised | Basic application level | 317 | 29 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 17% \| 83%” |  |

*Why est_E1_main is the main estimate:* The authors highlight the advanced category in the text as their primary finding.

### E2 — In T1, T1 versus C on Efficacy of technique.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 2, panel Efficacy of technique, col High (%), row Personalised | High efficacy level | 317 | 25 |  | 412 | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 13% \| 87%” | p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” |
| est_E2_supp1 | supporting | Table 2, panel Efficacy of technique, col Medium (%), row Personalised | Medium efficacy level | 317 | 63 |  | 412 | 13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 13% \| 87%” |  |
| est_E2_supp2 | supporting | Table 2, panel Efficacy of technique, col Low (%), row Personalised | Low efficacy level | 317 | 12 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 13% \| 87%” |  |

*Why est_E2_main is the main estimate:* The text emphasizes the high efficacy category.

### E3 — In T1, T1 versus C on Motivation and engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 3, col 5 = very high (%), row Personalised | Score 5 on motivation | 317 | 5 |  | 412 | 21 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| est_E3_supp1 | supporting | Table 3, col 4 (%), row Personalised | Score 4 on motivation | 317 | 22 |  | 412 | 49 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| est_E3_supp2 | supporting | Table 3, col 3 (%), row Personalised | Score 3 on motivation | 317 | 47 |  | 412 | 29 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| est_E3_supp3 | supporting | Table 3, col 2 (%), row Personalised | Score 2 on motivation | 317 | 23 |  | 412 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |
| est_E3_supp4 | supporting | Table 3, col 1 = very low (%), row Personalised | Score 1 on motivation | 317 | 3 |  | 412 | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |

*Why est_E3_main is the main estimate:* Highest rating scale value representing the greatest success.

### E4 — In T1, T1 versus C on Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 4, col 3 = full autonomy (%), row Personalised | Score 3 (full autonomy) | 317 | 2 |  | 412 | 58 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Personalised \| 412 \| 5% \| 37% \| 58%” | p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” |
| est_E4_supp1 | supporting | Table 4, col 2 = partial autonomy (%), row Personalised | Score 2 (partial autonomy) | 317 | 21 |  | 412 | 37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Personalised \| 412 \| 5% \| 37% \| 58%” |  |
| est_E4_supp2 | supporting | Table 4, col 1 = significant facilitator input (%), row Personalised | Score 1 (significant input) | 317 | 77 |  | 412 | 5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Personalised \| 412 \| 5% \| 37% \| 58%” |  |

*Why est_E4_main is the main estimate:* Highest level of autonomy highlighted in the text.

### E5 — In T1, T1 versus C on Preparation time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 5, col Mean (±SD), row Preparation time (h) | Comparison of mean preparation time |  | 3.9 |  |  | 1.5 |  |  | ≈60% reduction | 60 | percent_change | percent |  |  |  | < 0.05 |  |  | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h \| ≈60% reduction (p < 0.05)” | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

*Why est_E5_main is the main estimate:* Main table reporting preparation time reduction.

### E6 — In T1, T1 versus C on Time-to-completion.

*No estimate mapped.*

### E7 — In T1, T1 versus C on Participant clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 5, col Mean (±SD), row Participant clarity (%) | Survey percentage |  |  |  |  | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Participant clarity (%) \| Survey item: “The session objectives were clear.” \| 87% \| Improved cognitive alignment” | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |

*Why est_E7_main is the main estimate:* Main survey outcome reporting clarity.

### E8 — In T1, T1 versus C on Autonomy increase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 5, col Mean (±SD), row Autonomy increase (%) | Shift from facilitator-led to team-led execution |  |  |  |  |  |  |  | +56% | 56 | mean_difference | percent |  |  |  |  |  |  | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution \| +56% \| Greater self-direction and confidence” |  |

*Why est_E8_main is the main estimate:* Main summary of autonomy shift.

### E9 — In T1, T1 versus C on Participant motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 5, col Mean (±SD), row Participant motivation (%) | Survey percentage |  |  |  |  | 79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Participant motivation (%) \| Survey item: “I felt motivated and engaged.” \| 79% \| Higher sustained engagement” | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |

*Why est_E9_main is the main estimate:* Main survey outcome reporting motivation.

### E10 — In T1, T1 versus C on Inclusivity of discussions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | text | Post-sprint survey on inclusivity |  |  |  |  | 82 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |  |

*Why est_E10_main is the main estimate:* Only report of inclusivity.

### Estimands without a number

- E6: The text describes a reduction in time (e.g., from 3-5 days to 6-8 hours) but does not provide a single point estimate for the average time-to-completion across all projects.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Overall expert validation (%): Proportion of projects rated successful

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "other" [proposed: quasi-experimental methods] (p. 10 ✓) |
| identification_strategy | "other" [proposed: quasi-experimental comparison] (p. 19 ✓) |
| experimental_design | "across_person" (p. 17 ✓) |
| unit_of_analysis | "team" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 10 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 10 ✓) |
| period_end_month | null |
| sample_size | 250 (p. 10 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Innovation technique application in pilot projects" |
| task_label | "ideation" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "Tasks span across multiple different innovation pilot projects in various industries." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-Personalised" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators." (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 317 (p. 17 ✓) |
| arm_description | "innovation techniques were selected by human facilitators from standardised catalogues" (p. 11 ✓) |
| arm_notes | "Sample sizes per arm (n_arm) are not explicitly given in terms of number of participants, only the total number of technique applications." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Personalised" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators." (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 412 (p. 17 ✓) |
| arm_description | "techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-type (GPT 4.5, OpenAI Inc., San Francisco, CA, USA)" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | true (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 86/86.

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
| T1 | C |  | Motivation and engagement | full sample |  | reference | ✓ | 317 | 5 |  |  |  |  | Table 3, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | main | ✓ | 412 | 21 |  |  |  |  | Table 3, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 49 |  |  |  |  | Table 3, col 4 (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 29 |  |  |  |  | Table 3, col 3 (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 1 |  |  |  |  | Table 3, col 2 (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 3, col 1 = very low (%), row Personalised |
| T1 | C |  | Autonomy | full sample |  | reference | ✓ | 317 | 2 |  |  |  |  | Table 4, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | main | ✓ | 412 | 58 |  |  |  |  | Table 4, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 37 |  |  |  |  | Table 4, col 2 = partial autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 5 |  |  |  |  | Table 4, col 1 = significant facilitator input (%), row Personalised |
| T1 | C |  | Preparation time | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 5, col Mean (±SD), row Preparation time (h) |
| T1 | T1 | C | Preparation time | full sample |  | main | ✓ |  | 1.5 |  | ≈60% reduction |  | < 0.05 | Table 5, col Mean (±SD), row Preparation time (h) |
| T1 | C |  | Participant clarity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | T1 | C | Participant clarity | full sample |  | main | ✓ |  | 87 |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | C |  | Autonomy increase | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | T1 | C | Autonomy increase | full sample |  | main | ✓ |  |  |  | +56% |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | C |  | Participant motivation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | T1 | C | Participant motivation | full sample |  | main | ✓ |  | 79 |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | C |  | Inclusivity of discussions | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Inclusivity of discussions | full sample |  | main | ✓ |  | 82 |  |  |  |  | text |

### Checks: 7 failing, 26 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 24 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 25 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 5 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 729 exceeds sample_size 250
- **fail** `tasks[0].results[19].effect_value` sign_disagrees: a percent change of +60 but the means go from 3.9 to 1.5 (-61.5%): a reduction printed as a positive number
- **fail** `estimates[est_E5_main]` source_cell_mismatch: effect 60 is not printed in the cited cell “Baseline = 3.9 h → IF = 1.5 h” (Table 5, row “Preparation time (h)”, column “Mean (±SD)”)
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` n_not_in_quote: n = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_E1_main]` number_not_in_source_row: mean_ref = 24 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E1_supp1]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E1_supp2]` number_not_in_source_row: mean_ref = 29 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E2_main]` number_not_in_source_row: mean_ref = 25 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E2_supp1]` number_not_in_source_row: mean_ref = 63 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E2_supp2]` number_not_in_source_row: mean_ref = 12 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: mean_ref = 5 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E3_supp1]` number_not_in_source_row: mean_ref = 22 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E3_supp2]` number_not_in_source_row: mean_ref = 47 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E3_supp3]` number_not_in_source_row: mean_ref = 23 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E3_supp4]` number_not_in_source_row: mean_ref = 3 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: mean_ref = 2 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E4_supp1]` number_not_in_source_row: mean_ref = 21 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[est_E4_supp2]` number_not_in_source_row: mean_ref = 77 is not in the cited row “Personalised” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Application Level carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Efficacy of technique carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Description/Measurement Basis” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Result/Impact” of Table 5 is never cited although the panel is in use
- **warn** `estimates[est_E5_main]` sign_vs_text: effect 60 but the sentence says it went down: “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation wo”
- **warn** `estimates[14]` cell_text_mismatch: cell_as_printed '≈60% reduction (p < 0.05)' differs from the transcribed cell 'Baseline = 3.9 h → IF = 1.5 h'

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 10 of 10
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 1 stable, 4 with a differing field, 14 without a counterpart in r2, 14 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[19]`: estimate est_E5_main: run r2 gives n_obs=142
- `tasks[0].results[21]`: estimate est_E7_main: run r2 gives n_obs=142
- `tasks[0].results[23]`: estimate est_E8_main: run r2 gives n_obs=142
- `tasks[0].results[25]`: estimate est_E9_main: run r2 gives n_obs=142
- `study.identification_strategy`: 'other' by 2 of 3 readings; also none (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
