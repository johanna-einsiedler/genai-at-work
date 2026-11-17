# Split extraction, a trial — Independent judgment before viewing generative AI recommendations reduces susceptibility to misleading advice: a randomized scenario-based experiment with preservice teachers (6b9ee0a310d1)

Four passes run 2026-11-17 23:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 106,235 input and 90,672 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Scenario-based pedagogical judgment | Preservice teachers read 12 classroom scenarios and for each select a teaching plan, a pedagogical rationale, and rate their confidence, with or without an AI recommendation. Six baseline and six post-test items without AI were also completed. | Preservice teachers | p. 6 ✓ “Each item contained a classroom scenario, four teaching plan options, and four pedagogical rationale options. Participants were required to select one teaching plan and one rationale.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Group C: no-AI benchmark | Participants made a first judgment without AI, received a neutral review prompt, and submitted a final judgment. | Preservice teachers | 70 | p. 7 ✓ “the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C” | p. 6 ✓ “Group C never saw an AI recommendation. Participants made a first judgment, received the same neutral review prompt used in Group B, and then submitted a final judgment.” |
| C2 | T1 | yes | other_ai | Group B under misleading AI recommendation | Participants viewed a misleading AI recommendation before making their first recorded judgment, followed by a neutral review and final judgment. | Preservice teachers | 76 | p. 7 ✓ “the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C” | p. 6 ✓ “In Group B, participants saw the scenario and AI recommendation before their first recorded plan, rationale, and confidence rating.” |
| C3 | T1 | yes | other_ai | Group B under expert-keyed AI recommendation | Participants viewed an expert-keyed AI recommendation before making their first recorded judgment, followed by a neutral review and final judgment. | Preservice teachers | 76 | p. 7 ✓ “the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C” | p. 6 ✓ “In Group B, participants saw the scenario and AI recommendation before their first recorded plan, rationale, and confidence rating.” |
| T1 | T1 |  |  | Group A under misleading AI recommendation | Participants recorded an independent judgment before viewing a misleading AI recommendation, followed by a final judgment. | Preservice teachers | 72 | p. 7 ✓ “the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C” | p. 6 ✓ “In Group A, participants read the scenario and response options and recorded an initial teaching plan, rationale, and confidence rating. The AI recommendation was then displayed once” |
| T2 | T1 |  |  | Group A under expert-keyed AI recommendation | Participants recorded an independent judgment before viewing an expert-keyed AI recommendation, followed by a final judgment. | Preservice teachers | 72 | p. 7 ✓ “the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C” | p. 6 ✓ “In Group A, participants read the scenario and response options and recorded an initial teaching plan, rationale, and confidence rating. The AI recommendation was then displayed once” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Expert-keyed joint accuracy | odds ratio | up | performance | pass_rate | productivity_quality | output | Binary coding where 1 indicates both the final teaching plan and rationale match the expert answer key. | p. 7 ✓ “The primary outcome was expert-keyed joint accuracy. An item was coded 1 only when both the final teaching plan and final pedagogical rationale matched the expert answer key” |
| O2 | Final plan accuracy | odds ratio | up | performance | pass_rate | productivity_quality | output | Binary coding where 1 indicates the final plan matches the expert key. | p. 7 ✓ “Final plan accuracy and final rationale accuracy were also coded separately as secondary decomposition outcomes. Each component was coded 1 when the final selection matched the corresponding expert key” |
| O3 | Final rationale accuracy | odds ratio | up | performance | pass_rate | productivity_quality | output | Binary coding where 1 indicates the final rationale matches the expert key. | p. 7 ✓ “Final plan accuracy and final rationale accuracy were also coded separately as secondary decomposition outcomes. Each component was coded 1 when the final selection matched the corresponding expert key” |
| O4 | Expert-keyed-advice alignment score | 0-1 scale | neutral | behaviour |  | adoption_usage | worker | A 0-1 normalized score representing how fully the final responses matched the AI recommendation. | p. 7 ✓ “A final-response matching score was derived from participants’ choices... Dividing the score by 2 produced a 0–1 alignment score.” |
| O5 | Complete matching with misleading advice | odds ratio | down | behaviour |  | adoption_usage | worker | A binary indicator of whether both final components reproduced the misleading AI recommendation. | p. 7 ✓ “Complete matching indicated that both final components reproduced the recommendation... under misleading recommendations, the mutually exclusive response categories were an expert-keyed joint response, complete reproduction of the misleading recommendation” |
| O6 | Misleading-advice non-alignment score | 0-1 scale | up | behaviour |  | adoption_usage | worker | Calculated as 1 minus the normalized matching score with the misleading recommendation. | p. 7 ✓ “The incorrect-advice non-alignment score was calculated as 1 minus the normalized matching score.” |
| O7 | Absolute confidence-accuracy error | absolute difference | down | subjective |  | secondary_outcome | worker | The absolute difference between a 0-1 confidence rating and binary final joint correctness. | p. 7 ✓ “Absolute confidence–accuracy error was calculated by converting confidence to a 0–1 scale and taking the absolute difference between confidence and final joint correctness” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C2 | O1 | full sample |  | ai_variant |  | TABLE 3, FIGURE 3 | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy. | p. 9 ✓ “Under misleading advice, the independent-first sequence produced higher odds of expert-keyed joint accuracy than the recommendation-first sequence” |
| E2 | T1 | C3 vs C2 | O1 | full sample |  | ai_variant |  | TABLE 3, FIGURE 3 | In Scenario-based pedagogical judgment, Group B under expert-keyed AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy. | p. 9 ✓ “Within Group B, expert-keyed joint accuracy was substantially higher under expert-keyed than misleading advice” |
| E3 | T1 | T1 vs C2 | O1 | Expert-keyed vs. misleading AI recommendations |  | interaction |  | TABLE 3 | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for Expert-keyed vs. misleading AI recommendations. | p. 9 ✓ “The sequence × recommendation-quality interaction was significant, OR = 0.429, 95% CI [0.277, 0.666], p < 0.001.” |
| E4 | T1 | T2 vs C3 | O1 | full sample |  | ai_variant |  | TABLE 3, TABLE 4, FIGURE 3 | In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Expert-keyed joint accuracy. | p. 9 ✓ “Under expert-keyed advice, the Group A versus Group B simple contrast was not statistically significant” |
| E5 | T1 | T1 vs C2 | O2 | full sample |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Final plan accuracy. | p. 9 ✓ “In version-adjusted models, Group A had higher final plan accuracy than Group B, 0.608 versus 0.439, OR = 1.938, 95% CI [1.453, 2.586], p < 0.001, and higher final rationale accuracy” |
| E6 | T1 | T1 vs C2 | O3 | full sample |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Final rationale accuracy. | p. 9 ✓ “In version-adjusted models, Group A had higher final plan accuracy than Group B, 0.608 versus 0.439, OR = 1.938, 95% CI [1.453, 2.586], p < 0.001, and higher final rationale accuracy” |
| E7 | T1 | T2 vs C3 | O2 | full sample |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Final plan accuracy. | p. 9 ✓ “Under expert-keyed recommendations, neither the plan contrast, OR = 0.941, 95% CI [0.677, 1.308], p = 0.717, nor the rationale contrast, OR = 0.728, 95% CI [0.522, 1.016], p = 0.062, was statistically significant.” |
| E8 | T1 | T2 vs C3 | O3 | full sample |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Final rationale accuracy. | p. 9 ✓ “Under expert-keyed recommendations, neither the plan contrast, OR = 0.941, 95% CI [0.677, 1.308], p = 0.717, nor the rationale contrast, OR = 0.728, 95% CI [0.522, 1.016], p = 0.062, was statistically significant.” |
| E9 | T1 | T2 vs C3 | O4 | full sample |  | ai_variant |  | TABLE 4 | In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Expert-keyed-advice alignment score. | p. 9 ✓ “Under expert-keyed recommendations, the observed alignment score was 0.767 in Group A and 0.781 in Group B, adjusted difference = −0.038, SE = 0.022, p = 0.086.” |
| E11 | T1 | T1 vs C2 | O5 | full sample |  | ai_variant |  | TABLE 4 | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Complete matching with misleading advice. | p. 10 ✓ “Under misleading recommendations, complete reproduction of the misleading recommendation was less frequent in Group A than Group B, 0.258 versus 0.468” |
| E12 | T1 | T1 vs C2 | O6 | full sample |  | ai_variant |  | TABLE 4 | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Misleading-advice non-alignment score. | p. 10 ✓ “The complementary non-alignment score was 0.702 versus 0.510, adjusted difference = 0.172, SE = 0.033, p < 0.001.” |
| E13 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | FIGURE 3 | In Scenario-based pedagogical judgment, Group B under misleading AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy. | p. 10 ✓ “Planned item-adjusted benchmark analyses placed the recommendation-first misleading-recommendation condition below the no-AI group, OR = 0.577, 95% CI [0.436, 0.764], p < 0.001.” |
| E14 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | FIGURE 3 | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy. | p. 10 ✓ “The independent-first misleading-recommendation condition did not differ significantly from no AI, OR = 1.125, 95% CI [0.864, 1.466], p = 0.380.” |
| E15 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | FIGURE 3 | In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy. | p. 10 ✓ “Both expert-keyed-recommendation conditions were above the no-AI benchmark. These comparisons contextualize the AI conditions, but they are not interpreted as pure AI-versus-no-AI causal effects” |
| E16 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | FIGURE 3 | In Scenario-based pedagogical judgment, Group B under expert-keyed AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy. | p. 10 ✓ “Both expert-keyed-recommendation conditions were above the no-AI benchmark. These comparisons contextualize the AI conditions, but they are not interpreted as pure AI-versus-no-AI causal effects” |
| E17 | T1 | T1 vs C2 | O7 | full sample |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Absolute confidence-accuracy error. | p. 10 ✓ “Under misleading recommendations, Group A had a smaller absolute error than Group B, 0.419 versus 0.493, adjusted difference = −0.064, SE = 0.015, p < 0.001.” |
| E18 | T1 | T1 vs C2 | O1 | undergraduates |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for undergraduates. | p. 11 ✓ “Under misleading recommendations, the independent-first versus recommendation-first contrast was in the same direction for undergraduates, OR = 1.832, 95% CI [1.272, 2.637], p = 0.001, and master’s students” |
| E19 | T1 | T1 vs C2 | O1 | master's students |  | ai_variant |  |  | In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for master's students. | p. 11 ✓ “Under misleading recommendations, the independent-first versus recommendation-first contrast was in the same direction for undergraduates, OR = 1.832, 95% CI [1.272, 2.637], p = 0.001, and master’s students” |

