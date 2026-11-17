# Split extraction, a trial — Conversing with a disagreeing LLM improves people’s inaccurate predictions (46a4c264592c)

Four passes run 2026-11-17 08:00 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 90,769 input and 51,257 output tokens, about $0.80. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 prediction task | Participants predicted the likelihood of 8 future events, discussed each prediction and their reasoning with an LLM, and then submitted a final prediction. | 334 university students | p. 4 ✓ “In Experiment 1, participants responded to eight prediction questions. Experiment 2 also included eight predictions.” |
| T2 | Experiment 2 prediction task | Participants predicted the likelihood of 4 future events, discussed their predictions with an LLM, and submitted final predictions, with financial incentives for accuracy. | 473 adults from a representative UK sample on Prolific | p. 4 ✓ “Specifically, for Experiment 2, after being randomly assigned to one of the experimental conditions, each participant was randomly assigned to one of two batches of prediction questions” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | other_ai | Agreeing LLM | The LLM responded in a supporting, agreeing manner to participants' reasoning. | Adults predicting future events |  |  | p. 2 ✓ “either the LLM responded in a supporting, agreeing manner to participants’ reasoning or in a critical, disagreeing manner.” |
| T1 | T1, T2 |  |  | Disagreeing LLM | The LLM responded in a critical, disagreeing manner to participants' reasoning. | Adults predicting future events |  |  | p. 2 ✓ “Crucially, we manipulated how the LLM responded during these discussions: either the LLM responded in a supporting, agreeing manner to participants’ reasoning or in a critical, disagreeing manner.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Rate of revision | Percentage of occasions | neutral | behaviour |  | other | worker | Whether the final prediction differed from the initial prediction. | p. 3 ✓ “participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition” |
| O2 | Magnitude of revision | Absolute difference | neutral | behaviour |  | other | worker | The absolute difference between the initial and final prediction: abs(initial - final). | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments” |
| O3 | Directionally correct revisions | Rate | up | performance | pass_rate | productivity_quality | worker | Whether revisions moved toward the event’s true outcome. | p. 3 ✓ “accuracy improves only when those revisions move toward the event’s true outcome, particularly when initial predictions are inaccurate.” |
| O4 | Crossed to the correct side | Percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of times participants crossed to the correct side of the 50% probability midpoint when initially on the wrong side. | p. 3 ✓ “participants crossed to the correct side more often after conversing with a disagreeing LLM” |
| O5 | Moved to the correct side from undecided | Percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of times participants moved to the correct side when their initial prediction was exactly 50%. | p. 3 ✓ “they moved to the correct side more often after discussing it with a disagreeing LLM” |
| O6 | Accuracy improvement | Brier score difference | up | performance | other | productivity_quality | output | The prediction error (Brier score) of the final prediction subtracted from the error of the initial prediction. | p. 3 ✓ “whether revisions translated into greater accuracy improvements as a function of the (in)accuracy of participants’ initial predictions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample | p. 3 ✓ “In Experiment 1, participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition” |
| E2 | T2 | T1 vs C | O1 | Full sample |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample | p. 3 ✓ “In Experiment 2, the same pattern emerged (40.4% vs. 34.9%), although the estimate was smaller and more uncertain” |
| E3 | T1 | T1 vs C | O2 | Full sample |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |
| E4 | T2 | T1 vs C | O2 | Full sample |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |
| E5 | T1 | T1 vs C | O3 | by initial prediction error |  | ai_variant |  | Figure. 1 | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial prediction error | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |
| E6 | T2 | T1 vs C | O3 | by initial prediction error |  | ai_variant |  | Figure. 1 | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial prediction error | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |
| E7 | T1 | T1 vs C | O4 | initial predictions on wrong side |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |
| E8 | T2 | T1 vs C | O4 | initial predictions on wrong side |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |
| E9 | T1 | T1 vs C | O5 | initially undecided beliefs (50%) |  | ai_variant |  |  | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%) | p. 3 ✓ “they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |
| E10 | T2 | T1 vs C | O5 | initially undecided beliefs (50%) |  | ai_variant |  |  | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%) | p. 3 ✓ “they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |
| E11 | T1 | T1 vs C | O6 | by initial prediction error |  | ai_variant |  | Figure. 1 | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction error | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |
| E12 | T2 | T1 vs C | O6 | by initial prediction error |  | ai_variant |  | Figure. 1 | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction error | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |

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

