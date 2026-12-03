# Split extraction, a trial — Исследование отечественного и глобального рынка консалтинговых услуг: эволюция и современное состояние (ndc37dc92102)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 149,538 input and 119,140 output tokens, about $1.73. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Inside the Frontier Experiment | Participants were tasked with conceptualizing a footwear idea for niche markets and delineating every step involved | 385 consultants | p. 12 ✓ “conceptualizing a footwear idea for niche markets and delineating every step involved, from prototype description to market segmentation to entering the market.” |
| T2 | Outside the Frontier Experiment | Participants engaged in business problem-solving tasks using quantitative data and interviews to analyze brand performance and provide recommendations. | 373 consultants | p. 17 ✓ “The focus transitioned from the examination of the company’s distribution channels to brand analysis, as subjects had to analyze the company’s brand performance.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Control | proceeded without AI support | consultants |  |  | p. 11 ✓ “The first group (a control condition) proceeded without AI support” |
| T1 | T1, T2 |  |  | GPT Only | had the assistance of an AI tool based on GPT-4 | consultants |  |  | p. 11 ✓ “the second (“GPT Only”) had the assistance of an AI tool based on GPT-4” |
| T2 | T1, T2 |  |  | GPT + Overview | utilized the same AI tool but also benefited from supplementary prompt engineering overview | consultants |  |  | p. 11 ✓ “the third (“GPT + Overview”) not only utilized the same AI tool but also benefited from supplementary prompt engineering overview” |
| T3 | T1, T2 |  |  | Combined AI Treatment | merged our AI treatments | consultants |  |  | p. 14 ✓ “We merged our AI treatments and used all our pre-registered quality variables as dependent variables.” |
| C2 | T1, T2 | yes | no_ai_prior | Assessment Task | undertook a task without the aid of AI, establishing a baseline for performance | consultants |  |  | p. 11 ✓ “Initially, participants undertook a task without the aid of AI, establishing a baseline for performance and enabling within-subject analyses.” |
| C3 | T1 | yes | ai_alone | GPT No Human | produced with a simulation in 100 independent ChatGPT sessions responding to the experimental task’s instructions as a prompt. | ChatGPT sessions | 100 | p. 36 ✓ “produced with a simulation in 100 independent ChatGPT sessions” | p. 36 ✓ “yellow for the additional "GPT No Human" condition produced with a simulation in 100 independent ChatGPT sessions responding to the experimental task’s instructions as a prompt.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Quality_Human | Quality | score | up | performance | rating | productivity_quality | output | evaluated by two human graders | p. 13 ✓ “Each response was evaluated by two human graders. We then calculated the mean grade assigned by humans to each question.” |
| O_Quality_GPT | Quality (GPT) | score | up | performance | rating | productivity_quality | output | independently score the subjects’ responses | p. 13 ✓ “As an additional assessment, we also utilized GPT-4, to independently score the subjects’ responses.” |
| O_Quality_Individual_Human | Quality of individual question | score | up | performance | rating | productivity_quality | output | estimated treatment effect for a specific question as evaluated by human graders | p. 33 ✓ “each representing the estimated treatment effect for a specific question as evaluated by human graders” |
| O_Quality_Individual_GPT | Quality of individual question (GPT) | score | up | performance | rating | productivity_quality | output | estimated treatment effect for a specific question as evaluated by GPT | p. 34 ✓ “each representing the estimated treatment effect for a specific question as evaluated by GPT” |
| O_Percent_Compl | Percent Compl. | percentage | up | performance | completion_share | productivity_time | worker | percentage of task completion by subjects | p. 15 ✓ “percentage of task completion by subjects, which is the dependent variable in this analysis.” |
| O_Timing_Inside | Timing | seconds | down | performance | duration | productivity_time | worker | amount of time that they took to reach this last question | p. 16 ✓ “we nevertheless tracked the amount of time that they took to reach this last question, having completed the first 17 questions.” |
| O_Semantic_Similarity | Average Within-Subject Semantic Similarity | similarity score | neutral | performance |  | output_diversity | output | semantically analyzed the ideas presented by subjects | p. 16 ✓ “By employing Google’s Universal Sentence Encoder (USE), we semantically analyzed the ideas presented by subjects” |
| O_Retainment | Average Subject Answer Retainment | score | neutral | behaviour |  | adoption_usage | worker | measure the smallest amount of character edits | p. 49 ✓ “We utilize Restricted Damerau-Levenshtein distance (RDL) which essentially measures the smallest amount of character edits” |
| O_Correctness | Correctness | binary | up | performance | pass_rate | productivity_quality | output | binary variable, where a value of ’1’ indicates that subjects provided the accurate recommendation | p. 18 ✓ “represented as a binary variable, where a value of ’1’ indicates that subjects provided the accurate recommendation, and ’0’ signifies otherwise.” |
| O_Timing_Outside | Timing | seconds | down | performance | duration | productivity_time | worker | duration subjects spent on the task calculated in seconds | p. 18 ✓ “The dependent variable here is "Timing," representing the duration subjects spent on the task calculated in seconds.” |
| O_Recommendation_Quality | Recommendation Quality | score | up | performance | rating | productivity_quality | output | scored (on a 1-10 scale) by two different sets of human graders | p. 19 ✓ “These were scored (on a 1-10 scale) by two different sets of human graders” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Quality_Human | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T_inside, T_GPT versus C_control on O_Quality_Human. | p. 14 ✓ “GPT Only led to a 1.56, or 38% increase.” |
| E2 | T1 | T2 vs C | O_Quality_Human | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T_inside, T_GPT_Overview versus C_control on O_Quality_Human. | p. 14 ✓ “GPT + Overview leads to a 1.75 increase in scores over the control mean of 4.1” |
| E3 | T1 | T2 vs T1 | O_Quality_Human | full sample |  | ai_vs_ai |  | Table 1 | In T_inside, T_GPT_Overview versus T_GPT on O_Quality_Human. | p. 14 ✓ “tests whether the effects of receiving GPT + Overview were equivalent to those of being assigned to GPT Only” |
| E4 | T1 | T1 vs C | O_Quality_GPT | full sample |  | ai_vs_no_ai |  | Table 1 | In T_inside, T_GPT versus C_control on O_Quality_GPT. | p. 14 ✓ “Column 4 uses GPT scores as the dependent variable, and shows coefficients of... 1.21 for the GPT Only treatment” |
| E5 | T1 | T2 vs C | O_Quality_GPT | full sample |  | ai_vs_no_ai |  | Table 1 | In T_inside, T_GPT_Overview versus C_control on O_Quality_GPT. | p. 14 ✓ “1.34 for the GPT + Overview treatment” |
| E6 | T1 | T2 vs T1 | O_Quality_GPT | full sample |  | ai_vs_ai |  | Table 1 | In T_inside, T_GPT_Overview versus T_GPT on O_Quality_GPT. | p. 38 ✓ “displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment.” |
| E7 | T1 | T3 vs C | O_Quality_Individual_Human | full sample |  | ai_vs_no_ai |  | Figure 3 | In T_inside, T_AI_Combined versus C_control on O_Quality_Individual_Human. | p. 14 ✓ “The mean effect size when comparing subjects using AI with a control with no GPT-4 access is 1.69” |
| E8 | T1 | T3 vs C | O_Quality_Individual_GPT | full sample |  | ai_vs_no_ai |  | Figure 4 | In T_inside, T_AI_Combined versus C_control on O_Quality_Individual_GPT. | p. 14 ✓ “and 1.36 (20.2%) when using GPT-4 evaluations.” |
| E9 | T1 | T1 vs C | O_Percent_Compl | full sample |  | ai_vs_no_ai |  | Table 2 | In T_inside, T_GPT versus C_control on O_Percent_Compl. | p. 15 ✓ “Across Columns 1, 2, and 3, both treatments — GPT + Overview and GPT Only — demonstrate a positive effect on task completion.” |
| E10 | T1 | T2 vs C | O_Percent_Compl | full sample |  | ai_vs_no_ai |  | Table 2 | In T_inside, T_GPT_Overview versus C_control on O_Percent_Compl. | p. 15 ✓ “The control group completed on average 82% of their tasks, while the GPT + Overview condition completed about 93%” |
| E11 | T1 | T2 vs T1 | O_Percent_Compl | full sample |  | ai_vs_ai |  | Table 2 | In T_inside, T_GPT_Overview versus T_GPT on O_Percent_Compl. | p. 15 ✓ “When directly comparing the two AI treatments at the bottom of the table, the difference in their impacts is not statistically significant.” |
| E12 | T1 | T1 vs C | O_Timing_Inside | full sample |  | ai_vs_no_ai |  | Table 3 | In T_inside, T_GPT versus C_control on O_Timing_Inside. | p. 16 ✓ “while the GPT Only treatment reduces time spent on the first 17 questions by 1388 seconds” |
| E13 | T1 | T2 vs C | O_Timing_Inside | full sample |  | ai_vs_no_ai |  | Table 3 | In T_inside, T_GPT_Overview versus C_control on O_Timing_Inside. | p. 16 ✓ “The GPT + Overview treatment makes subjects faster by 1129 seconds” |
| E14 | T1 | T2 vs T1 | O_Timing_Inside | full sample |  | ai_vs_ai |  | Table 3 | In T_inside, T_GPT_Overview versus T_GPT on O_Timing_Inside. | p. 40 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment.” |
| E15 | T1 | T3 vs C2 | O_Quality_Human | Top-half-skill performers | experimental task | pre_vs_post |  | Figure 5 | In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Top-half-skill performers, at experimental task. | p. 15 ✓ “the top-half-skill performers also receive a significant boost, although not as much” |
| E16 | T1 | T3 vs C2 | O_Quality_Human | Bottom-half-skill performers | experimental task | pre_vs_post |  | Figure 5 | In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Bottom-half-skill performers, at experimental task. | p. 15 ✓ “the bottom-half-skill performers exhibited the most substantial surge in performance, 43%” |
| E17 | T1 | T3 vs C2 | O_Quality_Human | Bottom-half-skill performers vs Top-half-skill performers | experimental task | interaction |  | Figure 5 | In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Bottom-half-skill performers vs Top-half-skill performers, at experimental task. | p. 15 ✓ “we see the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%” |
| E18 | T1 | T1 vs C | O_Semantic_Similarity | full sample |  | ai_vs_no_ai |  | Figure 6 | In T_inside, T_GPT versus C_control on O_Semantic_Similarity. | p. 16 ✓ “while subjects using AI produce ideas of higher quality... there is a marked reduction in the variability of these ideas compared to those not using AI.” |
| E19 | T1 | T2 vs C | O_Semantic_Similarity | full sample |  | ai_vs_no_ai |  | Figure 6 | In T_inside, T_GPT_Overview versus C_control on O_Semantic_Similarity. | p. 16 ✓ “Figure 6 shows the distribution of similarity across experimental groups.” |
| E20 | T1 | C vs C3 | O_Semantic_Similarity | full sample |  | human_ai_vs_ai |  | Figure 1 (p. 53) | In T_inside, C_control versus T_Sim on O_Semantic_Similarity. | p. 53 ✓ “the variation across responses produced by ChatGPT is smaller than what human subjects would produce on their own” |
| E21 | T1 | T1 vs C3 | O_Semantic_Similarity | full sample |  | human_ai_vs_ai |  | Figure 1 (p. 53) | In T_inside, T_GPT versus T_Sim on O_Semantic_Similarity. | p. 53 ✓ “the GPT Only group has the highest degree of between semantic similarity, measured across each of the simulated subjects.” |
| E22 | T1 | T2 vs C3 | O_Semantic_Similarity | full sample |  | human_ai_vs_ai |  | Figure 1 (p. 53), Figure 6 | In T_inside, T_GPT_Overview versus T_Sim on O_Semantic_Similarity. | p. 32 ✓ “This figure displays the distribution of Average Within-Subject Semantic Similarity by experimental condition.” |
| E23 | T1 | T2 vs T1 | O_Retainment | full sample |  | ai_vs_ai |  | Figure 2 (p. 50) | In T_inside, T_GPT_Overview versus T_GPT on O_Retainment. | p. 50 ✓ “those subjectswhoreceivetrainingaremorepronetoretaininglargeamountsof ChatGPTresponsesintheir answers.” |
| E24 | T2 | T1 vs C | O_Correctness | full sample |  | ai_vs_no_ai |  | Table 4, Figure 7 | In T_outside, T_GPT versus C_control on O_Correctness. | p. 18 ✓ “Both AI treatments— GPT + Overview and GPT Only — show a significant negative impact” |
| E25 | T2 | T2 vs C | O_Correctness | full sample |  | ai_vs_no_ai |  | Table 4, Figure 7 | In T_outside, T_GPT_Overview versus C_control on O_Correctness. | p. 18 ✓ “with the GPT + Overview group experiencing a more pronounced decrease (24 percentage points” |
| E26 | T2 | T2 vs T1 | O_Correctness | full sample |  | ai_vs_ai |  | Table 4 | In T_outside, T_GPT_Overview versus T_GPT on O_Correctness. | p. 18 ✓ “When directly comparing the two treatments, the difference in their impacts is statistically significant at the 10% threshold” |
| E27 | T2 | T3 vs C | O_Correctness | full sample |  | ai_vs_no_ai |  |  | In T_outside, T_AI_Combined versus C_control on O_Correctness. | p. 18 ✓ “average decrease of 19 percentage points when combining the AI treatment conditions and comparing them to the control condition” |
| E28 | T2 | T1 vs C | O_Timing_Outside | full sample |  | ai_vs_no_ai |  | Table 5 | In T_outside, T_GPT versus C_control on O_Timing_Outside. | p. 18 ✓ “and more than 6 minutes for GPT Only” |
| E29 | T2 | T2 vs C | O_Timing_Outside | full sample |  | ai_vs_no_ai |  | Table 5 | In T_outside, T_GPT_Overview versus C_control on O_Timing_Outside. | p. 18 ✓ “more than 11 minutes for GPT + Overview” |
| E30 | T2 | T2 vs T1 | O_Timing_Outside | full sample |  | ai_vs_ai |  | Table 5 | In T_outside, T_GPT_Overview versus T_GPT on O_Timing_Outside. | p. 18 ✓ “we find that GPT + Overview shows a more substantial decrease in time, and one that is statistically significant, compared to the GPT Only group.” |
| E31 | T2 | T1 vs C | O_Recommendation_Quality | full sample |  | ai_vs_no_ai |  | Table 6 | In T_outside, T_GPT versus C_control on O_Recommendation_Quality. | p. 19 ✓ “while GPT Only increases the score by 1.05” |
| E32 | T2 | T2 vs C | O_Recommendation_Quality | full sample |  | ai_vs_no_ai |  | Table 6 | In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality. | p. 19 ✓ “the treatment GPT + Overview leads to a 1.47 greater score” |
| E33 | T2 | T2 vs T1 | O_Recommendation_Quality | full sample |  | ai_vs_ai |  | Table 6 | In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality. | p. 43 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment.” |
| E34 | T2 | T1 vs C | O_Recommendation_Quality | incorrect response |  | ai_vs_no_ai |  | Table 6, Figure 8 | In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for incorrect response. | p. 19 ✓ “Column 3 reports the same regression in column 2 only for the subset of participants whose answers were incorrect” |
| E35 | T2 | T2 vs C | O_Recommendation_Quality | incorrect response |  | ai_vs_no_ai |  | Table 6, Figure 8 | In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for incorrect response. | p. 19 ✓ “In both instances, the effects of using AI are positive.” |
| E36 | T2 | T2 vs T1 | O_Recommendation_Quality | incorrect response |  | ai_vs_ai |  | Table 6 | In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for incorrect response. | p. 43 ✓ “Column 3 takes into account only subjects who provided an incorrect response to the experimental task.” |
| E37 | T2 | T1 vs C | O_Recommendation_Quality | correct response |  | ai_vs_no_ai |  | Table 6, Figure 8 | In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for correct response. | p. 19 ✓ “while column 4 does the same for the subject of participants whose answers were correct.” |
| E38 | T2 | T2 vs C | O_Recommendation_Quality | correct response |  | ai_vs_no_ai |  | Table 6, Figure 8 | In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for correct response. | p. 43 ✓ “Column 4 takes into account only those who provided a correct response.” |
| E39 | T2 | T2 vs T1 | O_Recommendation_Quality | correct response |  | ai_vs_ai |  | Table 6 | In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for correct response. | p. 43 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment” |

## b. The exhibits as printed

### Table 1 (p. 38) — Inside the Frontier - Quality

Cells found on the page: 60/60 (table_cells).

|  | (1) Quality | (2) Quality | (3) Quality | (4) Quality (GPT) |
|---|---|---|---|---|
| GPT + Overview | 1.746*** | 1.752*** | 1.769*** | 1.349*** |
| GPT + Overview (SE) | (0.074) | (0.070) | (0.075) | (0.058) |
| GPT Only | 1.556*** | 1.585*** | 1.592*** | 1.216*** |
| GPT Only (SE) | (0.080) | (0.077) | (0.078) | (0.059) |
| Assessment |  | 0.161*** | 0.158*** |  |
| Assessment (SE) |  | (0.048) | (0.051) |  |
| Assessment (GPT) |  |  |  | 0.167** |
| Assessment (GPT) (SE) |  |  |  | (0.070) |
| Female | -0.182*** | -0.183*** | -0.042 |  |
| Female (SE) | (0.070) | (0.070) | (0.049) |  |
| English Native | 0.088 | 0.088 | 0.097* |  |
| English Native (SE) | (0.072) | (0.076) | (0.055) |  |
| Low Tenure | 0.061 | 0.062 | 0.018 |  |
| Low Tenure (SE) | (0.064) | (0.065) | (0.048) |  |
| Location | -0.047 | -0.048 | 0.049 |  |
| Location (SE) | (0.080) | (0.082) | (0.061) |  |
| Tech Openness | 0.086 | 0.075 | 0.065 |  |
| Tech Openness (SE) | (0.068) | (0.076) | (0.058) |  |
| Controls |  |  | X | X |
| R2 | 0.598 | 0.631 | 0.634 | 0.638 |
| GPT = GPT + Overview | 0.029 | 0.053 | 0.047 | 0.049 |
| Control Mean | 4.099 | 4.099 | 4.099 | 7.207 |
| Observations | 385 | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on the quality of the responses for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. Columns 1-3 have the average response quality, graded by two human evaluators, as their dependent variable. In contrast, Column 4 uses the average response quality in the experimental task as determined by GPT. Columns 2-3 incorporate the average response quality from the assessment task, as graded by human evaluators, while Column 4 utilizes the GPT-evaluated metric. Columns 3 and 4 include additional controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors. *** p < 0.01 ** p < 0.05 * p < 0.10

### Table 2 (p. 39) — Inside the Frontier - Completion

Cells found on the page: 51/51 (table_cells).

|  | (1) Percent Compl. | (2) Percent Compl. | (3) Percent Compl. |
|---|---|---|---|
| GPT + Overview | 0.111*** | 0.109*** | 0.105*** |
| GPT + Overview (SE) | (0.020) | (0.020) | (0.020) |
| GPT Only | 0.090*** | 0.088*** | 0.082*** |
| GPT Only (SE) | (0.021) | (0.021) | (0.018) |
| Assessment |  | -0.007 | 0.006 |
| Assessment (SE) |  | (0.013) | (0.011) |
| Female |  | -0.001 | 0.014 |
| Female (SE) |  | (0.018) | (0.016) |
| English Native |  | 0.014 | -0.003 |
| English Native (SE) |  | (0.020) | (0.019) |
| Low Tenure |  | 0.025 | 0.025* |
| Low Tenure (SE) |  | (0.017) | (0.015) |
| Location |  | -0.021 | -0.004 |
| Location (SE) |  | (0.020) | (0.018) |
| Tech Openness |  | 0.017 | 0.009 |
| Tech Openness (SE) |  | (0.017) | (0.017) |
| Percent Compl. (Assess) |  |  | 0.367*** |
| Percent Compl. (Assess) (SE) |  |  | (0.052) |
| Controls |  |  | X |
| R2 | 0.083 | 0.100 | 0.303 |
| GPT = GPT + Overview | 0.282 | 0.265 | 0.216 |
| Control Mean | 0.824 | 0.824 | 0.824 |
| Observations | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on the subject’s task completion for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is the percentage of total questions that subjects successfully completed. Columns 2-3 use the average response quality in the assessment task as evaluated by two human graders as a control. Column 3 additionally includes the percentage of completed questions in the assessment task and additional controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors. *** p < 0.01 ** p < 0.05 * p < 0.10

### Table 3 (p. 40) — Inside the Frontier - Timing

Cells found on the page: 51/51 (table_cells).

|  | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + Overview | -1129.143*** | -1105.622*** | -1094.640*** |
| GPT + Overview (SE) | (135.181) | (136.614) | (129.681) |
| GPT Only | -1388.415*** | -1356.364*** | -1351.998*** |
| GPT Only (SE) | (150.204) | (152.252) | (138.056) |
| Assessment |  | 159.955* | -0.376 |
| Assessment (SE) |  | (88.270) | (81.973) |
| Female |  | 53.466 | -4.081 |
| Female (SE) |  | (141.422) | (134.884) |
| English Native |  | -70.594 | 144.690 |
| English Native (SE) |  | (147.939) | (143.001) |
| Low Tenure |  | -89.041 | -18.741 |
| Low Tenure (SE) |  | (128.835) | (117.147) |
| Location |  | 45.125 | 12.766 |
| Location (SE) |  | (151.060) | (144.315) |
| Tech Openness |  | -45.955 | -96.996 |
| Tech Openness (SE) |  | (132.155) | (132.153) |
| Timing (Assessment) |  |  | 1.474*** |
| Timing (Assessment) (SE) |  |  | (0.183) |
| Controls |  |  | X |
| R2 | 0.196 | 0.206 | 0.345 |
| GPT = GPT + Overview | 0.137 | 0.155 | 0.124 |
| Control Mean | 5023 | 5023 | 5023 |
| Observations | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on timing the experimental task inside the frontier. The dependent variable represents the total seconds taken to reach the final question. Each column displays the results of a distinct linear regression model. Columns 2-3 use the average response quality in the assessment task as evaluated by two human graders as a control. Column 3 additionally includes the timing necessary to reach the last question in the assessment task, as well as additional controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors. *** p < 0.01 ** p < 0.05 * p < 0.10

### Table 4 (p. 41) — Outside the Frontier - Correctness

Cells found on the page: 49/49 (table_cells).

|  | (1) Correctness | (2) Correctness | (3) Correctness |
|---|---|---|---|
| GPT + Overview | -0.245*** | -0.245*** | -0.248*** |
| GPT + Overview (SE) | (0.054) | (0.054) | (0.054) |
| GPT Only | -0.139*** | -0.145*** | -0.145*** |
| GPT Only (SE) | (0.053) | (0.052) | (0.053) |
| Assessment |  | 0.109** | 0.117** |
| Assessment (SE) |  | (0.046) | (0.047) |
| Female |  | -0.063 | -0.073 |
| Female (SE) |  | (0.050) | (0.053) |
| English Native |  | -0.096** | -0.097** |
| English Native (SE) |  | (0.046) | (0.048) |
| Low Tenure |  | -0.118*** | -0.118** |
| Low Tenure (SE) |  | (0.045) | (0.046) |
| Location |  | -0.098* | -0.104* |
| Location (SE) |  | (0.052) | (0.053) |
| Tech Openness |  | 0.012 | 0.016 |
| Tech Openness (SE) |  | (0.050) | (0.052) |
| Controls |  |  | X |
| R2 | 0.051 | 0.099 | 0.109 |
| GPT = GPT + Overview | 0.082 | 0.095 | 0.088 |
| Control Mean | 0.844 | 0.844 | 0.844 |
| Observations | 373 | 373 | 373 |

*Notes:* This table examines the effects of introducing GPT-4 on the correctness of the responses for the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. All columns use a binary correctness variable, as evaluated by human graders, as their dependent variable. Column 3 additionally includes a binary correctness metric from the assessment task, as graded by human evaluators, and introduces further controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors.*** p < 0.01 ** p < 0.05 * p < 0.10

### Table 5 (p. 42) — Outside the Frontier - Timing

Cells found on the page: 49/49 (table_cells).

|  | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + Overview | -689.191*** | -671.526*** | -677.139*** |
| GPT + Overview (SE) | (115.266) | (94.987) | (96.131) |
| GPT Only | -407.329*** | -279.837*** | -287.775*** |
| GPT Only (SE) | (121.833) | (95.751) | (97.945) |
| Assessment Timing |  | 0.681*** | 0.681*** |
| Assessment Timing (SE) |  | (0.046) | (0.046) |
| Female |  | 18.777 | 5.163 |
| Female (SE) |  | (87.671) | (90.485) |
| English Native |  | -114.277 | -118.673 |
| English Native (SE) |  | (85.932) | (90.779) |
| Low Tenure |  | 82.151 | 86.135 |
| Low Tenure (SE) |  | (81.736) | (83.910) |
| Location |  | 57.024 | 48.935 |
| Location (SE) |  | (95.524) | (97.050) |
| Tech Openness |  | 34.603 | 65.572 |
| Tech Openness (SE) |  | (85.090) | (89.744) |
| Controls |  |  | X |
| R2 | 0.085 | 0.407 | 0.414 |
| GPT = GPT + Overview | 0.022 | 0.000 | 0.000 |
| Control Mean | 2260 | 2260 | 2260 |
| Observations | 373 | 373 | 373 |

*Notes:* This table examines the effects of introducing GPT-4 on timing the experimental task outside the frontier. The dependent variable represents the total seconds taken to complete the exercise. Each column displays the results of a distinct linear regression model. Columns 2-3 include the timing of the assessment task, as well as additional controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors. *** p < 0.01 ** p < 0.05 * p < 0.10

### Table 6 (p. 43) — Outside the Frontier - Recommendation Quality

Cells found on the page: 60/60 (table_cells).

|  | (1) Rec. Quality | (2) Rec. Quality | (3) Rec. Quality | (4) Rec. Quality |
|---|---|---|---|---|
| GPT + Overview | 1.475*** | 1.331*** | 1.343* | 1.544*** |
| GPT + Overview (SE) | (0.242) | (0.233) | (0.725) | (0.253) |
| GPT Only | 1.046*** | 0.941*** | 1.570* | 0.841*** |
| GPT Only (SE) | (0.289) | (0.265) | (0.807) | (0.285) |
| Assessment - Rec. |  | 0.303*** | 0.277*** | 0.324*** |
| Assessment - Rec. (SE) |  | (0.044) | (0.102) | (0.048) |
| Female |  | -0.423* | -0.876 | -0.186 |
| Female (SE) |  | (0.243) | (0.582) | (0.259) |
| English Native |  | -0.105 | -0.642 | 0.202 |
| English Native (SE) |  | (0.224) | (0.558) | (0.241) |
| Low Tenure |  | -0.057 | -0.639 | 0.230 |
| Low Tenure (SE) |  | (0.214) | (0.554) | (0.221) |
| Location |  | 0.178 | -0.148 | 0.324 |
| Location (SE) |  | (0.236) | (0.543) | (0.247) |
| Tech Openness |  | 0.197 | -0.122 | 0.323 |
| Tech Openness (SE) |  | (0.220) | (0.514) | (0.227) |
| Controls |  | X | X | X |
| R2 | 0.085 | 0.235 | 0.212 | 0.313 |
| GPT = GPT + Overview | 0.098 | 0.112 | 0.664 | 0.011 |
| Control Mean | 5.856 | 5.856 | 5.325 | 5.954 |
| Observations | 372 | 372 | 105 | 267 |

*Notes:* This table examines the effects of introducing GPT-4 on the quality of the recommendations provided in the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. Columns 1-2 have the quality of recommendations provided in the experimental task, graded by two human evaluators, as their dependent variable. Column 2 includes the quality of recommendations provided in the assessment task, as well as additional controls for measures of familiarity with AI, ChatGPT use, and perceptions about AI’s automation abilities. Columns 3 and 4 run the same regression as Column 2, using different samples. Column 3 takes into account only subjects who provided an incorrect response to the experimental task. Column 4 takes into account only those who provided a correct response. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + Overview treatment versus the GPT Only treatment. All regressions include robust standard errors. *** p < 0.01 ** p < 0.05 * p < 0.10

### Table 1 (p. 56) — Centaur and Cyborg Practices

Cells found on the page: 0/0 (empty).

|  | Practices and Descriptions |
|---|---|
| Centaur Practices | Use individual’s knowledge of the current strengths of generative AI relative to theirs to switch between human and AI for each of the modules/sub-task of the tasks accordingly throughout the workflow. Examples of Behavior/practices (given the state of AI at the time of the experiment): • Mapping Problem domain: Asking AI for general information related to the problem’s domain for the human to use for their sub-task. • Gathering methods information: Asking AI for specific information on methods that the human is employing to solve their sub-task • Refining human generated content: Users providing their own output and using AI to refine its presentation. |
| Cyborg Practices | Use AI for each of the sub-tasks throughout the whole workflow. Apply principles based on current knowledge about how to best elicit useful outputs from AI and/or continually question AI and experiment to reach a better output. For example: • Assigning a persona: Instructing AI to simulate a specific type of personality or character • Requesting editorial changes to AI output: Asking AI to make editorial changes to the outputs AI has produced • Teaching through examples: Giving example of correct answer before asking AI a question • Modularizing tasks: Breaking down tasks into multiple sub-steps for AI to execute • Validating: Asking AI to check its inputs, analysis, and outputs • Demanding logic explanation: Asking AI to explain a confusing output; or why a particular recommendation was made • Exposing Contradictions Pointing out logical or factual inconsistencies • Elaborating: Asking AI to bring more breadth of details and nuance on an interesting or unexpected point • Directing a Deep dive: Directing AI to focus on a particular data point, content or task • Adding user’s own data: Adding data after an output is generated to re-do the analysis in iterative cycles • Pushing back: Disagreeing with the output and ask AI to reconsider |

### Figure 1 (p. 31) — The Jagged AI Frontier

This figure displays the AI frontier as jagged. Tasks with the same perceived difficulty may be on one side or the other of the frontier. ChatGPT produced this image starting from the authors’ prompts.

### Figure 2 (p. 32) — Performance Distribution - Inside the Frontier

This figure displays the full distribution of performance in the experimental task inside the frontier for subjects in the three experimental groups (red for subjects in the GPT+Overview condition; green for subjects in the GPT Only condition; blue for subjects in the control condition).

### Figure 3 (p. 33) — Performance - Inside the Frontier - Human Grades

The figure displays a series of horizontal lines, each representing the estimated treatment effect for a specific question as evaluated by human graders and linear regression model. In total, there are 54 lines: 18 questions and 3 regression models for each question. These are the three regressions reported in Columns 1-3 in Table 1 Additionally, three dashed lines report the average effects in each regression. The y-axis of the figure is labeled with the outcome variable’s scale. ChatGPT produced this image using data provided by the authors.

### Figure 4 (p. 34) — Performance - Inside the Frontier - GPT Grades

The figure displays a series of horizontal lines, each representing the estimated treatment effect for a specific question as evaluated by GPT and linear regression model. In total, there are 54 lines: 18 questions and 3 regression models for each question. These are the three regressions reported in Columns 1-3 in Table 1 Additionally, three dashed lines report the average effects in each regression. The y-axis of the figure is labeled with the outcome variable’s scale. ChatGPT produced this image using data provided by the authors.

### Figure 5 (p. 35) — Bottom-Half Skills and Top-Half Skills - Inside the Frontier

This figure displays the average performance of subjects in the bottom-half performance distribution in the assessment task (on the left), and those in the top-half performance distribution in the assessment task (on the right). The bars in green report their performance in the assessment task, while the bars in blue report their performance in the experimental task. The y-axis is labeled with the average scores (on a 1-10 scale).

### Figure 6 (p. 36) — Similarity across Participants

This figure displays the distribution of Average Within-Subject Semantic Similarity by experimental condition. Red for subjects in the GPT+Overview condition; green for subjects in the GPT Only condition; blue for subjects in the control condition; yellow for the additional "GPT No Human" condition produced with a simulation in 100 independent ChatGPT sessions responding to the experimental task’s instructions as a prompt.

### Figure 7 (p. 37) — Performance - Outside the Frontier

This figure displays average performance for the task outside the frontier. It reports the percentage of subjects in each experimental group providing a correct response in the experimental task.

### Figure 8 (p. 37) — Recommendation Quality

This figure displays the average performance of subjects who were correct in the experimental task outside the frontier (on the left), and those who were incorrect on that task (on the right). The green bars represent the recommendation quality of the control group, while the blue bars indicate the average recommendation quality of the treatment groups. The y-axis denotes the average recommendation scores, ranging from 1 to 10.

### Figure 1 (p. 49) — Distribution of Average Subject Answer Retainment



### Figure 2 (p. 50) — Distribution of Average Subject Retainment by Training Condition



### Figure 3 (p. 51) — Relationship between Average Answer Quality and Average Retention



### Figure 1 (p. 53) — Distribution of Average Within Subject Semantic Similarity by experimental condition: Group A (Access to ChatGPT), Group B (Access to ChatGPT + Training), Group C (No access to ChatGPT), and GPT Only (Simulated ChatGPT Sessions).



### Figure 1 (p. 58) — Centaur Practices – Using AI to Refine Input from User’s Strength



### Figure 2 (p. 58) — Cyborg Practices – Using AI to Validate Work and Requesting Editorial Changes



### Numbers stated in the text

- p. 9 ✓ “Approximately 7% of BCG’s global individual contributor consultants’ cohort engaged in and completed the experiment.” — completion rate
- p. 9 ✓ “Out of the 852 consultants who responded to the survey, 758 - about 89% - completed the experiment.” — survey respondents and completion
- p. 10 ✓ “The study encompassed 758 strategy consultants, each of whom completed the initial survey and experimental tasks.” — sample size
- p. 10 ✓ “Approximately half of the participants (385 consultants) tackled a series of tasks where they were prompted to conceptualize and develop new product ideas, focusing on aspects such as creativity, analytical skills, persuasiveness and writing skills.” — number of participants for inside-the-frontier task
- p. 10 ✓ “The other half (373 consultants) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and including a persuasive writing component.” — number of participants for outside-the-frontier task
- p. 11 ✓ “In the experiment using a task inside the frontier, the assessment task duration was set for 30 minutes, while the subsequent one was allotted 90 minutes.” — task duration
- p. 11 ✓ “Conversely, in the outside-the-frontier experiment, both the first and second tasks were designated 60 minutes each, though participants could complete them earlier if they finished ahead of time.” — outside-the-frontier task duration
- p. 14 ✓ “In Column 1, GPT + Overview leads to a 1.75 increase in scores over the control mean of 4.1, which is a 42.5% increase; GPT Only led to a 1.56, or 38% increase.” — GPT+Overview effect on quality
- p. 14 ✓ “Column 4 uses GPT scores as the dependent variable, and shows coefficients of 1.34 for the GPT + Overview treatment and 1.21 for the GPT Only treatment over the control group, which are equal respectively to 18.6% and 16.8% increases in performance.” — GPT evaluations of performance increase
- p. 14 ✓ “The mean effect size when comparing subjects using AI with a control with no GPT-4 access is 1.69 (a 46.6% increase over the control mean) when using human evaluations and 1.36 (20.2%) when using GPT-4 evaluations.” — mean effect sizes of AI
- p. 15 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” — effect on task completion rates
- p. 15 ✓ “The control group completed on average 82% of their tasks, while the GPT + Overview condition completed about 93% and GPT Only about 91%.” — completion percentages by condition
- p. 15 ✓ “When comparing the two groups, though, we see the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%.” — differential performance surge by skill level
- p. 16 ✓ “The GPT + Overview treatment makes subjects faster by 1129 seconds (18.8 minutes or 22.5% faster than the control), while the GPT Only treatment reduces time spent on the first 17 questions by 1388 seconds (23.13 minutes or 27.63% faster than the control).” — task speed improvement
- p. 16 ✓ “Not only did the use of AI lead to an increase in the number of subtasks completed by an average of 12.5%, but it also enhanced the quality of the responses by an average of more than 40%.” — summary of AI effect on productivity and quality
- p. 18 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, while the AI conditions scored at 60% and 70% (for an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them to the control condition).” — correctness in outside-the-frontier task
- p. 18 ✓ “Both AI treatments— GPT + Overview and GPT Only — show a significant negative impact, with the GPT + Overview group experiencing a more pronounced decrease (24 percentage points versus 13 percentage points).” — decrease in correctness
- p. 18 ✓ “Both AI treatments — GPT + Overview and GPT Only — indicate a reduction in the time spent, more than 11 minutes for GPT + Overview (a 30% decrease in timing over the control mean), and more than 6 minutes for GPT Only (a decrease of 18%) when compared to the control.” — reduction in time for outside-the-frontier task
- p. 19 ✓ “Looking at Column 1, the treatment GPT + Overview leads to a 1.47 greater score (25.1% increase over the control mean), while GPT Only increases the score by 1.05 (17.9% over the control mean).” — increase in recommendation quality score
- p. 21 ✓ “Across 18 realistic business tasks, AI significantly increased performance and quality for every model specification, increasing speed by more than 25%, performance as rated by humans by more than 40%, and task completion by more than 12%.” — overarching impact of AI
- p. 50 ✓ “The mode of average retainment is approximately 0.87, for context such a retainment value for a singular answer is quite high and can be obtained by changing a few words.” — average retainment mode
- p. 51 ✓ “Essentially all subjects do a fair job (the regression intercept is approximately 7.55 and highly significnat) which is not surprising given that the subjects represent the upper-end of the skills distribution and this experimental task is very representative of their work tasks.” — regression intercept for subject performance
- p. 51 ✓ “However, even in this highly-skilled subject pool, increased retainment of the response from ChatGPT is related to increased performance (the coefficient is approximately 1.21 and highly significant).” — relationship between retainment and performance

## c. The estimates mapped to the estimands

### E1 — In T_inside, T_GPT versus C_control on O_Quality_Human.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | Table 1, col (1) Quality, row GPT Only | Linear regression, no controls |  | 4.099 |  |  |  |  | 385 | 1.556*** | 1.556 | regression_coefficient | points | 0.08 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT Only 1.556*** (0.080) Control Mean 4.099” | p. 14 ✓ “GPT Only led to a 1.56, or 38% increase.” |
| E1_est2 | supporting | Table 1, col (2) Quality, row GPT Only | Linear regression, controls for assessment response quality |  | 4.099 |  |  |  |  | 385 | 1.585*** | 1.585 | regression_coefficient | points | 0.077 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT Only 1.585*** (0.077) Control Mean 4.099” |  |
| E1_est3 | supporting | Table 1, col (3) Quality, row GPT Only | Linear regression, additional controls |  | 4.099 |  |  |  |  | 385 | 1.592*** | 1.592 | regression_coefficient | points | 0.078 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT Only 1.592*** (0.078) Control Mean 4.099” |  |

*Why E1_est1 is the main estimate:* This is the first specification and the one the text quotes directly for the effect magnitude.

### E2 — In T_inside, T_GPT_Overview versus C_control on O_Quality_Human.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | Table 1, col (1) Quality, row GPT + Overview | Linear regression, no controls |  | 4.099 |  |  |  |  | 385 | 1.746*** | 1.746 | regression_coefficient | points | 0.074 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT + Overview 1.746*** (0.074) Control Mean 4.099” | p. 14 ✓ “In Column 1, GPT + Overview leads to a 1.75 increase in scores over the control mean of 4.1, which is a 42.5% increase” |
| E2_est2 | supporting | Table 1, col (2) Quality, row GPT + Overview | Linear regression, controls for assessment response quality |  | 4.099 |  |  |  |  | 385 | 1.752*** | 1.752 | regression_coefficient | points | 0.07 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT + Overview 1.752*** (0.070) Control Mean 4.099” |  |
| E2_est3 | supporting | Table 1, col (3) Quality, row GPT + Overview | Linear regression, additional controls |  | 4.099 |  |  |  |  | 385 | 1.769*** | 1.769 | regression_coefficient | points | 0.075 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT + Overview 1.769*** (0.075) Control Mean 4.099” |  |

*Why E2_est1 is the main estimate:* This is the first specification and the one the text quotes directly for the effect magnitude.

### E3 — In T_inside, T_GPT_Overview versus T_GPT on O_Quality_Human.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 1, col (1) Quality, row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 385 | 0.029 |  |  |  |  |  | 0.029 | 0.029 |  | robust standard errors | p. 38 ✓ “GPT = GPT + Overview 0.029” |  |
| E3_est2 | supporting | Table 1, col (2) Quality, row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 385 | 0.053 |  |  |  |  |  | 0.053 | 0.053 |  | robust standard errors | p. 38 ✓ “GPT = GPT + Overview 0.053” |  |
| E3_est3 | supporting | Table 1, col (3) Quality, row GPT = GPT + Overview | Linear regression, additional controls |  |  |  |  |  |  | 385 | 0.047 |  |  |  |  |  | 0.047 | 0.047 |  | robust standard errors | p. 38 ✓ “GPT = GPT + Overview 0.047” |  |

*Why E3_est1 is the main estimate:* This corresponds to the main specification of Table 1.

### E4 — In T_inside, T_GPT versus C_control on O_Quality_GPT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 1, col (4) Quality (GPT), row GPT Only | Linear regression, uses GPT scores, additional controls |  | 7.207 |  |  |  |  | 385 | 1.216*** | 1.216 | regression_coefficient | points | 0.059 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT Only 1.216*** (0.059) Control Mean 7.207” | p. 14 ✓ “Column 4 uses GPT scores as the dependent variable, and shows coefficients of 1.34 for the GPT + Overview treatment and 1.21 for the GPT Only treatment over the control group” |

*Why E4_est1 is the main estimate:* Only specification presented for this outcome in the main table.

### E5 — In T_inside, T_GPT_Overview versus C_control on O_Quality_GPT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 1, col (4) Quality (GPT), row GPT + Overview | Linear regression, uses GPT scores, additional controls |  | 7.207 |  |  |  |  | 385 | 1.349*** | 1.349 | regression_coefficient | points | 0.058 |  |  | *** |  | robust standard errors | p. 38 ✓ “GPT + Overview 1.349*** (0.058) Control Mean 7.207” | p. 14 ✓ “Column 4 uses GPT scores as the dependent variable, and shows coefficients of 1.34 for the GPT + Overview treatment and 1.21 for the GPT Only treatment over the control group” |

*Why E5_est1 is the main estimate:* Only specification presented for this outcome in the main table.

### E6 — In T_inside, T_GPT_Overview versus T_GPT on O_Quality_GPT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 1, col (4) Quality (GPT), row GPT = GPT + Overview | Linear regression, uses GPT scores, additional controls |  |  |  |  |  |  | 385 | 0.049 |  |  |  |  |  | 0.049 | 0.049 |  | robust standard errors | p. 38 ✓ “GPT = GPT + Overview 0.049” |  |

*Why E6_est1 is the main estimate:* Only specification for this comparison.

### E7 — In T_inside, T_AI_Combined versus C_control on O_Quality_Individual_Human.

*No estimate mapped.*

### E8 — In T_inside, T_AI_Combined versus C_control on O_Quality_Individual_GPT.

*No estimate mapped.*

### E9 — In T_inside, T_GPT versus C_control on O_Percent_Compl.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | Table 2, col (1) Percent Compl., row GPT Only | Linear regression, no controls |  | 0.824 |  |  |  |  | 385 | 0.090*** | 0.09 | regression_coefficient | proportion points | 0.021 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT Only 0.090*** (0.021) Control Mean 0.824” |  |
| E9_est2 | supporting | Table 2, col (2) Percent Compl., row GPT Only | Linear regression, controls for assessment response quality |  | 0.824 |  |  |  |  | 385 | 0.088*** | 0.088 | regression_coefficient | proportion points | 0.021 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT Only 0.088*** (0.021) Control Mean 0.824” |  |
| E9_est3 | supporting | Table 2, col (3) Percent Compl., row GPT Only | Linear regression, additional controls |  | 0.824 |  |  |  |  | 385 | 0.082*** | 0.082 | regression_coefficient | proportion points | 0.018 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT Only 0.082*** (0.018) Control Mean 0.824” |  |

*Why E9_est1 is the main estimate:* First column of the main table, quoted in text.

### E10 — In T_inside, T_GPT_Overview versus C_control on O_Percent_Compl.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | Table 2, col (1) Percent Compl., row GPT + Overview | Linear regression, no controls |  | 0.824 |  |  |  |  | 385 | 0.111*** | 0.111 | regression_coefficient | proportion points | 0.02 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT + Overview 0.137 0.155 0.124 Control Mean 1 5023” |  |
| E10_est2 | supporting | Table 2, col (2) Percent Compl., row GPT + Overview | Linear regression, controls for assessment response quality |  | 0.824 |  |  |  |  | 385 | 0.109*** | 0.109 | regression_coefficient | proportion points | 0.02 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT + Overview 0.282 0.265 0.216 Control Mean 0.824” |  |
| E10_est3 | supporting | Table 2, col (3) Percent Compl., row GPT + Overview | Linear regression, additional controls |  | 0.824 |  |  |  |  | 385 | 0.105*** | 0.105 | regression_coefficient | proportion points | 0.02 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT + Overview 0.282 0.265 0.216 Control Mean 0.824” |  |

*Why E10_est1 is the main estimate:* First column of the main table.

### E11 — In T_inside, T_GPT_Overview versus T_GPT on O_Percent_Compl.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 2, col (1) Percent Compl., row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 385 | 0.282 |  |  |  |  |  | 0.282 | 0.282 |  | robust standard errors | p. 39 ✓ “GPT = GPT + Overview 0.282” |  |
| E11_est2 | supporting | Table 2, col (2) Percent Compl., row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 385 | 0.265 |  |  |  |  |  | 0.265 | 0.265 |  | robust standard errors | p. 39 ✓ “GPT = GPT + Overview 0.265” |  |
| E11_est3 | supporting | Table 2, col (3) Percent Compl., row GPT = GPT + Overview | Linear regression, additional controls |  |  |  |  |  |  | 385 | 0.216 |  |  |  |  |  | 0.216 | 0.216 |  | robust standard errors | p. 39 ✓ “GPT = GPT + Overview 0.216” |  |

*Why E11_est1 is the main estimate:* Main specification.

### E12 — In T_inside, T_GPT versus C_control on O_Timing_Inside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 3, col (1) Timing, row GPT Only | Linear regression, no controls |  | 5023 |  |  |  |  | 385 | -1388.415*** | -1388.415 | regression_coefficient | seconds | 150.204 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT Only -1388.415*** (150.204) Control Mean 5023” | p. 16 ✓ “while the GPT Only treatment reduces time spent on the first 17 questions by 1388 seconds” |
| E12_est2 | supporting | Table 3, col (2) Timing, row GPT Only | Linear regression, controls for assessment response quality |  | 5023 |  |  |  |  | 385 | -1356.364*** | -1356.364 | regression_coefficient | seconds | 152.252 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT Only -1356.364*** (152.252) Control Mean 5023” |  |
| E12_est3 | supporting | Table 3, col (3) Timing, row GPT Only | Linear regression, additional controls |  | 5023 |  |  |  |  | 385 | -1351.998*** | -1351.998 | regression_coefficient | seconds | 138.056 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT Only -1351.998*** (138.056) Control Mean 5023” |  |

*Why E12_est1 is the main estimate:* First column of the main table, quoted in text.

### E13 — In T_inside, T_GPT_Overview versus C_control on O_Timing_Inside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Table 3, col (1) Timing, row GPT + Overview | Linear regression, no controls |  | 5023 |  |  |  |  | 385 | -1129.143*** | -1129.143 | regression_coefficient | seconds | 135.181 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT + Overview -1129.143*** (135.181) Control Mean 5023” | p. 16 ✓ “The GPT + Overview treatment makes subjects faster by 1129 seconds” |
| E13_est2 | supporting | Table 3, col (2) Timing, row GPT + Overview | Linear regression, controls for assessment response quality |  | 5023 |  |  |  |  | 385 | -1105.622*** | -1105.622 | regression_coefficient | seconds | 136.614 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT + Overview -1105.622*** (136.614) Control Mean 5023” |  |
| E13_est3 | supporting | Table 3, col (3) Timing, row GPT + Overview | Linear regression, additional controls |  | 5023 |  |  |  |  | 385 | -1094.640*** | -1094.64 | regression_coefficient | seconds | 129.681 |  |  | *** |  | robust standard errors | p. 40 ✓ “GPT + Overview -1094.640*** (129.681) Control Mean 5023” |  |

*Why E13_est1 is the main estimate:* First column of the main table, quoted in text.

### E14 — In T_inside, T_GPT_Overview versus T_GPT on O_Timing_Inside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Table 3, col (1) Timing, row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 385 | 0.137 |  |  |  |  |  | 0.137 | 0.137 |  | robust standard errors | p. 40 ✓ “GPT = GPT + Overview 0.137” |  |
| E14_est2 | supporting | Table 3, col (2) Timing, row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 385 | 0.155 |  |  |  |  |  | 0.155 | 0.155 |  | robust standard errors | p. 40 ✓ “GPT = GPT + Overview 0.155” |  |
| E14_est3 | supporting | Table 3, col (3) Timing, row GPT = GPT + Overview | Linear regression, additional controls |  |  |  |  |  |  | 385 | 0.124 |  |  |  |  |  | 0.124 | 0.124 |  | robust standard errors | p. 40 ✓ “GPT = GPT + Overview 0.124” |  |

*Why E14_est1 is the main estimate:* Main specification.

### E15 — In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Top-half-skill performers, at experimental task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | text | Relative change in percent |  |  |  |  |  |  |  | 17% | 0.17 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “When comparing the two groups, though, we see the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%.” |  |

*Why E15_est1 is the main estimate:* Only estimate for this subgroup.

### E16 — In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Bottom-half-skill performers, at experimental task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | text | Relative change in percent |  |  |  |  |  |  |  | 43% | 0.43 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “When comparing the two groups, though, we see the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%.” |  |

*Why E16_est1 is the main estimate:* Only estimate for this subgroup.

### E17 — In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Bottom-half-skill performers vs Top-half-skill performers, at experimental task.

*No estimate mapped.*

### E18 — In T_inside, T_GPT versus C_control on O_Semantic_Similarity.

*No estimate mapped.*

### E19 — In T_inside, T_GPT_Overview versus C_control on O_Semantic_Similarity.

*No estimate mapped.*

### E20 — In T_inside, C_control versus T_Sim on O_Semantic_Similarity.

*No estimate mapped.*

### E21 — In T_inside, T_GPT versus T_Sim on O_Semantic_Similarity.

*No estimate mapped.*

### E22 — In T_inside, T_GPT_Overview versus T_Sim on O_Semantic_Similarity.

*No estimate mapped.*

### E23 — In T_inside, T_GPT_Overview versus T_GPT on O_Retainment.

*No estimate mapped.*

### E24 — In T_outside, T_GPT versus C_control on O_Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_est1 | main | Table 4, col (1) Correctness, row GPT Only | Linear regression, no controls |  | 0.844 |  |  |  |  | 373 | -0.139*** | -0.139 | regression_coefficient | proportion points | 0.053 |  |  | *** |  | robust standard errors | p. 41 ✓ “GPT Only -0.139*** (0.053) Control Mean 0.844” | p. 18 ✓ “with the GPT + Overview group experiencing a more pronounced decrease (24 percentage points versus 13 percentage points)” |
| E24_est2 | supporting | Table 4, col (2) Correctness, row GPT Only | Linear regression, controls for assessment response quality |  | 0.844 |  |  |  |  | 373 | -0.145*** | -0.145 | regression_coefficient | proportion points | 0.052 |  |  | *** |  | robust standard errors | p. 41 ✓ “GPT Only -0.145*** (0.052) Control Mean 0.844” |  |
| E24_est3 | supporting | Table 4, col (3) Correctness, row GPT Only | Linear regression, additional controls |  | 0.844 |  |  |  |  | 373 | -0.145*** | -0.145 | regression_coefficient | proportion points | 0.053 |  |  | *** |  | robust standard errors | p. 41 ✓ “GPT Only -0.145*** (0.053) Control Mean 0.844” |  |

*Why E24_est1 is the main estimate:* First column of the main table, quoted in text.

### E25 — In T_outside, T_GPT_Overview versus C_control on O_Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_est1 | main | Table 4, col (1) Correctness, row GPT + Overview | Linear regression, no controls |  | 0.844 |  |  |  |  | 373 | -0.245*** | -0.245 | regression_coefficient | proportion points | 0.054 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT + Overview 0.282 0.265 0.216 Control Mean 0.824” | p. 18 ✓ “with the GPT + Overview group experiencing a more pronounced decrease (24 percentage points versus 13 percentage points)” |
| E25_est2 | supporting | Table 4, col (2) Correctness, row GPT + Overview | Linear regression, controls for assessment response quality |  | 0.844 |  |  |  |  | 373 | -0.245*** | -0.245 | regression_coefficient | proportion points | 0.054 |  |  | *** |  | robust standard errors | p. 39 ✓ “GPT + Overview 0.282 0.265 0.216 Control Mean 0.824” |  |
| E25_est3 | supporting | Table 4, col (3) Correctness, row GPT + Overview | Linear regression, additional controls |  | 0.844 |  |  |  |  | 373 | -0.248*** | -0.248 | regression_coefficient | proportion points | 0.054 |  |  | *** |  | robust standard errors | p. 41 ✓ “GPT + Overview 0.082 0.095 0.088 Control Mean 0.844” |  |

*Why E25_est1 is the main estimate:* First column of the main table, quoted in text.

### E26 — In T_outside, T_GPT_Overview versus T_GPT on O_Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_est1 | main | Table 4, col (1) Correctness, row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 373 | 0.082 |  |  |  |  |  | 0.082 | 0.082 |  | robust standard errors | p. 41 ✓ “GPT = GPT + Overview 0.082” |  |
| E26_est2 | supporting | Table 4, col (2) Correctness, row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 373 | 0.095 |  |  |  |  |  | 0.095 | 0.095 |  | robust standard errors | p. 41 ✓ “GPT = GPT + Overview 0.095” |  |
| E26_est3 | supporting | Table 4, col (3) Correctness, row GPT = GPT + Overview | Linear regression, additional controls |  |  |  |  |  |  | 373 | 0.088 |  |  |  |  |  | 0.088 | 0.088 |  | robust standard errors | p. 41 ✓ “GPT = GPT + Overview 0.088” |  |

*Why E26_est1 is the main estimate:* Main specification.

### E27 — In T_outside, T_AI_Combined versus C_control on O_Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_est1 | main | text | Difference in proportions |  |  |  |  |  |  |  | -19 percentage points | -0.19 | mean_difference | percentage points |  |  |  |  |  |  | p. 18 ✓ “(for an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them to the control condition)” |  |

*Why E27_est1 is the main estimate:* Only estimate for this comparison.

### E28 — In T_outside, T_GPT versus C_control on O_Timing_Outside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_est1 | main | Table 5, col (1) Timing, row GPT Only | Linear regression, no controls |  | 2260 |  |  |  |  | 373 | -407.329*** | -407.329 | regression_coefficient | seconds | 121.833 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT Only -407.329*** (121.833) Control Mean 2260” | p. 18 ✓ “and more than 6 minutes for GPT Only (a decrease of 18%) when compared to the control.” |
| E28_est2 | supporting | Table 5, col (2) Timing, row GPT Only | Linear regression, controls for assessment response quality |  | 2260 |  |  |  |  | 373 | -279.837*** | -279.837 | regression_coefficient | seconds | 95.751 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT Only -279.837*** (95.751) Control Mean 2260” |  |
| E28_est3 | supporting | Table 5, col (3) Timing, row GPT Only | Linear regression, additional controls |  | 2260 |  |  |  |  | 373 | -287.775*** | -287.775 | regression_coefficient | seconds | 97.945 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT Only -287.775*** (97.945) Control Mean 2260” |  |

*Why E28_est1 is the main estimate:* First column of the main table, quoted in text.

### E29 — In T_outside, T_GPT_Overview versus C_control on O_Timing_Outside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_est1 | main | Table 5, col (1) Timing, row GPT + Overview | Linear regression, no controls |  | 2260 |  |  |  |  | 373 | -689.191*** | -689.191 | regression_coefficient | seconds | 115.266 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT + Overview -689.191*** (115.266) Control Mean 2260” | p. 18 ✓ “more than 11 minutes for GPT + Overview (a 30% decrease in timing over the control mean)” |
| E29_est2 | supporting | Table 5, col (2) Timing, row GPT + Overview | Linear regression, controls for assessment response quality |  | 2260 |  |  |  |  | 373 | -671.526*** | -671.526 | regression_coefficient | seconds | 94.987 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT + Overview -671.526*** (94.987) Control Mean 2260” |  |
| E29_est3 | supporting | Table 5, col (3) Timing, row GPT + Overview | Linear regression, additional controls |  | 2260 |  |  |  |  | 373 | -677.139*** | -677.139 | regression_coefficient | seconds | 96.131 |  |  | *** |  | robust standard errors | p. 42 ✓ “GPT + Overview -677.139*** (96.131) Control Mean 2260” |  |

*Why E29_est1 is the main estimate:* First column of the main table, quoted in text.

### E30 — In T_outside, T_GPT_Overview versus T_GPT on O_Timing_Outside.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_est1 | main | Table 5, col (1) Timing, row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 373 | 0.022 |  |  |  |  |  | 0.022 | 0.022 |  | robust standard errors | p. 42 ✓ “GPT = GPT + Overview 0.022” |  |
| E30_est2 | supporting | Table 5, col (2) Timing, row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 373 | 0.000 |  |  |  |  |  | 0.0 | 0.000 |  | robust standard errors | p. 42 ✓ “GPT = GPT + Overview 0.000” |  |
| E30_est3 | supporting | Table 5, col (3) Timing, row GPT = GPT + Overview | Linear regression, additional controls |  |  |  |  |  |  | 373 | 0.000 |  |  |  |  |  | 0.0 | 0.000 |  | robust standard errors | p. 42 ✓ “GPT = GPT + Overview 0.000” |  |

*Why E30_est1 is the main estimate:* Main specification.

### E31 — In T_outside, T_GPT versus C_control on O_Recommendation_Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_est1 | main | Table 6, col (1) Rec. Quality, row GPT Only | Linear regression, no controls |  | 5.856 |  |  |  |  | 372 | 1.046*** | 1.046 | regression_coefficient | points | 0.289 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT Only 1.046*** (0.289) Control Mean 5.856” | p. 19 ✓ “while GPT Only increases the score by 1.05 (17.9% over the control mean).” |
| E31_est2 | supporting | Table 6, col (2) Rec. Quality, row GPT Only | Linear regression, controls for assessment response quality |  | 5.856 |  |  |  |  | 372 | 0.941*** | 0.941 | regression_coefficient | points | 0.265 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT Only 0.941*** (0.265) Control Mean 5.856” |  |

*Why E31_est1 is the main estimate:* First column of the main table, quoted in text.

### E32 — In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_est1 | main | Table 6, col (1) Rec. Quality, row GPT + Overview | Linear regression, no controls |  | 5.856 |  |  |  |  | 372 | 1.475*** | 1.475 | regression_coefficient | points | 0.242 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT + Overview 1.475*** (0.242) Control Mean 5.856” | p. 19 ✓ “Looking at Column 1, the treatment GPT + Overview leads to a 1.47 greater score” |
| E32_est2 | supporting | Table 6, col (2) Rec. Quality, row GPT + Overview | Linear regression, controls for assessment response quality |  | 5.856 |  |  |  |  | 372 | 1.331*** | 1.331 | regression_coefficient | points | 0.233 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT + Overview 1.331*** (0.233) Control Mean 5.856” |  |

*Why E32_est1 is the main estimate:* First column of the main table, quoted in text.

### E33 — In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_est1 | main | Table 6, col (1) Rec. Quality, row GPT = GPT + Overview | Linear regression, no controls |  |  |  |  |  |  | 372 | 0.098 |  |  |  |  |  | 0.098 | 0.098 |  | robust standard errors | p. 43 ✓ “GPT = GPT + Overview 0.098” |  |
| E33_est2 | supporting | Table 6, col (2) Rec. Quality, row GPT = GPT + Overview | Linear regression, controls for assessment response quality |  |  |  |  |  |  | 372 | 0.112 |  |  |  |  |  | 0.112 | 0.112 |  | robust standard errors | p. 43 ✓ “GPT = GPT + Overview 0.112” |  |

*Why E33_est1 is the main estimate:* Main specification.

### E34 — In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_est1 | main | Table 6, col (3) Rec. Quality, row GPT Only | Linear regression, restricted to subjects with incorrect responses |  | 5.325 |  |  |  |  | 105 | 1.570* | 1.57 | regression_coefficient | points | 0.807 |  |  | * |  | robust standard errors | p. 43 ✓ “GPT Only 1.570* (0.807) Control Mean 5.325” |  |

*Why E34_est1 is the main estimate:* Only specification for this subgroup.

### E35 — In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_est1 | main | Table 6, col (3) Rec. Quality, row GPT + Overview | Linear regression, restricted to subjects with incorrect responses |  | 5.325 |  |  |  |  | 105 | 1.343* | 1.343 | regression_coefficient | points | 0.725 |  |  | * |  | robust standard errors | p. 43 ✓ “GPT + Overview 1.343* (0.725) Control Mean 5.325” |  |

*Why E35_est1 is the main estimate:* Only specification for this subgroup.

### E36 — In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_est1 | main | Table 6, col (3) Rec. Quality, row GPT = GPT + Overview | Linear regression, restricted to subjects with incorrect responses |  |  |  |  |  |  | 105 | 0.664 |  |  |  |  |  | 0.664 | 0.664 |  | robust standard errors | p. 43 ✓ “GPT = GPT + Overview 0.664” |  |

*Why E36_est1 is the main estimate:* Only specification for this subgroup.

### E37 — In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_est1 | main | Table 6, col (4) Rec. Quality, row GPT Only | Linear regression, restricted to subjects with correct responses |  | 5.954 |  |  |  |  | 267 | 0.841*** | 0.841 | regression_coefficient | points | 0.285 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT Only 0.841*** (0.285) Control Mean 5.954” |  |

*Why E37_est1 is the main estimate:* Only specification for this subgroup.

### E38 — In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_est1 | main | Table 6, col (4) Rec. Quality, row GPT + Overview | Linear regression, restricted to subjects with correct responses |  | 5.954 |  |  |  |  | 267 | 1.544*** | 1.544 | regression_coefficient | points | 0.253 |  |  | *** |  | robust standard errors | p. 43 ✓ “GPT + Overview 1.544*** (0.253) Control Mean 5.954” |  |

*Why E38_est1 is the main estimate:* Only specification for this subgroup.

### E39 — In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_est1 | main | Table 6, col (4) Rec. Quality, row GPT = GPT + Overview | Linear regression, restricted to subjects with correct responses |  |  |  |  |  |  | 267 | 0.011 |  |  |  |  |  | 0.011 | 0.011 |  | robust standard errors | p. 43 ✓ “GPT = GPT + Overview 0.011” |  |

*Why E39_est1 is the main estimate:* Only specification for this subgroup.

### Estimands without a number

- E7: Figure 3 plots the 54 coefficients but prints no specific numbers for the individual question effects.
- E8: Figure 4 plots the 54 coefficients but prints no specific numbers for the individual question effects.
- E17: The text describes the difference in the performance surge between bottom-half and top-half subjects but does not print the difference itself.
- E18: Figure 6 displays distributions but prints no numeric effect.
- E19: Figure 6 displays distributions but prints no numeric effect.
- E20: Figure 1 (p. 53) displays distributions but prints no numeric effect.
- E21: Figure 1 (p. 53) displays distributions but prints no numeric effect.
- E22: Figure 1 (p. 53) displays distributions but prints no numeric effect.
- E23: Figure 2 (p. 50) displays distributions but prints no numeric effect.

### Effect estimates in the exhibits that belong to no estimand

- text, page 14: Average effect of combining the two AI treatments vs Control on human-graded Quality across all 18 specifications.
- text, page 15: Effect of combining the two AI treatments vs Control on the percentage of task completion.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 22 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | 2023 (p. 12 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 12 ✓) |
| period_end_month | null |
| sample_size | 758 (p. 10 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| preregistration_id | "osf.io/ytaev" (p. 9 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 8 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 9 ✓) |
| study_notes | "The paper includes two distinct experiments on BCG consultants, measuring both within-subject assessment tasks and across-subject main experimental tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "conceptualizing a footwear idea for niche markets and delineating every step involved" |
| task_label | null (p. 13 ✓) |
| soc_major_group | "13" (p. 10 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "This is a bundle of 18 subtasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "proceeded without AI support" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT Only" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "had the assistance of an AI tool based on GPT-4" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT + Overview" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "utilized the same AI tool but also benefited from supplementary prompt engineering overview" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Combined AI Treatment" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "merged our AI treatments" (p. 14 ✓) |
| arm_notes | "Pooled treatment arm for regression analyses." |
| ai_model | "GPT-4" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Assessment Task" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "undertook a task without the aid of AI, establishing a baseline for performance" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "GPT No Human" |
| is_baseline | true |
| control_type | "ai_alone" (p. 36 ✓) |
| sample_population | "ChatGPT sessions" (p. 36 ✓) |
| sample_population_type | "ai_alone" (p. 36 ✓) |
| sample_expertise | "not_applicable" (p. 36 ✓) |
| sample_representativeness | "non_representative_sample" (p. 36 ✓) |
| countries | ["online, unspecified"] (p. 36 ✓) |
| n_arm | 100 (p. 36 ✓) |
| arm_description | "produced with a simulation in 100 independent ChatGPT sessions responding to the experimental task’s instructions as a prompt." (p. 36 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 36 ✓) |
| ai_role | "ai_only" (p. 36 ✓) |
| ai_use_required | "not_applicable" (p. 36 ✓) |
| is_agentic | false (p. 36 ✓) |
| ai_measure | "experimental_access" (p. 36 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "business problem-solving tasks using quantitative data and interviews" |
| task_label | "analytical_problem_solving" (p. 17 ✓) |
| soc_major_group | "13" (p. 10 ✓) |
| task_structure | "closed" (p. 18 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "The primary outcome for this task was closed (correctness), though a secondary open-ended recommendation quality score was also applied." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "proceeded without AI support" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT Only" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "had the assistance of an AI tool based on GPT-4" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT + Overview" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "utilized the same AI tool but also benefited from supplementary prompt engineering overview" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Combined AI Treatment" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "merged our AI treatments" (p. 14 ✓) |
| arm_notes | "Pooled AI arm for outside the frontier task analysis." |
| ai_model | "GPT-4" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Assessment Task" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 11 ✓) |
| sample_population | "strategy consultants" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "undertook a task without the aid of AI, establishing a baseline for performance" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 11 arm(s), 83 result row(s) (20 reference-arm rows, 50 marked main). Quotes found: 302/303.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality | full sample |  | reference | ✓ |  | 4.099 |  |  |  |  | Table 1, col (1) Quality, row GPT Only |
| T1 | T1 | C | Quality | full sample |  | main | ✓ |  |  |  | 1.556*** | 0.08 | *** | Table 1, col (1) Quality, row GPT Only |
| T1 | T1 | C | Quality | full sample |  | supporting |  |  |  |  | 1.585*** | 0.077 | *** | Table 1, col (2) Quality, row GPT Only |
| T1 | T1 | C | Quality | full sample |  | supporting |  |  |  |  | 1.592*** | 0.078 | *** | Table 1, col (3) Quality, row GPT Only |
| T1 | T2 | C | Quality | full sample |  | main | ✓ |  |  |  | 1.746*** | 0.074 | *** | Table 1, col (1) Quality, row GPT + Overview |
| T1 | T2 | C | Quality | full sample |  | supporting |  |  |  |  | 1.752*** | 0.07 | *** | Table 1, col (2) Quality, row GPT + Overview |
| T1 | T2 | C | Quality | full sample |  | supporting |  |  |  |  | 1.769*** | 0.075 | *** | Table 1, col (3) Quality, row GPT + Overview |
| T1 | T1 |  | Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (1) Quality, row GPT = GPT + Overview |
| T1 | T2 | T1 | Quality | full sample |  | main | ✓ |  |  |  | 0.029 |  | 0.029 | Table 1, col (1) Quality, row GPT = GPT + Overview |
| T1 | T2 | T1 | Quality | full sample |  | supporting |  |  |  |  | 0.053 |  | 0.053 | Table 1, col (2) Quality, row GPT = GPT + Overview |
| T1 | T2 | T1 | Quality | full sample |  | supporting |  |  |  |  | 0.047 |  | 0.047 | Table 1, col (3) Quality, row GPT = GPT + Overview |
| T1 | C |  | Quality (GPT) | full sample |  | reference | ✓ |  | 7.207 |  |  |  |  | Table 1, col (4) Quality (GPT), row GPT Only |
| T1 | T1 | C | Quality (GPT) | full sample |  | main | ✓ |  |  |  | 1.216*** | 0.059 | *** | Table 1, col (4) Quality (GPT), row GPT Only |
| T1 | T2 | C | Quality (GPT) | full sample |  | main | ✓ |  |  |  | 1.349*** | 0.058 | *** | Table 1, col (4) Quality (GPT), row GPT + Overview |
| T1 | T1 |  | Quality (GPT) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (4) Quality (GPT), row GPT = GPT + Overview |
| T1 | T2 | T1 | Quality (GPT) | full sample |  | main | ✓ |  |  |  | 0.049 |  | 0.049 | Table 1, col (4) Quality (GPT), row GPT = GPT + Overview |
| T1 | C |  | Percent Compl. | full sample |  | reference | ✓ |  | 0.824 |  |  |  |  | Table 2, col (1) Percent Compl., row GPT Only |
| T1 | T1 | C | Percent Compl. | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.021 | *** | Table 2, col (1) Percent Compl., row GPT Only |
| T1 | T1 | C | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.088*** | 0.021 | *** | Table 2, col (2) Percent Compl., row GPT Only |
| T1 | T1 | C | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.082*** | 0.018 | *** | Table 2, col (3) Percent Compl., row GPT Only |
| T1 | T2 | C | Percent Compl. | full sample |  | main | ✓ |  |  |  | 0.111*** | 0.02 | *** | Table 2, col (1) Percent Compl., row GPT + Overview |
| T1 | T2 | C | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.109*** | 0.02 | *** | Table 2, col (2) Percent Compl., row GPT + Overview |
| T1 | T2 | C | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.105*** | 0.02 | *** | Table 2, col (3) Percent Compl., row GPT + Overview |
| T1 | T1 |  | Percent Compl. | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) Percent Compl., row GPT = GPT + Overview |
| T1 | T2 | T1 | Percent Compl. | full sample |  | main | ✓ |  |  |  | 0.282 |  | 0.282 | Table 2, col (1) Percent Compl., row GPT = GPT + Overview |
| T1 | T2 | T1 | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.265 |  | 0.265 | Table 2, col (2) Percent Compl., row GPT = GPT + Overview |
| T1 | T2 | T1 | Percent Compl. | full sample |  | supporting |  |  |  |  | 0.216 |  | 0.216 | Table 2, col (3) Percent Compl., row GPT = GPT + Overview |
| T1 | C |  | Timing | full sample |  | reference | ✓ |  | 5023 |  |  |  |  | Table 3, col (1) Timing, row GPT Only |
| T1 | T1 | C | Timing | full sample |  | main | ✓ |  |  |  | -1388.415*** | 150.204 | *** | Table 3, col (1) Timing, row GPT Only |
| T1 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -1356.364*** | 152.252 | *** | Table 3, col (2) Timing, row GPT Only |
| T1 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -1351.998*** | 138.056 | *** | Table 3, col (3) Timing, row GPT Only |
| T1 | T2 | C | Timing | full sample |  | main | ✓ |  |  |  | -1129.143*** | 135.181 | *** | Table 3, col (1) Timing, row GPT + Overview |
| T1 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -1105.622*** | 136.614 | *** | Table 3, col (2) Timing, row GPT + Overview |
| T1 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -1094.640*** | 129.681 | *** | Table 3, col (3) Timing, row GPT + Overview |
| T1 | T1 |  | Timing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) Timing, row GPT = GPT + Overview |
| T1 | T2 | T1 | Timing | full sample |  | main | ✓ |  |  |  | 0.137 |  | 0.137 | Table 3, col (1) Timing, row GPT = GPT + Overview |
| T1 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  | 0.155 |  | 0.155 | Table 3, col (2) Timing, row GPT = GPT + Overview |
| T1 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  | 0.124 |  | 0.124 | Table 3, col (3) Timing, row GPT = GPT + Overview |
| T1 | C2 |  | Quality | Top-half-skill performers | experimental task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C2 | Quality | Top-half-skill performers | experimental task | main | ✓ |  |  |  | 17% |  |  | text |
| T1 | C2 |  | Quality | Bottom-half-skill performers | experimental task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C2 | Quality | Bottom-half-skill performers | experimental task | main | ✓ |  |  |  | 43% |  |  | text |
| T2 | C |  | Correctness | full sample |  | reference | ✓ |  | 0.844 |  |  |  |  | Table 4, col (1) Correctness, row GPT Only |
| T2 | T1 | C | Correctness | full sample |  | main | ✓ |  |  |  | -0.139*** | 0.053 | *** | Table 4, col (1) Correctness, row GPT Only |
| T2 | T1 | C | Correctness | full sample |  | supporting |  |  |  |  | -0.145*** | 0.052 | *** | Table 4, col (2) Correctness, row GPT Only |
| T2 | T1 | C | Correctness | full sample |  | supporting |  |  |  |  | -0.145*** | 0.053 | *** | Table 4, col (3) Correctness, row GPT Only |
| T2 | T2 | C | Correctness | full sample |  | main | ✓ |  |  |  | -0.245*** | 0.054 | *** | Table 4, col (1) Correctness, row GPT + Overview |
| T2 | T2 | C | Correctness | full sample |  | supporting |  |  |  |  | -0.245*** | 0.054 | *** | Table 4, col (2) Correctness, row GPT + Overview |
| T2 | T2 | C | Correctness | full sample |  | supporting |  |  |  |  | -0.248*** | 0.054 | *** | Table 4, col (3) Correctness, row GPT + Overview |
| T2 | T1 |  | Correctness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Correctness, row GPT = GPT + Overview |
| T2 | T2 | T1 | Correctness | full sample |  | main | ✓ |  |  |  | 0.082 |  | 0.082 | Table 4, col (1) Correctness, row GPT = GPT + Overview |
| T2 | T2 | T1 | Correctness | full sample |  | supporting |  |  |  |  | 0.095 |  | 0.095 | Table 4, col (2) Correctness, row GPT = GPT + Overview |
| T2 | T2 | T1 | Correctness | full sample |  | supporting |  |  |  |  | 0.088 |  | 0.088 | Table 4, col (3) Correctness, row GPT = GPT + Overview |
| T2 | T3 | C | Correctness | full sample |  | main | ✓ |  |  |  | -19 percentage points |  |  | text |
| T2 | C |  | Timing | full sample |  | reference | ✓ |  | 2260 |  |  |  |  | Table 5, col (1) Timing, row GPT Only |
| T2 | T1 | C | Timing | full sample |  | main | ✓ |  |  |  | -407.329*** | 121.833 | *** | Table 5, col (1) Timing, row GPT Only |
| T2 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -279.837*** | 95.751 | *** | Table 5, col (2) Timing, row GPT Only |
| T2 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -287.775*** | 97.945 | *** | Table 5, col (3) Timing, row GPT Only |
| T2 | T2 | C | Timing | full sample |  | main | ✓ |  |  |  | -689.191*** | 115.266 | *** | Table 5, col (1) Timing, row GPT + Overview |
| T2 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -671.526*** | 94.987 | *** | Table 5, col (2) Timing, row GPT + Overview |
| T2 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -677.139*** | 96.131 | *** | Table 5, col (3) Timing, row GPT + Overview |
| T2 | T1 |  | Timing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Timing, row GPT = GPT + Overview |
| T2 | T2 | T1 | Timing | full sample |  | main | ✓ |  |  |  | 0.022 |  | 0.022 | Table 5, col (1) Timing, row GPT = GPT + Overview |
| T2 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  | 0.000 |  | 0.0 | Table 5, col (2) Timing, row GPT = GPT + Overview |
| T2 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  | 0.000 |  | 0.0 | Table 5, col (3) Timing, row GPT = GPT + Overview |
| T2 | C |  | Recommendation Quality | full sample |  | reference | ✓ |  | 5.856 |  |  |  |  | Table 6, col (1) Rec. Quality, row GPT Only |
| T2 | T1 | C | Recommendation Quality | full sample |  | main | ✓ |  |  |  | 1.046*** | 0.289 | *** | Table 6, col (1) Rec. Quality, row GPT Only |
| T2 | T1 | C | Recommendation Quality | full sample |  | supporting |  |  |  |  | 0.941*** | 0.265 | *** | Table 6, col (2) Rec. Quality, row GPT Only |
| T2 | T2 | C | Recommendation Quality | full sample |  | main | ✓ |  |  |  | 1.475*** | 0.242 | *** | Table 6, col (1) Rec. Quality, row GPT + Overview |
| T2 | T2 | C | Recommendation Quality | full sample |  | supporting |  |  |  |  | 1.331*** | 0.233 | *** | Table 6, col (2) Rec. Quality, row GPT + Overview |
| T2 | T1 |  | Recommendation Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Rec. Quality, row GPT = GPT + Overview |
| T2 | T2 | T1 | Recommendation Quality | full sample |  | main | ✓ |  |  |  | 0.098 |  | 0.098 | Table 6, col (1) Rec. Quality, row GPT = GPT + Overview |
| T2 | T2 | T1 | Recommendation Quality | full sample |  | supporting |  |  |  |  | 0.112 |  | 0.112 | Table 6, col (2) Rec. Quality, row GPT = GPT + Overview |
| T2 | C |  | Recommendation Quality | incorrect response |  | reference | ✓ |  | 5.325 |  |  |  |  | Table 6, col (3) Rec. Quality, row GPT Only |
| T2 | T1 | C | Recommendation Quality | incorrect response |  | main | ✓ |  |  |  | 1.570* | 0.807 | * | Table 6, col (3) Rec. Quality, row GPT Only |
| T2 | T2 | C | Recommendation Quality | incorrect response |  | main | ✓ |  |  |  | 1.343* | 0.725 | * | Table 6, col (3) Rec. Quality, row GPT + Overview |
| T2 | T1 |  | Recommendation Quality | incorrect response |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (3) Rec. Quality, row GPT = GPT + Overview |
| T2 | T2 | T1 | Recommendation Quality | incorrect response |  | main | ✓ |  |  |  | 0.664 |  | 0.664 | Table 6, col (3) Rec. Quality, row GPT = GPT + Overview |
| T2 | C |  | Recommendation Quality | correct response |  | reference | ✓ |  | 5.954 |  |  |  |  | Table 6, col (4) Rec. Quality, row GPT Only |
| T2 | T1 | C | Recommendation Quality | correct response |  | main | ✓ |  |  |  | 0.841*** | 0.285 | *** | Table 6, col (4) Rec. Quality, row GPT Only |
| T2 | T2 | C | Recommendation Quality | correct response |  | main | ✓ |  |  |  | 1.544*** | 0.253 | *** | Table 6, col (4) Rec. Quality, row GPT + Overview |
| T2 | T1 |  | Recommendation Quality | correct response |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) Rec. Quality, row GPT = GPT + Overview |
| T2 | T2 | T1 | Recommendation Quality | correct response |  | main | ✓ |  |  |  | 0.011 |  | 0.011 | Table 6, col (4) Rec. Quality, row GPT = GPT + Overview |

### Checks: 10 failing, 216 warnings

- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 10): "using quantitative data and interviews to analyze brand performance"
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.111 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = 0.109 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = 0.105 does not appear in its quote
- **fail** `tasks[1].results[4].effect:effect_value` number_not_in_quote: effect_value = -0.245 does not appear in its quote
- **fail** `tasks[1].results[4].effect:se` number_not_in_quote: se = 0.054 does not appear in its quote
- **fail** `tasks[1].results[5].effect:effect_value` number_not_in_quote: effect_value = -0.245 does not appear in its quote
- **fail** `tasks[1].results[5].effect:se` number_not_in_quote: se = 0.054 does not appear in its quote
- **fail** `tasks[1].results[6].effect:effect_value` number_not_in_quote: effect_value = -0.248 does not appear in its quote
- **fail** `tasks[0].arms[5].ai_use_required` not_in_options: 'not_applicable' is not a category of ai_use_required
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` n_not_in_quote: n_obs = 373 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[5].effect:n_obs` n_not_in_quote: n_obs = 373 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- **warn** `tasks[1].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 11 of 11
- estimands: 39 in both runs, 0 only here, 0 only in r2
- estimates: 63 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 82/88
- design cells over 0 runs and the primary: 109 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'thinking_creatively' by 2 of 3 readings; also None (1)
