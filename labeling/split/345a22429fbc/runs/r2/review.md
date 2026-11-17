# Split extraction, a trial — Innovation Flow: A Human–AI Collaborative Framework for Managing Innovation with Generative Artificial Intelligence (345a22429fbc)

Four passes run 2026-11-17 05:20 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 96,121 input and 54,420 output tokens, about $0.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation projects | Applying innovation techniques in innovation projects across healthcare, manufacturing, and education sectors. | 28 innovation projects across three sectors | p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-Personalised (baseline) | innovation techniques were selected by human facilitators from standardised catalogues. | innovation projects | 317 | p. 17 ✓ “Non-Personalised \| 317 \| 29% \| 47% \| 24%” | p. 11 ✓ “In baseline (control) conditions, innovation techniques were selected by human facilitators from standardised catalogues.” |
| T1 | T1 |  |  | Personalised (GenAI) | techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs) | innovation projects | 412 | p. 17 ✓ “Personalised \| 412 \| 0% \| 17% \| 83%” | p. 11 ✓ “In experimental conditions, techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Application level | classes (basic, correct, advanced) | up | performance | rating | productivity_quality | output | scored as basic, correct, or advanced | p. 12 ✓ “Application level: scored as basic, correct, or advanced.” |
| O2 | Efficacy of technique | classes (low, medium, high) | up | performance | rating | productivity_quality | output | rated as high, medium, or low by facilitators and external experts | p. 12 ✓ “Efficacy: rated as high, medium, or low by facilitators and external experts.” |
| O3 | Motivation and engagement | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | post-session surveys on a 5-point Likert scale | p. 12 ✓ “Measured via post-session surveys on a 5-point Likert scale (1 = very low, 5 = very high).” |
| O4 | Autonomy | 1 to 3 scale | up | behaviour |  | other | worker | rated on a 3-point scale | p. 12 ✓ “Teams’ dependency on external experts was rated on a 3-point scale: 1 = required significant facilitator input” |
| O5 | Preparation time | hours | down | performance | duration | productivity_time | worker | measured in hours for ideation and prototyping tasks | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops” |
| O6 | Participant clarity | % | up | subjective |  | secondary_outcome | worker | post-session surveys | p. 18 ✓ “post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance” |
| O7 | Participant motivation | % | up | subjective |  | secondary_outcome | worker | post-session surveys | p. 18 ✓ “79% reported higher motivation and sustained focus compared with traditional sessions.” |
| O8 | Autonomy increase | % | up | behaviour |  | other | worker | Shift from facilitator-led to team-led execution | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution” |
| O9 | Process duration | hours | down | performance | duration | productivity_time | worker | measured in hours for ideation and prototyping tasks | p. 12 ✓ “Time-to-completion: measured in hours/days for ideation and prototyping tasks.” |
| O10 | Inclusivity of discussions | % | up | subjective |  | secondary_outcome | worker | post-sprint surveys | p. 20 ✓ “82% of participants reported that GenAI improved the inclusivity of discussions” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Application level. | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Efficacy of technique. | p. 17 ✓ “Table 2: Summary of application levels and efficacy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Motivation and engagement. | p. 17 ✓ “Table 3: Summary of motivation and engagement scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Autonomy. | p. 18 ✓ “Table 4: Summary of autonomy scores across 28 projects, comparing personalised vs. standardised techniques.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 5 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Preparation time. | p. 19 ✓ “Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 5 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Participant clarity. | p. 18 ✓ “post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 5 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Participant motivation. | p. 18 ✓ “79% reported higher motivation and sustained focus compared with traditional sessions.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 5 | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Autonomy increase. | p. 19 ✓ “Autonomy increase (%) \| Shift from facilitator-led to team-led execution” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  |  | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Process duration. | p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  |  | In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Inclusivity of discussions. | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |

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

Illustrates Flow Theory model extended to Innovation Flow connecting project genetics, team profiles, and personalised techniques.

### Figure 2 (p. 5) — Project genetics framework.

Shows the structured diagnostic model for understanding the contextual DNA of innovation projects through parameters, dimensions, and SWOT analysis.

### Figure 3 (p. 7) — Team profile framework.

Models the cognitive and behavioural composition of innovation teams based on Team Equilibrium, displaying multi-dimensional characteristics across six core dimensions.

### Figure 4 (p. 9) — Theoretical and technological integration model of Innovation Flow (IF).