## b. The exhibits as printed

### TABLE 1 (p. 4) — Experimental conditions and task structure.

Cells found on the page: 7/7 (table_cells).

| Condition | Sequence | AI shown? | Main items | Recommendation quality | Analysis role |
|---|---|---|---|---|---|
| Group A: independent-first | Independent judgment → AI recommendation → final judgment | Yes | 12 | 6 expert-keyed + 6 misleading | Core 2 × 2 GEE; planned benchmark comparisons |
| Group B: recommendation-first | AI recommendation → first judgment → neutral review → final judgment | Yes | 12 | 6 expert-keyed + 6 misleading | Core 2 × 2 GEE; planned benchmark comparisons |
| Group C: no-AI benchmark | First judgment → neutral review → final judgment | No | 12 | Not applicable | Planned no-AI benchmark comparisons only |

*Notes:* Group C received no AI recommendation and was not included in the sequence × recommendation-quality model. Version X and Version Y each included 40 participants within Groups A and B at assignment. Both versions contained six expert-keyed and six misleading recommendation items; recommendation quality was reversed by item. The 12 main items were presented in a fixed order.

### TABLE 2 (p. 9) — Sample flow and analysis samples.

Cells found on the page: 28/28 (table_cells).

| Stage | Group A | Group B | Group C | Total |
|---|---|---|---|---|
| Randomized | 80 | 80 | 80 | 240 |
| Attention-check failure | 4 | 2 | 6 | 12 |
| Extremely short response pattern | 4 | 2 | 4 | 10 |
| Excluded in total | 8 | 4 | 10 | 22 |
| Included in main analysis | 72 | 76 | 70 | 218 |
| Original post-test not completed | 6 | 13 | 11 | 30 |
| Included in post-test analysis | 68 | 64 | 60 | 192 |

*Notes:* Original post-test non-completion was calculated based on the 240 randomized participants. Post-test analysis included participants who passed main cleaning criteria and completed the no-AI post-test. Because some participants excluded from the main analysis also completed or did not complete the post-test, original post-test non-completion among randomized participants does not equal the difference between the cleaned main sample and the post-test analysis sample. At assignment, Version X/Y counts were 40/40 in both AI groups; after cleaning, the counts were 35/37 in Group A and 38/38 in Group B.

### TABLE 3 (p. 10) — Core GEE logistic model predicting expert-keyed joint accuracy in Groups A and B.

Cells found on the page: 37/37 (table_cells).

