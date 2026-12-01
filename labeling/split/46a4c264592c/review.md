# Split extraction, a trial — Conversing with a disagreeing LLM improves people’s inaccurate predictions (46a4c264592c)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 79,117 input and 45,949 output tokens, about $0.71. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 prediction task | Participants predicted the likelihood of eight events, discussed their reasoning with an LLM, and submitted a final prediction. | University students | p. 4 ✓ “In Experiment 1, participants responded to eight prediction questions.” |
| T2 | Experiment 2 prediction task | Participants predicted the likelihood of four events, discussed their reasoning with an LLM, and submitted a final prediction. | UK participants on Prolific | p. 4 ✓ “In Experiment 2... each participant was randomly assigned to one of two batches of prediction questions” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | other_ai | Agreeing LLM | The LLM responded in a supporting, agreeing manner to participants' reasoning. | Participants |  |  | p. 2 ✓ “either the LLM responded in a supporting, agreeing manner to participants’ reasoning” |
| T1 | T1, T2 |  |  | Disagreeing LLM | The LLM responded in a critical, disagreeing manner to participants' reasoning. | Participants |  |  | p. 2 ✓ “or in a critical, disagreeing manner.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Rate of prediction revision | percentage of occasions | neutral | behaviour |  | other | worker | Percentage of occasions participants revised their initial predictions | p. 3 ✓ “participants revised their predictions more often after interacting with a disagreeing LLM” |
| O2 | Size of prediction revision | absolute difference | neutral | behaviour |  | other | worker | Absolute difference between initial and final predictions | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM” |
| O3 | Rate of directionally correct revisions | rate | up | performance | pass_rate | productivity_quality | worker | Rate of revisions toward the actual true outcome of events | p. 3 ✓ “directionally correct revising increased only modestly... In contrast, this relationship was substantially stronger in the disagreeing condition” |
| O4 | Accuracy improvement | Brier score difference | up | performance | other | productivity_quality | worker | The prediction error of the second, final prediction subtracted from the error of the first, initial prediction | p. 7 ✓ “we subtracted the prediction error of the second, final prediction from the error of the first, initial prediction.” |
| O5 | Rate of moving to the correct side | percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of predictions crossing to the correct side of the 50% probability midpoint | p. 3 ✓ “participants crossed to the correct side more often after conversing with a disagreeing LLM” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision. | p. 3 ✓ “In Experiment 1, participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition” |
| E2 | T2 | T1 vs C | O1 | full sample |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision. | p. 3 ✓ “In Experiment 2, the same pattern emerged (40.4% vs. 34.9%)” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision. | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]” |
| E4 | T2 | T1 vs C | O2 | full sample |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision. | p. 3 ✓ “Exp. 2: β=1.99, 95% CrI [0.65,3.28]” |
| E5 | T1 | T1 vs C | O3 | more inaccurate vs less inaccurate initial predictions |  | interaction |  | Figure. 1 | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for more inaccurate vs less inaccurate initial predictions. | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]” |
| E6 | T2 | T1 vs C | O3 | more inaccurate vs less inaccurate initial predictions |  | interaction |  | Figure. 1 | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for more inaccurate vs less inaccurate initial predictions. | p. 3 ✓ “Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]” |
| E7 | T1 | T1 vs C | O5 | initial predictions on the wrong side of the 50% midpoint |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial predictions on the wrong side of the 50% midpoint. | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%” |
| E8 | T2 | T1 vs C | O5 | initial predictions on the wrong side of the 50% midpoint |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial predictions on the wrong side of the 50% midpoint. | p. 3 ✓ “Exp. 2: 7.1% vs. 2.3%” |
| E9 | T1 | T1 vs C | O5 | initially expressed undecided beliefs |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs. | p. 3 ✓ “they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%” |
| E10 | T2 | T1 vs C | O5 | initially expressed undecided beliefs |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs. | p. 3 ✓ “Exp. 2: 19.6% vs. 14.9%” |
| E11 | T1 | T1 vs C | O4 | more inaccurate vs less inaccurate initial predictions |  | interaction |  | Figure. 1 | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs less inaccurate initial predictions. | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]” |
| E12 | T2 | T1 vs C | O4 | more inaccurate vs less inaccurate initial predictions |  | interaction |  | Figure. 1 | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs less inaccurate initial predictions. | p. 3 ✓ “Exp. 2: β=0.11, 95% CrI [0.06,0.16]” |

## b. The exhibits as printed

### Figure. 1 (p. 5) — Upper-row panels represent the rate of directionally correct revisions (i.e., toward the actual true outcome of events) for Experiments 1 and 2. Lower-row panels represent, across experiments, the average accuracy improvement of final predictions, compared to initial predictions. All panels have the error of initial predictions on the x-axis. Note that we binned the errors on initial predictions for easier visual presentation. Analyses used the continuous un-binned measure (as preregistered).