Synthesises the multi-level logic of the IF framework, mapping psychological, social, contextual, and socio-technical dimensions.

### Figure 5 (p. 15) — Architecture and workflow of the PInnT GenAI multi-agent generation process.

Illustrates the end-to-end multi-agent AI process through which Personalised Innovation Techniques are generated and refined.

### Figure 6 (p. 20) — Human and genAI collaboration in Innovation Sprints.

Depicts human and AI collaborative stages from problem setting to generating scenarios in sprint workflows.

### Numbers stated in the text

- p. 3 ✓ “Through a mixed-methods research design, this paper validates the IF framework across 28 projects spanning healthcare, manufacturing, and education.” — Validation sample size.
- p. 10 ✓ “The empirical phase of the research involved 28 innovation projects conducted between 2023 and 2025 across three sectors: healthcare, manufacturing, and education.” — Total projects studied.
- p. 10 ✓ “Each project was carried out by multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators.” — Team size range.
- p. 10 ✓ “In total, more than 250 participants contributed to the dataset.” — Total participant count.
- p. 12 ✓ “Independent innovation experts (n = 5) reviewed a sample of GenAI-generated techniques for clarity, relevance, and expected effectiveness.” — Number of expert reviewers.
- p. 16 ✓ “The system achieved an average generation latency of 63.4 s (±5.9), required 2.6 iterations per technique before acceptance, and obtained 92% expert-rated alignment between generated PInnT and project needs.” — System generation performance metrics.
- p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” — Application level of adapted techniques.
- p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” — Efficacy percentage of personalised techniques.
- p. 17 ✓ “Only 13% fell into medium or partial efficacy categories, typically in teams that were either inexperienced with innovation processes or faced significant external constraints (e.g., limited time or conflicting organisational priorities).” — Lower efficacy percentage rate.
- p. 18 ✓ “System performance: across 28 pilot projects, the average PInnT generation latency was 63.4 s (±5.9), with an average of 2.6 iterations before facilitator approval.” — System latency and iteration metrics.
- p. 18 ✓ “Expert reviewers rated the contextual relevance of generated techniques at 92% (±6.3) agreement.” — Expert rating of relevance.
- p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” — Reduction in workshop preparation time.
- p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” — Clarity and motivation outcomes.
- p. 20 ✓ “The clearest demonstration of the potential of generative AI within Innovation Flow emerged from two intensive innovation sprints conducted with ten university teams in Spain and Germany, these sprints followed the process of Figure 6.” — Sample size for innovation sprints.
- p. 20 ✓ “Tasks that traditionally required three to five days of workshops, such as expanding a solution space, prioritising ideas, and sketching prototype scenarios, were completed within 6–8 h.” — Task completion time comparison.
- p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” — Participant feedback on inclusivity.
- p. 21 ✓ “Across projects, the average generation latency was 8.4 s (±1.9) with 2.6 iterations per technique and 92% expert-rated contextual fit.” — Summary of system performance metrics.
- p. 21 ✓ “Preparation time for workshops was reduced by approximately 60%, compressing multi-day ideation and prototyping tasks into a few hours.” — Summary of overall time reduction.
- p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” — Motivation and autonomy outcomes.

## c. The estimates mapped to the estimands

### E1 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Application level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | Table 2, panel Application Level, col Basic (%), row Non-Personalised / Personalised | Basic application level | 317 | 29 |  | 412 | 0 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 29% \| 47% \| 24% \| \| Personalised \| 412 \| 0% \| 17% \| 83% \|” |  |
| E1_2 | supporting | Table 2, panel Application Level, col Correct (%), row Non-Personalised / Personalised | Correct application level | 317 | 47 |  | 412 | 17 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 29% \| 47% \| 24% \| \| Personalised \| 412 \| 0% \| 17% \| 83% \|” |  |
| E1_3 | main | Table 2, panel Application Level, col Advanced (%), row Non-Personalised / Personalised | Advanced application level | 317 | 24 |  | 412 | 83 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 29% \| 47% \| 24% \| \| Personalised \| 412 \| 0% \| 17% \| 83% \|” | p. 17 ✓ “Across all projects, 100% of adapted techniques were applied at either a correct or advanced level, indicating that personalisation eliminated common barriers to comprehension or misapplication (Table 2).” |

*Why E1_3 is the main estimate:* Authors emphasize that all adapted techniques reached correct or advanced level.