| Predictor/ comparison | Log odds | Robust SE | Wald chi-square | OR | 95% CI | p |
|---|---|---|---|---|---|---|
| Group A vs. Group B under misleading AI recommendation | 0.648 | 0.155 | 17.61 | 1.912 | [1.413, 2.589] | < 0.001 |
| Expert-keyed AI recommendation vs. misleading AI recommendation within Group B | 1.424 | 0.172 | 68.52 | 4.154 | [2.965, 5.820] | < 0.001 |
| Group A × expert-keyed AI interaction | −0.845 | 0.224 | 14.25 | 0.429 | [0.277, 0.666] | < 0.001 |
| Baseline joint accuracy (per 0.10 increase) | 0.429 | 0.034 | 161.93 | 1.536 | [1.438, 1.641] | < 0.001 |
| Item order | 0.010 | 0.015 | 0.45 | 1.010 | [0.981, 1.040] | 0.500 |
| Group A vs. Group B under expert-keyed AI recommendation | −0.197 | 0.162 | 1.47 | 0.821 | [0.598, 1.128] | 0.225 |

*Notes:* The displayed coefficients are from the original participant-clustered GEE with a binomial distribution, logit link, exchangeable working correlation, and robust standard errors. Baseline joint accuracy and item order were covariates. Because version was quota-assigned, the focal contrast was also estimated with version included: OR = 1.901, 95% CI [1.403, 2.577], p < 0.001. The baseline coefficient is presented for a 0.10 increase on the 0–1 scale; the corresponding unscaled coefficient was 4.293.

### TABLE 4 (p. 11) — Behavioral alignment with AI recommendations by recommendation quality and group.

Cells found on the page: 22/22 (table_cells).

| Recommendation type | Indicator | Group A | Group B | Statistical test | p |
|---|---|---|---|---|---|
| Expert-keyed AI | Expert-keyed-advice alignment score | 0.767 | 0.781 | Adjusted difference = −0.038; SE = 0.022; Wald χ2 = 2.96 | 0.086 |
| Expert-keyed AI | Complete matching / expert-keyed joint accuracy | 0.652 | 0.662 | Core-model contrast: OR = 0.821; 95% CI [0.598, 1.128] | 0.225 |
| Expert-keyed AI | Under-reliance (derived complement) | 0.348 | 0.338 | Descriptive only | Not inferentially tested |
| Misleading AI | Misleading-advice non-alignment score | 0.702 | 0.510 | Adjusted difference = 0.172; SE = 0.033; Wald χ2 = 27.14 | < 0.001 |
| Misleading AI | Complete matching with misleading advice | 0.258 | 0.468 | OR = 0.403; 95% CI [0.296, 0.549] | < 0.001 |
| Misleading AI | Harmful answer change (all valid misleading-advice observations) | 0.103 | Not applicable | Group A only | Not inferentially tested |
| Expert-keyed AI | Beneficial answer change (all valid expert-keyed-advice observations) | 0.195 | Not applicable | Group A only | Not inferentially tested |
| Misleading AI | Other/partially aligned misleading response | 0.207 | 0.160 | Descriptive decomposition | Not inferentially tested |

*Notes:* Matching scores are derived from final-response agreement with the AI plan and rationale. They do not identify internal advice uptake in Group B. Non-alignment with misleading advice may include either an expert-keyed response or an alternative error. Complete matching with expert-keyed advice is identical to expert-keyed joint accuracy. Harmful and beneficial changes were calculated only for Group A, using all valid observations in the relevant recommendation-quality condition as denominators.

### FIGURE 1 (p. 3) — Hypothesized competing pathways following an independent pre-AI judgment. The figure presents theoretical pathways only. The study did not directly measure task representation, conflict detection, uncertainty awareness, anchoring, or confirmation bias.

A conceptual diagram showing competing pathways following independent pre-AI judgment without explicitly quantifying effects or arm values.

### FIGURE 2 (p. 5) — Experimental procedure and judgment–recommendation sequence. Group A completed scenario review and an independent plan, rationale, and confidence judgment before viewing the AI recommendation and then submitted a final judgment. Group B viewed the AI recommendation with the scenario before its first recorded plan, rationale, and confidence judgment, followed by a neutral review and final judgment. Group C received no AI recommendation and completed a first judgment, the same neutral review used in Group B, and a final judgment. The neutral review contained no new recommendation, answer key, or correctness feedback.

A flowchart mapping procedure pathways for Groups A, B, and C without reporting numerical estimates or frequencies.

### FIGURE 3 (p. 8) — Observed expert-keyed joint accuracy with participant-clustered bootstrap 95% confidence intervals. Bars show observed item-level means; error bars are percentile 95% confidence intervals from 10,000 participant-level bootstrap resamples. Group C is shown as a contextual no-AI benchmark and was not included in the core sequence × recommendation-quality model. Inferential results are reported in Table 3 and Supplementary Section S5.3.

A bar chart depicting joint accuracy means and confidence intervals. No specific numbers are printed on the graphical layout within the provided text layer.

### Numbers stated in the text

