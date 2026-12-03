# The abstract's claims — ChatGPT Access and Writing Skill: A Bayesian Reanalysis of an Online Randomized Experiment (ndf7074ede80)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 5,793 input and 5,663 output tokens, about $0.08. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–6 (5,479 characters, ending at heading: Theoretical Background), 34 sentences.

10 sentences, 3 results: 3 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 3 exact, 0 consistent, 0 partial, 0 none; 11/11 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative writing tools are entering professional work, and their effects differ across people. |  |  |  |  |  |  |
| A2 | method | I reanalyze a published online randomized experiment in which college-educated professionals in six writing-intensive occupations completed two incentivized writing tasks, and a randomly assigned half were given access to ChatGPT before the second task (Noy & Zhang, 2023a). | six, two, half |  |  |  |  |  |
| A3 | background | I ask whether access weakens the link between first-task and second-task writing grades, whether that weakening is stronger for writing than for content, whether access narrows differences between people more for originality than for writing quality, and how access relates to felt effectiveness and enjoyment on the task. |  |  |  |  |  |  |
| A4 | method | Grades and ratings are standardized; the analysis plan, fixed beforehand, retests hypotheses already tested on these data. |  |  |  |  |  |  |
| A5 | method | Bayesian regression models with weakly informative priors are fit to the linear and convex incentive conditions. |  |  |  |  |  |  |
| A6 | method | Each estimate is a posterior median with a 95% equal-tailed credible interval and the posterior probability of the predicted direction, P(direction), with no decision cutoffs. | 95% |  |  |  |  |  |
| A7 | result | Under access, second-task writing grades depended less on first-task grades, −0.159 [−0.317, −0.002], with P(direction) = .976; the data did not distinguish content from writing interactions, or originality from writing spread ratios. | −0.159, −0.317, −0.002, .976 |  | est_1_1, est_2_1, est_3_1 | exact | −0.159 (abstract): exact in est_1_1.effect_reported; −0.317 (abstract): exact in est_1_1.ci_low; −0.002 (abstract): exact in est_1_1.ci_high | −0.159 is the effect of ChatGPT access on the dependence of second-task writing grades on first-task grades in est_1_1 (note: States multiple findings: one on grade dependence and null results on interactions and spread ratios.) |
| A8 | result | Access was associated with higher enjoyment (0.44 [0.29, 0.60]); felt effectiveness was 0.12 [−0.06, 0.29], P(direction) = .905. | 0.44, 0.29, 0.60, 0.12, −0.06, 0.29, .905 |  | est_6_1, est_4_1 | exact | 0.44 (abstract): exact in est_6_1.effect_reported; 0.29 (abstract): exact in est_6_1.ci_low; 0.60 (abstract): exact in est_6_1.ci_high; 0.12 (abstract): exact in est_4_1.effect_reported; −0.06 (abstract): exact in est_4_1.ci_low | 0.44 is the effect of ChatGPT access on enjoyment in est_6_1; 0.12 is the effect on felt effectiveness in est_4_1 (note: States two findings: one on enjoyment and one on felt effectiveness.) |
| A9 | result | After a disclosed code correction, two-month workplace use of ChatGPT, the secondary outcome, was 13.4 [3.0, 23.5] percentage points higher under access. | 13.4, 3.0, 23.5 |  | est_8_1 | exact | 13.4 (abstract): exact in est_8_1.effect_reported; 3.0 (abstract): exact in est_8_1.ci_low; 23.5 (abstract): exact in est_8_1.ci_high | 13.4 is the effect of ChatGPT access on workplace adoption of ChatGPT in est_8_1 |
| A10 | implication | For organizations, results suggest one structured encounter was associated with higher enjoyment and followed by more use at work. | one |  |  |  |  |  |

## Main estimates no claim rests on

- est_5_1: In T1, T1 versus C on O4, for first-essay overall grade. — −0.11 (Table 3, col Mdn [95% CrI], row H4: condition × first-essay overall grade)
- est_7_1: In T1, T1 versus C on O5, for first-essay overall grade. — 0.04 (Table 3, col Mdn [95% CrI], row H5: condition × first-essay overall grade)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1_1 | main | In T1, T1 versus C on O1, for first-task writing grade. | −0.159 | A7 |
| est_2_1 | main | In T1, T1 versus C on O2. | −0.01 | A7 |
| est_3_1 | main | In T1, T1 versus C on O3. | −0.01 | A7 |
| est_6_1 | main | In T1, T1 versus C on O5. | 0.44 | A8 |
| est_4_1 | main | In T1, T1 versus C on O4. | 0.12 | A8 |
| est_8_1 | main | In T1, T1 versus C on O6, at two-month follow-up. | 13.4 | A9 |
