# Split extraction, a trial — From Text to Trust: Empowering AI-assisted Decision Making with Adaptive LLM-powered Analysis (nd1f0b19c400)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 236,388 input and 160,281 output tokens, about $2.40. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Income Prediction (Experiment 1) | Participants predict whether a person's annual income is >$50k with AI assistance and LLM-generated analysis. | 134 U.S.-based Prolific workers | p. 3 ✓ “Human decision makers were asked to determine whether a person’s annual income level is higher or lower than $50k with the assistance of an AI model.” |
| T2 | Recidivism Prediction (Experiment 1) | Participants predict whether a defendant would reoffend within two years with AI assistance and LLM-generated analysis. | 150 U.S.-based Prolific workers | p. 3 ✓ “Human decision makers needed to predict whether a defendant would reoffend within two years.” |
| T3 | Income Prediction (Experiment 2) | Participants predict income with AI assistance and adaptively selected LLM-generated analyses. | 447 U.S.-based Prolific workers | p. 9 ✓ “For each participant in the income prediction task, we randomly sampled 15 different tasks from a pool of about 500 task instances” |
| T4 | Recidivism Prediction (Experiment 2) | Participants predict recidivism with AI assistance and adaptively selected LLM-generated analyses. | 397 U.S.-based Prolific workers | p. 9 ✓ “in the recidivism task, we also randomly sampled 15 different tasks from a pool of about 200 task instances” |
| T5 | Income Prediction (Experiment 3) | Participants predict income with AI assistance, fixing the number of interaction rounds with the LLM. | 150 U.S.-based Prolific workers | p. 10 ✓ “For each type of decision making task, we recruited 50 participants for each treatment.” |
| T6 | Recidivism Prediction (Experiment 3) | Participants predict recidivism with AI assistance, fixing the number of interaction rounds with the LLM. | 150 U.S.-based Prolific workers | p. 10 ✓ “we controlled the number of interaction rounds in a decision making task in the Seq or Rank treatments to match that experienced by participants in the Alg treatment” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | other_ai | Control | AI model's recommendation without any LLM-powered analysis | Prolific workers |  |  | p. 4 ✓ “Control: In this treatment, we did not incorporate LLM-powered analysis into the AI-assisted decision making process.” |
| C2 | T1, T2, T3, T4, T5, T6 | yes | other_ai | Seq | LLM analysis presented sequentially in random order | Prolific workers |  |  | p. 4 ✓ “in each turn, the LLM’s analysis about one task feature’s contribution to the AI recommendation would be randomly sampled from the generated set and presented to the participant.” |
| C3 | T1, T2, T3, T4 | yes | other_ai | All | All LLM-powered analyses presented at once | Prolific workers |  |  | p. 4 ✓ “All: In this treatment, we presented all the LLM-powered analyses for each one of the task features to participants at once, along with the task instance and the AI model’s decision recommendation.” |
| C4 | T3, T4, T5, T6 | yes | other_ai | Rank | LLM analysis presented sequentially based on LIME feature importance ranking | Prolific workers |  |  | p. 9 ✓ “We then selected the LLM-powered analysis to present according to a decreasing order of the absolute importance score of the corresponding feature” |
| T1 | T3, T4, T5, T6 |  |  | Alg | LLM analysis presented sequentially based on algorithmic selection to maximize appropriate reliance | Prolific workers |  |  | p. 9 ✓ “in each turn, the LLM-powered analysis to be presented was selected based on Equation 10 to nudge the participant towards relying on the AI model’s recommendation appropriately.” |
| C5 | T3, T4 | yes | no_ai_concurrent | Human-Solo | No AI recommendation and no LLM analysis | Prolific workers |  |  | p. 9 ✓ “Human-Solo treatment where participants completed the decision making tasks on their own without receiving either the AI model’s recommendation or any LLM-powered analysis.” |
| C6 | T3, T4 | yes | none | None | No comparison | Tasks |  |  | p. 11 ✓ “we analyzed whether each LLM-powered analysis presented to them on a decision task aligned with the AI model’s recommendation” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | decision accuracy | rate | up | performance | pass_rate | productivity_quality | worker | fraction of correct decisions | p. 5 ✓ “we used participants’ decision accuracy to measure the human-AI team performance in decision making” |
| O2 | overreliance | fraction | down | behaviour |  | productivity_quality | worker | fraction of tasks in which the participant agreed with an incorrect AI recommendation | p. 5 ✓ “Overreliance refers to the fraction of tasks in which the participant’s decision was the same as the AI model’s decision among all tasks where the AI model’s decision was incorrect.” |
| O3 | underreliance | fraction | down | behaviour |  | productivity_quality | worker | fraction of tasks in which the participant disagreed with a correct AI recommendation | p. 5 ✓ “Underreliance refers to the fraction of tasks in which the participant’s decision was different from the AI model’s decision among all tasks where the AI model’s decision was correct.” |
| O4 | number of interaction rounds | rounds | down | behaviour |  | productivity_time | worker | average number of interaction rounds between participants and the LLM | p. 10 ✓ “Table 2 compares the average number of interaction rounds between participants and the LLM in the Seq, Rank, and Alg treatments in a single decision making task.” |
| O5 | alignment rate of initial LLM analysis | percentage | neutral | performance | pass_rate | productivity_quality (from the kind; the model said other) | output | fraction of selected initial LLM analysis that aligned with AI recommendation | p. 11 ✓ “when considering only the first analysis selected by the LLM on each task (see the “Initial analysis” column)” |
| O6 | alignment rate of all selected LLM analyses | percentage | neutral | performance | pass_rate | productivity_quality (from the kind; the model said other) | output | fraction of all selected LLM analyses that aligned with AI recommendation | p. 11 ✓ “or considering all analyses selected by the LLM on each task (see the “All analyses” column).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), Seq versus Control on decision accuracy, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E2 | T1 | C2 vs C | O2 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), Seq versus Control on overreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E3 | T1 | C2 vs C | O3 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), Seq versus Control on underreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E4 | T1 | C3 vs C | O1 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), All versus Control on decision accuracy, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E5 | T1 | C3 vs C | O2 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), All versus Control on overreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E6 | T1 | C3 vs C | O3 | full sample |  | ai_variant |  | Figure 2 | In Income Prediction (Experiment 1), All versus Control on underreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E7 | T2 | C2 vs C | O1 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), Seq versus Control on decision accuracy, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E8 | T2 | C2 vs C | O2 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), Seq versus Control on overreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E9 | T2 | C2 vs C | O3 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), Seq versus Control on underreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E10 | T2 | C3 vs C | O1 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), All versus Control on decision accuracy, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E11 | T2 | C3 vs C | O2 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), All versus Control on overreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E12 | T2 | C3 vs C | O3 | full sample |  | ai_variant |  | Figure 2 | In Recidivism Prediction (Experiment 1), All versus Control on underreliance, for full sample. | p. 6 ✓ “Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments” |
| E13 | T3 | C2 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Seq versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E14 | T3 | C2 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Seq versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E15 | T3 | C2 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Seq versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E16 | T3 | C3 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), All versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E17 | T3 | C3 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), All versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E18 | T3 | C3 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), All versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E19 | T3 | C4 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Rank versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E20 | T3 | C4 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Rank versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E21 | T3 | C4 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Rank versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E22 | T3 | C5 vs C | O1 | full sample |  | ai_vs_ai |  | Figure 4 | In Income Prediction (Experiment 2), Human-Solo versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E23 | T3 | C5 vs C | O2 | full sample |  | ai_vs_ai |  | Figure 4 | In Income Prediction (Experiment 2), Human-Solo versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E24 | T3 | C5 vs C | O3 | full sample |  | ai_vs_ai |  | Figure 4 | In Income Prediction (Experiment 2), Human-Solo versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E25 | T3 | T1 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Control on decision accuracy, for full sample. | p. 9 ✓ “participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (p < 0.001)” |
| E26 | T3 | T1 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Control on overreliance, for full sample. | p. 9 ✓ “our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (p = 0.028)” |
| E27 | T3 | T1 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E28 | T3 | T1 vs C2 | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample. | p. 9 ✓ “participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (p < 0.001), Seq (p = 0.007)” |
| E29 | T3 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample. | p. 9 ✓ “our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (p = 0.028), Seq (p = 0.011)” |
| E30 | T3 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Seq on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E31 | T3 | T1 vs C4 | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample. | p. 9 ✓ “participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (p < 0.001), Seq (p = 0.007), Rank (p = 0.041)” |
| E32 | T3 | T1 vs C4 | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample. | p. 9 ✓ “our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (p = 0.028), Seq (p = 0.011), All (p = 0.014), and Rank (p = 0.034)” |
| E33 | T3 | T1 vs C4 | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Rank on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E34 | T3 | T1 vs C3 | O1 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus All on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E35 | T3 | T1 vs C3 | O2 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus All on overreliance, for full sample. | p. 9 ✓ “our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (p = 0.028), Seq (p = 0.011), All (p = 0.014)” |
| E36 | T3 | T1 vs C3 | O3 | full sample |  | ai_variant |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus All on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E37 | T3 | T1 vs C5 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample. | p. 9 ✓ “participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (p < 0.001), Seq (p = 0.007), Rank (p = 0.041) and Human-Solo (p < 0.001)” |
| E38 | T3 | T1 vs C5 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Human-Solo on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E39 | T3 | T1 vs C5 | O3 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Income Prediction (Experiment 2), Alg versus Human-Solo on underreliance, for full sample. | p. 10 ✓ “participants in the Alg treatment disagreed with correct AI recommendations significantly less than the natural degree of disagreement exhibited by participants in the Human-Solo treatment (p < 0.001).” |
| E40 | T3 | C2 vs C6 | O4 | full sample |  | other |  | Table 2 | In Income Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E41 | T3 | C4 vs C6 | O4 | full sample |  | other |  | Table 2 | In Income Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E42 | T3 | T1 vs C6 | O4 | full sample |  | other |  | Table 2 | In Income Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E43 | T3 | T1 vs C2 | O4 | full sample |  | ai_variant |  |  | In Income Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample. | p. 10 ✓ “our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (p < 0.001 for both tasks) and Seq (p < 0.001 for both tasks) treatments.” |
| E44 | T3 | T1 vs C4 | O4 | full sample |  | ai_variant |  |  | In Income Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample. | p. 10 ✓ “our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (p < 0.001 for both tasks) and Seq (p < 0.001 for both tasks) treatments.” |
| E45 | T3 | T1 vs C6 | O5 | AI Correct |  | other |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E46 | T3 | T1 vs C6 | O5 | AI Incorrect |  | other |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E47 | T3 | T1 vs C6 | O5 | AI Correct vs AI Incorrect |  | association |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect. | p. 11 ✓ “we compared the fraction of selected LLM analysis that aligned with AI recommendation for tasks in which the AI recommendation was correct and tasks in which the AI recommendation was wrong” |
| E48 | T3 | T1 vs C6 | O6 | AI Correct |  | other |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E49 | T3 | T1 vs C6 | O6 | AI Incorrect |  | other |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E50 | T3 | T1 vs C6 | O6 | AI Correct vs AI Incorrect |  | association |  | Table 3 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct vs AI Incorrect. | p. 11 ✓ “we compared the fraction of selected LLM analysis that aligned with AI recommendation for tasks in which the AI recommendation was correct and tasks in which the AI recommendation was wrong” |
| E51 | T3 | T1 vs C6 | O5 | AI = Target |  | other |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E52 | T3 | T1 vs C6 | O5 | AI ≠ Target |  | other |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E53 | T3 | T1 vs C6 | O5 | AI = Target vs AI ≠ Target |  | association |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target vs AI ≠ Target. | p. 11 ✗ “focusing on the comparison between tasks where the target decision was the same as the AI recommendation (hence the algorithm aimed to nudge the participant towards relying on AI), versus tasks where the target decision was different” |
| E54 | T3 | T1 vs C6 | O6 | AI = Target |  | other |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E55 | T3 | T1 vs C6 | O6 | AI ≠ Target |  | other |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E56 | T3 | T1 vs C6 | O6 | AI = Target vs AI ≠ Target |  | association |  | Table 4 | In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target vs AI ≠ Target. | p. 11 ✗ “focusing on the comparison between tasks where the target decision was the same as the AI recommendation (hence the algorithm aimed to nudge the participant towards relying on AI), versus tasks where the target decision was different” |
| E57 | T4 | C2 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Seq versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E58 | T4 | C2 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Seq versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E59 | T4 | C2 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Seq versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E60 | T4 | C3 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), All versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E61 | T4 | C3 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), All versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E62 | T4 | C3 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), All versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E63 | T4 | C4 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Rank versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E64 | T4 | C4 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Rank versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E65 | T4 | C4 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Rank versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E66 | T4 | C5 vs C | O1 | full sample |  | ai_vs_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Human-Solo versus Control on decision accuracy, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E67 | T4 | C5 vs C | O2 | full sample |  | ai_vs_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Human-Solo versus Control on overreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E68 | T4 | C5 vs C | O3 | full sample |  | ai_vs_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Human-Solo versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E69 | T4 | T1 vs C | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Control on decision accuracy, for full sample. | p. 9 ✓ “Our regression results indicate that our proposed algorithmic framework can significantly improve humans’ decision making accuracy in both the income prediction and recidivism prediction tasks.” |
| E70 | T4 | T1 vs C | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Control on overreliance, for full sample. | p. 9 ✓ “in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (p = 0.002)” |
| E71 | T4 | T1 vs C | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Control on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E72 | T4 | T1 vs C2 | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample. | p. 9 ✓ “in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (p = 0.006)” |
| E73 | T4 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample. | p. 9 ✓ “in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (p = 0.002), Seq (p = 0.013)” |
| E74 | T4 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Seq on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E75 | T4 | T1 vs C4 | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample. | p. 9 ✓ “in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (p = 0.006), All (p < 0.001), Rank (p = 0.047)” |
| E76 | T4 | T1 vs C4 | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample. | p. 9 ✓ “in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (p = 0.002), Seq (p = 0.013), All (p < 0.001), and Rank (p < 0.001)” |
| E77 | T4 | T1 vs C4 | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Rank on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E78 | T4 | T1 vs C3 | O1 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus All on decision accuracy, for full sample. | p. 9 ✓ “in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (p = 0.006), All (p < 0.001)” |
| E79 | T4 | T1 vs C3 | O2 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus All on overreliance, for full sample. | p. 9 ✓ “in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (p = 0.002), Seq (p = 0.013), All (p < 0.001)” |
| E80 | T4 | T1 vs C3 | O3 | full sample |  | ai_variant |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus All on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E81 | T4 | T1 vs C5 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample. | p. 9 ✓ “in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (p = 0.006), All (p < 0.001), Rank (p = 0.047) and Human-Solo (p < 0.001)” |
| E82 | T4 | T1 vs C5 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on overreliance, for full sample. | p. 10 ✓ “it even made participants agree with the wrong AI recommendations less than the natural degree of agreement exhibited by participants in the Human-Solo treatment (p < 0.001).” |
| E83 | T4 | T1 vs C5 | O3 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on underreliance, for full sample. | p. 10 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.” |
| E84 | T4 | C2 vs C6 | O4 | full sample |  | other |  | Table 2 | In Recidivism Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E85 | T4 | C4 vs C6 | O4 | full sample |  | other |  | Table 2 | In Recidivism Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E86 | T4 | T1 vs C6 | O4 | full sample |  | other |  | Table 2 | In Recidivism Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample. | p. 10 ✓ “The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments” |
| E87 | T4 | T1 vs C2 | O4 | full sample |  | ai_variant |  |  | In Recidivism Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample. | p. 10 ✓ “our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (p < 0.001 for both tasks) and Seq (p < 0.001 for both tasks) treatments.” |
| E88 | T4 | T1 vs C4 | O4 | full sample |  | ai_variant |  |  | In Recidivism Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample. | p. 10 ✓ “our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (p < 0.001 for both tasks) and Seq (p < 0.001 for both tasks) treatments.” |
| E89 | T4 | T1 vs C6 | O5 | AI Correct |  | other |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E90 | T4 | T1 vs C6 | O5 | AI Incorrect |  | other |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E91 | T4 | T1 vs C6 | O5 | AI Correct vs AI Incorrect |  | association |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect. | p. 11 ✓ “we compared the fraction of selected LLM analysis that aligned with AI recommendation for tasks in which the AI recommendation was correct and tasks in which the AI recommendation was wrong” |
| E92 | T4 | T1 vs C6 | O6 | AI Correct |  | other |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E93 | T4 | T1 vs C6 | O6 | AI Incorrect |  | other |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.” |
| E94 | T4 | T1 vs C6 | O6 | AI Correct vs AI Incorrect |  | association |  | Table 3 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct vs AI Incorrect. | p. 11 ✓ “we compared the fraction of selected LLM analysis that aligned with AI recommendation for tasks in which the AI recommendation was correct and tasks in which the AI recommendation was wrong” |
| E95 | T4 | T1 vs C6 | O5 | AI = Target |  | other |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E96 | T4 | T1 vs C6 | O5 | AI ≠ Target |  | other |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E97 | T4 | T1 vs C6 | O5 | AI = Target vs AI ≠ Target |  | association |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target vs AI ≠ Target. | p. 11 ✗ “focusing on the comparison between tasks where the target decision was the same as the AI recommendation (hence the algorithm aimed to nudge the participant towards relying on AI), versus tasks where the target decision was different” |
| E98 | T4 | T1 vs C6 | O6 | AI = Target |  | other |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E99 | T4 | T1 vs C6 | O6 | AI ≠ Target |  | other |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target. | p. 11 ✓ “The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision” |
| E100 | T4 | T1 vs C6 | O6 | AI = Target vs AI ≠ Target |  | association |  | Table 4 | In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target vs AI ≠ Target. | p. 11 ✗ “focusing on the comparison between tasks where the target decision was the same as the AI recommendation (hence the algorithm aimed to nudge the participant towards relying on AI), versus tasks where the target decision was different” |
| E101 | T5 | C4 vs C2 | O1 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Rank versus Seq on decision accuracy, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E102 | T5 | C4 vs C2 | O2 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Rank versus Seq on overreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E103 | T5 | C4 vs C2 | O3 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Rank versus Seq on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E104 | T5 | T1 vs C2 | O1 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample. | p. 10 ✓ “we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (income prediction: p = 0.044, recidivism prediction: p < 0.001)” |
| E105 | T5 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample. | p. 10 ✓ “participants in the Alg treatment significantly decreased their overreliance on AI compared to those in the Seq treatment for both the income prediction task (p = 0.042) and the recidivism prediction task” |
| E106 | T5 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Seq on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E107 | T5 | T1 vs C4 | O1 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample. | p. 10 ✓ “we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq ... and Rank (income prediction: p = 0.032” |
| E108 | T5 | T1 vs C4 | O2 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Rank on overreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E109 | T5 | T1 vs C4 | O3 | full sample |  | ai_variant |  | Figure 5 | In Income Prediction (Experiment 3), Alg versus Rank on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E110 | T6 | C4 vs C2 | O1 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Rank versus Seq on decision accuracy, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E111 | T6 | C4 vs C2 | O2 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Rank versus Seq on overreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E112 | T6 | C4 vs C2 | O3 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Rank versus Seq on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E113 | T6 | T1 vs C2 | O1 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample. | p. 10 ✓ “we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq ... (recidivism prediction: p < 0.001)” |
| E114 | T6 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample. | p. 10 ✓ “participants in the Alg treatment significantly decreased their overreliance on AI compared to those in the Seq treatment for both the income prediction task (p = 0.042) and the recidivism prediction task (p = 0.004).” |
| E115 | T6 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Seq on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E116 | T6 | T1 vs C4 | O1 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample. | p. 10 ✓ “we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq ... and Rank (income prediction: p = 0.032, recidivism prediction: p = 0.012) treatments.” |
| E117 | T6 | T1 vs C4 | O2 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Rank on overreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |
| E118 | T6 | T1 vs C4 | O3 | full sample |  | ai_variant |  | Figure 5 | In Recidivism Prediction (Experiment 3), Alg versus Rank on underreliance, for full sample. | p. 11 ✓ “Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds” |

## b. The exhibits as printed

### Table 1 (p. 2) — Examples of analysis generated by the LLM for (top) how the education level of a person might have affected AI’s prediction on this person’s income level; and (bottom) how the charge degree of a defendant might have affected AI’s prediction on this defendant’s recidivism status.

Cells found on the page: 2/2 (table_cells).

|  |
|---|
| Income Prediction |
| Education Level Value: 10 years |
| Concept: Higher education is commonly linked to higher earning potential. |
| In this case: With 10 years of education, this might be slightly below the threshold for high-earning positions, which decreases the likelihood of making over $50000 per year. |
| Recidivism Prediction |
| Charge Degree Value: Felony |
| Concept: The severity of the charge can predict recidivism, with felonies often leading to harsher predictions than misdemeanors. |
| In this case: Facing a felony charge, which increases the likelihood of recidivating because felonies are associated with more severe criminal behavior. |

### Table 2 (p. 10) — The mean and standard deviation in the round of interactions between participants and the LLM in the Seq, Rank, and Alg treatments in a single decision making task.

Cells found on the page: 6/6 (table_cells).

| Treatment | Income prediction | Recidivism prediction |
|---|---|---|
| Seq | 4.88 ± 1.79 | 4.71 ± 1.89 |
| Rank | 4.87 ± 1.03 | 3.72 ± 1.33 |
| Alg | 2.99 ± 1.51 | 2.50 ± 1.19 |

*Notes:* According to the results of the ANOVA test, followed by Tukey’s HSD test, the number of interaction rounds in the Alg treatment is significantly lower than the number in the other treatments.

### Table 3 (p. 11) — The alignment rate between the LLM analyses and the AI model recommendations when the AI model’s decision recommendation is correct or incorrect for the income prediction and recidivism prediction tasks.

Cells found on the page: 8/8 (table_cells).

| Task | Initial Analysis - AI Correct | Initial Analysis - AI Incorrect | All Analyses - AI Correct | All Analyses - AI Incorrect |
|---|---|---|---|---|
| Income Prediction | 59 | 25 | 51 | 21 |
| Recidivism Prediction | 51 | 38 | 50 | 37 |

### Table 4 (p. 11) — The alignment rate between the LLM analyses and the AI model recommendation when the AI model’s decision recommendation matches or does not match the target decision for the income prediction and recidivism prediction tasks.

Cells found on the page: 8/8 (table_cells).

| Task | Initial Analysis - AI = Target | Initial Analysis - AI ≠ Target | All Analyses - AI = Target | All Analyses - AI ≠ Target |
|---|---|---|---|---|
| Income Prediction | 66 | 5 | 64 | 11 |
| Recidivism Prediction | 64 | 23 | 69 | 15 |

### Figure 1 (p. 5) — The example interfaces used in the Seq and All treatments of our experiment for the recidivism prediction task.

Screenshot of user interface.

### Figure 2 (p. 6) — Comparing the average decision accuracy, overreliance, and underreliance on the AI model for participants across the Control, Seq, and All treatments, for both the income prediction and the recidivism prediction tasks.

Bar plots of metrics across treatments.

### Figure 3 (p. 7) — Our human behavior model comprises three components...

Diagram illustrating components of behavior model.

### Figure 4 (p. 10) — Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks.

Bar plots showing decision outcomes across treatments.

### Figure 5 (p. 11) — Comparing the participants’ average decision accuracy, overreliance, and underreliance on AI in different treatments for income prediction and recidivism prediction tasks, when fixing the number of interaction rounds at the same level.

Bar plots showing outcomes for fixed interaction rounds.

### Numbers stated in the text

- p. 3 ✓ “Specifically, in each task, we presented the participant with a person’s profile containing 7 features, which include the person’s gender, age, education level, marital status, occupation, work type, and working hours per week.” — Features in the income prediction task
- p. 3 ✓ “We trained a random forest model to provide decision recommendations, and the accuracy of the model was 76%.” — Accuracy of the AI model for income prediction
- p. 3 ✓ “Each task presented a defendant profile with 8 features, including basic demographics (e.g., gender, age, race), criminal history (e.g., the count of prior non-juvenile crimes, juvenile misdemeanor crimes, and juvenile felony crimes” — Features in the recidivism prediction task
- p. 4 ✓ “We again trained a random forest model to provide decision recommendations, and the accuracy of the model was 62%1.” — Accuracy of the AI model for recidivism prediction
- p. 4 ✓ “When evaluating on the same test dataset, we found that the accuracy of GPT-4 on income prediction tasks and recidivism prediction tasks were 59% and 56%, respectively, which were lower than the random forest models.” — GPT-4 zero/few-shot accuracy
- p. 4 ✓ “The participant must interact with the LLM for at least 𝑋 rounds where 𝑋 is randomly sampled between 1 and 3 for each task.” — Minimum interaction rounds with the LLM in Seq treatment
- p. 5 ✓ “To help participants get familiar with the decision making task, we set up a training stage in which participants completed five decision making tasks independently without seeing the AI model’s recommendation or any LLM-powered analyses.” — Number of training tasks
- p. 5 ✓ “In the real tasks, each participant was asked to complete a total of 15 decision making tasks in the assigned treatment.” — Number of real tasks per participant
- p. 5 ✓ “We offered a base payment of $1.20 and a raffle with $1 bonus if the participant’s accuracy was above 85%.” — Participant compensation and bonus threshold
- p. 5 ✓ “After filtering out the inattentive participants, for the income prediction task, we obtained data from 134 participants (Control: 41, Seq: 45, All: 48), while for the recidivism prediction task, we obtained data from 150 participants ( Control: 49, Seq: 40, All: 61).” — Valid sample sizes for the first experiment
- p. 5 ✓ “The median working time for participants was about 8 minutes, which translates to a median hourly payment of $8.9 per hour.” — Median time and hourly pay for the first experiment
- p. 8 ✓ “The behavior models are optimized using Adam [37] with an initial learning rate of 1𝑒 − 4 and a batch size of each training iteration of 128.” — Optimization parameters for the behavior models
- p. 8 ✓ “The 5-fold cross validation on the collected data shows that the average accuracy of the learned models in predicting humans’ decisions under the assistance of AI recommendations and LLM-powered analysis is 0.74 for income prediction and 0.71 for recidivism prediction, respectively.” — Prediction accuracy of human behavior models
- p. 8 ✓ “Using this pilot data, we trained two models of humans’ independent decision making, which achieved an average accuracy of 0.81 and 0.84 for predicting humans’ independent judgment in income prediction and recidivism prediction, respectively.” — Accuracy of models predicting independent human decisions
- p. 9 ✓ “For each participant in the income prediction task, we randomly sampled 15 different tasks from a pool of about 500 task instances, which were different from the instances used in either the Section 3 study or our pilot study (i.e., these task instances have not be used previously for learning human behavior models or human independent decision models).” — Task instance sampling for income prediction in the second experiment
- p. 9 ✓ “Similarly, in the recidivism task, we also randomly sampled 15 different tasks from a pool of about 200 task instances which were different from the task pool used in the Section 3 study and our pilot study.” — Task instance sampling for recidivism prediction in the second experiment
- p. 9 ✓ “We offered a base payment of $1.20 and a potential bonus of $1.00 if the participant’s decision accuracy was above 85%.” — Participant compensation for the second experiment
- p. 9 ✓ “After filtering out inattentive participants, for the income prediction task, we obtained data from 447 participants, while for the recidivism prediction task, we obtained data from 397 participants.” — Sample sizes for the second experiment
- p. 9 ✓ “The median working time of the participants was 9.3 minutes, which translates to a median hourly pay of $8.3 per hour.” — Median time and hourly pay for the second experiment
- p. 9 ✓ “Specifically, in the income prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (𝑝 < 0.001), Seq (𝑝 = 0.007), Rank (𝑝 = 0.041) and Human-Solo (𝑝 < 0.001) treatments.” — Significance of accuracy improvements in income prediction
- p. 9 ✓ “Similarly, in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (𝑝 = 0.006), All (𝑝 < 0.001), Rank (𝑝 = 0.047) and Human-Solo (𝑝 < 0.001) treatments.” — Significance of accuracy improvements in recidivism prediction
- p. 9 ✓ “For example, in the income prediction task, our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (𝑝 = 0.028), Seq (𝑝 = 0.011), All (𝑝 = 0.014), and Rank (𝑝 = 0.034) treatments.” — Significance of decreased overreliance in income prediction
- p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (𝑝 = 0.002), Seq (𝑝 = 0.013), All (𝑝 < 0.001), and Rank (𝑝 < 0.001) treatments, and it even made participants agree with the wrong AI recommendations less than the natural degree of agreement exhibited by participants in theHuman-Solo treatment (𝑝 < 0.001).” — Significance of decreased overreliance in recidivism prediction
- p. 10 ✓ “On the other hand, our regression results suggest that the decrease in participants’ underreliance on AI in theAlg treatment was not statistically significant compared to other treatments; the only exception was that on the income prediction task, participants in the Alg treatment disagreed with correct AI recommendations significantly less than the natural degree of disagreement exhibited by participants in the Human-Solo treatment (𝑝 < 0.001).” — Significance differences for underreliance on AI
- p. 10 ✓ “Results of ANOVA tests indicate that the number of interaction rounds is significantly different across treatments for both types of decision making tasks (𝑝 < 0.001).” — ANOVA significance for interaction rounds across treatments
- p. 10 ✓ “We found that, for both the income prediction task and the recidivism prediction task, our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (𝑝 < 0.001 for both tasks) and Seq (𝑝 < 0.001 for both tasks) treatments.” — Significance of interaction rounds reduction in Alg treatment
- p. 10 ✓ “For each type of decision making task, we recruited 50 participants for each treatment.” — Sample size per condition for the fixed interactions experiment
- p. 10 ✓ “Again, we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in theSeq (income prediction: 𝑝 = 0.044, recidivism prediction: 𝑝 < 0.001) and Rank (income prediction: 𝑝 = 0.032, recidivism prediction: 𝑝 = 0.012) treatments.” — Accuracy differences for fixed interaction rounds
- p. 10 ✓ “Moreover, we observed that participants in the Alg treatment significantly decreased their overreliance on AI compared to those in the Seq treatment for both the income prediction task (𝑝 = 0.042) and the recidivism prediction task (𝑝 = 0.004).” — Significance of decreased overreliance with fixed interaction rounds
- p. 11 ✓ “Clearly, for both income prediction and recidivism prediction tasks, we found that LLM analyses that aligned with the AI recommendation were significantly more likely to be selected on tasks where the AI recommendation was correct than on tasks where the AI recommendation was wrong (proportion tests suggest that 𝑝 < 0.001).” — Significance of alignment rates when the AI is correct

## c. The estimates mapped to the estimands

### E1 — In Income Prediction (Experiment 1), Seq versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E2 — In Income Prediction (Experiment 1), Seq versus Control on overreliance, for full sample.

*No estimate mapped.*

### E3 — In Income Prediction (Experiment 1), Seq versus Control on underreliance, for full sample.

*No estimate mapped.*

### E4 — In Income Prediction (Experiment 1), All versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E5 — In Income Prediction (Experiment 1), All versus Control on overreliance, for full sample.

*No estimate mapped.*

### E6 — In Income Prediction (Experiment 1), All versus Control on underreliance, for full sample.

*No estimate mapped.*

### E7 — In Recidivism Prediction (Experiment 1), Seq versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E8 — In Recidivism Prediction (Experiment 1), Seq versus Control on overreliance, for full sample.

*No estimate mapped.*

### E9 — In Recidivism Prediction (Experiment 1), Seq versus Control on underreliance, for full sample.

*No estimate mapped.*

### E10 — In Recidivism Prediction (Experiment 1), All versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E11 — In Recidivism Prediction (Experiment 1), All versus Control on overreliance, for full sample.

*No estimate mapped.*

### E12 — In Recidivism Prediction (Experiment 1), All versus Control on underreliance, for full sample.

*No estimate mapped.*

### E13 — In Income Prediction (Experiment 2), Seq versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E14 — In Income Prediction (Experiment 2), Seq versus Control on overreliance, for full sample.

*No estimate mapped.*

### E15 — In Income Prediction (Experiment 2), Seq versus Control on underreliance, for full sample.

*No estimate mapped.*

### E16 — In Income Prediction (Experiment 2), All versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E17 — In Income Prediction (Experiment 2), All versus Control on overreliance, for full sample.

*No estimate mapped.*

### E18 — In Income Prediction (Experiment 2), All versus Control on underreliance, for full sample.

*No estimate mapped.*

### E19 — In Income Prediction (Experiment 2), Rank versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E20 — In Income Prediction (Experiment 2), Rank versus Control on overreliance, for full sample.

*No estimate mapped.*

### E21 — In Income Prediction (Experiment 2), Rank versus Control on underreliance, for full sample.

*No estimate mapped.*

### E22 — In Income Prediction (Experiment 2), Human-Solo versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E23 — In Income Prediction (Experiment 2), Human-Solo versus Control on overreliance, for full sample.

*No estimate mapped.*

### E24 — In Income Prediction (Experiment 2), Human-Solo versus Control on underreliance, for full sample.

*No estimate mapped.*

### E25 — In Income Prediction (Experiment 2), Alg versus Control on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Specifically, in the income prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (𝑝 < 0.001), Seq (𝑝 = 0.007), Rank (𝑝 = 0.041) and Human-Solo (𝑝 < 0.001) treatments.” |  |

*Why E25_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E26 — In Income Prediction (Experiment 2), Alg versus Control on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.028 | 0.028 |  |  | p. 9 ✓ “For example, in the income prediction task, our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (𝑝 = 0.028), Seq (𝑝 = 0.011), All (𝑝 = 0.014), and Rank (𝑝 = 0.034) treatments.” |  |

*Why E26_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E27 — In Income Prediction (Experiment 2), Alg versus Control on underreliance, for full sample.

*No estimate mapped.*

### E28 — In Income Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.007 | 0.007 |  |  | p. 9 ✓ “Specifically, in the income prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (𝑝 < 0.001), Seq (𝑝 = 0.007), Rank (𝑝 = 0.041) and Human-Solo (𝑝 < 0.001) treatments.” |  |

*Why E28_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E29 — In Income Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.011 | 0.011 |  |  | p. 9 ✓ “For example, in the income prediction task, our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (𝑝 = 0.028), Seq (𝑝 = 0.011), All (𝑝 = 0.014), and Rank (𝑝 = 0.034) treatments.” |  |

*Why E29_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E30 — In Income Prediction (Experiment 2), Alg versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E31 — In Income Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.041 | 0.041 |  |  | p. 9 ✓ “Specifically, in the income prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (𝑝 < 0.001), Seq (𝑝 = 0.007), Rank (𝑝 = 0.041) and Human-Solo (𝑝 < 0.001) treatments.” |  |

*Why E31_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E32 — In Income Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.034 | 0.034 |  |  | p. 9 ✓ “For example, in the income prediction task, our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (𝑝 = 0.028), Seq (𝑝 = 0.011), All (𝑝 = 0.014), and Rank (𝑝 = 0.034) treatments.” |  |

*Why E32_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E33 — In Income Prediction (Experiment 2), Alg versus Rank on underreliance, for full sample.

*No estimate mapped.*

### E34 — In Income Prediction (Experiment 2), Alg versus All on decision accuracy, for full sample.

*No estimate mapped.*

### E35 — In Income Prediction (Experiment 2), Alg versus All on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.014 | 0.014 |  |  | p. 9 ✓ “For example, in the income prediction task, our proposed framework led to participants’ significantly decreased overreliance on AI compared to that of participants in the Control (𝑝 = 0.028), Seq (𝑝 = 0.011), All (𝑝 = 0.014), and Rank (𝑝 = 0.034) treatments.” |  |

*Why E35_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E36 — In Income Prediction (Experiment 2), Alg versus All on underreliance, for full sample.

*No estimate mapped.*

### E37 — In Income Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Specifically, in the income prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Control (𝑝 < 0.001), Seq (𝑝 = 0.007), Rank (𝑝 = 0.041) and Human-Solo (𝑝 < 0.001) treatments.” |  |

*Why E37_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E38 — In Income Prediction (Experiment 2), Alg versus Human-Solo on overreliance, for full sample.

*No estimate mapped.*

### E39 — In Income Prediction (Experiment 2), Alg versus Human-Solo on underreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_text | main | text | Regression with demographic and AI accuracy covariates |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “On the other hand, our regression results suggest that the decrease in participants’ underreliance on AI in theAlg treatment was not statistically significant compared to other treatments; the only exception was that on the income prediction task, participants in the Alg treatment disagreed with correct AI recommendations significantly less than the natural degree of disagreement exhibited by participants in the Human-Solo treatment (𝑝 < 0.001).” |  |

*Why E39_text is the main estimate:* Stated in the results section as the main finding for this comparison.

### E40 — In Income Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_Table2 | main | Table 2, col Income prediction, row Seq | Per-arm mean of interaction rounds |  |  |  |  | 4.88 | 1.79 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “4.88 ± 1.79” |  |

*Why E40_Table2 is the main estimate:* Only estimate of this estimand

### E41 — In Income Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 2, col Income prediction, row Rank | Descriptive per-arm mean |  |  |  |  | 4.87 | 1.03 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “4.87 ± 1.03” |  |

*Why E41_1 is the main estimate:* Main table reporting interaction rounds by treatment.

### E42 — In Income Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 2, col Income prediction, row Alg | Descriptive per-arm mean |  |  |  |  | 2.99 | 1.51 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “2.99 ± 1.51” |  |

*Why E42_1 is the main estimate:* Main table reporting interaction rounds by treatment.

### E43 — In Income Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | text | ANOVA followed by Tukey's HSD test |  | 4.88 | 1.79 |  | 2.99 | 1.51 |  |  |  | mean_difference | rounds |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “We found that, for both the income prediction task and the recidivism prediction task, our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (𝑝 < 0.001 for both tasks) and Seq (𝑝 < 0.001 for both tasks) treatments.” |  |

*Why E43_1 is the main estimate:* Text provides the p-value for the comparison of interaction rounds.

### E44 — In Income Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | text | ANOVA followed by Tukey's HSD test |  | 4.87 | 1.03 |  | 2.99 | 1.51 |  |  |  | mean_difference | rounds |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “We found that, for both the income prediction task and the recidivism prediction task, our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (𝑝 < 0.001 for both tasks) and Seq (𝑝 < 0.001 for both tasks) treatments.” |  |

*Why E44_1 is the main estimate:* Text provides the p-value for the comparison of interaction rounds.

### E45 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table 3, col Initial Analysis - AI Correct, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 59.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “59” |  |

*Why E45_1 is the main estimate:* Main table for alignment rates.

### E46 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table 3, col Initial Analysis - AI Incorrect, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 25.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “25” |  |

*Why E46_1 is the main estimate:* Main table for alignment rates.

### E47 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table 3, col Initial Analysis - AI Correct, row Income Prediction | Proportion test |  | 25.0 |  |  | 59.0 |  |  |  |  | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 11 ✓ “59” | p. 11 ✓ “Clearly, for both income prediction and recidivism prediction tasks, we found that LLM analyses that aligned with the AI recommendation were significantly more likely to be selected on tasks where the AI recommendation was correct than on tasks where the AI recommendation was wrong (proportion tests suggest that ሐ < 0.001).” |

*Why E47_1 is the main estimate:* Text states the main comparison result for alignment rates.

### E48 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table 3, col All Analyses - AI Correct, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 51.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “51” |  |

*Why E48_1 is the main estimate:* Main table for alignment rates.

### E49 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table 3, col All Analyses - AI Incorrect, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 21.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “21” |  |

*Why E49_1 is the main estimate:* Main table for alignment rates.

### E50 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct vs AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table 3, col All Analyses - AI Correct, row Income Prediction | Proportion test |  | 21.0 |  |  | 51.0 |  |  |  |  | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 11 ✓ “51” | p. 11 ✓ “Clearly, for both income prediction and recidivism prediction tasks, we found that LLM analyses that aligned with the AI recommendation were significantly more likely to be selected on tasks where the AI recommendation was correct than on tasks where the AI recommendation was wrong (proportion tests suggest that ሐ < 0.001).” |

*Why E50_1 is the main estimate:* Text states the main comparison result for alignment rates.

### E51 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table 4, col Initial Analysis - AI = Target, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 66.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “66” |  |

*Why E51_1 is the main estimate:* Main table for alignment rates vs target.

### E52 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table 4, col Initial Analysis - AI ≠ Target, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 5.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “5” |  |

*Why E52_1 is the main estimate:* Main table for alignment rates vs target.

### E53 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target vs AI ≠ Target.

*No estimate mapped.*

### E54 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table 4, col All Analyses - AI = Target, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 64.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “64” |  |

*Why E54_1 is the main estimate:* Main table for alignment rates vs target.

### E55 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 4, col All Analyses - AI ≠ Target, row Income Prediction | Descriptive per-arm mean |  |  |  |  | 11.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “11” |  |

*Why E55_1 is the main estimate:* Main table for alignment rates vs target.

### E56 — In Income Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target vs AI ≠ Target.

*No estimate mapped.*

### E57 — In Recidivism Prediction (Experiment 2), Seq versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E58 — In Recidivism Prediction (Experiment 2), Seq versus Control on overreliance, for full sample.

*No estimate mapped.*

### E59 — In Recidivism Prediction (Experiment 2), Seq versus Control on underreliance, for full sample.

*No estimate mapped.*

### E60 — In Recidivism Prediction (Experiment 2), All versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E61 — In Recidivism Prediction (Experiment 2), All versus Control on overreliance, for full sample.

*No estimate mapped.*

### E62 — In Recidivism Prediction (Experiment 2), All versus Control on underreliance, for full sample.

*No estimate mapped.*

### E63 — In Recidivism Prediction (Experiment 2), Rank versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E64 — In Recidivism Prediction (Experiment 2), Rank versus Control on overreliance, for full sample.

*No estimate mapped.*

### E65 — In Recidivism Prediction (Experiment 2), Rank versus Control on underreliance, for full sample.

*No estimate mapped.*

### E66 — In Recidivism Prediction (Experiment 2), Human-Solo versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E67 — In Recidivism Prediction (Experiment 2), Human-Solo versus Control on overreliance, for full sample.

*No estimate mapped.*

### E68 — In Recidivism Prediction (Experiment 2), Human-Solo versus Control on underreliance, for full sample.

*No estimate mapped.*

### E69 — In Recidivism Prediction (Experiment 2), Alg versus Control on decision accuracy, for full sample.

*No estimate mapped.*

### E70 — In Recidivism Prediction (Experiment 2), Alg versus Control on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | text | Comparison of overreliance |  |  |  |  |  |  |  |  |  | mean_difference | fraction |  |  | 0.002 | =0.002 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (ሐ = 0.002), Seq (ሐ = 0.013), All (ሐ < 0.001), and Rank (ሐ < 0.001) treatments” |  |

*Why E70_1 is the main estimate:* Main text states the comparison result.

### E71 — In Recidivism Prediction (Experiment 2), Alg versus Control on underreliance, for full sample.

*No estimate mapped.*

### E72 — In Recidivism Prediction (Experiment 2), Alg versus Seq on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | text | Comparison of decision accuracy |  |  |  |  |  |  |  |  |  | mean_difference | rate |  |  | 0.006 | =0.006 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (ሐ = 0.006), All (ሐ < 0.001), Rank (ሐ = 0.047) and Human-Solo (ሐ < 0.001) treatments.” |  |

*Why E72_1 is the main estimate:* Main text states the comparison result.

### E73 — In Recidivism Prediction (Experiment 2), Alg versus Seq on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_1 | main | text | Comparison of overreliance |  |  |  |  |  |  |  |  |  | mean_difference | fraction |  |  | 0.013 | =0.013 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (ሐ = 0.002), Seq (ሐ = 0.013), All (ሐ < 0.001), and Rank (ሐ < 0.001) treatments” |  |

*Why E73_1 is the main estimate:* Main text states the comparison result.

### E74 — In Recidivism Prediction (Experiment 2), Alg versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E75 — In Recidivism Prediction (Experiment 2), Alg versus Rank on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | text | Comparison of decision accuracy |  |  |  |  |  |  |  |  |  | mean_difference | rate |  |  | 0.047 | =0.047 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (ሐ = 0.006), All (ሐ < 0.001), Rank (ሐ = 0.047) and Human-Solo (ሐ < 0.001) treatments.” |  |

*Why E75_1 is the main estimate:* Main text states the comparison result.

### E76 — In Recidivism Prediction (Experiment 2), Alg versus Rank on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_1 | main | text | Comparison of overreliance |  |  |  |  |  |  |  |  |  | mean_difference | fraction |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (ሐ = 0.002), Seq (ሐ = 0.013), All (ሐ < 0.001), and Rank (ሐ < 0.001) treatments” |  |

*Why E76_1 is the main estimate:* Main text states the comparison result.

### E77 — In Recidivism Prediction (Experiment 2), Alg versus Rank on underreliance, for full sample.

*No estimate mapped.*

### E78 — In Recidivism Prediction (Experiment 2), Alg versus All on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | text | Comparison of decision accuracy |  |  |  |  |  |  |  |  |  | mean_difference | rate |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (ሐ = 0.006), All (ሐ < 0.001), Rank (ሐ = 0.047) and Human-Solo (ሐ < 0.001) treatments.” |  |

*Why E78_1 is the main estimate:* Main text states the comparison result.

### E79 — In Recidivism Prediction (Experiment 2), Alg versus All on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_1 | main | text | Comparison of overreliance |  |  |  |  |  |  |  |  |  | mean_difference | fraction |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (ሐ = 0.002), Seq (ሐ = 0.013), All (ሐ < 0.001), and Rank (ሐ < 0.001) treatments” |  |

*Why E79_1 is the main estimate:* Main text states the comparison result.

### E80 — In Recidivism Prediction (Experiment 2), Alg versus All on underreliance, for full sample.

*No estimate mapped.*

### E81 — In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E81 | main | text | Difference in accuracy |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, participants in the Alg treatment achieved significantly higher accuracy compared to participants in the Seq (𝑝 = 0.006), All (𝑝 < 0.001), Rank (𝑝 = 0.047) and Human-Solo (𝑝 < 0.001) treatments.” |  |

*Why est_E81 is the main estimate:* This is the only estimate of the effect.

### E82 — In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E82 | main | text | Difference in overreliance |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 9 ✓ “Similarly, in the recidivism prediction task, our proposed framework significantly decreased overreliance compared to Control (𝑝 = 0.002), Seq (𝑝 = 0.013), All (𝑝 < 0.001), and Rank (𝑝 < 0.001) treatments, and it even made participants agree with the wrong AI recommendations less than the natural degree of agreement exhibited by participants in theHuman-Solo treatment (𝑝 < 0.001).” |  |

*Why est_E82 is the main estimate:* This is the only estimate of the effect.

### E83 — In Recidivism Prediction (Experiment 2), Alg versus Human-Solo on underreliance, for full sample.

*No estimate mapped.*

### E84 — In Recidivism Prediction (Experiment 2), Seq versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84 | main | Table 2, col Recidivism prediction, row Seq | Descriptive arm level |  |  |  |  | 4.71 | 1.89 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “4.71 ± 1.89” |  |

*Why est_E84 is the main estimate:* This is the only estimate of the arm level.

### E85 — In Recidivism Prediction (Experiment 2), Rank versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85 | main | Table 2, col Recidivism prediction, row Rank | Descriptive arm level |  |  |  |  | 3.72 | 1.33 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “3.72 ± 1.33” |  |

*Why est_E85 is the main estimate:* This is the only estimate of the arm level.

### E86 — In Recidivism Prediction (Experiment 2), Alg versus None on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86 | main | Table 2, col Recidivism prediction, row Alg | Descriptive arm level |  |  |  |  | 2.5 | 1.19 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “2.50 ± 1.19” |  |

*Why est_E86 is the main estimate:* This is the only estimate of the arm level.

### E87 — In Recidivism Prediction (Experiment 2), Alg versus Seq on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E87 | main | Table 2, col Recidivism prediction, row Alg | Difference in interaction rounds |  | 4.71 | 1.89 |  | 2.5 | 1.19 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “2.50 ± 1.19” | p. 10 ✓ “We found that, for both the income prediction task and the recidivism prediction task, our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (𝑝 < 0.001 for both tasks) and Seq (𝑝 < 0.001 for both tasks) treatments.” |

*Why est_E87 is the main estimate:* This is the only estimate of the effect.

### E88 — In Recidivism Prediction (Experiment 2), Alg versus Rank on number of interaction rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E88 | main | Table 2, col Recidivism prediction, row Alg | Difference in interaction rounds |  | 3.72 | 1.33 |  | 2.5 | 1.19 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “2.50 ± 1.19” | p. 10 ✓ “We found that, for both the income prediction task and the recidivism prediction task, our proposed approach led to significantly fewer rounds of interactions between participants and the LLM compared to the Rank (𝑝 < 0.001 for both tasks) and Seq (𝑝 < 0.001 for both tasks) treatments.” |

*Why est_E88 is the main estimate:* This is the only estimate of the effect.

### E89 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E89 | main | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “51” |  |

*Why est_E89 is the main estimate:* This is the only estimate of the arm level.

### E90 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E90 | main | Table 3, col Initial Analysis - AI Incorrect, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “38” |  |

*Why est_E90 is the main estimate:* This is the only estimate of the arm level.

### E91 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI Correct vs AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E91 | main | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction | Difference in alignment rate |  | 38 |  |  | 51 |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 11 ✓ “51” | p. 11 ✓ “Clearly, for both income prediction and recidivism prediction tasks, we found that LLM analyses that aligned with the AI recommendation were significantly more likely to be selected on tasks where the AI recommendation was correct than on tasks where the AI recommendation was wrong (proportion tests suggest that 𝑝 < 0.001).” |

*Why est_E91 is the main estimate:* This is the only estimate of the contrast.

### E92 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E92 | main | Table 3, col All Analyses - AI Correct, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 50 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “50” |  |

*Why est_E92 is the main estimate:* This is the only estimate of the arm level.

### E93 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E93 | main | Table 3, col All Analyses - AI Incorrect, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “37” |  |

*Why est_E93 is the main estimate:* This is the only estimate of the arm level.

### E94 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI Correct vs AI Incorrect.

*No estimate mapped.*

### E95 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95 | main | Table 4, col Initial Analysis - AI = Target, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 64 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “64” |  |

*Why est_E95 is the main estimate:* This is the only estimate of the arm level.

### E96 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI ≠ Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96 | main | Table 4, col Initial Analysis - AI ≠ Target, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “23” |  |

*Why est_E96 is the main estimate:* This is the only estimate of the arm level.

### E97 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of initial LLM analysis, for AI = Target vs AI ≠ Target.

*No estimate mapped.*

### E98 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E98 | main | Table 4, col All Analyses - AI = Target, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “69” |  |

*Why est_E98 is the main estimate:* This is the only estimate of the arm level.

### E99 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI ≠ Target.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99 | main | Table 4, col All Analyses - AI ≠ Target, row Recidivism Prediction | Descriptive arm level |  |  |  |  | 15 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “15” |  |

*Why est_E99 is the main estimate:* This is the only estimate of the arm level.

### E100 — In Recidivism Prediction (Experiment 2), Alg versus None on alignment rate of all selected LLM analyses, for AI = Target vs AI ≠ Target.

*No estimate mapped.*

### E101 — In Income Prediction (Experiment 3), Rank versus Seq on decision accuracy, for full sample.

*No estimate mapped.*

### E102 — In Income Prediction (Experiment 3), Rank versus Seq on overreliance, for full sample.

*No estimate mapped.*

### E103 — In Income Prediction (Experiment 3), Rank versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E104 — In Income Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E104 | main | text | Difference in accuracy |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.044 | 0.044 |  |  | p. 10 ✓ “Again, we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in theSeq (income prediction: 𝑝 = 0.044, recidivism prediction: 𝑝 < 0.001) and Rank (income prediction: 𝑝 = 0.032, recidivism prediction: 𝑝 = 0.012) treatments.” |  |

*Why est_E104 is the main estimate:* This is the only estimate of the effect.

### E105 — In Income Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E105 | main | text | Difference in overreliance |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.042 | 0.042 |  |  | p. 10 ✓ “Moreover, we observed that participants in the Alg treatment significantly decreased their overreliance on AI compared to those in the Seq treatment for both the income prediction task (𝑝 = 0.042) and the recidivism prediction task (𝑝 = 0.004).” |  |

*Why est_E105 is the main estimate:* This is the only estimate of the effect.

### E106 — In Income Prediction (Experiment 3), Alg versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E107 — In Income Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E107 | main | text | Difference in accuracy |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.032 | 0.032 |  |  | p. 10 ✓ “Again, we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in theSeq (income prediction: 𝑝 = 0.044, recidivism prediction: 𝑝 < 0.001) and Rank (income prediction: 𝑝 = 0.032, recidivism prediction: 𝑝 = 0.012) treatments.” |  |

*Why est_E107 is the main estimate:* This is the only estimate of the effect.

### E108 — In Income Prediction (Experiment 3), Alg versus Rank on overreliance, for full sample.

*No estimate mapped.*

### E109 — In Income Prediction (Experiment 3), Alg versus Rank on underreliance, for full sample.

*No estimate mapped.*

### E110 — In Recidivism Prediction (Experiment 3), Rank versus Seq on decision accuracy, for full sample.

*No estimate mapped.*

### E111 — In Recidivism Prediction (Experiment 3), Rank versus Seq on overreliance, for full sample.

*No estimate mapped.*

### E112 — In Recidivism Prediction (Experiment 3), Rank versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E113 — In Recidivism Prediction (Experiment 3), Alg versus Seq on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E113 | main | text | Difference in accuracy |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 10 ✓ “Again, we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in theSeq (income prediction: 𝑝 = 0.044, recidivism prediction: 𝑝 < 0.001) and Rank (income prediction: 𝑝 = 0.032, recidivism prediction: 𝑝 = 0.012) treatments.” |  |

*Why est_E113 is the main estimate:* This is the only estimate of the effect.

### E114 — In Recidivism Prediction (Experiment 3), Alg versus Seq on overreliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E114 | main | text | Difference in overreliance |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.004 | 0.004 |  |  | p. 10 ✓ “Moreover, we observed that participants in the Alg treatment significantly decreased their overreliance on AI compared to those in the Seq treatment for both the income prediction task (𝑝 = 0.042) and the recidivism prediction task (𝑝 = 0.004).” |  |

*Why est_E114 is the main estimate:* This is the only estimate of the effect.

### E115 — In Recidivism Prediction (Experiment 3), Alg versus Seq on underreliance, for full sample.

*No estimate mapped.*

### E116 — In Recidivism Prediction (Experiment 3), Alg versus Rank on decision accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E116 | main | text | Difference in accuracy |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.012 | 0.012 |  |  | p. 10 ✓ “Again, we found that participants in the Alg treatment achieved significantly higher accuracy compared to participants in theSeq (income prediction: 𝑝 = 0.044, recidivism prediction: 𝑝 < 0.001) and Rank (income prediction: 𝑝 = 0.032, recidivism prediction: 𝑝 = 0.012) treatments.” |  |

*Why est_E116 is the main estimate:* This is the only estimate of the effect.

### E117 — In Recidivism Prediction (Experiment 3), Alg versus Rank on overreliance, for full sample.

*No estimate mapped.*

### E118 — In Recidivism Prediction (Experiment 3), Alg versus Rank on underreliance, for full sample.

*No estimate mapped.*

### Estimands without a number

- E1: Figure 2 presents the results as bar plots without printing the values.
- E2: Figure 2 presents the results as bar plots without printing the values.
- E3: Figure 2 presents the results as bar plots without printing the values.
- E4: Figure 2 presents the results as bar plots without printing the values.
- E5: Figure 2 presents the results as bar plots without printing the values.
- E6: Figure 2 presents the results as bar plots without printing the values.
- E7: Figure 2 presents the results as bar plots without printing the values.
- E8: Figure 2 presents the results as bar plots without printing the values.
- E9: Figure 2 presents the results as bar plots without printing the values.
- E10: Figure 2 presents the results as bar plots without printing the values.
- E11: Figure 2 presents the results as bar plots without printing the values.
- E12: Figure 2 presents the results as bar plots without printing the values.
- E13: Figure 4 presents the results as bar plots without printing the values.
- E14: Figure 4 presents the results as bar plots without printing the values.
- E15: Figure 4 presents the results as bar plots without printing the values.
- E16: Figure 4 presents the results as bar plots without printing the values.
- E17: Figure 4 presents the results as bar plots without printing the values.
- E18: Figure 4 presents the results as bar plots without printing the values.
- E19: Figure 4 presents the results as bar plots without printing the values.
- E20: Figure 4 presents the results as bar plots without printing the values.
- E21: Figure 4 presents the results as bar plots without printing the values.
- E22: Figure 4 presents the results as bar plots without printing the values.
- E23: Figure 4 presents the results as bar plots without printing the values.
- E24: Figure 4 presents the results as bar plots without printing the values.
- E27: Figure 4 presents the results without values and the text only mentions it was not statistically significant.
- E30: Figure 4 presents the results without values and the text only mentions it was not statistically significant.
- E33: Figure 4 presents the results without values and the text only mentions it was not statistically significant.
- E34: Figure 4 presents the results as bar plots without printing the values.
- E36: Figure 4 presents the results without values and the text only mentions it was not statistically significant.
- E38: Figure 4 presents the results as bar plots without printing the values.
- E53: The text describes the discrepancy between AI = Target and AI ≠ Target subgroups but prints no number or p-value for the comparison.
- E56: The text describes the discrepancy between AI = Target and AI ≠ Target subgroups but prints no number or p-value for the comparison.
- E57: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E58: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E59: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E60: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E61: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E62: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E63: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E64: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E65: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E66: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E67: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E68: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison.
- E69: Figure 4 shows a bar for the outcome but prints no exact number or p-value for this comparison, and it is missing from the list of text p-values.
- E71: The text states the decrease in underreliance was not statistically significant compared to other treatments, but prints no exact number or p-value.
- E74: The text states the decrease in underreliance was not statistically significant compared to other treatments, but prints no exact number or p-value.
- E77: The text states the decrease in underreliance was not statistically significant compared to other treatments, but prints no exact number or p-value.
- E80: The text states the decrease in underreliance was not statistically significant compared to other treatments, but prints no exact number or p-value.
- E83: The text states the difference was not statistically significant but prints no number or p-value.
- E94: The text does not report a test for the difference between AI Correct and AI Incorrect for All Analyses.
- E97: The text does not report a test for the difference between AI = Target and AI ≠ Target.
- E100: The text does not report a test for the difference between AI = Target and AI ≠ Target.
- E101: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E102: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E103: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E106: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E108: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E109: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E110: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E111: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E112: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E115: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E117: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.
- E118: Figure 5 plots the effect but prints no numerical value, and the text reports no test for this pair.

*Pass c was asked in 3 request(s) of 40, 40, 38 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✗) |
| unit_of_analysis | "individual" (p. 4 ✗) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 844 (p. 9 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Three online experiments conducted with Prolific workers across two task types." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Income Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants view a data profile alongside AI predictions and optionally an LLM explanation to make their own binary forecast." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI model's recommendation without any LLM-powered analysis" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "All" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "All LLM-powered analyses presented at once" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Recidivism Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants predict a defendant's recidivism outcome based on profile features and AI assistance." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI model's recommendation without any LLM-powered analysis" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "All" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "All LLM-powered analyses presented at once" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Income Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Experiment 2 introduces novel algorithmic approaches for presenting analyses." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI model's recommendation without any LLM-powered analysis" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "All" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "All LLM-powered analyses presented at once" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Rank" |
| is_baseline | true |
| control_type | "other_ai" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on LIME feature importance ranking" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Alg" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on algorithmic selection to maximize appropriate reliance" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Human-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No AI recommendation and no LLM analysis" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "None" |
| is_baseline | true |
| control_type | "none" (p. 11 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "No comparison" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Recidivism Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Experiment 2 expands with additional experimental setups related to algorithmic sorting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI model's recommendation without any LLM-powered analysis" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "All" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "All LLM-powered analyses presented at once" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Rank" |
| is_baseline | true |
| control_type | "other_ai" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on LIME feature importance ranking" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Alg" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on algorithmic selection to maximize appropriate reliance" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Human-Solo" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No AI recommendation and no LLM analysis" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "None" |
| is_baseline | true |
| control_type | "none" (p. 11 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "No comparison" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Income Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Experiment 3 evaluates fixing interaction rounds while isolating algorithmic sorting properties." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Rank" |
| is_baseline | true |
| control_type | "other_ai" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on LIME feature importance ranking" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Alg" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on algorithmic selection to maximize appropriate reliance" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Recidivism Prediction" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Experiment 3 explores fixed rounds interactions for Recidivism setup." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Seq" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "LLM analysis presented sequentially in random order" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Rank" |
| is_baseline | true |
| control_type | "other_ai" (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on LIME feature importance ranking" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Alg" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "U.S.-based workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "LLM analysis presented sequentially based on algorithmic selection to maximize appropriate reliance" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and random forest model" (p. 2 ✓) |
| ai_role | "ai_advice" (p. 1 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

6 task(s), 26 arm(s), 102 result row(s) (49 reference-arm rows, 102 marked main). Quotes found: 532/536.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3 | C |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T3 | C2 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C2 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.007 | text |
| T3 | C4 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C4 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.041 | text |
| T3 | C5 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C5 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T3 | C |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.028 | text |
| T3 | C2 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C2 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.011 | text |
| T3 | C3 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C3 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.014 | text |
| T3 | C4 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C4 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.034 | text |
| T3 | C5 |  | underreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C5 | underreliance | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T3 | C6 |  | number of interaction rounds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Income prediction, row Seq |
| T3 | C2 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 4.88 | 1.79 |  |  |  | Table 2, col Income prediction, row Seq |
| T3 | C4 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 4.87 | 1.03 |  |  |  | Table 2, col Income prediction, row Rank |
| T3 | T1 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 2.99 | 1.51 |  |  |  | Table 2, col Income prediction, row Alg |
| T3 | C2 |  | number of interaction rounds | full sample |  | reference | ✓ |  | 4.88 | 1.79 |  |  |  | text |
| T3 | T1 | C2 | number of interaction rounds | full sample |  | main | ✓ |  | 2.99 | 1.51 |  |  | <0.001 | text |
| T3 | C4 |  | number of interaction rounds | full sample |  | reference | ✓ |  | 4.87 | 1.03 |  |  |  | text |
| T3 | T1 | C4 | number of interaction rounds | full sample |  | main | ✓ |  | 2.99 | 1.51 |  |  | <0.001 | text |
| T3 | C6 |  | alignment rate of initial LLM analysis | AI Correct |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Income Prediction |
| T3 | T1 | C6 | alignment rate of initial LLM analysis | AI Correct |  | main | ✓ |  | 59.0 |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Income Prediction |
| T3 | C6 |  | alignment rate of initial LLM analysis | AI Incorrect |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Initial Analysis - AI Incorrect, row Income Prediction |
| T3 | T1 | C6 | alignment rate of initial LLM analysis | AI Incorrect |  | main | ✓ |  | 25.0 |  |  |  |  | Table 3, col Initial Analysis - AI Incorrect, row Income Prediction |
| T3 | C6 |  | alignment rate of initial LLM analysis | AI Correct vs AI Incorrect |  | reference | ✓ |  | 25.0 |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Income Prediction |
| T3 | T1 | C6 | alignment rate of initial LLM analysis | AI Correct vs AI Incorrect |  | main | ✓ |  | 59.0 |  |  |  | <0.001 | Table 3, col Initial Analysis - AI Correct, row Income Prediction |
| T3 | C6 |  | alignment rate of all selected LLM analyses | AI Correct |  | reference | ✓ |  |  |  |  |  |  | Table 3, col All Analyses - AI Correct, row Income Prediction |
| T3 | T1 | C6 | alignment rate of all selected LLM analyses | AI Correct |  | main | ✓ |  | 51.0 |  |  |  |  | Table 3, col All Analyses - AI Correct, row Income Prediction |
| T3 | C6 |  | alignment rate of all selected LLM analyses | AI Incorrect |  | reference | ✓ |  |  |  |  |  |  | Table 3, col All Analyses - AI Incorrect, row Income Prediction |
| T3 | T1 | C6 | alignment rate of all selected LLM analyses | AI Incorrect |  | main | ✓ |  | 21.0 |  |  |  |  | Table 3, col All Analyses - AI Incorrect, row Income Prediction |
| T3 | C6 |  | alignment rate of all selected LLM analyses | AI Correct vs AI Incorrect |  | reference | ✓ |  | 21.0 |  |  |  |  | Table 3, col All Analyses - AI Correct, row Income Prediction |
| T3 | T1 | C6 | alignment rate of all selected LLM analyses | AI Correct vs AI Incorrect |  | main | ✓ |  | 51.0 |  |  |  | <0.001 | Table 3, col All Analyses - AI Correct, row Income Prediction |
| T3 | C6 |  | alignment rate of initial LLM analysis | AI = Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Initial Analysis - AI = Target, row Income Prediction |
| T3 | T1 | C6 | alignment rate of initial LLM analysis | AI = Target |  | main | ✓ |  | 66.0 |  |  |  |  | Table 4, col Initial Analysis - AI = Target, row Income Prediction |
| T3 | C6 |  | alignment rate of initial LLM analysis | AI ≠ Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Initial Analysis - AI ≠ Target, row Income Prediction |
| T3 | T1 | C6 | alignment rate of initial LLM analysis | AI ≠ Target |  | main | ✓ |  | 5.0 |  |  |  |  | Table 4, col Initial Analysis - AI ≠ Target, row Income Prediction |
| T3 | C6 |  | alignment rate of all selected LLM analyses | AI = Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col All Analyses - AI = Target, row Income Prediction |
| T3 | T1 | C6 | alignment rate of all selected LLM analyses | AI = Target |  | main | ✓ |  | 64.0 |  |  |  |  | Table 4, col All Analyses - AI = Target, row Income Prediction |
| T3 | C6 |  | alignment rate of all selected LLM analyses | AI ≠ Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col All Analyses - AI ≠ Target, row Income Prediction |
| T3 | T1 | C6 | alignment rate of all selected LLM analyses | AI ≠ Target |  | main | ✓ |  | 11.0 |  |  |  |  | Table 4, col All Analyses - AI ≠ Target, row Income Prediction |
| T4 | C |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.002 | text |
| T4 | C2 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C2 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T4 | C2 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C2 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.013 | text |
| T4 | C4 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C4 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.047 | text |
| T4 | C4 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C4 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T4 | C3 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C3 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T4 | C3 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C3 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T4 | C5 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C5 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T4 | C5 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C5 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T4 | C6 |  | number of interaction rounds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Recidivism prediction, row Seq |
| T4 | C2 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 4.71 | 1.89 |  |  |  | Table 2, col Recidivism prediction, row Seq |
| T4 | C4 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 3.72 | 1.33 |  |  |  | Table 2, col Recidivism prediction, row Rank |
| T4 | T1 | C6 | number of interaction rounds | full sample |  | main | ✓ |  | 2.5 | 1.19 |  |  |  | Table 2, col Recidivism prediction, row Alg |
| T4 | C2 |  | number of interaction rounds | full sample |  | reference | ✓ |  | 4.71 | 1.89 |  |  |  | Table 2, col Recidivism prediction, row Alg |
| T4 | T1 | C2 | number of interaction rounds | full sample |  | main | ✓ |  | 2.5 | 1.19 |  |  | <0.001 | Table 2, col Recidivism prediction, row Alg |
| T4 | C4 |  | number of interaction rounds | full sample |  | reference | ✓ |  | 3.72 | 1.33 |  |  |  | Table 2, col Recidivism prediction, row Alg |
| T4 | T1 | C4 | number of interaction rounds | full sample |  | main | ✓ |  | 2.5 | 1.19 |  |  | <0.001 | Table 2, col Recidivism prediction, row Alg |
| T4 | C6 |  | alignment rate of initial LLM analysis | AI Correct |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of initial LLM analysis | AI Correct |  | main | ✓ |  | 51 |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of initial LLM analysis | AI Incorrect |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Initial Analysis - AI Incorrect, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of initial LLM analysis | AI Incorrect |  | main | ✓ |  | 38 |  |  |  |  | Table 3, col Initial Analysis - AI Incorrect, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of initial LLM analysis | AI Correct vs AI Incorrect |  | reference | ✓ |  | 38 |  |  |  |  | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of initial LLM analysis | AI Correct vs AI Incorrect |  | main | ✓ |  | 51 |  |  |  | <0.001 | Table 3, col Initial Analysis - AI Correct, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of all selected LLM analyses | AI Correct |  | reference | ✓ |  |  |  |  |  |  | Table 3, col All Analyses - AI Correct, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of all selected LLM analyses | AI Correct |  | main | ✓ |  | 50 |  |  |  |  | Table 3, col All Analyses - AI Correct, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of all selected LLM analyses | AI Incorrect |  | reference | ✓ |  |  |  |  |  |  | Table 3, col All Analyses - AI Incorrect, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of all selected LLM analyses | AI Incorrect |  | main | ✓ |  | 37 |  |  |  |  | Table 3, col All Analyses - AI Incorrect, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of initial LLM analysis | AI = Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Initial Analysis - AI = Target, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of initial LLM analysis | AI = Target |  | main | ✓ |  | 64 |  |  |  |  | Table 4, col Initial Analysis - AI = Target, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of initial LLM analysis | AI ≠ Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Initial Analysis - AI ≠ Target, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of initial LLM analysis | AI ≠ Target |  | main | ✓ |  | 23 |  |  |  |  | Table 4, col Initial Analysis - AI ≠ Target, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of all selected LLM analyses | AI = Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col All Analyses - AI = Target, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of all selected LLM analyses | AI = Target |  | main | ✓ |  | 69 |  |  |  |  | Table 4, col All Analyses - AI = Target, row Recidivism Prediction |
| T4 | C6 |  | alignment rate of all selected LLM analyses | AI ≠ Target |  | reference | ✓ |  |  |  |  |  |  | Table 4, col All Analyses - AI ≠ Target, row Recidivism Prediction |
| T4 | T1 | C6 | alignment rate of all selected LLM analyses | AI ≠ Target |  | main | ✓ |  | 15 |  |  |  |  | Table 4, col All Analyses - AI ≠ Target, row Recidivism Prediction |
| T5 | C2 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C2 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.044 | text |
| T5 | C2 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C2 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.042 | text |
| T5 | C4 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C4 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.032 | text |
| T6 | C2 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T1 | C2 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T6 | C2 |  | overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T1 | C2 | overreliance | full sample |  | main | ✓ |  |  |  |  |  | 0.004 | text |
| T6 | C4 |  | decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T1 | C4 | decision accuracy | full sample |  | main | ✓ |  |  |  |  |  | 0.012 | text |

### Checks: 13 failing, 60 warnings

- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 4): "randomly assigned them to one of the two types of tasks and one of the three treatments."
- **fail** `study.unit_of_analysis` quote_not_found: quote not found in the PDF text (p. 4): "randomly assigned them to one of the two types of tasks and one of the three treatments."
- **fail** `tasks[2].arms[6].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "No comparison"
- **fail** `tasks[3].arms[6].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "No comparison"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 844 does not appear in its quote
- **fail** `tasks[2].results[23].stats:mean` number_not_in_quote: mean = 2.99 does not appear in its quote
- **fail** `tasks[2].results[23].stats:sd` number_not_in_quote: sd = 1.51 does not appear in its quote
- **fail** `tasks[2].results[25].stats:mean` number_not_in_quote: mean = 2.99 does not appear in its quote
- **fail** `tasks[2].results[25].stats:sd` number_not_in_quote: sd = 1.51 does not appear in its quote
- **fail** `estimates[E45_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 1): E45_1, E47_1
- **fail** `estimates[E48_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 3): E48_1, E50_1
- **fail** `estimates[est_E86]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 2): est_E86, est_E87, est_E88
- **fail** `estimates[est_E89]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 1, column 1): est_E89, est_E91
- **warn** `estimates[E47_1]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Income Prediction” nor its SE row
- **warn** `estimates[E50_1]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Income Prediction” nor its SE row
- **warn** `estimates[est_E87]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E87]` number_not_in_source_row: mean_ref = 4.71 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E87]` number_not_in_source_row: sd_ref = 1.89 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E88]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E88]` number_not_in_source_row: mean_ref = 3.72 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E88]` number_not_in_source_row: sd_ref = 1.33 is not in the cited row “Alg” nor its SE row
- **warn** `estimates[est_E91]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Recidivism Prediction” nor its SE row
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C on O4
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C on O5
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C on O6
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C2 on O5
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C2 on O6
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C3 on O4
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C3 on O5
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C3 on O6
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C4 on O5
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C4 on O6
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C5 on O4
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C5 on O5
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C5 on O6
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C6 on O1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C6 on O3
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C6 on O2
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C on O4
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C on O5
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C on O6
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C2 on O5
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C2 on O6
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C3 on O4
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C3 on O5
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C3 on O6
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C4 on O5
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C4 on O6
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C5 on O4
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C5 on O5
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C5 on O6
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C6 on O1
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C6 on O3
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C6 on O2
- **info** `estimates[E45_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E46_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E47_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E48_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E49_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E50_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E51_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E52_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E54_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E55_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E89]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E90]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E91]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E92]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E93]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E95]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E96]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E98]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E99]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 7 of 7; outcomes 6 of 6
- estimands: 118 in both runs, 0 only here, 0 only in r2
- estimates: 53 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 24/24, arms 186/208
- design cells over 0 runs and the primary: 216 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[2].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[2].arms[6].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also other (1)
- `tasks[2].arms[6].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[3].arms[6].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also other (1)
- `tasks[3].arms[6].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[4].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[5].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