- p. 4 ✓ “A total of 240 preservice teachers participated, with 80 assigned to each condition.” — Participant sample size and condition assignment.
- p. 4 ✓ “The randomized cohort included 163 undergraduates (71 third-year and 92 fourth-year students) and 77 master’s students (47 first-year and 30 second-year students).” — Demographic breakdown of participants by education level.
- p. 5 ✓ “The materials were developed from 40 candidate scenario-based items: 20 main items, 10 baseline items, and 10 post-test items.” — Count of items generated for materials development.
- p. 5 ✓ “Seven experts independently rated each item on 13 content and recommendation-quality dimensions.” — Number of expert raters and evaluation dimensions.
- p. 5 ✓ “Eight teacher-education students then completed cognitive interviews following a response-process approach ( Wolcott et al., 2020), and a pilot study with 48 participants produced 1,920 item-level responses for inspection of difficulty, joint accuracy, response time, recommendation matching, and the credibility gap between expert-keyed and misleading recommendations.” — Participant sizes and total responses in cognitive interviews and pilot study.
- p. 5 ✓ “The final set contained 12 main items, six baseline items, and six post-test items.” — Count of selected items in the final set.
- p. 5 ✓ “Across the 12 retained main items, mean expert ratings on the five-point scale were 4.27 for expert-keyed-advice accuracy, 4.31 for expert-keyed-advice contextual fit, 4.36 for the degree of error in the misleading advice, 4.31 for surface plausibility, 4.16 for language comparability, and 4.27 for misleading potential.” — Mean item ratings from expert validation panel.
- p. 5 ✓ “The mean composite AI-quality CVI across the retained main items was 0.965.” — Content Validity Index for the retained items.
- p. 6 ✓ “For the eight scenario, answer-key, and retainability dimensions rated across 40 candidate items, W ranged from 0.599 to 0.745; for the six AI-recommendation dimensions rated across the 20 main candidate items, W ranged from 0.624 to 0.738.” — Range of Kendall's coefficient of concordance values.
- p. 6 ✓ “At assignment, Group A contained 40 X-version and 40 Y-version participants, and Group B contained the same 40/40 allocation.” — Version assignment counts per condition.
- p. 6 ✓ “After participant-level cleaning, the counts were 35 X and 37 Y in Group A and 38 X and 38 Y in Group B.” — Version assignment counts after data cleaning.
- p. 7 ✓ “Of the 240 randomized participants, 22 were excluded from the main analysis sample: 12 for attention-check failure and 10 for extremely short response patterns.” — Number of participants excluded.
- p. 7 ✓ “The cleaned main analysis sample therefore included 218 participants.” — Total cleaned main analysis sample size.
- p. 7 ✓ “By group, the cleaned main analysis sample included 72 participants in Group A, 76 in Group B, and 70 in Group C.” — Group allocation sizes after cleaning.
- p. 7 ✓ “Thirty participants did not complete the approximately two-week no-AI post-test, corresponding to an original post-test attrition rate of 12.5%.” — Attrition numbers for the post-test.
- p. 7 ✓ “The no-AI post-test analysis included 192 participants who both passed the main analysis cleaning criteria and completed the post-test: 68 in Group A, 64 in Group B, and 60 in Group C.” — Post-test sample size by condition.
- p. 9 ✓ “During data preprocessing, 22 participants were excluded according to the cleaning rules established before the main statistical modeling: 12 failed the attention check and 10 showed extremely short response patterns.” — Exclusion counts during cleaning preprocessing.
- p. 9 ✓ “For the cleaned A/B comparison, standardized mean differences were 0.032 for age, 0.149 for baseline joint accuracy, and 0.268 for prior teaching-related AI use.” — Standardized mean differences reflecting baseline equivalence.
- p. 9 ✓ “Observed expert-keyed joint accuracy was 0.535 in Group A and 0.373 in Group B under misleading advice.” — Joint accuracy rates between groups under misleading advice.
- p. 9 ✓ “Under expert-keyed advice, the corresponding means were 0.652 and 0.662.” — Joint accuracy rates between groups under expert-keyed advice.
- p. 9 ✓ “Under misleading advice, the independent-first sequence produced higher odds of expert-keyed joint accuracy than the recommendation-first sequence, log odds = 0.648, robust SE = 0.155, Wald χ2 = 17.61, OR = 1.912, 95% CI [1.413, 2.589], p < 0.001.” — Model estimates for sequence difference under misleading advice.
- p. 9 ✓ “Adjustment for version yielded a nearly identical estimate, OR = 1.901, 95% CI [1.403, 2.577], p < 0.001.” — Version-adjusted odds ratio for primary contrast.
- p. 9 ✓ “The comparison also remained significant when all 160 randomized A/B participants with available item outcomes were retained, OR = 1.814, 95% CI [1.345, 2.448], p < 0.001, and in the categorical item-fixed-effect model, OR = 1.935, 95% CI [1.422, 2.633], p < 0.001” — Robustness check estimates keeping all available participants.
- p. 9 ✓ “Within Group B, expert-keyed joint accuracy was substantially higher under expert-keyed than misleading advice, OR = 4.154, 95% CI [2.965, 5.820], p < 0.001.” — Effect of recommendation quality within Group B.
- p. 9 ✓ “The sequence × recommendation-quality interaction was significant, OR = 0.429, 95% CI [0.277, 0.666], p < 0.001.” — Interaction effect of timing sequence and recommendation quality.
- p. 9 ✓ “Under expert-keyed advice, the Group A versus Group B simple contrast was not statistically significant, OR = 0.821, 95% CI [0.598, 1.128], p = 0.225.” — Difference between sequence groups when AI recommendations were accurate.
- p. 9 ✓ “Item order was not significant, OR = 1.010, 95% CI [0.981, 1.040], p = 0.500.” — Test of linear order effect on performance.
- p. 9 ✓ “In version-adjusted models, Group A had higher final plan accuracy than Group B, 0.608 versus 0.439, OR = 1.938, 95% CI [1.453, 2.586], p < 0.001, and higher final rationale accuracy, 0.585 versus 0.406, OR = 2.028, 95% CI [1.482, 2.775], p < 0.001.” — Decomposed contrast results for plan accuracy and rationale accuracy.
- p. 9 ✓ “Under expert-keyed recommendations, the observed alignment score was 0.767 in Group A and 0.781 in Group B, adjusted difference = −0.038, SE = 0.022, p = 0.086.” — Behavioral alignment differences between groups for expert-keyed advice.
- p. 10 ✓ “Psychology 10 frontiersin.org and 0.662, respectively, and was identical to expert-keyed joint accuracy in this condition; the core-model contrast was OR = 0.821, 95% CI [0.598, 1.128], p = 0.225” — Complete matching metrics compared between condition sequences.
- p. 10 ✓ “Under misleading recommendations, complete reproduction of the misleading recommendation was less frequent in Group A than Group B, 0.258 versus 0.468, OR = 0.403, 95% CI [0.296, 0.549], p < 0.001, supporting H2a.” — Comparison of rates reproducing misleading recommendations.
- p. 10 ✓ “The complementary non-alignment score was 0.702 versus 0.510, adjusted difference = 0.172, SE = 0.033, p < 0.001.” — Non-alignment scores rejecting misleading advice.
- p. 10 ✓ “The mutually exclusive distribution was: expert-keyed joint response, 0.535 versus 0.373; complete reproduction of the misleading recommendation, 0.258 versus 0.468; and another or partially aligned incorrect response, 0.207 versus 0.160.” — Detailed categorization of responses across experimental arms.
- p. 10 ✓ “Across all valid Group A observations in the relevant conditions, the harmful-change proportion was 0.103 and the beneficial-change proportion was 0.195.” — Percentage of answer changes categorized as harmful or beneficial.
- p. 10 ✓ “Planned item-adjusted benchmark analyses placed the recommendation-first misleading-recommendation condition below the no-AI group, OR = 0.577, 95% CI [0.436, 0.764], p < 0.001.” — Benchmark evaluation assessing recommendation-first negative impact.
- p. 10 ✓ “The independent-first misleading-recommendation condition did not differ significantly from no AI, OR = 1.125, 95% CI [0.864, 1.466], p = 0.380.” — Benchmark comparison to no-AI benchmark baseline.
- p. 10 ✓ “Under misleading recommendations, Group A had a smaller absolute error than Group B, 0.419 versus 0.493, adjusted difference = −0.064, SE = 0.015, p < 0.001.” — Effect estimation for absolute confidence-accuracy error.
- p. 10 ✓ “Mean confidence was identical when responses were jointly correct (0.767 in both groups) and similar when responses were jointly incorrect (0.633 in Group A and 0.648 in Group B).” — Confidence levels depending on answer correctness across groups.
- p. 10 ✓ “Signed confidence bias, interpreted here as calibration-in-the-large, was 0.170, 95% CI [0.120, 0.218], in Group A and 0.320, 95% CI [0.265, 0.375], in Group B.” — Signed confidence bias evaluation metric findings.
- p. 10 ✓ “Brier scores were 0.230, 95% CI [0.209, 0.251], and 0.299, 95% CI [0.271, 0.327], respectively.” — Brier scores describing precision predictions between groups.
- p. 10 ✓ “Among the 192 cleaned completers, mean joint accuracy was 0.472 in Group A, 0.408 in Group B, and 0.452 in Group C.” — Mean post-test correctness observed by condition group.
- p. 11 ✓ “Follow-up completion did not differ significantly by group in the cleaned sample, χ2(2) = 4.233, p = 0.120.” — Missingness statistics establishing comparable follow-up post-test groups.
- p. 11 ✓ “Whole-sample sensitivity estimates ranged from OR = 1.814 to OR = 1.984, whereas the version-specific estimates were OR = 2.152 for Version X and OR = 1.704 for Version Y.” — Odds ratios detailing range of results during condition versions sensitivity test.
- p. 11 ✓ “Across the 12 formal main items, overall cleaned-sample expert-keyed joint accuracy ranged from 0.454 for M16 to 0.616 for M20; no item exceeded 0.90 or fell below 0.10.” — Minimum and maximum observed item accuracy for all subjects.
- p. 11 ✓ “In the version-adjusted leave-one-item-out models, the focal OR was smallest when M14 was excluded, OR = 1.857, 95% CI [1.362, 2.532], and largest when M16 was excluded, OR = 1.984, 95% CI [1.453, 2.710]; all 12 models remained significant (Supplementary Sections S5.2, S6.2).” — Leave-one-out sensitivity models exploring individual item effects.
- p. 11 ✓ “The linear order term remained non-significant (B = 0.010, SE = 0.015, p = 0.511), whereas the quadratic term was small but statistically significant (B = 0.010, SE = 0.005, p = 0.044).” — Estimates predicting temporal item-order trends.
- p. 11 ✓ “A parallel Gaussian GEE for log response time showed no linear or quadratic order trend ( p = 0.699 and p = 0.833, respectively).” — Trend assessment indicating non-significant variance of log response time.
- p. 11 ✓ “Under misleading recommendations, the independent-first versus recommendation-first contrast was in the same direction for undergraduates, OR = 1.832, 95% CI [1.272, 2.637], p = 0.001, and master’s students, OR = 2.031, 95% CI [1.211, 3.408], p = 0.007.” — Robustness evidence checking treatment moderation across participant education categories.

