# Split extraction, a trial — Innovation Flow: A Human–AI Collaborative Framework for Managing Innovation with Generative Artificial Intelligence (345a22429fbc)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 83,556 input and 41,482 output tokens, about $0.66. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation projects technique application | Participants working in multidisciplinary teams executed selected innovation techniques during workshops, project phases, or university sprints across healthcare, manufacturing, and education sectors. | Multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators | p. 11 ✓ “teams executed the selected techniques during workshops, project phases, or university sprints.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Standardised techniques | innovation techniques were selected by human facilitators from standardised catalogues | Multidisciplinary teams | 317 | p. 17 ✓ “Non-Personalised 317” | p. 11 ✓ “In baseline (control) conditions, innovation techniques were selected by human facilitators from standardised catalogues.” |
| T1 | T1 |  |  | Personalised Innovation Techniques (PInnTs) | techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs) | Multidisciplinary teams | 412 | p. 17 ✓ “Personalised 412” | p. 11 ✓ “In experimental conditions, techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Application level | share of techniques | up | performance | rating | productivity_quality | output | scored as basic, correct, or advanced | p. 12 ✓ “• Application level: scored as basic, correct, or advanced.” |
| O2 | Efficacy of technique | share of techniques | up | performance | rating | productivity_quality | output | rated as high, medium, or low by facilitators and external experts | p. 12 ✓ “• Efficacy: rated as high, medium, or low by facilitators and external experts.” |
| O3 | Motivation and engagement | share of responses on 5-point Likert scale | up | subjective |  | secondary_outcome | worker | assessed via post-session Likert-scale surveys | p. 12 ✓ “• Motivation and engagement: assessed via post-session Likert-scale surveys.” |
| O4 | Autonomy | share of techniques | up | behaviour |  | adoption_usage | worker | Teams’ dependency on external experts was rated on a 3-point scale | p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale:” |
| O5 | Preparation time | hours | down | performance | duration | productivity_time | worker | Comparison between conventional vs. IF-assisted workshops | p. 19 ✓ “Comparison between conventional vs. IF-assisted workshops” |
| O6 | Participant clarity | percentage of participants | up | subjective |  | secondary_outcome | worker | Survey item: “The session objectives were clear.” | p. 19 ✓ “Survey item: “The session objectives were clear.”” |
| O7 | Participant motivation | percentage of participants | up | subjective |  | secondary_outcome | worker | Survey item: “I felt motivated and engaged.” | p. 19 ✓ “Survey item: “I felt motivated and engaged.”” |
| O8 | Autonomy increase | percentage shift | up | behaviour |  | adoption_usage | worker | Shift from facilitator-led to team-led execution | p. 19 ✓ “Shift from facilitator-led to team-led execution” |
| O9 | Time-to-completion | hours or days | down | performance | duration | productivity_time | worker | Measured in hours or days, comparing GenAI-enabled vs. facilitator-led processes. | p. 12 ✓ “Measured in hours or days, comparing GenAI-enabled vs. facilitator-led processes.” |
| O10 | Inclusivity of discussions | percentage of participants | up | subjective |  | secondary_outcome | worker | In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Application level. | p. 17 ✓ “teams using PInnT consistently demonstrated a high quality of technique execution.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Efficacy of technique. | p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Motivation and engagement. | p. 17 ✓ “Table 3. Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on Autonomy. | p. 18 ✓ “Table 4. Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Preparation time. | p. 18 ✓ “teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Participant clarity. | p. 18 ✓ “post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Participant motivation. | p. 18 ✓ “and 79% reported higher motivation and sustained focus compared with traditional sessions.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on Autonomy increase. | p. 19 ✓ “Autonomy increase (%) Shift from facilitator-led to team-led execution +56% Greater self-direction and confidence” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Time-to-completion. | p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Inclusivity of discussions. | p. 20 ✓ “82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |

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
| E1_1 | main | Table 2, panel Application Level, col Advanced (%), row Personalised | Comparison of percentages across groups without controls | 317 | 24 |  | 412 | 83 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 17% \| 83%” | p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level” |

