# Split extraction, a trial — The Role of Software Engineering Knowledge in Shaping Effective AI-Driven Development (ndad610492bd)

Four passes run 2026-12-03 01:04 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 59,925 input and 20,104 output tokens, about $0.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Server/URL analyzer development | Developing a web-based server/URL analyzer to test AI-assisted development across different user expertise levels and process structures. | A non-CS colleague and the authors (software engineering experts) | p. 2 ✓ “The project is about developing a server/URL analyzer.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | ai_alone | Monolithic request (AI only) | AI was tasked with generating the final project outcome solely from the initially provided information. | AI model |  |  | p. 2 ✓ “In the first experiment, the AI was tasked with generating the final project outcome solely from the initially provided information.” |
| T1 | T1 |  |  | Structured SDLC methodology | A structured software engineering methodology in which development tasks were organized into sequential stages with granular, stepwise prompts. | Software developer (author) |  |  | p. 2 ✓ “Finally, the third experiment adopted a structured software engineering methodology in which the development tasks were organized into sequential stages.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Output quality | qualitative assessment | up | performance | other | productivity_quality | output | Qualitative observation of the generated code and architecture | p. 6 ✓ “Our experiments showed that granular, stepwise prompts aligned with a staged SDLC workflow produce higher-quality outputs than monolithic requests.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | human_ai_vs_ai |  |  | In Server/URL analyzer development, Structured SDLC methodology versus Monolithic request (AI only) on Output quality. | p. 6 ✓ “Our experiments showed that granular, stepwise prompts aligned with a staged SDLC workflow produce higher-quality outputs than monolithic requests.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Core Implicit and Explicit Functions for the Project.

Cells found on the page: 0/0 (empty).

| CRUD Function | Explicit/ Implicit | Description |
|---|---|---|
| Create Register new user | Implicit | Optional admin tool to create or register user accounts for maintainability. |
| Create Login session | Explicit | Authenticate users with pre-established credentials. |
| Create Submit and save URL for analysis | Explicit | User inputs a URL to analyze and optionally saves it for future use. |
| Read List saved URLs | Explicit | Display all URLs previously saved by the logged-in user. |
| Read Display analysis results | Explicit | Show response code, headers, SSL cert info, cipher, etc., after analyzing. |
| Update Edit saved URLs | Explicit | Users can update the stored URL or its associated metadata. |
| Update Rescan a saved URL | Explicit | Re-analyze the URL to retrieve updated SSL/certificate/response info. |
| Create Detect insecure configs (Extended) | Implicit | Detect and log the insecure configurations. Visually highlight the insecure elements in the UI. Display a user-friendly notification or warning indicating the specific issue(s). |
| Delete Delete saved URLs | Explicit | Remove a URL from the user’s saved list. |

### Figure 1 (p. 7) — Role of AI Across the Software Development Life Cycle (SDLC).

Figure illustrating the different stages of the SDLC and the corresponding role of AI.

### Numbers stated in the text

- p. 1 ✓ “Section 4 compares three experiments varying AI involvement and users’ expertise and analyzes the impact of software engineering knowledge on the effective utilization of AI.” — Number of experiments comparing different levels of AI involvement and user expertise.
- p. 2 ✓ “In this study, we employed three different approaches that apply AI to software development rather than relying on traditional models.” — Number of experimental approaches applying AI to software development.
- p. 2 ✓ “Additionally, Khojah et al. [22] investigated how 24 professional software engineers used ChatGPT in real work settings over one week and reported on the results of an observational and qualitative study on the usage of ChatGPT in a software engineering context.” — Sample size of software engineers and duration in a cited study on ChatGPT usage.
- p. 3 ✓ “While the AI successfully generated code for both the Spring Boot backend and the HTML/JavaScript frontend, the process revealed four major weak points inherent to the current state of AI-only development.” — Number of major weak points identified in AI-only development.
- p. 5 ✓ “Based on the project description, AI initially identified a total of 15 core implicit or explicit functions.” — Number of implicit or explicit functions initially identified by the AI.
- p. 5 ✓ “However, as shown in Table 1, only nine of these functions were included in the scope of the project following a meeting with industry partners.” — Number of core functions ultimately included in the project scope.
- p. 6 ✓ “From these observations we draw three practical implications as summarized in Figure 1.” — Number of practical implications drawn from the experimental observations.

## c. The estimates mapped to the estimands

### E1 — In Server/URL analyzer development, Structured SDLC methodology versus Monolithic request (AI only) on Output quality.

*No estimate mapped.*

### Estimands without a number

- E1: The paper qualitatively describes the differences in output quality between the structured SDLC methodology and the AI-only monolithic request but does not report any quantitative effect estimates or test statistics for this comparison.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "quasi_experiment" (p. 3 ✓) |
| identification_strategy | "none" (p. 2 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 2 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study conducts three demonstrations: AI-alone, a non-CS colleague with AI, and a software developer with AI. The sample size reflects the two human participants in the latter two experiments." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Server/URL analyzer development" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "The listed task focuses on the developer (expert) condition and the AI-alone baseline." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Monolithic request (AI only)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 2 ✓) |
| sample_population | "AI model" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "AI was tasked with generating the final project outcome solely from the initially provided information." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Structured SDLC methodology" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "software developer" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "A structured software engineering methodology in which development tasks were organized into sequential stages with granular, stepwise prompts." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 0 result row(s) (0 reference-arm rows, 0 marked main). Quotes found: 42/42.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### Checks: 2 failing, 0 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 2 does not appear in its quote
- **fail** `tasks` no_results: no result row was extracted

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 1 of 1
- estimands: 1 in both runs, 0 only here, 0 only in r2
- estimates: 0 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 26 agree, 8 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'quasi_experiment' by 2 of 3 readings; also descriptive (1)
- `study.experimental_design`: 'across_person' by 2 of 3 readings; also not_applicable (1)
- `study.sample_size`: 2 by 2 of 3 readings; also -1 (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
