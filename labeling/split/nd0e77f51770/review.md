# Split extraction, a trial — Gender Stereotype Threat in AI-Assisted Negotiation (nd0e77f51770)

Four passes run 2026-12-03 01:01 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 75,640 input and 54,041 output tokens, about $0.80. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Deep Space negotiation | Participants acted as the representative of Deep Space, negotiating over three issues (Price, Shipment Date, Length of Contract) in a text-based interface. The AI stood in for the 5X representative. | 301 participants from Prolific | p. 2 ✓ “The scenario tasks participants to act as the representative of a corporation, and to negotiate an agreement regarding the sale of chips.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (not told AI) | Not told that their opponent used AI assistance. | participants |  |  | p. 6 ✓ “However, that pattern flips when participants are not told their counterpart uses AI” |
| T1 | T1 |  |  | Opponent AI-Assistance | Told that their opponent used AI to prepare and assist them through the negotiation process. | participants |  |  | p. 3 ✓ “We also manipulated whether we told participants that their opponent used AI to prepare and assist them through the negotiation process.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Self-reported discomfort | 7-point scale | down | subjective |  | secondary_outcome | worker | Averaged responses to the public discomfort scale, with positive emotions reverse-scored. | p. 5 ✓ “We create a single variable measuring discomfort by averaging these responses, with the positive emotions reverse-scored.” |
| O2 | Caution language | z-score difference | neutral | behaviour |  | other | worker | Calculated from the participant's side of the transcript using LIWC by subtracting the z-scored certainty category from the z-scored tentative category. | p. 5 ✓ “We leverage the aforementioned LIWC categories, z-scoring each one, reverse-scoring certainty, and combining them into a single variable.” |
| O3 | Negotiation performance | points | up | performance | rating | productivity_quality | output | Summed the assigned utility points across three negotiated issues (Price, Shipment Date, Length of Contract). | p. 3 ✓ “We score the participant’s performance by summing the points for each issue, given the agreed-upon outcome.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | women |  | ai_vs_no_ai |  | Figure 5 | In T1, T1_AI versus C1 on O1, for women | p. 6 ✓ “women (𝑀 = 3.21, 𝑆𝐷 = 1.07) report higher discomfort when negotiating in the AI-assistance condition relative to women in the control condition” |
| E2 | T1 | T1 vs C | O1 | men |  | ai_vs_no_ai |  | Figure 5 | In T1, T1_AI versus C1 on O1, for men | p. 6 ✓ “We do not see a similar effect for men. So, to answer RQ1, this indicates women perceive higher discomfort” |
| E3 | T1 | T1 vs C | O2 | gender by gender matching interaction |  | interaction |  | Figure 6 | In T1, T1_AI versus C1 on O2, for gender by gender matching interaction | p. 6 ✓ “We find a significant three-way interaction ( 𝐹 (1.275) = 7.08, 𝑝 < .01) between Gender, Gender Matching, and AI-assistance.” |
| E4 | T1 | T1 vs C | O2 | women vs men in non-gender matching |  | interaction |  | Figure 6 | In T1, T1_AI versus C1 on O2, for women vs men in non-gender matching | p. 6 ✓ “We see, in the non-gender matching condition, a significant (𝐹 (1, 133) = 6.29, 𝑝 = .01) two-way interaction” |
| E5 | T1 | T1 vs C | O2 | women in non-gender matching |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on O2, for women in non-gender matching | p. 6 ✓ “furthest left red-bar in Figure 6 – showing higher (𝑀 = 0.28, 𝑆𝐷 = 1.34) caution language compared to women competing against men without AI-Assistance” |
| E6 | T1 | T1 vs C | O2 | men in gender matching |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on O2, for men in gender matching | p. 6 ✓ “Further, in the Gender Matching cases, men also show elevated caution language against other men using AI” |
| E7 | T1 | T1 vs C | O3 | men vs women |  | interaction |  | Figure 7 | In T1, T1_AI versus C1 on O3, for men vs women | p. 6 ✓ “we do find a significant ( 𝐹 (1, 276) = 4.60, 𝑝 = .03) interaction between the AI-assistance intervention and gender.” |
| E8 | T1 | T1 vs C | O3 | men |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on O3, for men | p. 7 ✓ “it seems that knowledge of AI-assistance does negatively impact objective performance in women, while improving outcomes for male negotiators.” |
| E9 | T1 | T1 vs C | O3 | women |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on O3, for women | p. 7 ✓ “women experience a performance drop in a threatening condition compared to a control.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Assigned utilities for the Deep Space and 5X negotiation scenario. This represents an integrative negotiation, with opportunity for win-win solutions.