*Why E1_1 is the main estimate:* Main result for application level presented in Table 2.

### E2 — In T1, T1 versus C on Efficacy of technique.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, panel Efficacy of technique, col High (%), row Personalised | Comparison of percentages across groups without controls | 317 | 25 |  | 412 | 87 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 13% \| 87%” | p. 17 ✓ “87% of cases achieved full alignment with the intended objectives of the technique” |

*Why E2_1 is the main estimate:* Main result for efficacy presented in Table 2.

### E3 — In T1, T1 versus C on Motivation and engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 3, col 5 = very high (%), row Personalised | Comparison of percentages across groups without controls | 317 | 5 |  | 412 | 21 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21%” |  |

*Why E3_1 is the main estimate:* Main result for motivation presented in Table 3.

### E4 — In T1, T1 versus C on Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 4, col 3 = full autonomy (%), row Personalised | Comparison of percentages across groups without controls | 317 | 2 |  | 412 | 58 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Personalised \| 412 \| 5% \| 37% \| 58%” | p. 23 ✓ “participants reported higher motivation (79%) and autonomy (58% full self-direction)” |

*Why E4_1 is the main estimate:* Main result for autonomy presented in Table 4.

### E5 — In T1, T1 versus C on Preparation time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 5, col Result/Impact, row Preparation time (h) | Comparison between conventional vs. IF-assisted workshops |  | 3.9 |  |  | 1.5 |  |  | ≈60% reduction | 60 | percent_change | percent |  |  |  | < 0.05 |  |  | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h \| ≈60% reduction (p < 0.05)” | p. 18 ✓ “teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05)” |

*Why E5_1 is the main estimate:* Main result for preparation time presented in Table 5.

### E6 — In T1, T1 versus C on Participant clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 5, col Mean (±SD), row Participant clarity (%) | Survey response for IF-assisted sessions |  |  |  |  | 87 |  | 142 |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Participant clarity (%) \| Survey item: “The session objectives were clear.” \| 87% \| Improved cognitive alignment” | p. 18 ✓ “87% experienced greater clarity of goals and task relevance” |

*Why E6_1 is the main estimate:* Main result for participant clarity in Table 5.

### E7 — In T1, T1 versus C on Participant motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 5, col Mean (±SD), row Participant motivation (%) | Survey response for IF-assisted sessions |  |  |  |  | 79 |  | 142 |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Participant motivation (%) \| Survey item: “I felt motivated and engaged.” \| 79% \| Higher sustained engagement” | p. 18 ✓ “79% reported higher motivation and sustained focus compared with traditional sessions” |

*Why E7_1 is the main estimate:* Main result for participant motivation in Table 5.

### E8 — In T1, T1 versus C on Autonomy increase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 5, col Mean (±SD), row Autonomy increase (%) | Reported increase in autonomy |  |  |  |  |  |  | 142 | +56% | 56 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution \| +56% \| Greater self-direction and confidence” |  |

*Why E8_1 is the main estimate:* Main result for autonomy increase in Table 5.

### E9 — In T1, T1 versus C on Time-to-completion.

*No estimate mapped.*

### E10 — In T1, T1 versus C on Inclusivity of discussions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Survey percentage of participants reporting improvement |  |  |  |  | 82 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |  |

*Why E10_1 is the main estimate:* Only estimate for inclusivity reported in text.

### Estimands without a number