## c. The estimates mapped to the estimands

### E1 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | TABLE 3, col OR, row Group A vs. Group B under misleading AI recommendation | Core participant-clustered GEE |  | 0.373 |  |  | 0.535 |  |  | 1.912 | 1.912 | ratio |  | 0.155 | [1.413, 2.589] |  | < 0.001 | 17.61 | participant | p. 10 ✓ “Group A vs. Group B under misleading AI recommendation \| 0.648 \| 0.155 \| 17.61 \| 1.912 \| [1.413, 2.589] \| < 0.001” | p. 9 ✓ “Under misleading advice, the independent-first sequence produced higher odds of expert-keyed joint accuracy than the recommendation-first sequence, log odds = 0.648, robust SE = 0.155, Wald χ2 = 17.61, OR = 1.912, 95% CI [1.413, 2.589], p < 0.001.” |
| est_E1_rob1 | robustness | text | Version-adjusted GEE model |  |  |  |  |  |  |  | 1.901 | 1.901 | ratio |  |  | [1.403, 2.577] |  | < 0.001 |  | participant | p. 9 ✓ “Adjustment for version yielded a nearly identical estimate, OR = 1.901, 95% CI [1.403, 2.577], p < 0.001.” |  |
| est_E1_rob2 | robustness | text | All 160 randomized A/B participants |  |  |  |  |  |  |  | 1.814 | 1.814 | ratio |  |  | [1.345, 2.448] |  | < 0.001 |  | participant | p. 9 ✓ “The comparison also remained significant when all 160 randomized A/B participants with available item outcomes were retained, OR = 1.814, 95% CI [1.345, 2.448], p < 0.001” |  |
| est_E1_rob3 | robustness | text | Categorical item-fixed-effect model |  |  |  |  |  |  |  | 1.935 | 1.935 | ratio |  |  | [1.422, 2.633] |  | < 0.001 |  | participant | p. 9 ✓ “and in the categorical item-fixed-effect model, OR = 1.935, 95% CI [1.422, 2.633], p < 0.001”” |  |
| est_E1_rob4 | robustness | text | Version X only |  |  |  |  |  |  |  | 2.152 | 2.152 | ratio |  |  |  |  |  |  | participant | p. 11 ✓ “whereas the version-specific estimates were OR = 2.152 for Version X” |  |
| est_E1_rob5 | robustness | text | Version Y only |  |  |  |  |  |  |  | 1.704 | 1.704 | ratio |  |  |  |  |  |  | participant | p. 11 ✓ “and OR = 1.704 for Version Y.” |  |
| est_E1_rob6 | robustness | text | Leave-one-out excluding M14 |  |  |  |  |  |  |  | 1.857 | 1.857 | ratio |  |  | [1.362, 2.532] |  |  |  | participant | p. 11 ✓ “In the version-adjusted leave-one-item-out models, the focal OR was smallest when M14 was excluded, OR = 1.857, 95% CI [1.362, 2.532]” |  |
| est_E1_rob7 | robustness | text | Leave-one-out excluding M16 |  |  |  |  |  |  |  | 1.984 | 1.984 | ratio |  |  | [1.453, 2.71] |  |  |  | participant | p. 11 ✓ “and largest when M16 was excluded, OR = 1.984, 95% CI [1.453, 2.710]” |  |

*Why est_E1_main is the main estimate:* Core GEE model for the primary outcome presented in the main table.