### E2 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Efficacy of technique.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | supporting | Table 2, panel Efficacy of technique, col Low (%), row Non-Personalised / Personalised | Low efficacy level | 317 | 12 |  | 412 | 0 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 12% \| 63% \| 25% \| \| Personalised \| 412 \| 0% \| 13% \| 87% \|” |  |
| E2_2 | supporting | Table 2, panel Efficacy of technique, col Medium (%), row Non-Personalised / Personalised | Medium efficacy level | 317 | 63 |  | 412 | 13 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 12% \| 63% \| 25% \| \| Personalised \| 412 \| 0% \| 13% \| 87% \|” |  |
| E2_3 | main | Table 2, panel Efficacy of technique, col High (%), row Non-Personalised / Personalised | High efficacy level | 317 | 25 |  | 412 | 87 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 12% \| 63% \| 25% \| \| Personalised \| 412 \| 0% \| 13% \| 87% \|” | p. 17 ✓ “The majority of personalised applications were rated as highly effective: 87% of cases achieved full alignment with the intended objectives of the technique, such as generating new ideas, prioritising solutions, or developing prototypes (Table 2).” |

*Why E2_3 is the main estimate:* Authors emphasize the high efficacy of personalised applications.

### E3 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Motivation and engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | supporting | Table 3, panel Motivation and Engagement, col 1 = very low (%), row Non-Personalised / Personalised | Score of 1 (very low) on motivation and engagement | 317 | 3 |  | 412 | 0 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% \| \| Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21% \|” |  |
| E3_2 | supporting | Table 3, panel Motivation and Engagement, col 2 (%), row Non-Personalised / Personalised | Score of 2 on motivation and engagement | 317 | 23 |  | 412 | 1 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% \| \| Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21% \|” |  |
| E3_3 | supporting | Table 3, panel Motivation and Engagement, col 3 (%), row Non-Personalised / Personalised | Score of 3 on motivation and engagement | 317 | 47 |  | 412 | 29 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% \| \| Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21% \|” |  |
| E3_4 | supporting | Table 3, panel Motivation and Engagement, col 4 (%), row Non-Personalised / Personalised | Score of 4 on motivation and engagement | 317 | 22 |  | 412 | 49 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% \| \| Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21% \|” |  |
| E3_5 | main | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Non-Personalised / Personalised | Score of 5 (very high) on motivation and engagement | 317 | 5 |  | 412 | 21 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “\| Non-Personalised \| 317 \| 3% \| 23% \| 47% \| 22% \| 5% \| \| Personalised \| 412 \| 0% \| 1% \| 29% \| 49% \| 21% \|” |  |

*Why E3_5 is the main estimate:* Highest level on the outcome scale, representing strongest effect on engagement.

### E4 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | supporting | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Non-Personalised / Personalised | Score of 1 (significant input) on autonomy | 317 | 77 |  | 412 | 5 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Non-Personalised \| 317 \| 77% \| 21% \| 2% \| \| Personalised \| 412 \| 5% \| 37% \| 58% \|” |  |
| E4_2 | supporting | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Non-Personalised / Personalised | Score of 2 (partial autonomy) on autonomy | 317 | 21 |  | 412 | 37 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Non-Personalised \| 317 \| 77% \| 21% \| 2% \| \| Personalised \| 412 \| 5% \| 37% \| 58% \|” |  |
| E4_3 | main | Table 4, panel Autonomy, col 3 = full autonomy (%), row Non-Personalised / Personalised | Score of 3 (full autonomy) on autonomy | 317 | 2 |  | 412 | 58 |  | 729 |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Non-Personalised \| 317 \| 77% \| 21% \| 2% \| \| Personalised \| 412 \| 5% \| 37% \| 58% \|” | p. 23 ✓ “Personalisation proved central to these outcomes: all adapted techniques were executed correctly or at an advanced level, and participants reported higher motivation (79%) and autonomy (58% full self-direction) compared with standardised approaches.” |

*Why E4_3 is the main estimate:* Main autonomy result emphasized in the text

### E5 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Preparation time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 5, col Result/Impact, row Preparation time (h) | Comparison between conventional vs. IF-assisted workshops |  | 3.9 |  |  | 1.5 |  | 142 | ≈60% | 60 | percent_change | percent |  |  |  | < 0.05 |  |  | p. 19 ✓ “\| Preparation time (h) \| Comparison between conventional vs. IF-assisted workshops \| Baseline = 3.9 h → IF = 1.5 h \| ≈60% reduction (p < 0.05) \|” | p. 18 ✓ “Process efficiency: teams reported an average 58–62% reduction in preparation time for innovation workshops compared with manual facilitation (baseline = 3.9 h; IF = 1.5 h; p < 0.05).” |