### E1 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Bayesian multilevel mixed-effects model |  | 47.2 |  |  | 57.4 |  |  | 0.57 | 0.57 | regression_coefficient |  |  | [0.13, 1.02] |  |  |  |  | p. 3 ✓ “In Experiment 1, participants revised their predictions on 57.4% of occasions in the disagreeing LMM condition versus 47.2% in the agreeing condition (β = 0.57, 95% CrI [0.13, 1.02]).” |  |

*Why E1_main is the main estimate:* Main result reported in the text.

### E2 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Bayesian multilevel mixed-effects model |  | 34.9 |  |  | 40.4 |  |  | 0.32 | 0.32 | regression_coefficient |  |  | [-0.07, 0.7] |  |  |  |  | p. 3 ✓ “In Experiment 2, the same pattern emerged (40.4% vs. 34.9%), although the estimate was smaller and more uncertain (β=0.32, 95%CrI [-0.07,0.70]).” |  |

*Why E2_main is the main estimate:* Main result reported in the text.

### E3 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 2.57 | 2.57 | regression_coefficient |  |  | [0.84, 4.28] |  |  |  |  | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |  |

*Why E3_main is the main estimate:* Main result reported in the text.

### E4 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 1.99 | 1.99 | regression_coefficient |  |  | [0.65, 3.28] |  |  |  |  | p. 3 ✓ “Participants also made much larger revisions after interacting with a disagreeing LLM in both experiments (Exp. 1: β=2.57, 95%CrI [0.84,4.28]; Exp. 2: β=1.99, 95% CrI [0.65,3.28]).” |  |

*Why E4_main is the main estimate:* Main result reported in the text.

### E5 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial prediction error

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 2.60 | 2.6 | interaction |  |  | [1.58, 3.68] |  |  |  |  | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |  |

*Why E5_main is the main estimate:* Main result reported in the text.

### E6 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial prediction error

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 1.96 | 1.96 | interaction |  |  | [0.94, 3.09] |  |  |  |  | p. 3 ✓ “We found strong evidence in both experiments for this pattern (Exp. 1: β = 2.60, 95% CrI [1.58, 3.68]; Exp. 2: β = 1.96, 95% CrI [0.94, 3.09]).” |  |

*Why E6_main is the main estimate:* Main result reported in the text.

### E7 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | text | Bayesian multilevel mixed-effects model |  | 9.5 |  |  | 19.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |  |

*Why E7_main is the main estimate:* Main result reported in the text.

### E8 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | text | Bayesian multilevel mixed-effects model |  | 2.3 |  |  | 7.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In such cases, participants crossed to the correct side more often after conversing with a disagreeing LLM (Exp. 1: 19.6% vs. 9.5%; Exp. 2: 7.1% vs. 2.3%).” |  |

*Why E8_main is the main estimate:* Main result reported in the text.

### E9 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Bayesian multilevel mixed-effects model |  | 19.5 |  |  | 24.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “A similar pattern emerged when participants initially expressed undecided beliefs in their predictions (i.e., 50% chance predictions): they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |  |

*Why E9_main is the main estimate:* Main result reported in the text.

### E10 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | text | Bayesian multilevel mixed-effects model |  | 14.9 |  |  | 19.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “A similar pattern emerged when participants initially expressed undecided beliefs in their predictions (i.e., 50% chance predictions): they moved to the correct side more often after discussing it with a disagreeing LLM (Exp. 1: 24.0% vs. 19.5%; Exp. 2: 19.6% vs. 14.9%).” |  |

*Why E10_main is the main estimate:* Main result reported in the text.

### E11 — In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction error

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 0.05 | 0.05 | interaction |  |  | [0.03, 0.06] |  |  |  |  | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |  |

*Why E11_main is the main estimate:* Main result reported in the text.

### E12 — In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction error

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | text | Bayesian multilevel mixed-effects model |  |  |  |  |  |  |  | 0.11 | 0.11 | interaction |  |  | [0.06, 0.16] |  |  |  |  | p. 3 ✓ “In both experiments, the results provided strong evidence for the interaction (Exp. 1: β=0.05, 95% CrI [0.03,0.06]; Exp. 2: β=0.11, 95% CrI [0.06,0.16]).” |  |