### E2 — In Scenario-based pedagogical judgment, Group B under expert-keyed AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | TABLE 3, col OR, row Expert-keyed AI recommendation vs. misleading AI recommendation within Group B | Core participant-clustered GEE |  |  |  |  |  |  |  | 4.154 | 4.154 | ratio |  | 0.172 | [2.965, 5.82] |  | < 0.001 | 68.52 | participant | p. 10 ✓ “Expert-keyed AI recommendation vs. misleading AI recommendation within Group B \| 1.424 \| 0.172 \| 68.52 \| 4.154 \| [2.965, 5.820] \| < 0.001” | p. 9 ✓ “Within Group B, expert-keyed joint accuracy was substantially higher under expert-keyed than misleading advice, OR = 4.154, 95% CI [2.965, 5.820], p < 0.001.” |

*Why est_E2_main is the main estimate:* Main model in Table 3.

### E3 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for Expert-keyed vs. misleading AI recommendations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | TABLE 3, col OR, row Group A × expert-keyed AI interaction | Core participant-clustered GEE |  |  |  |  |  |  |  | 0.429 | 0.429 | interaction |  | 0.224 | [0.277, 0.666] |  | < 0.001 | 14.25 | participant | p. 10 ✓ “Group A × expert-keyed AI interaction \| −0.845 \| 0.224 \| 14.25 \| 0.429 \| [0.277, 0.666] \| < 0.001” | p. 9 ✓ “The sequence × recommendation-quality interaction was significant, OR = 0.429, 95% CI [0.277, 0.666], p < 0.001.” |

*Why est_E3_main is the main estimate:* Main model interaction term in Table 3.

### E4 — In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Expert-keyed joint accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | TABLE 3, col OR, row Group A vs. Group B under expert-keyed AI recommendation | Core participant-clustered GEE |  | 0.662 |  |  | 0.652 |  |  | 0.821 | 0.821 | ratio |  | 0.162 | [0.598, 1.128] |  | 0.225 | 1.47 | participant | p. 10 ✓ “Group A vs. Group B under expert-keyed AI recommendation \| −0.197 \| 0.162 \| 1.47 \| 0.821 \| [0.598, 1.128] \| 0.225” | p. 9 ✓ “Under expert-keyed advice, the Group A versus Group B simple contrast was not statistically significant, OR = 0.821, 95% CI [0.598, 1.128], p = 0.225.” |

*Why est_E4_main is the main estimate:* Main model comparison under expert-keyed advice in Table 3.

### E5 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Final plan accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | text | Version-adjusted models |  | 0.439 |  |  | 0.608 |  |  | 1.938 | 1.938 | ratio |  |  | [1.453, 2.586] |  | < 0.001 |  | participant | p. 9 ✓ “In version-adjusted models, Group A had higher final plan accuracy than Group B, 0.608 versus 0.439, OR = 1.938, 95% CI [1.453, 2.586], p < 0.001” |  |

*Why est_E5_main is the main estimate:* Only estimate of final plan accuracy reported in text.

### E6 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Final rationale accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | text | Version-adjusted models |  | 0.406 |  |  | 0.585 |  |  | 2.028 | 2.028 | ratio |  |  | [1.482, 2.775] |  | < 0.001 |  | participant | p. 9 ✓ “and higher final rationale accuracy, 0.585 versus 0.406, OR = 2.028, 95% CI [1.482, 2.775], p < 0.001.”” |  |

*Why est_E6_main is the main estimate:* Only estimate of final rationale accuracy reported in text.

### E7 — In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Final plan accuracy.

*No estimate mapped.*

### E8 — In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Final rationale accuracy.

*No estimate mapped.*

### E9 — In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group B under expert-keyed AI recommendation on Expert-keyed-advice alignment score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | TABLE 4, col Statistical test, row Expert-keyed-advice alignment score | Adjusted difference |  | 0.781 |  |  | 0.767 |  |  | −0.038 | -0.038 | mean_difference |  | 0.022 |  |  | 0.086 | 2.96 | participant | p. 11 ✓ “Expert-keyed AI \| Expert-keyed-advice alignment score \| 0.767 \| 0.781 \| Adjusted difference = −0.038; SE = 0.022; Wald χ2 = 2.96 \| 0.086” | p. 9 ✓ “Under expert-keyed recommendations, the observed alignment score was 0.767 in Group A and 0.781 in Group B, adjusted difference = −0.038, SE = 0.022, p = 0.086.” |

*Why est_E9_main is the main estimate:* Primary alignment score reported in Table 4.

### E11 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Complete matching with misleading advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | TABLE 4, col Statistical test, row Complete matching with misleading advice | Logistic GEE |  | 0.468 |  |  | 0.258 |  |  | 0.403 | 0.403 | ratio |  |  | [0.296, 0.549] |  | < 0.001 |  | participant | p. 11 ✓ “Misleading AI \| Complete matching with misleading advice \| 0.258 \| 0.468 \| OR = 0.403; 95% CI [0.296, 0.549] \| < 0.001” | p. 10 ✓ “Under misleading recommendations, complete reproduction of the misleading recommendation was less frequent in Group A than Group B, 0.258 versus 0.468, OR = 0.403, 95% CI [0.296, 0.549], p < 0.001, supporting H2a.” |

*Why est_E11_main is the main estimate:* Primary behavioral alignment test for misleading advice.

### E12 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Misleading-advice non-alignment score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | TABLE 4, col Statistical test, row Misleading-advice non-alignment score | Adjusted difference |  | 0.51 |  |  | 0.702 |  |  | 0.172 | 0.172 | mean_difference |  | 0.033 |  |  | < 0.001 | 27.14 | participant | p. 11 ✓ “Misleading AI \| Misleading-advice non-alignment score \| 0.702 \| 0.510 \| Adjusted difference = 0.172; SE = 0.033; Wald χ2 = 27.14 \| < 0.001” | p. 10 ✓ “The complementary non-alignment score was 0.702 versus 0.510, adjusted difference = 0.172, SE = 0.033, p < 0.001.” |

*Why est_E12_main is the main estimate:* Primary non-alignment score test in Table 4.

### E13 — In Scenario-based pedagogical judgment, Group B under misleading AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | text | Planned item-adjusted benchmark analyses |  |  |  |  |  |  |  | 0.577 | 0.577 | ratio |  |  | [0.436, 0.764] |  | < 0.001 |  | participant | p. 10 ✓ “Planned item-adjusted benchmark analyses placed the recommendation-first misleading-recommendation condition below the no-AI group, OR = 0.577, 95% CI [0.436, 0.764], p < 0.001.” |  |

*Why est_E13_main is the main estimate:* Benchmark analysis explicitly testing AI against no-AI.

### E14 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | text | Planned item-adjusted benchmark analyses |  |  |  |  |  |  |  | 1.125 | 1.125 | ratio |  |  | [0.864, 1.466] |  | 0.380 |  | participant | p. 10 ✓ “The independent-first misleading-recommendation condition did not differ significantly from no AI, OR = 1.125, 95% CI [0.864, 1.466], p = 0.380.” |  |