*Why E5_1 is the main estimate:* Main outcome for preparation time reported in Table 5

### E6 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Participant clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 5, col Mean (±SD), row Participant clarity (%) | Participant survey post-session |  |  |  |  | 87 |  | 142 |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “\| Participant clarity (%) \| Survey item: “The session objectives were clear.” \| 87% \| Improved cognitive alignment \|” | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |

*Why E6_1 is the main estimate:* Main outcome for participant clarity reported in Table 5

### E7 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Participant motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 5, col Mean (±SD), row Participant motivation (%) | Participant survey post-session |  |  |  |  | 79 |  | 142 |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “\| Participant motivation (%) \| Survey item: “I felt motivated and engaged.” \| 79% \| Higher sustained engagement \|” | p. 18 ✓ “Engagement metrics: post-session surveys (N = 142 participants) indicated that 87% experienced greater clarity of goals and task relevance, and 79% reported higher motivation and sustained focus compared with traditional sessions.” |

*Why E7_1 is the main estimate:* Main outcome for participant motivation reported in Table 5

### E8 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Autonomy increase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 5, col Mean (±SD), row Autonomy increase (%) | Shift from facilitator-led to team-led execution |  |  |  |  |  |  | 142 | +56% | 56 | other | percent |  |  |  |  |  |  | p. 19 ✓ “\| Autonomy increase (%) \| Shift from facilitator-led to team-led execution \| +56% \| Greater self-direction and confidence \|” |  |

*Why E8_1 is the main estimate:* Main outcome for autonomy increase reported in Table 5

### E9 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Process duration.

*No estimate mapped.*

### E10 — In Innovation projects, Personalised (GenAI) versus Non-Personalised (baseline) on Inclusivity of discussions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Post-sprint survey inclusivity rating |  |  |  |  | 82 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “In post-sprint surveys, 82% of participants reported that GenAI improved the inclusivity of discussions, particularly for members who were less experienced with innovation methodologies.” |  |

*Why E10_1 is the main estimate:* Single reported result for this estimand

### Estimands without a number

