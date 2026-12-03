# Split extraction, a trial — Gap the (Theory of) Mind: Sharing Beliefs About Teammates' Goals Boosts Collaboration Perception, Not Performance (ndafb3aa9475)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 64,912 input and 32,489 output tokens, about $0.52. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Modified tool-fetching domain | Participants played a collaborative game where they controlled a worker navigating to a goal station, while an AI fetcher inferred the goal and retrieved a tool. | 279 participants from English-speaking countries | p. 3 ✓ “In the experimental phase, the participant controlled the worker and navigated it toward their intended goal, while the fetcher had to infer the goal based on the worker’s movements.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | No Recognition (NR) | Participants did not receive any access to the agent's goal recognition beliefs. | Participants in the NR condition |  |  | p. 3 ✓ “NR (No Recognition) : Participants did not receive any access to the agent’s goal recognition beliefs.” |
| T1 | T1 |  |  | Viable Goals (VG) | Participants could see all goals the agent perceived were viable based on the player's actions at all times. | Participants in the VG condition |  |  | p. 3 ✓ “VG (Viable Goals) : Participants could see all goals the agent perceived were viable based on the player’s actions at all times.” |
| T2 | T1 |  |  | Viable Goals On-Demand (VGod) | Participants could view the agent's perceived viable goals when requested by clicking a button. | Participants in the VGod condition |  |  | p. 3 ✓ “VGod (Viable Goals On-Demand) : Participants could view the agent’s perceived viable goals when requested by clicking a button.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_perf | number of game steps | steps | down | performance | duration | productivity_time | worker | The number of game steps taken until the fetcher joins the worker at the goal. | p. 4 ✓ “Our primary objective performance metric was the number of steps taken to complete the task” |
| O_dur | task completion duration | time | down | performance | duration | productivity_time | worker | Duration of participants in each scenario. | p. 4 ✓ “In addition to the number of steps, we compared task completion durations to assess whether access to the agent’s inferred goals affected the speed of task execution.” |
| O_n4c | Need for Cognition (N4C) score | 7-point Likert scale | neutral | subjective |  | secondary_outcome | worker | Assessed via questionnaire using de Holanda Coelho et al. [20]. | p. 4 ✓ “Need for cognition, using de Holanda Coelho et al. [20].” |
| O_ai_att | Attitude towards AI score | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Assessed via questionnaire using AIAS-4. | p. 4 ✓ “Attitude towards AI (AIAS-4) [21].” |
| O_sat | Explanation satisfaction | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Assessed via questionnaire using Hoffman et al. [19]. | p. 4 ✓ “Explanation satisfaction using Hoffman et al. [19].” |
| O_cog | Cognitive load (NASA-TLX) | score | up | subjective |  | secondary_outcome | worker | Cognitive load, using NASA Task Load Index [18]. | p. 3 ✓ “Cognitive load, using NASA Task Load Index [18].” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_perf | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on number of game steps. | p. 4 ✓ “ANOV A tests confirmed that there were no statistically significant differences between conditions: Performance- F = 0 .036, p = 0 .965” |
| E2 | T1 | T2 vs C | O_perf | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on number of game steps. | p. 4 ✓ “ANOV A tests confirmed that there were no statistically significant differences between conditions: Performance- F = 0 .036, p = 0 .965” |
| E3 | T1 | T1 vs C | O_dur | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on task completion duration. | p. 4 ✓ “ANOV A tests confirmed that there were no statistically significant differences between conditions: Performance- F = 0 .036, p = 0 .965, Duration- F = 0 .075, p = 0 .928” |
| E4 | T1 | T2 vs C | O_dur | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on task completion duration. | p. 4 ✓ “ANOV A tests confirmed that there were no statistically significant differences between conditions: Performance- F = 0 .036, p = 0 .965, Duration- F = 0 .075, p = 0 .928” |
| E5 | T1 | T1 vs C | O_n4c | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Need for Cognition (N4C) score. | p. 4 ✓ “N4C Score- F = 0 .411, p = 0 .663, AI Attitude- F = 2.404, p = 0.092.” |
| E6 | T1 | T2 vs C | O_n4c | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Need for Cognition (N4C) score. | p. 4 ✓ “N4C Score- F = 0 .411, p = 0 .663, AI Attitude- F = 2.404, p = 0.092.” |
| E7 | T1 | T1 vs C | O_ai_att | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Attitude towards AI score. | p. 4 ✓ “N4C Score- F = 0 .411, p = 0 .663, AI Attitude- F = 2.404, p = 0.092.” |
| E8 | T1 | T2 vs C | O_ai_att | full sample |  | ai_variant |  | Fig. 2 | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Attitude towards AI score. | p. 4 ✓ “N4C Score- F = 0 .411, p = 0 .663, AI Attitude- F = 2.404, p = 0.092.” |
| E9 | T1 | T1 vs C | O_sat | full sample |  | ai_variant |  |  | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Explanation satisfaction. | p. 4 ✓ “The analysis revealed no statistically significant differences between the conditions ( F = 2 .24, p = 0 .11), indicating that the type of explanation provided did not have a meaningful impact on participants’ reported satisfaction.” |
| E10 | T1 | T2 vs C | O_sat | full sample |  | ai_variant |  |  | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Explanation satisfaction. | p. 4 ✓ “The analysis revealed no statistically significant differences between the conditions ( F = 2 .24, p = 0 .11), indicating that the type of explanation provided did not have a meaningful impact on participants’ reported satisfaction.” |
| E11 | T1 | T1 vs C | O_cog | full sample |  | ai_variant |  | Fig. 3 | In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Cognitive load (NASA-TLX). | p. 5 ✓ “An ANOV A conducted on the aggregated scores revealed no statistically significant differences in overall TLX scores across conditions ( F = 1 .455, p = 0 .235)” |
| E12 | T1 | T2 vs C | O_cog | full sample |  | ai_variant |  | Fig. 3 | In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Cognitive load (NASA-TLX). | p. 5 ✓ “An ANOV A conducted on the aggregated scores revealed no statistically significant differences in overall TLX scores across conditions ( F = 1 .455, p = 0 .235)” |