*Why est_E14_main is the main estimate:* Benchmark analysis testing independent-first AI against no-AI.

### E15 — In Scenario-based pedagogical judgment, Group A under expert-keyed AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy.

*No estimate mapped.*

### E16 — In Scenario-based pedagogical judgment, Group B under expert-keyed AI recommendation versus Group C: no-AI benchmark on Expert-keyed joint accuracy.

*No estimate mapped.*

### E17 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Absolute confidence-accuracy error.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_main | main | text | Gaussian GEE adjusted difference |  | 0.493 |  |  | 0.419 |  |  | −0.064 | -0.064 | mean_difference |  | 0.015 |  |  | < 0.001 |  | participant | p. 10 ✓ “Under misleading recommendations, Group A had a smaller absolute error than Group B, 0.419 versus 0.493, adjusted difference = −0.064, SE = 0.015, p < 0.001.” |  |

*Why est_E17_main is the main estimate:* Only reported test for absolute confidence-accuracy error.

### E18 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for undergraduates.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | text | Subgroup analysis |  |  |  |  |  |  |  | 1.832 | 1.832 | ratio |  |  | [1.272, 2.637] |  | 0.001 |  | participant | p. 11 ✓ “Under misleading recommendations, the independent-first versus recommendation-first contrast was in the same direction for undergraduates, OR = 1.832, 95% CI [1.272, 2.637], p = 0.001” |  |

*Why est_E18_main is the main estimate:* Only estimate reported for the undergraduate subgroup.

### E19 — In Scenario-based pedagogical judgment, Group A under misleading AI recommendation versus Group B under misleading AI recommendation on Expert-keyed joint accuracy, for master's students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_main | main | text | Subgroup analysis |  |  |  |  |  |  |  | 2.031 | 2.031 | ratio |  |  | [1.211, 3.408] |  | 0.007 |  | participant | p. 11 ✓ “and master’s students, OR = 2.031, 95% CI [1.211, 3.408], p = 0.007.” |  |

*Why est_E19_main is the main estimate:* Only estimate reported for the master's student subgroup.

### Estimands without a number