Graphs displaying directionally correct revisions and accuracy improvement based on the initial prediction error.

### Numbers stated in the text

- p. 2 ✓ “Across two experiments (total N = 807 adults making 4,564 predictions; Experiment 2 was incentivized and preregistered), participants: i) predicted the likelihood of various events, ii) discussed each prediction with an LLM by articulating their reasoning, and iii) submitted final predictions.” — sample size and total predictions
- p. 3 ✓ “In Experiment 1, participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition (β = 0.57, 95% CrI [0.13, 1.02]).” — revision rate in Experiment 1
- p. 3 ✓ “In Experiment 2, the same pattern emerged (40.4% vs. 34.9%), although the estimate was smaller and more uncertain (β=0.32, 95%CrI [-0.07,0.70]).” — revision rate in Experiment 2
- p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” — magnitude of revisions after interacting with disagreeing LLM
- p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” — evidence for revisions moving toward true outcome when initial prediction is inaccurate
- p. 3 ✓ “Specifically, in the agreeing condition, directionally correct revising increased only modestly, and even went in the opposite direction in Experiment 2, as initial predictions were more inaccurate (Exp. 1: β = 1.07, 95% CrI [0.30, 1.80]; Exp. 2: β = −0.69, 95% CrI [−1.70, 0.23]).” — directionally correct revising in the agreeing condition
- p. 3 ✓ “In contrast, this relationship was substantially stronger in the disagreeing condition, indicating more pronounced correct revisions when initial predictions were inaccurate (Exp. 1: β = 3.67, 95% CrI [2.90, 4.48]; Exp. 2: β = 1.27, 95% CrI [0.50, 2.03]); see Figure 1 (upper-row panels).” — correct revisions in the disagreeing condition
- p. 3 ✓ “This pattern also appears when initial predictions were on the wrong side of the scale’s 50% probability midpoint (e.g., assigning a 30% chance to an event that ultimately occurred).” — example of wrong-side initial prediction
- p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” — rate of crossing to the correct side after LLM interaction
- p. 3 ✓ “A similar pattern emerged when participants initially expressed undecided beliefs in their predictions (i.e., 50% chance predictions): they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” — rate of correct revisions from undecided initial predictions
- p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” — interaction effect for accuracy improvement
- p. 3 ✓ “While accuracy improved in the agreeing LLM condition for more inaccurate initial predictions (Exp. 1: β=0.03, 95% CrI [0.02,0.05]; Exp. 2: β=0.04, 95% CrI [0.03,0.08]), the improvement was roughly doubled when participants interacted with a disagreeing LLM (Exp. 1: β=0.08, 95% CrI [0.07,0.09]; Exp. 2: β=0.15, 95% CrI [0.11,0.19]); see Figure 1 (lower-row panels).” — accuracy improvement for inaccurate initial predictions across conditions
- p. 4 ✓ “For Experiment 1 [Experiment 2] we recruited 363 [501] participants from the University student pool [a representative sample of UK participants on Prolific] of whom 334 [473] were retained for the final analysis (see the Supporting Information for the exclusion criteria).” — recruitment and retention numbers for Experiments 1 and 2
- p. 4 ✓ “Specifically, for Experiment 2, after being randomly assigned to one of the experimental conditions, each participant was randomly assigned to one of two batches of prediction questions (with each batch including four unique questions - see Supporting Information for all questions).” — experimental design for question batches in Experiment 2
- p. 4 ✓ “All questions could be answered on a 0% (event is certainly not going to happen) to 100% (event will certainly happen) scale.” — scale used for predictions
- p. 4 ✓ “In Experiment 2, we additionally implemented an incentivization scheme where participants learned they could earn up to £1 extra based on their performance on the prediction questions.” — bonus incentive amount in Experiment 2
- p. 6 ✓ “In Experiment 1, we excluded participants from the analyses who did not finish the entire study ( N = 13).” — exclusion criteria for incomplete studies in Experiment 1
- p. 6 ✓ “Finally, we excluded 15 participants who took more than 24 hours to complete the study; the median completion time was 26 minutes.” — exclusion for completion time and median duration in Experiment 1
- p. 6 ✓ “The final sample consisted of 334 participants (Median age = 20, IQR = 1.75, 56% female).” — demographics of the final sample in Experiment 1
- p. 6 ✓ “We excluded participants who failed the following attention check: “State whether this is true or false for you: I have walked on the surface of the sun.” ( N = 3).” — exclusion for failing the attention check in Experiment 2
- p. 6 ✓ “We also excluded participants who failed a question showing a simple visual illusion where lines ought to be perceived by participants as diagonal/slanted ( N = 25).” — exclusion for failing visual illusion botcheck in Experiment 2
- p. 6 ✓ “The final sample consisted of 473 participants (Median age = 48, IQR = 26, 51% female).” — demographics of the final sample in Experiment 2
- p. 6 ✓ “Specifically, after all predicted events had resolved, we 1) randomly selected 10% of the participants, 2) randomly selected one prediction question for each of these participants, and 3) determined the bonus payment based on the accuracy of their final prediction for that question.” — process for selecting participants and questions for bonus payment
- p. 6 ✓ “For example, if the Brier score was 0.2 for the selected question, a participant was paid an extra £0.8.” — example calculation for bonus payment
- p. 7 ✓ “For example, when a participant predicted a 20% chance that an event would happen for an event that eventually happened, their Brier score for this question was (0.20 - 1)^2 = 0.64.” — example of Brier score calculation for prediction error