*Why E12_main is the main estimate:* Main result reported in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 473 (p. 6 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "other" [proposed: prediction accuracy] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates interacting with an agreeing versus a disagreeing LLM. The AI effect is measured within-person (final versus initial prediction), while the LLM stance is assigned across-person." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Experiment 1 prediction task" |
| task_label | "forecasting" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants interacted with an LLM between their initial and final predictions." |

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
| arm_notes | null |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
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
| arm_notes | null |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Experiment 2 prediction task" |
| task_label | "forecasting" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants interacted with an LLM between their initial and final predictions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Agreeing LLM" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "representative sample of UK participants on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["UK"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a supporting, agreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Disagreeing LLM" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "representative sample of UK participants on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["UK"] (p. 4 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The LLM responded in a critical, disagreeing manner to participants' reasoning." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o mini" (p. 6 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 24 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 111/111.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Rate of revision | Full sample |  | reference | ✓ |  | 47.2 |  |  |  |  | text |
| T1 | T1 | C | Rate of revision | Full sample |  | main | ✓ |  | 57.4 |  | 0.57 |  |  | text |
| T1 | C |  | Magnitude of revision | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Magnitude of revision | Full sample |  | main | ✓ |  |  |  | 2.57 |  |  | text |
| T1 | C |  | Directionally correct revisions | by initial prediction error |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Directionally correct revisions | by initial prediction error |  | main | ✓ |  |  |  | 2.60 |  |  | text |
| T1 | C |  | Crossed to the correct side | initial predictions on wrong side |  | reference | ✓ |  | 9.5 |  |  |  |  | text |
| T1 | T1 | C | Crossed to the correct side | initial predictions on wrong side |  | main | ✓ |  | 19.6 |  |  |  |  | text |
| T1 | C |  | Moved to the correct side from undecided | initially undecided beliefs (50%) |  | reference | ✓ |  | 19.5 |  |  |  |  | text |
| T1 | T1 | C | Moved to the correct side from undecided | initially undecided beliefs (50%) |  | main | ✓ |  | 24.0 |  |  |  |  | text |
| T1 | C |  | Accuracy improvement | by initial prediction error |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Accuracy improvement | by initial prediction error |  | main | ✓ |  |  |  | 0.05 |  |  | text |
| T2 | C |  | Rate of revision | Full sample |  | reference | ✓ |  | 34.9 |  |  |  |  | text |
| T2 | T1 | C | Rate of revision | Full sample |  | main | ✓ |  | 40.4 |  | 0.32 |  |  | text |
| T2 | C |  | Magnitude of revision | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Magnitude of revision | Full sample |  | main | ✓ |  |  |  | 1.99 |  |  | text |
| T2 | C |  | Directionally correct revisions | by initial prediction error |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Directionally correct revisions | by initial prediction error |  | main | ✓ |  |  |  | 1.96 |  |  | text |
| T2 | C |  | Crossed to the correct side | initial predictions on wrong side |  | reference | ✓ |  | 2.3 |  |  |  |  | text |
| T2 | T1 | C | Crossed to the correct side | initial predictions on wrong side |  | main | ✓ |  | 7.1 |  |  |  |  | text |
| T2 | C |  | Moved to the correct side from undecided | initially undecided beliefs (50%) |  | reference | ✓ |  | 14.9 |  |  |  |  | text |
| T2 | T1 | C | Moved to the correct side from undecided | initially undecided beliefs (50%) |  | main | ✓ |  | 19.6 |  |  |  |  | text |
| T2 | C |  | Accuracy improvement | by initial prediction error |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Accuracy improvement | by initial prediction error |  | main | ✓ |  |  |  | 0.11 |  |  | text |

### Checks: 0 failing, 4 warnings

- **warn** `tasks[0].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = 4.28 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.7 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = 3.28 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.16 is on the cited page but not in the quote

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 50 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.period_start_year`: None by 2 of 3 readings; also 2025 (1)
- `study.period_end_year`: None by 2 of 3 readings; also 2025 (1)
- `study.sample_size`: 807 by 2 of 3 readings; also 473 (1)