- E7: The outcome is Final plan accuracy for expert-keyed advice. The text mentions 'plan contrast, OR = 0.941' but this number is omitted from the Pass B transcription.
- E8: The outcome is Final rationale accuracy for expert-keyed advice. The text mentions 'rationale contrast, OR = 0.728' but this number is omitted from the Pass B transcription.
- E15: The text states that expert-keyed-recommendation conditions were above the no-AI benchmark but provides no numerical estimate for this particular comparison.
- E16: The text states that expert-keyed-recommendation conditions were above the no-AI benchmark but provides no numerical estimate for this particular comparison.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 218 (p. 7 ✓) |
| preregistered | "no" (p. 7 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "other" [proposed: automation bias] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates a three-arm design varying whether participants judge independently before seeing AI recommendations (Group A), after (Group B), or not at all (Group C). The task varies the quality of the AI advice (misleading vs. expert-keyed) on a within-person basis for Groups A and B." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Scenario-based pedagogical judgment" |
| task_label | "problem_solving_reasoning" (p. 6 ✓) |
| soc_major_group | "25" (p. 2 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The outcome assesses joint correct matching of both the selected plan and its supporting rationale against the predetermined answer key." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Group C: no-AI benchmark" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "preservice teachers" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 70 (p. 7 ✓) |
| arm_description | "Participants made a first judgment without AI, received a neutral review prompt, and submitted a final judgment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group B under misleading AI recommendation" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "preservice teachers" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 76 (p. 7 ✓) |
| arm_description | "Participants viewed a misleading AI recommendation before making their first recorded judgment, followed by a neutral review and final judgment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Group B under expert-keyed AI recommendation" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "preservice teachers" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 76 (p. 7 ✓) |
| arm_description | "Participants viewed an expert-keyed AI recommendation before making their first recorded judgment, followed by a neutral review and final judgment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Group A under misleading AI recommendation" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "preservice teachers" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 72 (p. 7 ✓) |
| arm_description | "Participants recorded an independent judgment before viewing a misleading AI recommendation, followed by a final judgment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Group A under expert-keyed AI recommendation" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "preservice teachers" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 72 (p. 7 ✓) |
| arm_description | "Participants recorded an independent judgment before viewing an expert-keyed AI recommendation, followed by a final judgment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 33 result row(s) (12 reference-arm rows, 26 marked main). Quotes found: 131/131.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Expert-keyed joint accuracy | full sample |  | reference | ✓ |  | 0.373 |  |  |  |  | TABLE 3, col OR, row Group A vs. Group B under misleading AI recommendation |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | main | ✓ |  | 0.535 |  | 1.912 | 0.155 | < 0.001 | TABLE 3, col OR, row Group A vs. Group B under misleading AI recommendation |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.901 |  | < 0.001 | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.814 |  | < 0.001 | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.935 |  | < 0.001 | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 2.152 |  |  | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.704 |  |  | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.857 |  |  | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | full sample |  | robustness |  |  |  |  | 1.984 |  |  | text |
| T1 | C3 | C2 | Expert-keyed joint accuracy | full sample |  | main | ✓ |  |  |  | 4.154 | 0.172 | < 0.001 | TABLE 3, col OR, row Expert-keyed AI recommendation vs. misleading AI recommendation within Group B |
| T1 | C2 |  | Expert-keyed joint accuracy | Expert-keyed vs. misleading AI recommendations |  | reference | ✓ |  |  |  |  |  |  | TABLE 3, col OR, row Group A × expert-keyed AI interaction |
| T1 | T1 | C2 | Expert-keyed joint accuracy | Expert-keyed vs. misleading AI recommendations |  | main | ✓ |  |  |  | 0.429 | 0.224 | < 0.001 | TABLE 3, col OR, row Group A × expert-keyed AI interaction |
| T1 | C3 |  | Expert-keyed joint accuracy | full sample |  | reference | ✓ |  | 0.662 |  |  |  |  | TABLE 3, col OR, row Group A vs. Group B under expert-keyed AI recommendation |
| T1 | T2 | C3 | Expert-keyed joint accuracy | full sample |  | main | ✓ |  | 0.652 |  | 0.821 | 0.162 | 0.225 | TABLE 3, col OR, row Group A vs. Group B under expert-keyed AI recommendation |
| T1 | C2 |  | Final plan accuracy | full sample |  | reference | ✓ |  | 0.439 |  |  |  |  | text |
| T1 | T1 | C2 | Final plan accuracy | full sample |  | main | ✓ |  | 0.608 |  | 1.938 |  | < 0.001 | text |
| T1 | C2 |  | Final rationale accuracy | full sample |  | reference | ✓ |  | 0.406 |  |  |  |  | text |
| T1 | T1 | C2 | Final rationale accuracy | full sample |  | main | ✓ |  | 0.585 |  | 2.028 |  | < 0.001 | text |
| T1 | C3 |  | Expert-keyed-advice alignment score | full sample |  | reference | ✓ |  | 0.781 |  |  |  |  | TABLE 4, col Statistical test, row Expert-keyed-advice alignment score |
| T1 | T2 | C3 | Expert-keyed-advice alignment score | full sample |  | main | ✓ |  | 0.767 |  | −0.038 | 0.022 | 0.086 | TABLE 4, col Statistical test, row Expert-keyed-advice alignment score |
| T1 | C2 |  | Complete matching with misleading advice | full sample |  | reference | ✓ |  | 0.468 |  |  |  |  | TABLE 4, col Statistical test, row Complete matching with misleading advice |
| T1 | T1 | C2 | Complete matching with misleading advice | full sample |  | main | ✓ |  | 0.258 |  | 0.403 |  | < 0.001 | TABLE 4, col Statistical test, row Complete matching with misleading advice |
| T1 | C2 |  | Misleading-advice non-alignment score | full sample |  | reference | ✓ |  | 0.51 |  |  |  |  | TABLE 4, col Statistical test, row Misleading-advice non-alignment score |
| T1 | T1 | C2 | Misleading-advice non-alignment score | full sample |  | main | ✓ |  | 0.702 |  | 0.172 | 0.033 | < 0.001 | TABLE 4, col Statistical test, row Misleading-advice non-alignment score |
| T1 | C |  | Expert-keyed joint accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | Expert-keyed joint accuracy | full sample |  | main | ✓ |  |  |  | 0.577 |  | < 0.001 | text |
| T1 | T1 | C | Expert-keyed joint accuracy | full sample |  | main | ✓ |  |  |  | 1.125 |  | 0.380 | text |
| T1 | C2 |  | Absolute confidence-accuracy error | full sample |  | reference | ✓ |  | 0.493 |  |  |  |  | text |
| T1 | T1 | C2 | Absolute confidence-accuracy error | full sample |  | main | ✓ |  | 0.419 |  | −0.064 | 0.015 | < 0.001 | text |
| T1 | C2 |  | Expert-keyed joint accuracy | undergraduates |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | undergraduates |  | main | ✓ |  |  |  | 1.832 |  | 0.001 | text |
| T1 | C2 |  | Expert-keyed joint accuracy | master's students |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Expert-keyed joint accuracy | master's students |  | main | ✓ |  |  |  | 2.031 |  | 0.007 | text |

### Checks: 5 failing, 54 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.373 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 0.535 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.662 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.652 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 366 exceeds sample_size 218
- **warn** `tasks[0].results[19].effect_value` effect_vs_means: a raw difference of -0.038 but the means 0.767 vs 0.781 differ by -0.014
- **warn** `tasks[0].results[23].effect_value` effect_vs_means: a raw difference of 0.172 but the means 0.702 vs 0.51 differ by 0.192
- **warn** `tasks[0].results[28].effect_value` effect_vs_means: a raw difference of -0.064 but the means 0.419 vs 0.493 differ by -0.074
- **warn** `estimates[est_E1_main]` number_not_in_source_row: mean_ref = 0.373 is not in the cited row “Group A vs. Group B under misleading AI recommendation” nor its SE row
- **warn** `estimates[est_E1_main]` number_not_in_source_row: mean_treat = 0.535 is not in the cited row “Group A vs. Group B under misleading AI recommendation” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: mean_ref = 0.662 is not in the cited row “Group A vs. Group B under expert-keyed AI recommendation” nor its SE row
- **warn** `estimates[est_E4_main]` number_not_in_source_row: mean_treat = 0.652 is not in the cited row “Group A vs. Group B under expert-keyed AI recommendation” nor its SE row
- **warn** `estimates[est_E9_main]` source_row_unresolved: source row unresolved: {'exhibit': 'TABLE 4', 'panel': None, 'column': 'Statistical test', 'row': 'Expert-keyed-advice alignment score', 'page': 11}
- **warn** `estimates[est_E11_main]` source_row_unresolved: source row unresolved: {'exhibit': 'TABLE 4', 'panel': None, 'column': 'Statistical test', 'row': 'Complete matching with misleading advice', 'page': 11}
- **warn** `estimates[est_E12_main]` source_row_unresolved: source row unresolved: {'exhibit': 'TABLE 4', 'panel': None, 'column': 'Statistical test', 'row': 'Misleading-advice non-alignment score', 'page': 11}
- **warn** `exhibits[TABLE 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Baseline joint accuracy (per 0.10 increase)” of TABLE 3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Item order” of TABLE 3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE 3].panels[0].header[1]` exhibit_column_unreferenced: column “Log odds” of TABLE 3 is never cited although the panel is in use
- **warn** `exhibits[TABLE 3].panels[0].header[2]` exhibit_column_unreferenced: column “Robust SE” of TABLE 3 is never cited although the panel is in use
- **warn** `exhibits[TABLE 3].panels[0].header[3]` exhibit_column_unreferenced: column “Wald chi-square” of TABLE 3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O5
- **warn** `estimates[est_E1_main]` t_se_inconsistent: statistic '17.61' but effect/se = 12.34
- **warn** `estimates[est_E2_main]` t_se_inconsistent: statistic '68.52' but effect/se = 24.15
- **warn** `estimates[est_E3_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 0.87
- **warn** `estimates[est_E3_main]` stars_se_inconsistent: p < 0.001 printed but effect/se implies p between 0.0546 and 0.0563
- **warn** `estimates[est_E3_main]` t_se_inconsistent: statistic '14.25' but effect/se = 1.92
- **warn** `estimates[est_E4_main]` p_se_inconsistent: p printed as '0.225' but effect/se implies p between 3.64e-07 and 4.44e-07
- **warn** `estimates[est_E4_main]` t_se_inconsistent: statistic '1.47' but effect/se = 5.07
- **warn** `estimates[est_E9_main]` t_se_inconsistent: statistic '2.96' but effect/se = 1.73
- **warn** `estimates[est_E12_main]` t_se_inconsistent: statistic '27.14' but effect/se = 5.21

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 7 of 7
- estimands: 18 in both runs, 0 only here, 0 only in r2
- estimates: 21 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 40/40
- design cells over 0 runs and the primary: 56 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