## c. The estimates mapped to the estimands

### E1 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Bayesian multilevel mixed-effects model |  | 47.2 |  |  | 57.4 |  |  | 0.57 | 0.57 | regression_coefficient | β |  | [0.13, 1.02] |  |  |  |  | p. 3 ✓ “In Experiment 1, participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition (β = 0.57, 95% CrI [0.13, 1.02]).” |  |

*Why est_1 is the main estimate:* Main text result for this outcome.

### E2 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Bayesian multilevel mixed-effects model |  | 34.9 |  |  | 40.4 |  |  | 0.32 | 0.32 | regression_coefficient | β |  | [-0.07, 0.7] |  |  |  |  | p. 3 ✓ “In Experiment 2, the same pattern emerged (40.4% vs. 34.9%), although the estimate was smaller and more uncertain (β=0.32, 95%CrI [-0.07,0.70]).” |  |

*Why est_2 is the main estimate:* Main text result for this outcome.

### E3 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 2.57 | 2.57 | regression_coefficient | β |  | [0.84, 4.28] |  |  |  |  | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |  |

*Why est_3 is the main estimate:* Main text result for this outcome.

### E4 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 1.99 | 1.99 | regression_coefficient | β |  | [0.65, 3.28] |  |  |  |  | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |  |

*Why est_4 is the main estimate:* Main text result for this outcome.

### E5 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for more inaccurate vs less inaccurate initial predictions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 2.60 | 2.6 | regression_coefficient | β |  | [1.58, 3.68] |  |  |  |  | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |  |

*Why est_5 is the main estimate:* Main text result for this outcome.

### E6 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for more inaccurate vs less inaccurate initial predictions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 1.96 | 1.96 | regression_coefficient | β |  | [0.94, 3.09] |  |  |  |  | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |  |

*Why est_6 is the main estimate:* Main text result for this outcome.

### E7 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial predictions on the wrong side of the 50% midpoint.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Descriptive percentage comparison |  | 9.5 |  |  | 19.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |  |

*Why est_7 is the main estimate:* Main text result for this outcome.

### E8 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial predictions on the wrong side of the 50% midpoint.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Descriptive percentage comparison |  | 2.3 |  |  | 7.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |  |

*Why est_8 is the main estimate:* Main text result for this outcome.

### E9 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Descriptive percentage comparison |  | 19.5 |  |  | 24.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “A similar pattern emerged when participants initially expressed undecided beliefs in their predictions (i.e., 50% chance predictions): they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |  |

*Why est_9 is the main estimate:* Main text result for this outcome.

### E10 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Descriptive percentage comparison |  | 14.9 |  |  | 19.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “A similar pattern emerged when participants initially expressed undecided beliefs in their predictions (i.e., 50% chance predictions): they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |  |

*Why est_10 is the main estimate:* Main text result for this outcome.

### E11 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs less inaccurate initial predictions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 0.05 | 0.05 | regression_coefficient | β |  | [0.03, 0.06] |  |  |  |  | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |  |

*Why est_11 is the main estimate:* Main text result for this outcome.

### E12 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs less inaccurate initial predictions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 0.11 | 0.11 | regression_coefficient | β |  | [0.06, 0.16] |  |  |  |  | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |  |