- E9: The text reports time ranges (3-5 days reduced to 6-8 h) rather than a single numerical estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "quasi_experiment" (p. 10 ✓) |
| identification_strategy | "none" (p. 11 ✓) |
| experimental_design | "across_person" (p. 11 ✓) |
| unit_of_analysis | "other" [proposed: technique application] (p. 17 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 10 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 10 ✓) |
| period_end_month | null |
| sample_size | 250 (p. 10 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 8 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Participants engaged in innovation projects; outcomes are measured partially at the technique application level and partially via participant surveys." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Innovation projects technique application" |
| task_label | "thinking_creatively" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "Participants engaged in varied innovation activities which functioned effectively as a bundle of creative tasks (e.g., brainstorming, prototyping)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Standardised techniques" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "Multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 317 (p. 17 ✓) |
| arm_description | "innovation techniques were selected by human facilitators from standardised catalogues" (p. 11 ✓) |
| arm_notes | "Sample sizes per arm are not stated, though technique applications are provided." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Personalised Innovation Techniques (PInnTs)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "Multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 412 (p. 17 ✓) |
| arm_description | "techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs)" (p. 11 ✓) |
| arm_notes | "Sample sizes per arm are not stated, though technique applications are provided." |
| ai_model | "GPT-type (GPT 4.5)" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 20 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 18 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 68/68.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Application level | full sample |  | reference | ✓ | 317 | 24 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | T1 | C | Application level | full sample |  | main | ✓ | 412 | 83 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Personalised |
| T1 | C |  | Efficacy of technique | full sample |  | reference | ✓ | 317 | 25 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | main | ✓ | 412 | 87 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Personalised |
| T1 | C |  | Motivation and engagement | full sample |  | reference | ✓ | 317 | 5 |  |  |  |  | Table 3, col 5 = very high (%), row Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | main | ✓ | 412 | 21 |  |  |  |  | Table 3, col 5 = very high (%), row Personalised |
| T1 | C |  | Autonomy | full sample |  | reference | ✓ | 317 | 2 |  |  |  |  | Table 4, col 3 = full autonomy (%), row Personalised |
| T1 | T1 | C | Autonomy | full sample |  | main | ✓ | 412 | 58 |  |  |  |  | Table 4, col 3 = full autonomy (%), row Personalised |
| T1 | C |  | Preparation time | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 5, col Result/Impact, row Preparation time (h) |
| T1 | T1 | C | Preparation time | full sample |  | main | ✓ |  | 1.5 |  | ≈60% reduction |  | < 0.05 | Table 5, col Result/Impact, row Preparation time (h) |
| T1 | C |  | Participant clarity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | T1 | C | Participant clarity | full sample |  | main | ✓ |  | 87 |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | C |  | Participant motivation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | T1 | C | Participant motivation | full sample |  | main | ✓ |  | 79 |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | C |  | Autonomy increase | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | T1 | C | Autonomy increase | full sample |  | main | ✓ |  |  |  | +56% |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | C |  | Inclusivity of discussions | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Inclusivity of discussions | full sample |  | main | ✓ |  | 82 |  |  |  |  | text |

### Checks: 5 failing, 31 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 24 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 25 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 5 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 729 exceeds sample_size 250
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 317 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` n_not_in_quote: n = 317 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **info** `tasks[0].results[9].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 24 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: mean_ref = 25 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: mean_ref = 5 is not in the cited row “Personalised” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 2 is not in the cited row “Personalised” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Application Level carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Basic (%)” of Table 2 Application Level is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Correct (%)” of Table 2 Application Level is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 2 Efficacy of technique carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].header[2]` exhibit_column_unreferenced: column “Low (%)” of Table 2 Efficacy of technique is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[3]` exhibit_column_unreferenced: column “Medium (%)” of Table 2 Efficacy of technique is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “1 = very low (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “2 (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “3 (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “4 (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Non-Personalised” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “1 = significant facilitator input (%)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “2 = partial autonomy (%)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Description/Measurement Basis” of Table 5 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 10 of 10
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 9 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 28 agree, 4 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'team' by 2 of 3 readings; also other (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('substitute_complement',) (1), ('productivity',) (1), () (1)
- `tasks[0].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