## b. The exhibits as printed

### Fig. 1 (p. 3) — The Worker-Fetcher Environment. The worker (W) moves to a numbered goal station (1, 2, 3, 4). The fetcher (F) infers the goal, retrieves the corresponding tool (T), and delivers it to the worker.

Illustration of the environment setup and mechanics.

### Fig. 2 (p. 4) — Box plot distributions of task-related metrics across the experimental conditions: Duration (top-left), Performance (top-right), Need for Cognition (N4C) Score (bottom-left), and AI Attitude Score (bottom-right).

Displays distributions of performance and satisfaction metrics.

### Fig. 3 (p. 5) — NASA-TLX scores across conditions, adjusted s.t. higher scores indicate better outcomes.

Bar chart or similar plot showing NASA-TLX cognitive load scores.

### Numbers stated in the text

- p. 1 ✓ “Three experimental conditions were tested: no recognition (NR), where participants received no access to the fetcher’s beliefs about their goal; viable goals (VG), where participants continuously saw all goals the agent deemed viable based on the participant’s actions; and viable goals on-demand (VGod), where participants could selectively view this information at their discretion.” — The three experimental conditions tested.
- p. 3 ✓ “In our experiments, we set η = 0.05 and h = 1 − η.” — Parameter settings for the agent's goal recognition inference.
- p. 3 ✓ “After filtering for incomplete data, attention check failures, and outliers, 279 participants remained in the final dataset.” — Final number of participants after data cleaning.
- p. 3 ✓ “Participants were from English-speaking countries (e.g., UK, US, Canada, Australia), with an average age of 36 and a roughly equal gender distribution.” — Average age of the participant sample.
- p. 3 ✓ “All participants played through four different game scenarios with rising difficulty.” — Number of game scenarios given to participants.
- p. 3 ✓ “Each scenario was played three times to allow participants to consider different paths.” — Number of times each scenario was played by a participant.
- p. 4 ✓ “ANOV A tests confirmed that there were no statistically significant differences between conditions: Performance- F = 0 .036, p = 0 .965, Duration- F = 0 .075, p = 0 .928, N4C Score- F = 0 .411, p = 0 .663, AI Attitude- F = 2.404, p = 0.092.” — ANOVA test results for performance, duration, N4C score, and AI attitude.
- p. 4 ✓ “The analysis revealed no statistically significant differences between the conditions ( F = 2 .24, p = 0 .11), indicating that the type of explanation provided did not have a meaningful impact on participants’ reported satisfaction.” — ANOVA test results for explanation type on satisfaction scores.
- p. 5 ✓ “In contrast, 50% of Condition VGod participants relied on trial-and-error strategies to adapt to fetcher behavior (e.g., “I tried different paths and used the fetcher’s response to refine my movements”).” — Percentage of VGod participants using trial-and-error strategies.
- p. 5 ✓ “Across the conditions, 65% of participants consistently noted that the fetcher’s movements were based on the worker’s direction, with minor variations between conditions.” — Percentage of total participants noting the fetcher's movement logic.
- p. 5 ✓ “In the NR condition, 40% observed randomness or inefficiency (e.g., “It seemed to follow my direction but take the longest route.”).” — Percentage of NR participants observing random or inefficient behavior.
- p. 5 ✓ “In the VG condition, 50% described the fetcher waiting to build confidence (e.g., “It only moved once boxes in opposite directions had been ruled out.”).” — Percentage of VG participants observing the fetcher waiting to build confidence.
- p. 5 ✓ “In the VGod condition, 25% highlighted stronger interaction dynamics, such as, “I tried to move in ways that allowed the fetcher to minimize steps.”” — Percentage of VGod participants highlighting stronger interaction dynamics.
- p. 5 ✓ “Participants in the NR condition frequently reported difficulty understanding the fetcher’s behavior, with 36% expressing confusion and perceiving some actions as random (e.g., “Not really, it went in the direction I wanted but took a longer route”).” — Percentage of NR participants expressing confusion regarding the fetcher's behavior.
- p. 5 ✓ “Conversely, VG participants demonstrated a higher tendency to adjust their strategies proactively, with 49% mentioning deliberate efforts to influence the fetcher (e.g., “I would try to coax the fetcher to move towards the toolbox I wanted”).” — Percentage of VG participants proactively adjusting strategies.
- p. 5 ✓ “The VGod condition showed mixed results, with 40% highlighting their understanding of the fetcher’s logic in ambiguous scenarios, but 45% still reporting inefficiencies or lack of responsiveness (e.g., “It seemed like it became more inefficient, especially as it brought the tool back”).” — Percentage of VGod participants reporting understanding versus inefficiencies.
- p. 5 ✓ “An ANOV A conducted on the aggregated scores revealed no statistically significant differences in overall TLX scores across conditions ( F = 1 .455, p = 0 .235), suggesting that access to the agent’s perceived goals did not impose an additional cognitive burden on participants.” — ANOVA test results for overall NASA-TLX cognitive load scores across conditions.