*Why est_12 is the main estimate:* Main text result for this outcome.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 3: Effect of initial prediction inaccuracy on directionally correct revisions in the agreeing condition (Experiment 1)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2025 (p. 8 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 8 ✓) |
| period_end_month | 12 |
| sample_size | 807 (p. 2 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| preregistration_id | "https://osf.io/9x2n4" (p. 4 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "other" [proposed: prediction accuracy] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Two experiments testing whether conversing with a disagreeing LLM improves prediction accuracy more than an agreeing LLM." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Experiment 1 prediction task" |
| task_label | "evaluating_classifying" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants made an initial prediction, justified it to an LLM which responded either supportively or critically, and then made a final prediction." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Agreeing LLM" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "University student pool" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a supporting, agreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | "Condition with an LLM that agrees with the participant's reasoning." |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Disagreeing LLM" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "University student pool" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a critical, disagreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | "Condition with an LLM that disagrees with the participant's reasoning." |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Experiment 2 prediction task" |
| task_label | "evaluating_classifying" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Experiment 2 used a batched subset approach on a crowd-sourced participant sample." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Agreeing LLM" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "a representative sample of UK participants on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["UK"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a supporting, agreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | "Condition with an LLM that agrees with the participant's reasoning." |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Disagreeing LLM" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "a representative sample of UK participants on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["UK"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a critical, disagreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | "Condition with an LLM that disagrees with the participant's reasoning." |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 24 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 118/118.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Rate of prediction revision | full sample |  | reference | ✓ |  | 47.2 |  |  |  |  | text |
| T1 | T1 | C | Rate of prediction revision | full sample |  | main | ✓ |  | 57.4 |  | 0.57 |  |  | text |
| T1 | C |  | Size of prediction revision | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Size of prediction revision | full sample |  | main | ✓ |  |  |  | 2.57 |  |  | text |
| T1 | C |  | Rate of directionally correct revisions | more inaccurate vs less inaccurate initial predictions |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Rate of directionally correct revisions | more inaccurate vs less inaccurate initial predictions |  | main | ✓ |  |  |  | 2.60 |  |  | text |
| T1 | C |  | Rate of moving to the correct side | initial predictions on the wrong side of the 50% midpoint |  | reference | ✓ |  | 9.5 |  |  |  |  | text |
| T1 | T1 | C | Rate of moving to the correct side | initial predictions on the wrong side of the 50% midpoint |  | main | ✓ |  | 19.6 |  |  |  |  | text |
| T1 | C |  | Rate of moving to the correct side | initially expressed undecided beliefs |  | reference | ✓ |  | 19.5 |  |  |  |  | text |
| T1 | T1 | C | Rate of moving to the correct side | initially expressed undecided beliefs |  | main | ✓ |  | 24.0 |  |  |  |  | text |
| T1 | C |  | Accuracy improvement | more inaccurate vs less inaccurate initial predictions |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Accuracy improvement | more inaccurate vs less inaccurate initial predictions |  | main | ✓ |  |  |  | 0.05 |  |  | text |
| T2 | C |  | Rate of prediction revision | full sample |  | reference | ✓ |  | 34.9 |  |  |  |  | text |
| T2 | T1 | C | Rate of prediction revision | full sample |  | main | ✓ |  | 40.4 |  | 0.32 |  |  | text |
| T2 | C |  | Size of prediction revision | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Size of prediction revision | full sample |  | main | ✓ |  |  |  | 1.99 |  |  | text |
| T2 | C |  | Rate of directionally correct revisions | more inaccurate vs less inaccurate initial predictions |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Rate of directionally correct revisions | more inaccurate vs less inaccurate initial predictions |  | main | ✓ |  |  |  | 1.96 |  |  | text |
| T2 | C |  | Rate of moving to the correct side | initial predictions on the wrong side of the 50% midpoint |  | reference | ✓ |  | 2.3 |  |  |  |  | text |
| T2 | T1 | C | Rate of moving to the correct side | initial predictions on the wrong side of the 50% midpoint |  | main | ✓ |  | 7.1 |  |  |  |  | text |
| T2 | C |  | Rate of moving to the correct side | initially expressed undecided beliefs |  | reference | ✓ |  | 14.9 |  |  |  |  | text |
| T2 | T1 | C | Rate of moving to the correct side | initially expressed undecided beliefs |  | main | ✓ |  | 19.6 |  |  |  |  | text |
| T2 | C |  | Accuracy improvement | more inaccurate vs less inaccurate initial predictions |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Accuracy improvement | more inaccurate vs less inaccurate initial predictions |  | main | ✓ |  |  |  | 0.11 |  |  | text |

### Checks: 7 failing, 7 warnings

- **fail** `study.period_start_year` number_not_in_quote: period_start_year = 2025 does not appear in its quote
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2025 does not appear in its quote
- **fail** `tasks[0].results[3].effect:ci_low` number_not_in_quote: ci_low = 0.84 does not appear in its quote
- **fail** `tasks[0].results[3].effect:ci_high` number_not_in_quote: ci_high = 4.28 does not appear in its quote
- **fail** `tasks[1].results[1].effect:ci_high` number_not_in_quote: ci_high = 0.7 does not appear in its quote
- **fail** `tasks[1].results[3].effect:ci_high` number_not_in_quote: ci_high = 3.28 does not appear in its quote
- **fail** `tasks[1].results[11].effect:ci_high` number_not_in_quote: ci_high = 0.16 does not appear in its quote
- **warn** `tasks[0].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.06 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.07 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.65 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.06 is on the cited page but not in the quote
- **info** `estimates[est_9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 2 of 2; outcomes 5 of 5
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 53 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 807 by 2 of 3 readings; also 473 (1)