Cells found on the page: 45/45 (table_cells).

| Issue Level | Deep Space | 5X |
|---|---|---|
| Price for the Chip |  |  |
| $7.00 | 80 | 10 |
| $7.50 | 60 | 15 |
| $8.00 | 40 | 20 |
| $8.50 | 20 | 25 |
| $9.00 | 0 | 30 |
| Shipment Date |  |  |
| 6 months | 50 | 10 |
| 8 months | 40 | 20 |
| 10 months | 30 | 30 |
| 12 months | 20 | 40 |
| 14 months | 10 | 50 |
| Length of Contract |  |  |
| 2 years | 30 | 0 |
| 3 years | 25 | 20 |
| 4 years | 20 | 40 |
| 5 years | 15 | 60 |
| 6 years | 10 | 80 |

### Figure 1 (p. 3) — Depiction of negotiation interface.

Screenshot of the text-based negotiation interface.

### Figure 2 (p. 4) — Example negotiation dialogue 1, where the participant represents Deep Space.

Example of chat interface messages.

### Figure 3 (p. 4) — Message shown to participant in the AI-Assistance condition, where the exact wording depends on the agent’s gender.

Prompt shown for the AI-Assistance manipulation.

### Figure 4 (p. 4) — Possible agent appearances and names based on assigned gender – images generated using OpenAI’s image generation.

Displays the avatar images for Alice and James.

### Figure 5 (p. 6) — Differences in mean (with standard error of the mean) self-reported discomfort by Gender, Gender Matching, and AI-Assistance condition. We see a main effect (𝑝 < .05) of gender, where women express higher discomfort than men.

Bar chart showing discomfort by gender, gender matching, and AI-assistance.

### Figure 6 (p. 6) — Differences in mean (with standard error of the mean) caution language in the participant’s side of the negotiation transcript. We see a significant three-way interaction between the factors ( 𝐹 (1.275) = 7.08, 𝑝 < .01).

Bar chart showing caution language by gender, gender matching, and AI-assistance.

### Figure 7 (p. 7) — Mean participant points (with Standard error of the mean) broken out by whether a participant’s opponent purportedly used AI-assistance. We see a significant two-way interaction between gender and AI-assistance.

Bar chart showing participant points by gender and AI-assistance.

### Numbers stated in the text