## c. The estimates mapped to the estimands

### E1 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on number of game steps.

*No estimate mapped.*

### E2 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on number of game steps.

*No estimate mapped.*

### E3 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on task completion duration.

*No estimate mapped.*

### E4 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on task completion duration.

*No estimate mapped.*

### E5 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Need for Cognition (N4C) score.

*No estimate mapped.*

### E6 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Need for Cognition (N4C) score.

*No estimate mapped.*

### E7 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Attitude towards AI score.

*No estimate mapped.*

### E8 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Attitude towards AI score.

*No estimate mapped.*

### E9 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Explanation satisfaction.

*No estimate mapped.*

### E10 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Explanation satisfaction.

*No estimate mapped.*

### E11 — In the modified tool-fetching domain, Viable Goals (VG) versus No Recognition (NR) on Cognitive load (NASA-TLX).

*No estimate mapped.*

### E12 — In the modified tool-fetching domain, Viable Goals On-Demand (VGod) versus No Recognition (NR) on Cognitive load (NASA-TLX).

*No estimate mapped.*

### Estimands without a number

- E1: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E2: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E3: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E4: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E5: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E6: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E7: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E8: Figure 2 presents a box plot but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E9: The text reports an omnibus ANOVA testing for differences in satisfaction across all conditions, but prints no numbers for this specific pairwise comparison.
- E10: The text reports an omnibus ANOVA testing for differences in satisfaction across all conditions, but prints no numbers for this specific pairwise comparison.
- E11: Figure 3 presents a bar chart but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.
- E12: Figure 3 presents a bar chart but prints no numerical values for this pairwise comparison, and the text only reports an omnibus ANOVA.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 4: Omnibus ANOVA F-test for Performance across all three conditions
- text, p. 5: Omnibus ANOVA F-test for Cognitive load (NASA-TLX) across all three conditions

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 279 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "substitute_complement" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study was conducted online via Prolific where human workers collaborated with an AI agent in a grid-based game." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "playing a collaborative game in a tool-fetching domain" |
| task_label | "other" [proposed: navigating a collaborative game] (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 2 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Participants control a worker in a grid game while an AI fetcher attempts to identify their target station and deliver a tool." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No Recognition (NR)" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "Participants were from English-speaking countries" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["UK", "US", "Canada", "Australia"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Participants did not receive any access to the agent's goal recognition beliefs." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Viable Goals (VG)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Participants were from English-speaking countries" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["UK", "US", "Canada", "Australia"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Participants could see all goals the agent perceived were viable based on the player's actions at all times." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Viable Goals On-Demand (VGod)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Participants were from English-speaking countries" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["UK", "US", "Canada", "Australia"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Participants could view the agent's perceived viable goals when requested by clicking a button." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 0 result row(s) (0 reference-arm rows, 0 marked main). Quotes found: 54/54.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### Checks: 1 failing, 0 warnings

- **fail** `tasks` no_results: no result row was extracted

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 6 of 6
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 0 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 21/24
- design cells over 0 runs and the primary: 38 agree, 0 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 3 readings, no majority: substitute_complement (1), productivity (1), other (1)