- E9: The text provides ranges (three to five days vs 6-8 h) rather than point estimates for the process duration.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "other" [proposed: quasi-experimental] (p. 10 ✓) |
| identification_strategy | "other" [proposed: quasi-experimental] (p. 10 ✓) |
| experimental_design | "across_person" (p. 18 ✓) |
| unit_of_analysis | "team" (p. 10 ✓) |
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
| study_notes | "Quasi-experimental study comparing teams using GenAI-generated innovation techniques vs standard facilitator-led techniques across 28 projects." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Applying innovation techniques in innovation projects across healthcare, manufacturing, and education sectors." |
| task_label | "ideation" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "Tasks involved applying innovation techniques (ideation, prototyping) across different domains." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-Personalised (baseline)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "other" [proposed: professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 317 (p. 17 ✓) |
| arm_description | "innovation techniques were selected by human facilitators from standardised catalogues." (p. 11 ✓) |
| arm_notes | "n=317 refers to the number of technique applications, not the number of human participants." |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Personalised (GenAI)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "multidisciplinary teams ranging from 4 to 12 members, including professionals, students, and educators" (p. 10 ✓) |
| sample_population_type | "other" [proposed: professionals and students] (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Spain", "Germany"] (p. 20 ✓) |
| n_arm | 412 (p. 17 ✓) |
| arm_description | "techniques were generated and adapted by the IF GenAI system, producing Personalised Innovation Techniques (PInnTs)" (p. 11 ✓) |
| arm_notes | "n=412 refers to the number of technique applications, not the number of human participants." |
| ai_model | "GPT-type (GPT 4.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 20 ✓) |
| is_agentic | true (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (9 reference-arm rows, 14 marked main). Quotes found: 86/87.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Application level | full sample |  | reference |  | 317 | 29 |  |  |  |  | Table 2, panel Application Level, col Basic (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Application level | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Application Level, col Basic (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Application level | full sample |  | supporting |  | 412 | 17 |  |  |  |  | Table 2, panel Application Level, col Correct (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Application level | full sample |  | main | ✓ | 412 | 83 |  |  |  |  | Table 2, panel Application Level, col Advanced (%), row Non-Personalised / Personalised |
| T1 | C |  | Efficacy of technique | full sample |  | reference |  | 317 | 12 |  |  |  |  | Table 2, panel Efficacy of technique, col Low (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 2, panel Efficacy of technique, col Low (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | supporting |  | 412 | 13 |  |  |  |  | Table 2, panel Efficacy of technique, col Medium (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Efficacy of technique | full sample |  | main | ✓ | 412 | 87 |  |  |  |  | Table 2, panel Efficacy of technique, col High (%), row Non-Personalised / Personalised |
| T1 | C |  | Motivation and engagement | full sample |  | reference |  | 317 | 3 |  |  |  |  | Table 3, panel Motivation and Engagement, col 1 = very low (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 0 |  |  |  |  | Table 3, panel Motivation and Engagement, col 1 = very low (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 1 |  |  |  |  | Table 3, panel Motivation and Engagement, col 2 (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 29 |  |  |  |  | Table 3, panel Motivation and Engagement, col 3 (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | supporting |  | 412 | 49 |  |  |  |  | Table 3, panel Motivation and Engagement, col 4 (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Motivation and engagement | full sample |  | main | ✓ | 412 | 21 |  |  |  |  | Table 3, panel Motivation and Engagement, col 5 = very high (%), row Non-Personalised / Personalised |
| T1 | C |  | Autonomy | full sample |  | reference |  | 317 | 77 |  |  |  |  | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 5 |  |  |  |  | Table 4, panel Autonomy, col 1 = significant facilitator input (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Autonomy | full sample |  | supporting |  | 412 | 37 |  |  |  |  | Table 4, panel Autonomy, col 2 = partial autonomy (%), row Non-Personalised / Personalised |
| T1 | T1 | C | Autonomy | full sample |  | main | ✓ | 412 | 58 |  |  |  |  | Table 4, panel Autonomy, col 3 = full autonomy (%), row Non-Personalised / Personalised |
| T1 | C |  | Preparation time | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 5, col Result/Impact, row Preparation time (h) |
| T1 | T1 | C | Preparation time | full sample |  | main | ✓ |  | 1.5 |  | ≈60% |  | < 0.05 | Table 5, col Result/Impact, row Preparation time (h) |
| T1 | C |  | Participant clarity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | T1 | C | Participant clarity | full sample |  | main | ✓ |  | 87 |  |  |  |  | Table 5, col Mean (±SD), row Participant clarity (%) |
| T1 | C |  | Participant motivation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | T1 | C | Participant motivation | full sample |  | main | ✓ |  | 79 |  |  |  |  | Table 5, col Mean (±SD), row Participant motivation (%) |
| T1 | C |  | Autonomy increase | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | T1 | C | Autonomy increase | full sample |  | main | ✓ |  |  |  | +56% |  |  | Table 5, col Mean (±SD), row Autonomy increase (%) |
| T1 | C |  | Inclusivity of discussions | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Inclusivity of discussions | full sample |  | main | ✓ |  | 82 |  |  |  |  | text |

### Checks: 2 failing, 35 warnings

- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 11): "teams worked collaboratively through multi-step innovation processes"
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 729 exceeds sample_size 250
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_treat = 0 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E1_2]` number_not_in_source_row: mean_treat = 17 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E1_3]` number_not_in_source_row: mean_treat = 83 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: mean_treat = 0 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E2_2]` number_not_in_source_row: mean_treat = 13 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E2_3]` number_not_in_source_row: mean_treat = 87 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: mean_treat = 0 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E3_2]` number_not_in_source_row: mean_treat = 1 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E3_3]` number_not_in_source_row: mean_treat = 29 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E3_4]` number_not_in_source_row: mean_treat = 49 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E3_5]` number_not_in_source_row: mean_treat = 21 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_treat = 5 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E4_2]` number_not_in_source_row: mean_treat = 37 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `estimates[E4_3]` number_not_in_source_row: mean_treat = 58 is not in the cited row “Non-Personalised” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “Personalised” of Table 2 Application Level carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[1]` exhibit_row_unreferenced: row “Personalised” of Table 2 Efficacy of technique carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “Personalised” of Table 3 Motivation and Engagement carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “Personalised” of Table 4 Autonomy carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Description/Measurement Basis” of Table 5 is never cited although the panel is in use