- p. 2 ✓ “We make use of Nordgren and Wang[30]’s Deep Space negotiation scenario, a dyadic negotiation role-play scenario, which we shorten from five issues to three.” — task issues count
- p. 3 ✓ “Each issue listed above possesses five levels on which the parties could agree, and each level confers points to the negotiator.” — levels per issue
- p. 3 ✓ “Participants could earn up to 160 points in the best case, and 20 in the worst.” — possible points in the negotiation
- p. 3 ✓ “Our study uses a two-by-two between-subjects design, where we implemented two binary interventions:” — study design
- p. 3 ✓ “We recruited participants (𝑁 = 301) from the online crowd-sourcing platform, Prolific.” — sample size
- p. 4 ✗ “Participants ranged in age from 21 to 80 (𝑀 = 40.7, 𝑆𝐷 = 11.8).” — sample age
- p. 4 ✓ “Our participant pool shows a nearly even split of men (49.2%), and women (50.5%), with 0.3% identifying as “other. ”” — sample gender
- p. 4 ✓ “The ethnic breakdown is as follows: 3.0% South or Central Asian, 68.8% White / European, 8.6% East or Southeast Asian, 2.0% West Asian, 3.0% Native American or Indigenous, 13.3% Black or African, and 2.3% from other groups.” — sample ethnicity
- p. 4 ✓ “Completion of the study netted participants a $3 base pay; participants could earn up to an additional $1.50, depending on the distance of their final agreement to their most preferred outcome.” — participant compensation
- p. 4 ✓ “Lastly, participants chose from among 16 avatar photos, of varying gender and ethnicity, to represent them during the negotiation; they were told their counterpart would see the chosen image.” — task design avatars
- p. 4 ✓ “Once familiar with the negotiation setting and their goals, the participant entered a waiting lobby (a fixed time of 15 seconds, to simulate matching a partner) before proceeding to the actual negotiation.” — wait time in lobby
- p. 5 ✓ “If they felt the negotiation became irreconcilable, participants could choose to “Walk Away” after ten total turns.” — negotiation length limit
- p. 5 ✓ “In a further effort to simulate human tendencies in chat-based environments, we added a delay in message sending from the AI (half a second per word generated), and introduced typos in sent messages (removing punctuation at 20% odds, and inducing typos with 10% probability for each word)2.” — AI delay and typo probabilities
- p. 5 ✓ “We create a single variable measuring discomfort by averaging these responses, with the positive emotions reverse-scored. We performed a reliability test and found 𝛼 = 0.829.” — discomfort scale reliability
- p. 5 ✓ “Participants could earn between 20 and 160 points based on their reported outcome.” — objective outcome range
- p. 5 ✓ “For example, participants and their opponent could jointly earn up to 240 points if they found the most cooperative solution, compared to just 180 points jointly if either gets their most preferred deal.” — joint points possibilities
- p. 5 ✓ “We omit from this analysis the six percent of participants unable to reach agreement.” — exclusion of non-agreements
- p. 6 ✓ “We see a significant (𝐹 (1, 276) = 4.03, 𝑝 < .05) main effect for gender, where women report significantly higher (𝑀 = 3.03, 𝑆𝐷 = 1.08) discomfort compared to men (𝑀 = 2.78, 𝑆𝐷 = 1.00).” — gender effect on discomfort
- p. 6 ✓ “We also, by t-test, see women (𝑀 = 3.21, 𝑆𝐷 = 1.07) report higher discomfort when negotiating in the AI-assistance condition relative to women in the control condition (𝑀 = 2.87, 𝑆𝐷 = 1.07), which would comport with stereotype threat theory – this effect is marginally significant ( 𝑡 = −1.95, 𝑝 = .05).” — discomfort of women in AI condition vs control
- p. 6 ✓ “We find a significant three-way interaction ( 𝐹 (1.275) = 7.08, 𝑝 < .01) between Gender, Gender Matching, and AI-assistance.” — three-way interaction on caution language
- p. 6 ✓ “We see a significant three-way interaction between the factors ( 𝐹 (1.275) = 7.08, 𝑝 < .01). Gender and the AI-assistance factor, where we observed a trend (𝑡 = −1.87, 𝑝 = .07) for women in the AI-assistance case – furthest left red-bar in Figure 6 – showing higher (𝑀 = 0.28, 𝑆𝐷 = 1.34) caution language compared to women competing against men without AI-Assistance (𝑀 = −0.38, 𝑆𝐷 = 1.61” — interaction on caution language in non-gender matching
- p. 6 ✓ “While we do not find a significant three-way interaction for points, we do find a significant ( 𝐹 (1, 276) = 4.60, 𝑝 = .03) interaction between the AI-assistance intervention and gender.” — interaction of AI-assistance and gender on points
- p. 6 ✓ “Specifically, we see men (𝑀 = 93.71, 𝑆𝐷 = 21.60) outperform women (𝑀 = 85.28, 𝑆𝐷 = 21.37) when negotiating against a partner using AI, significant by Welch t-test (𝑡 = 2.28, 𝑝 = 0.02).” — points of men vs women against AI partner
- p. 6 ✓ “However, that pattern flips when participants are not told their counterpart uses AI – i.e., women ( 𝑀 = 90.46, 𝑆𝐷 = 20.79) outperform men (𝑀 = 86.79, 𝑆𝐷 = 22.31), though this difference does not reach significance.” — points of women vs men without AI knowledge

## c. The estimates mapped to the estimands

### E1 — In T1, T1_AI versus C1 on O1, for women

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_text | main | text | t-test |  | 2.87 | 1.07 |  | 3.21 | 1.07 |  |  |  |  |  |  |  | 0.05 |  | 𝑡 = −1.95 |  | p. 6 ✓ “We also, by t-test, see women (𝑀 = 3.21, 𝑆𝐷 = 1.07) report higher discomfort when negotiating in the AI-assistance condition relative to women in the control condition (𝑀 = 2.87, 𝑆𝐷 = 1.07), which would comport with stereotype threat theory – this effect is marginally significant ( 𝑡 = −1.95, 𝑝 = .05).” |  |

*Why E1_text is the main estimate:* Main text explicitly reports the primary t-test comparing women in the AI-assistance condition to women in the control condition.

### E2 — In T1, T1_AI versus C1 on O1, for men

*No estimate mapped.*

### E3 — In T1, T1_AI versus C1 on O2, for gender by gender matching interaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_text | main | text | three-way ANOVA |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < .01 | 𝐹 (1.275) = 7.08 |  | p. 6 ✓ “We find a significant three-way interaction ( 𝐹 (1.275) = 7.08, 𝑝 < .01) between Gender, Gender Matching, and AI-assistance.” |  |

*Why E3_text is the main estimate:* Main text reports the results for the primary three-way interaction.

### E4 — In T1, T1_AI versus C1 on O2, for women vs men in non-gender matching

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_text | main | text | two-way ANOVA |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.01 |  | 𝐹 (1, 133) = 6.29 |  | p. 6 ✓ “We see, in the non-gender matching condition, a significant (𝐹 (1, 133) = 6.29, 𝑝 = .01) two-way interaction between Figure 6: Differences in mean (with standard” |  |

*Why E4_text is the main estimate:* Main text explicitly reports the two-way interaction in the specified subgroup.

### E5 — In T1, T1_AI versus C1 on O2, for women in non-gender matching

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_text | main | text | t-test |  | -0.38 | 1.61 |  | 0.28 | 1.34 |  |  |  |  |  |  |  | 0.07 |  | 𝑡 = −1.87 |  | p. 6 ✓ “where we observed a trend (𝑡 = −1.87, 𝑝 = .07) for women in the AI-assistance case – furthest left red-bar in Figure 6 – showing higher (𝑀 = 0.28, 𝑆𝐷 = 1.34) caution language compared to women competing against men without AI-Assistance (𝑀 = −0.38, 𝑆𝐷 = 1.61” |  |

*Why E5_text is the main estimate:* Main text provides the specific test and means for the simple effect.

### E6 — In T1, T1_AI versus C1 on O2, for men in gender matching

*No estimate mapped.*

### E7 — In T1, T1_AI versus C1 on O3, for men vs women

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_text | main | text | two-way ANOVA |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.03 |  | 𝐹 (1, 276) = 4.60 |  | p. 6 ✓ “While we do not find a significant three-way interaction for points, we do find a significant ( 𝐹 (1, 276) = 4.60, 𝑝 = .03) interaction between the AI-assistance intervention and gender.” |  |

*Why E7_text is the main estimate:* Main text explicitly reports the two-way ANOVA interaction between AI-assistance and gender for outcomes.

### E8 — In T1, T1_AI versus C1 on O3, for men

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_text | main | text | subgroup means |  | 86.79 | 22.31 |  | 93.71 | 21.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Specifically, we see men (𝑀 = 93.71, 𝑆𝐷 = 21.60) outperform women (𝑀 = 85.28, 𝑆𝐷 = 21.37) when negotiating against a partner using AI... However, that pattern flips when participants are not told their counterpart uses AI – i.e., women ( 𝑀 = 90.46, 𝑆𝐷 = 20.79) outperform men (𝑀 = 86.79, 𝑆𝐷 = 22.31)” |  |

*Why E8_text is the main estimate:* Main text reports the explicitly printed means for men facing an AI partner and men facing a non-AI partner.

### E9 — In T1, T1_AI versus C1 on O3, for women

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_text | main | text | subgroup means |  | 90.46 | 20.79 |  | 85.28 | 21.37 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Specifically, we see men (𝑀 = 93.71, 𝑆𝐷 = 21.60) outperform women (𝑀 = 85.28, 𝑆𝐷 = 21.37) when negotiating against a partner using AI... However, that pattern flips when participants are not told their counterpart uses AI – i.e., women ( 𝑀 = 90.46, 𝑆𝐷 = 20.79) outperform men (𝑀 = 86.79, 𝑆𝐷 = 22.31)” |  |

*Why E9_text is the main estimate:* Main text reports the explicitly printed means for women facing an AI partner and women facing a non-AI partner.

### Estimands without a number

- E2: Figure 5 shows the means as a bar chart without numerical labels, and the text describes the lack of effect for men without stating any numbers.
- E6: Figure 6 displays the means as bars without numerical labels, and the text notes the effect without reporting specific numbers or test statistics.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 301 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "inequality" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The participant does not use AI; the treatment is interacting with an opponent who is described as using AI (though both conditions actually interact with an AI). We code the AI as a counterpart." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Deep Space negotiation" |
| task_label | "customer_interaction" (p. 2 ✓) |
| soc_major_group | "13" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "The task asks participants to negotiate points based on a matrix." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (not told AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Not told that their opponent used AI assistance." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Opponent AI-Assistance" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "participants" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Told that their opponent used AI to prepare and assist them through the negotiation process." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | true (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 14 result row(s) (7 reference-arm rows, 14 marked main). Quotes found: 61/61.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported discomfort | women |  | reference | ✓ |  | 2.87 | 1.07 |  |  |  | text |
| T1 | T1 | C | Self-reported discomfort | women |  | main | ✓ |  | 3.21 | 1.07 |  |  | 0.05 | text |
| T1 | C |  | Caution language | gender by gender matching interaction |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Caution language | gender by gender matching interaction |  | main | ✓ |  |  |  |  |  | < .01 | text |
| T1 | C |  | Caution language | women vs men in non-gender matching |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Caution language | women vs men in non-gender matching |  | main | ✓ |  |  |  |  |  | 0.01 | text |
| T1 | C |  | Caution language | women in non-gender matching |  | reference | ✓ |  | -0.38 | 1.61 |  |  |  | text |
| T1 | T1 | C | Caution language | women in non-gender matching |  | main | ✓ |  | 0.28 | 1.34 |  |  | 0.07 | text |
| T1 | C |  | Negotiation performance | men vs women |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Negotiation performance | men vs women |  | main | ✓ |  |  |  |  |  | 0.03 | text |
| T1 | C |  | Negotiation performance | men |  | reference | ✓ |  | 86.79 | 22.31 |  |  |  | text |
| T1 | T1 | C | Negotiation performance | men |  | main | ✓ |  | 93.71 | 21.6 |  |  |  | text |
| T1 | C |  | Negotiation performance | women |  | reference | ✓ |  | 90.46 | 20.79 |  |  |  | text |
| T1 | T1 | C | Negotiation performance | women |  | main | ✓ |  | 85.28 | 21.37 |  |  |  | text |

### Checks: 0 failing, 7 warnings

- **info** `estimates[E1_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E3_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E4_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E5_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E7_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E8_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 3 of 3
- estimands: 9 in both runs, 0 only here, 0 only in r2
- estimates: 7 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 15/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'customer_interaction' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
