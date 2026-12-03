# Split extraction, a trial — The effects of generative AI’s human-like competencies on clinical decision-making (nd7069c4be5f)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 192,304 input and 80,639 output tokens, about $1.35. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical Decision Augmentation Task | Participants diagnosed two clinical cases, making an initial decision, and a final decision after receiving genAI advice. | novice physicians | p. 14 ✓ “In each segment, participants were asked to make an initial diagnostic decision about the presented clinical case by choosing one of the four options.” |
| T2 | Manipulation Check Study | A separate study evaluating perceived anthropomorphism of the generated AI advice. | novice physicians | p. 18 ✓ “To validate participants’ perceived anthropomorphism, we conducted a 2 × 2 between-subject manipulation check study with 40 novice physicians from Prolific.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Non-anthropomorphic genAI | Non-anthropomorphic genAI advice | novice physicians |  |  | p. 14 ✓ “Similarly, we fine-tuned a third LLM to generate advice in a non-anthropomorphic and concise manner and yet another to generate non-anthropomorphic, elaborate advice.” |
| T1 | T1 |  |  | Anthropomorphic genAI | Anthropomorphic genAI advice | novice physicians |  |  | p. 15 ✓ “For the anthropomorphic conditions, we developed prompt templates to generate verbal and non-verbal anthropomorphic cues in both sections.” |
| C2 | T1 | yes | other_ai | Concise advice | Concise genAI advice | novice physicians |  |  | p. 15 ✓ “while in the concise advice conditions, 25-word advice was generated with minimal use of these argumentative statements.” |
| T2 | T1 |  |  | Elaborate advice | Elaborate genAI advice | novice physicians |  |  | p. 15 ✓ “In the elaborate advice conditions, we used prompt templates to generate approximately 100-word diagnostic advice, including claims, data, and warrants” |
| C3 | T1 | yes | no_ai_prior | Pre-advice decision | Initial decision without AI advice | novice physicians |  |  | p. 21 ✓ “Prior to receiving diagnostic advice, physicians’ decision accuracy was approximately 55%.” |
| T3 | T1 |  |  | Post-advice decision (pooled) | Final decision with AI advice (pooled across all AI conditions) | novice physicians | 368 | p. 16 ✓ “Thus, our main analyses incorporated a sample size of N = 368 participants” | p. 21 ✓ “When being augmented with incorrect genAI advice, physicians’ decision accuracy decreased by 37%, while their decision accuracy increased by 50% when being augmented with correct genAI advice.” |
| C4 | T1 | yes | none | No comparison (descriptive baseline) | No comparison (descriptive) | novice physicians |  |  | p. 7 ✓ “These outcomes can be broadly categorised as AI reliance or self-reliance, based on whether the physicians follow AI advice or rely on themselves” |
| C5 | T2 | yes | other_ai | MC Non-anthropomorphic genAI | Non-anthropomorphic genAI advice | novice physicians |  |  | p. 18 ✓ “Results on analysing anthropomorphism indicate that participants perceived significantly higher levels of anthropomorphism within the anthropomorphic treatment conditions as compared to the non-anthropomorphic condition” |
| T4 | T2 |  |  | MC Anthropomorphic genAI | Anthropomorphic genAI advice | novice physicians |  |  | p. 18 ✓ “To summarise, our manipulation check study confirms that our anthropomorphic fine-tuned genAI systems elicit significantly higher perceptions of anthropomorphism in participants than our non-anthropomorphic fine-tuned genAI systems.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_trust | Trust in the genAI system | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using a 3-item Likert scale | p. 16 ✓ “measured participants’ self-reported trust in the genAI system using a 3-item Likert scale” |
| out_cogload | Perceived cognitive load | 7-point Likert scale | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale | p. 17 ✓ “Participants were asked to rate their perceived cognitive load when using the genAI system on a 7-point Likert scale” |
| out_accuracy | Decision accuracy | Percentage | up | performance | pass_rate | productivity_quality | worker | Comparison of participant's diagnostic decision against the correct diagnosis | p. 13 ✓ “To make a correct diagnostic decision, both the participants and the clinical genAI systems must use logical reasoning on the presented textual patient information.” |
| out_reliance | AI reliance | Switch fraction | neutral | behaviour |  | adoption_usage | worker | Binary behavioural metric of whether initial decision was adjusted to match AI advice | p. 16 ✓ “We quantified AI reliance as 1 if a participant’s initial decision disagreed with the genAI’s advice and the participant’s final decision agreed with the genAI’s advice.” |
| out_correct_ai_reliance | Correct AI Reliance | Percentage | up | behaviour |  | adoption_usage | worker | Binary measure of following correct AI advice after incorrect initial decision | p. 7 ✓ “Correct AI Reliance occurs when physicians follow correct AI advice after an initial incorrect decision.” |
| out_underreliance | Underreliance | Percentage | down | behaviour |  | adoption_usage | worker | Binary measure of failing to follow correct AI advice after incorrect initial decision | p. 7 ✓ “failing to follow correct AI advice despite an initial incorrect decision (Underreliance)” |
| out_overreliance | Overreliance | Percentage | down | behaviour |  | adoption_usage | worker | Binary measure of following incorrect AI advice after a correct initial decision | p. 7 ✓ “following incorrect AI advice despite an initial correct decision (Overreliance)” |
| out_correct_self_reliance | Correct Self-Reliance | Percentage | up | behaviour |  | adoption_usage | worker | Binary measure of neglecting incorrect AI advice when initial decision was correct | p. 7 ✓ “Correct Self-Reliance, on the other hand, refers to cases in which the physicians’ initial decision is correct and they neglect incorrect AI advice.” |
| out_perc_anthro | Perceived Anthropomorphism | Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported through a four-item Likert scale | p. 18 ✓ “We measured perceived anthropomorphism through a four-item Likert scale, including measures such as the emotional expressiveness of the genAI advice.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_anthro | T1 | T1 vs C | out_trust | full sample |  | ai_variant |  | Table 4, Figure 4 | In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Trust in the genAI system | p. 18 ✓ “A pairwise t-test reveals significant mean differences in trust between non-anthropomorphic and anthropomorphic genAI” |
| est_trust_elaboration | T1 | T2 vs C2 | out_trust | full sample |  | ai_variant |  | Table 4, Figure 4 | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system | p. 18 ✓ “a pairwise comparison between elaborate and concise advice shows significant mean differences in trust” |
| est_cogload_anthro | T1 | T1 vs C | out_cogload | full sample |  | ai_variant |  | Table B1, Table 4 | In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Perceived cognitive load | p. 19 ✓ “anthropomorphic clinical genAI systems significantly induce less cognitive load compared to non-anthropomorphic ones” |
| est_cogload_elaboration | T1 | T2 vs C2 | out_cogload | full sample |  | ai_variant |  | Table 4 | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Perceived cognitive load | p. 19 ✓ “To test H4, we incorporate advice elaboration in an ordinal regression model, controlling for gender and age.” |
| est_trust_elaboration_lownfc | T1 | T2 vs C2 | out_trust | low need for cognition |  | ai_variant |  | Table C1 | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for low need for cognition | p. 20 ✓ “The simple slope of advice elaboration on trust is not significant at low levels of need for cognition” |
| est_trust_elaboration_highnfc | T1 | T2 vs C2 | out_trust | high need for cognition |  | ai_variant |  | Table C1 | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition | p. 20 ✓ “but significant at high levels of need for cognition” |
| est_trust_elaboration_intnfc | T1 | T2 vs C2 | out_trust | high need for cognition vs low need for cognition |  | interaction |  | Table C1, Figure 5, Table 4 | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition vs low need for cognition | p. 20 ✓ “The results of Model 1 and Model 2 indicate a significant moderating effect (p < 0.05), aligning with H5.” |
| est_reliance_anthro | T1 | T1 vs C | out_reliance | full sample |  | ai_variant |  |  | In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on AI reliance | p. 20 ✓ “We find no direct effect of anthropomorphism on AI reliance (99% CI: [-0.457, 0.330])” |
| est_reliance_elaboration | T1 | T2 vs C2 | out_reliance | full sample |  | ai_variant |  |  | In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on AI reliance | p. 20 ✓ “and no direct effect of advice elaboration on AI reliance (99% CI: [-0.496, 0.309]).” |
| est_accuracy_prepost | T1 | T3 vs C3 | out_accuracy | full sample |  | pre_vs_post |  |  | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus Pre-advice decision on Decision accuracy | p. 21 ✓ “When being augmented with diagnostic genAI advice, their augmented decision accuracy improved to 61%.” |
| est_reliance_descriptive | T1 | T3 vs C4 | out_reliance | full sample |  | other |  |  | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on AI reliance | p. 21 ✓ “In total, physicians relied on the diagnostic advice of the clinical genAI system for their final decision in 375 cases (50.9%).” |
| est_correctselfreliance_desc | T1 | T3 vs C4 | out_correct_self_reliance | full sample |  | other |  | Table 3 | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct Self-Reliance | p. 21 ✓ “Table 3 provides an overview of the respective reliance outcomes.” |
| est_overreliance_desc | T1 | T3 vs C4 | out_overreliance | full sample |  | other |  | Table 3 | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Overreliance | p. 21 ✓ “Table 3 provides an overview of the respective reliance outcomes.” |
| est_correctaireliance_desc | T1 | T3 vs C4 | out_correct_ai_reliance | full sample |  | other |  | Table 3 | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct AI Reliance | p. 21 ✓ “Table 3 provides an overview of the respective reliance outcomes.” |
| est_underreliance_desc | T1 | T3 vs C4 | out_underreliance | full sample |  | other |  | Table 3 | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Underreliance | p. 21 ✓ “Table 3 provides an overview of the respective reliance outcomes.” |
| est_mc_anthro | T2 | T4 vs C5 | out_perc_anthro | full sample |  | ai_variant |  |  | In Manipulation Check Study, MC Anthropomorphic genAI versus MC Non-anthropomorphic genAI on Perceived Anthropomorphism | p. 18 ✓ “A two-way analysis of covariance (ANCOVA), controlling for participants’ age and gender, shows a significant main effect for anthropomorphism on participants’ perceived anthropomorphism” |

## b. The exhibits as printed

### Table 1 (p. 7) — Conceptualisation of reliance in clinical-augmented decisions (cf. Schemmer, Kuehl, et al. ( 2023 )).

Cells found on the page: 0/0 (empty).

| Physicians’ Initial Decision | AI Advice | Physicians’ Final Decision Correct | Physicians’ Final Decision Incorrect |
|---|---|---|---|
| Correct | Incorrect | Correct Self-Reliance: Physicians neglect incorrect AI advice | Overreliance: Physicians follow incorrect AI advice |
| Incorrect | Correct | Correct AI Reliance: Physicians follow correct AI advice | Underreliance: Physicians neglect correct AI advice |

### Table 2 (p. 17) — Participants’ characteristics and control variables.

Cells found on the page: 59/59 (table_cells).

| Variable | Value | N = 368 | % | Variable | Value | N = 368 | % |
|---|---|---|---|---|---|---|---|
| AI Familiarity | Very unfamiliar | 5 | 1.4 | Clinical Domain Knowledge | No knowledge | 0 | 0.0 |
|  | Unfamiliar | 5 | 1.4 |  | Very limited knowledge | 3 | 0.8 |
|  | Somewhat unfamiliar | 23 | 6.3 |  | Limited knowledge | 18 | 4.9 |
|  | Moderately familiar | 66 | 17.9 |  | Moderate knowledge | 91 | 24.7 |
|  | Somewhat familiar | 116 | 31.5 |  | Proficient knowledge | 129 | 35.1 |
|  | Familiar | 115 | 31.3 |  | Advanced knowledge | 106 | 28.8 |
|  | Very familiar | 38 | 10.3 |  | Expert knowledge | 21 | 5.7 |
| Initial Trust in AI | Strongly distrust | 7 | 1.9 | Clinical Working Experience | No experience | 64 | 17.4 |
|  | Distrust | 18 | 4.9 |  | Less than 1 year | 76 | 20.7 |
|  | Somewhat distrust | 48 | 13.0 |  | 1–2 years | 83 | 22.6 |
|  | Neutral | 84 | 22.8 |  | 3–5 years | 104 | 28.3 |
|  | Somewhat trust | 139 | 37.8 |  | 6–10 years | 25 | 6.8 |
|  | Trust | 64 | 17.4 |  | Over 10 years | 16 | 4.3 |
|  | Strongly trust | 8 | 2.2 |  |  |  |  |

### Table 3 (p. 22) — Physicians’ appropriate and inappropriate reliance outcomes.

Cells found on the page: 4/4 (table_cells).

| Physician’s Initial Decision | Diagnostic AI Advice | Physician’s Final Decision Correct | Physician’s Final Decision Incorrect |
|---|---|---|---|
| Correct | Incorrect | Correct Self-Reliance: 28.2% | Overreliance: 39.2% |
| Incorrect | Correct | Correct AI Reliance: 51.6% | Underreliance: 6.8% |

### Table 4 (p. 22) — Summary of hypotheses and results.

Cells found on the page: 12/12 (table_cells).

| Hypotheses | Key Findings | Results |
|---|---|---|
| H1 : Individuals exhibit lower trust in anthropomorphic genAI systems compared to non- anthropomorphic genAI systems. | Anthropomorphic genAI systems lead to lower levels of trust in the advisor. | Supported ( p < 0.01) |
| H2 : Individuals show lower cognitive load for anthropomorphic genAI systems compared to non- anthropomorphic genAI systems. | Anthropomorphic genAI systems result in a lower cognitive load for individuals. | Supported ( p < 0.05) |
| H3 : Individuals exhibit higher trust in genAI systems that generate elaborate advice compared to concise advice. | Individuals trust genAI systems more when receiving elaborate advice. | Supported ( p < 0.001) |
| H4 : Individuals show higher cognitive load for genAI systems that generate elaborate advice compared to concise advice. | Individuals showed no difference in cognitive load when comparing elaborate and concise advice. | Rejected |
| H5 : Advice elaboration has a greater effect on changes in trust for individuals with a high need for cognition compared to those with a low need for cognition. | Individuals’ need for cognition moderates the levels of trust in the genAI system. | Marginally Supported ( p = 0.061) |
| H6a,b : Individuals’ trust mediates the effect of anthropomorphism (a) and advice elaboration (b) on the extent to which individuals rely on genAI systems. | Although anthropomorphism and advice elaboration do not directly influence reliance, trust serves as a mediator in this relationship. | Supported ( p < 0.01) |
| H7a,b : Individuals’ cognitive load mediates the effect of anthropomorphism (a) and advice elaboration (b) on the extent to which individuals rely on genAI systems. | There is not enough evidence to support the hypothesis. | Rejected |

### Table B1 (p. 39) — Regression Model results for cognitive load and control variables.

Cells found on the page: 27/27 (table_cells).

| Model | Coefficients | Estimate | SE | 95% CI [LL; UL] | p-value |
|---|---|---|---|---|---|
| Model 1 | Anthropomorphism | -0.3010 | 0.1300 | [-0.5570; -0.0460] | 0.021 |
| Model 2 | Anthropomorphism | -0.2840 | 0.1310 | [-0.5400; -0.0280] | 0.03 |
|  | Gender | -0.2130 | 0.1300 | [-0.4690; 0.0420] | 0.102 |
| Model 3 | Anthropomorphism | -0.2700 | 0.1310 | [-0.5260; -0.0140] | 0.039 |
|  | Gender | 0.2030 | 0.1310 | [-0.053; 0.4590] | 0.121 |
|  | Age | 0.0220 | 0.0080 | [0.0060; 0.0380] | 0.006 |

### Table C1 (p. 39) — Regression Model results for need for cognition as moderator and control variables.

Cells found on the page: 60/60 (table_cells).

| Model | Coefficients | Estimate | SE | 95% CI [LL; UL] | p-value |
|---|---|---|---|---|---|
| Model 1 | Intercept | 4.6076 | 0.4711 | [3.6827; 5.5324] | <0.001 |
|  | Advice Elaboration | -0.1531 | 0.2976 | [-0.7372; 0.4311] | 0.6071 |
|  | Need for Cognition | -0.5116 | 0.2971 | [-1.0948; 0.0717] | 0.0855 |
|  | Advice Elaboration*Need for Cognition | 0.3721 | 0.1882 | [0.0026; 0.7416] | 0.0484 |
| Model 2 | Intercept | 4.0399 | 0.4810 | [3.0956; 4.9841] | <0.001 |
|  | Advice Elaboration | -0.2845 | 0.2951 | [-0.8639; 0.2950] | 0.3355 |
|  | Need for Cognition | -0.5850 | 0.2937 | [-1.1616; -0.0084] | 0.0468 |
|  | Age | 0.0257 | 0.0058 | [0.0144; 0.0370] | <0.001 |
|  | Gender | 0.1327 | 0.0938 | [-0.0514; 0.3169] | 0.1574 |
|  | Advice Elaboration*Need for Cognition | 0.4157 | 0.1862 | [0.0502; 0.7812] | 0.0259 |
| Model 3 | Intercept | 3.4552 | 0.5433 | [2.3886; 4.5219] | <0.001 |
|  | Advice Elaboration | -0.1628 | 0.2990 | [-0.7499; 0.4243] | 0.5863 |
|  | Need for Cognition | -0.5167 | 0.2944 | [-1.0946; 0.0613] | 0.0797 |
|  | Age | 0.0257 | 0.0057 | [0.0144; 0.0370] | <0.001 |
|  | Gender | 0.0856 | 0.0958 | [-0.1025; 0.2736] | 0.3719 |
|  | AI Familiarity | 0.0916 | 0.0400 | [0.0131; 0.1701] | 0.0223 |
|  | Advice Elaboration*Need for Cognition | 0.3515 | 0.1877 | [-0.0171; 0.7200] | 0.0616 |

### Figure 1 (p. 8) — Theoretical research model and hypotheses.

Diagram illustrating theoretical research model without estimated numerical values.

### Figure 2 (p. 13) — Experimental procedure and treatment conditions.

Flowchart representing the steps and groups in the experiment.

### Figure 3 (p. 15) — Design and exemplary manipulation of genAI advice.

An illustration of how genAI advice is designed and structured.

### Figure 4 (p. 18) — Trust per treatment condition.

A chart showing trust levels for each treatment group; printed numerical values not extracted.

### Figure 5 (p. 20) — Moderation effect of individuals’ need for cognition on trust (marginal significant).

A plot depicting the moderation effect without specific explicit numerical text provided.

### Figure 6 (p. 21) — Likelihood of relying on GenAI advice or oneself as a function of trust.

Graphical illustration without explicitly extracted printed numbers.

### Figure 7 (p. 24) — The uncanny valley of human-likeness of AI-generated advice (cf. Mori, 1970 ).

Conceptual plot of the uncanny valley curve applied to AI advice.

### Figure A1 (p. 38) — Correct advice used in the experiment across treatment conditions.

Exemplary text structures of correct advice manipulations.

### Figure A2 (p. 38) — Incorrect advice used in the experiment across treatment conditions.

Exemplary text structures of incorrect advice manipulations.

### Numbers stated in the text

- p. 13 ✓ “To test our hypotheses, we conducted a 2 × 2 between-subjects full-factorial online experiment, manipulating anthropomorphism ( anthropomorphic genAI vs. non-anthropomorphic genAI ) and advice elaboration ( elaborate advice vs. concise advice ).” — Study design
- p. 13 ✓ “Participants were presented with a 90-word clinical patient case and had to decide on one of the four possible diagnoses.” — Experimental decision task
- p. 14 ✓ “In the first segment, participants were tasked with diagnosing the most likely location of intestinal bleeding using the patient case information of a 70-year-old man.” — Patient case details
- p. 14 ✓ “In the second segment, participants had to diagnose the most likely central nervous system disorder of a 25-year-old man, augmented with correct genAI advice.” — Second patient case details
- p. 15 ✓ “To prepare the data, we followed OpenAI’s fine-tuning recommendations by randomly sampling 50 questions for training and 10 questions for validation from the MedQA dataset for each model (OpenAI, 2023 ).” — Fine-tuning sample sizes
- p. 15 ✓ “In the elaborate advice conditions, we used prompt templates to generate approximately 100-word diagnostic advice, including claims, data, and warrants, while in the concise advice conditions, 25-word advice was generated with minimal use of these argumentative statements.” — Advice word counts
- p. 16 ✓ “Our study took approximately 8 minutes to complete, and participants received a base payment of £1.” — Study duration and payment
- p. 16 ✓ “In addition, their final decision was incentivised, with participants receiving an additional £0.15 as a bonus payment if their final decision was correct, resulting in a maximum hourly wage of £9.75.” — Bonus payment and maximum wage
- p. 16 ✓ “We began recruiting in November 2023 and enrolled 391 globally distributed participants via Prolific.” — Participant enrollment
- p. 16 ✓ “Additionally, we required a minimum 95% approval rate on Prolific and excluded individuals who had participated in any of our previous studies, such as the pre-test and manipulation check study, to maintain the integrity of our sample.” — Participant screening criteria
- p. 16 ✓ “Of the 391 recruited participants, we excluded 23: one for failing the attention check and 22 due to being temporal outliers (completion time <4 minutes).” — Participant exclusions
- p. 16 ✓ “Thus, our main analyses incorporated a sample size of N = 368 participants (49.5% women, Mage = 27.61), resulting in 736 augmented clinical augmented decisions to analyse.” — Final sample size and demographics
- p. 16 ✓ “This analysis resulted in a minimum sample size of 342 to detect medium effects of Cohen’s f = 0.25 and a power of 0.98 ( α = 0.01), similar to prior studies (Daschner & Obermaier, 2022 ).” — Power analysis requirements
- p. 16 ✓ “We quantified AI reliance as 1 if a participant’s initial decision disagreed with the genAI’s advice and the participant’s final decision agreed with the genAI’s advice.” — AI reliance coding
- p. 18 ✓ “To validate participants’ perceived anthropomorphism, we conducted a 2 × 2 between-subject manipulation check study with 40 novice physicians from Prolific.” — Manipulation check sample
- p. 18 ✓ “A two-way analysis of covariance (ANCOVA), controlling for participants’ age and gender, shows a significant main effect for anthropomorphism on participants’ perceived anthropomorphism (F(1, 34) = 125.37, p < 0.001, partial η2 = 0.787), no significant main effect for advice elaboration (F(1, 34) = 0.099, p = 0.75, partial η2 = 0.003) and no significant interaction between anthropomorphism and advice elaboration (F(1, 34) = 1.92, p = 0.17, partial η2 = 0.054).” — Manipulation check stats
- p. 18 ✓ “Results on analysing anthropomorphism indicate that participants perceived significantly higher levels of anthropomorphism within the anthropomorphic treatment conditions as compared to the non-anthropomorphic condition (Manthropomorphic = 5.46, SDanthropomorphic = 1.03; Mnon-anthropomorphic = 1.75, SDnon-anthropomorphic = 1.17; t(38) = 10.623, p < 0.001).” — Perceived anthropomorphism scores
- p. 18 ✓ “The results show a significant main effect for anthropomorphism on trust (F (1, 735) = 9.571, p = 0.002, partial η2 = 0.013) and a significant main effect for advice elaboration on trust (F(1, 735) = 15.683, p < 0.001, partial η2 = 0.021).” — Main effects on trust
- p. 18 ✓ “A pairwise t-test reveals significant mean differences in trust between non- anthropomorphic and anthropomorphic genAI (Mnon-anthropomorphic = 4.59, SDnon-anthropomorphic = 1.20; Manthropomorphic = 4.29, SDanthropomorphic = 1.35; t(734) = −3.12, p = 0.002), supporting H1.” — Trust means for anthropomorphism
- p. 18 ✓ “Further, a pairwise comparison between elaborate and concise advice shows significant mean differences in trust (Melaborate = 4.64, SDelaborate = 1.26; Mconcise = 4.24, SDconcise = 1.29; t(734) = −4.29, p < 0.001), thereby supporting H3.” — Trust means for elaboration
- p. 19 ✓ “In our initial regression model, we incorporate anthropomorphism to determine its impact on cognitive load, revealing a significant effect (R2Nagelkerke = 0.007; χ2(1, N = 736) = 5.347, p = 0.021).” — Cognitive load initial regression
- p. 19 ✓ “Subsequently, we refined our model to include the covariate gender, which slightly improved the model’s explanatory power and significance (R2Nagelkerke = 0.011; χ2(2, N = 736) = 8.009, p = 0.018).” — Cognitive load regression with gender
- p. 19 ✓ “In a third model, we incorporate both gender and age as covariates (R2Nagelkerke = 0.020; χ2(3, N = 736) = 14.535, p = 0.002), indicating that anthropomorphic clinical genAI systems significantly induce less cognitive load compared to non-anthropomorphic ones (B = −0.270, SE = 0.131, 95% CI [−0.526; −0.140], p = 0.039).” — Cognitive load regression with gender and age
- p. 19 ✓ “The third model, however, results in significant discrepancies ( χ2(579, N = 736) = 775.96, p < 0.001).” — Discrepancies in third model
- p. 19 ✓ “Consequently, to assess the reliability of our findings, we use Kendall’s Tau-b as a robustness test, revealing significant differences in cognitive load between anthropomorphic and non-anthropomorphic clinical genAI systems ( τb = 0.075, p = 0.021, median-anthropomorphic = 3, mediannon-anthropomorphic = 4), supporting H2.” — Kendall's Tau-b test for cognitive load
- p. 19 ✓ “To test H5, we perform bootstrap moderation analyses with 5,000 samples and 95% confidence intervals to estimate the conditional effects while controlling for age, gender, and AI familiarity (Hayes ( 2017 ), PROCESS Model 1).” — Bootstrap moderation analysis parameters
- p. 20 ✓ “The simple slope of advice elaboration on trust is not significant at low levels of need for cognition (b = 0.1887, SE = 0.137, p = 0.1618, Model 3) but significant at high levels of need for cognition (b = 0.5401, SE = 0.1318, p < 0.001, Model 3).” — Simple slopes for need for cognition
- p. 20 ✓ “We estimate the indirect effects of the mediation analyses via bootstrapping with 5000 samples and 99% confidence intervals (PROCESS by Hayes ( 2017 ), Model 4), controlling for age, gender, and AI familiarity.” — Mediation analysis bootstrapping parameters
- p. 20 ✓ “We find no direct effect of anthropomorphism on AI reliance (99% CI: [−0.457, 0.330]) and no direct effect of advice elaboration on AI reliance (99% CI: [−0.496, 0.309]).” — Direct effects on AI reliance
- p. 20 ✓ “However, we find significant indirect effects of anthropomorphism on AI reliance through trust (99% CI: [0.015, 0.223], b = 0.1027, SE = 0.0406) and advice elaboration on AI reliance through trust (99% CI: [0.0435, 0.2646], b = 0.1357, SE = 0.0422), supporting H6a and H6b.” — Indirect effects on AI reliance through trust
- p. 20 ✓ “The results indicate a significant effect of trust on AI reliance (R2Nagelkerke = 0.054; χ2(1, N = 736) = 30.407, p < .001) and a significant effect of trust on self-reliance (R2Nagelkerke = 0.231; χ2(1, N = 736) = 113.969, p < .001).” — Effect of trust on reliance types
- p. 21 ✗ “As trust levels increase, there is a corresponding increase in AI reliance (OR = 1.383, 99% CI [1.183, 1.616], p < .001, SE = 0.061) and a decrease in self-reliance (OR = 0.430, 99% CI [0.342, 0.541], p < .001, SE = 0.089).” — Trust increase relationship with reliance
- p. 21 ✓ “Furthermore, our results indicate a significant negative relationship between trust and underreliance (R2Nagelkerke = 0.051; χ2(1, N = 368) = 7.474, p = 0.006) and a significant negative relationship between trust correct self-reliance (R2Nagelkerke = 0.323; χ2(1, N = 368) = 93.860, p < 0.001).” — Negative relationship between trust and underreliance
- p. 21 ✓ “This relationship delineates that an increase in trust inversely affects underreliance (OR = 0.643, 99% CI [0.425, 0.972], p = .006, SE = 0.160) and correct self-reliance (OR = 0.367, 99% CI [0.266, 0.507], p < .001, SE = 0.125).” — Trust effect on underreliance odds ratios
- p. 21 ✓ “The results of the fifth regression model indicate a significant effect of trust on overreliance (R2Nagelkerke = 0.083; χ2(1, N = 368) = 23.308, p < 0.001), indicating a positive relationship between both variables (OR = 1.501, 99% CI [1.196, 1.883], p < .001, SE = 0.088).” — Trust effect on overreliance
- p. 21 ✓ “In total, physicians relied on the diagnostic advice of the clinical genAI system for their final decision in 375 cases (50.9%).” — Overall AI reliance rate
- p. 21 ✓ “Prior to receiving diagnostic advice, physicians’ decision accuracy was approximately 55%.” — Initial decision accuracy
- p. 21 ✓ “When being augmented with diagnostic genAI advice, their augmented decision accuracy improved to 61%.” — Augmented decision accuracy
- p. 21 ✓ “When being augmented with incorrect genAI advice, physicians’ decision accuracy decreased by 37%, while their decision accuracy increased by 50% when being augmented with correct genAI advice.” — Change in accuracy based on advice correctness
- p. 21 ✓ “To test H7a, we perform a bootstrap mediation analysis with 5,000 samples and a 95% confidence interval to determine whether the relationship between anthropomorphism and AI reliance is mediated by physicians’ cognitive load (Hayes ( 2017 ), Model 4).” — Bootstrap mediation analysis for cognitive load
- p. 23 ✓ “Our findings demonstrate a 6% improvement in physicians’ decision accuracy when augmented with clinical genAI systems, without significant differences across treatment conditions.” — Overall improvement in accuracy
- p. 23 ✓ “Although our results suggest that physicians were generally more likely to rely appropriately than inappropriately on the augmented diagnostic advice, we highlight that 39% of the decisions made by physicians still resulted in inappropriate overreliance.” — Rate of inappropriate overreliance

## c. The estimates mapped to the estimands

### est_trust_anthro — In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Trust in the genAI system

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_anthro_1 | main | text | Pairwise t-test |  | 4.59 | 1.2 |  | 4.29 | 1.35 | 736 |  |  |  |  |  |  | 0.002 | 0.002 | t(734) = −3.12 |  | p. 18 ✓ “A pairwise t-test reveals significant mean differences in trust between non- anthropomorphic and anthropomorphic genAI (Mnon-anthropomorphic = 4.59, SDnon-anthropomorphic = 1.20; Manthropomorphic = 4.29, SDanthropomorphic = 1.35; t(734) = −3.12, p = 0.002), supporting H1.” |  |

*Why est_trust_anthro_1 is the main estimate:* Sole numerical estimate of this effect in the text.

### est_trust_elaboration — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_elab_1 | main | text | Pairwise t-test |  | 4.24 | 1.29 |  | 4.64 | 1.26 | 736 |  |  |  |  |  |  |  | < 0.001 | t(734) = −4.29 |  | p. 18 ✓ “Further, a pairwise comparison between elaborate and concise advice shows significant mean differences in trust (Melaborate = 4.64, SDelaborate = 1.26; Mconcise = 4.24, SDconcise = 1.29; t(734) = −4.29, p < 0.001), thereby supporting H3.” |  |

*Why est_trust_elab_1 is the main estimate:* Sole numerical estimate of this effect in the text.

### est_cogload_anthro — In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Perceived cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cogload_anthro_m1 | main | Table B1, col Estimate, row Anthropomorphism | Ordinal regression without covariates (Model 1) |  |  |  |  |  |  | 736 | -0.3010 | -0.301 | regression_coefficient | points | 0.13 | [-0.557, -0.046] | 0.021 | 0.021 |  |  | p. 39 ✓ “Model 1 \| Anthropomorphism \| -0.3010 \| 0.1300 \| [-0.5570; -0.0460] \| 0.021” |  |
| est_cogload_anthro_m2 | supporting | Table B1, col Estimate, row Anthropomorphism | Ordinal regression controlling for gender (Model 2) |  |  |  |  |  |  | 736 | -0.2840 | -0.284 | regression_coefficient | points | 0.131 | [-0.54, -0.028] | 0.03 | 0.03 |  |  | p. 39 ✓ “Model 2 \| Anthropomorphism \| -0.2840 \| 0.1310 \| [-0.5400; -0.0280] \| 0.03” |  |
| est_cogload_anthro_m3 | supporting | Table B1, col Estimate, row Anthropomorphism | Ordinal regression controlling for gender and age (Model 3) |  |  |  |  |  |  | 736 | -0.2700 | -0.27 | regression_coefficient | points | 0.131 | [-0.526, -0.014] | 0.039 | 0.039 |  |  | p. 39 ✓ “Model 3 \| Anthropomorphism \| -0.2700 \| 0.1310 \| [-0.5260; -0.0140] \| 0.039” | p. 19 ✓ “indicating that anthropomorphic clinical genAI systems significantly induce less cognitive load compared to non-anthropomorphic ones (B = −0.270, SE = 0.131, 95% CI [−0.526; −0.140], p = 0.039).” |
| est_cogload_anthro_tau | robustness | text | Kendall's Tau-b robustness test |  |  |  |  |  |  | 736 | 0.075 | 0.075 | other | Kendall's Tau-b |  |  | 0.021 | 0.021 |  |  | p. 19 ✓ “Consequently, to assess the reliability of our findings, we use Kendall’s Tau-b as a robustness test, revealing significant differences in cognitive load between anthropomorphic and non-anthropomorphic clinical genAI systems ( τb = 0.075, p = 0.021, median-anthropomorphic = 3, mediannon-anthropomorphic = 4), supporting H2.” |  |

*Why est_cogload_anthro_m1 is the main estimate:* Model 1 is the baseline model without covariates.

### est_cogload_elaboration — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Perceived cognitive load

*No estimate mapped.*

### est_trust_elaboration_lownfc — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for low need for cognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_elab_lownfc | main | text | Simple slope analysis at low levels of need for cognition (Model 3) |  |  |  |  |  |  | 368 | 0.1887 | 0.1887 | regression_coefficient | points | 0.137 |  | 0.1618 | 0.1618 |  |  | p. 20 ✓ “The simple slope of advice elaboration on trust is not significant at low levels of need for cognition (b = 0.1887, SE = 0.137, p = 0.1618, Model 3)” |  |

*Why est_trust_elab_lownfc is the main estimate:* Sole numerical estimate of this simple slope in the text.

### est_trust_elaboration_highnfc — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_elab_highnfc | main | text | Simple slope analysis at high levels of need for cognition (Model 3) |  |  |  |  |  |  | 368 | 0.5401 | 0.5401 | regression_coefficient | points | 0.1318 |  |  | < 0.001 |  |  | p. 20 ✓ “but significant at high levels of need for cognition (b = 0.5401, SE = 0.1318, p < 0.001, Model 3).” |  |

*Why est_trust_elab_highnfc is the main estimate:* Sole numerical estimate of this simple slope in the text.

### est_trust_elaboration_intnfc — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition vs low need for cognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_elab_intnfc_m1 | supporting | Table C1, col Estimate, row Advice Elaboration*Need for Cognition | Regression model 1 for moderation analysis |  |  |  |  |  |  | 368 | 0.3721 | 0.3721 | interaction | points | 0.1882 | [0.0026, 0.7416] | 0.0484 | 0.0484 |  |  | p. 39 ✓ “Model 1 \| ... \| Advice Elaboration*Need for Cognition \| 0.3721 \| 0.1882 \| [0.0026; 0.7416] \| 0.0484” |  |
| est_trust_elab_intnfc_m2 | supporting | Table C1, col Estimate, row Advice Elaboration*Need for Cognition | Regression model 2 for moderation analysis controlling for Age and Gender |  |  |  |  |  |  | 368 | 0.4157 | 0.4157 | interaction | points | 0.1862 | [0.0502, 0.7812] | 0.0259 | 0.0259 |  |  | p. 39 ✓ “Model 2 \| ... \| Advice Elaboration*Need for Cognition \| 0.4157 \| 0.1862 \| [0.0502; 0.7812] \| 0.0259” |  |
| est_trust_elab_intnfc_m3 | main | Table C1, col Estimate, row Advice Elaboration*Need for Cognition | Regression model 3 for moderation analysis controlling for Age, Gender, and AI Familiarity |  |  |  |  |  |  | 368 | 0.3515 | 0.3515 | interaction | points | 0.1877 | [-0.0171, 0.72] | 0.0616 | 0.0616 |  |  | p. 39 ✓ “Model 3 \| ... \| Advice Elaboration*Need for Cognition \| 0.3515 \| 0.1877 \| [-0.0171; 0.7200] \| 0.0616” |  |

*Why est_trust_elab_intnfc_m3 is the main estimate:* Final model of the moderation analysis focusing on the marginal significance (H5).

### est_reliance_anthro — In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on AI reliance

*No estimate mapped.*

### est_reliance_elaboration — In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on AI reliance

*No estimate mapped.*

### est_accuracy_prepost — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus Pre-advice decision on Decision accuracy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accuracy_prepost | main | text | Comparison of pre- and post-advice accuracy |  | 55.0 |  |  | 61.0 |  | 736 | 6 | 6.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 23 ✓ “Our findings demonstrate a 6% improvement in physicians’ decision accuracy when augmented with clinical genAI systems, without significant differences across treatment conditions.” |  |

*Why est_accuracy_prepost is the main estimate:* Sole numerical estimate of this effect in the text.

### est_reliance_descriptive — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on AI reliance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_reliance_desc | main | text | Overall descriptive AI reliance rate |  |  |  |  | 50.9 |  | 736 |  |  |  |  |  |  |  |  |  |  | p. 21 ✓ “In total, physicians relied on the diagnostic advice of the clinical genAI system for their final decision in 375 cases (50.9%).” |  |

*Why est_reliance_desc is the main estimate:* Descriptive statistic of AI reliance.

### est_correctselfreliance_desc — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct Self-Reliance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_correctselfreliance | main | Table 3, col Physician’s Final Decision Correct, row Correct | Descriptive percentage of Correct Self-Reliance |  |  |  |  | 28.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Correct Self-Reliance: 28.2%” |  |

*Why est_correctselfreliance is the main estimate:* Descriptive value from the table.

### est_overreliance_desc — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Overreliance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overreliance | main | Table 3, col Physician’s Final Decision Incorrect, row Correct | Descriptive percentage of Overreliance |  |  |  |  | 39.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Overreliance: 39.2%” |  |

*Why est_overreliance is the main estimate:* Descriptive value from the table.

### est_correctaireliance_desc — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct AI Reliance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_correctaireliance | main | Table 3, col Physician’s Final Decision Correct, row Incorrect | Descriptive percentage of Correct AI Reliance |  |  |  |  | 51.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Correct AI Reliance: 51.6%” |  |

*Why est_correctaireliance is the main estimate:* Descriptive value from the table.

### est_underreliance_desc — In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Underreliance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_underreliance | main | Table 3, col Physician’s Final Decision Incorrect, row Incorrect | Descriptive percentage of Underreliance |  |  |  |  | 6.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Underreliance: 6.8%” |  |

*Why est_underreliance is the main estimate:* Descriptive value from the table.

### est_mc_anthro — In Manipulation Check Study, MC Anthropomorphic genAI versus MC Non-anthropomorphic genAI on Perceived Anthropomorphism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mc_anthro | main | text | T-test of manipulation check |  | 1.75 | 1.17 |  | 5.46 | 1.03 | 40 |  |  |  |  |  |  |  | < 0.001 | t(38) = 10.623 |  | p. 18 ✓ “Results on analysing anthropomorphism indicate that participants perceived significantly higher levels of anthropomorphism within the anthropomorphic treatment conditions as compared to the non-anthropomorphic condition (Manthropomorphic = 5.46, SDanthropomorphic = 1.03; Mnon-anthropomorphic = 1.75, SDnon-anthropomorphic = 1.17; t(38) = 10.623, p < 0.001).” |  |

*Why est_mc_anthro is the main estimate:* Sole numerical estimate of this manipulation check in the text.

### Estimands without a number

- est_cogload_elaboration: The text states 'results are insignificant (p = 0.987), rejecting H4' but does not provide effect sizes.
- est_reliance_anthro: The text provides 99% CI [-0.457, 0.330] but no point estimate.
- est_reliance_elaboration: The text provides 99% CI [-0.496, 0.309] but no point estimate.

### Effect estimates in the exhibits that belong to no estimand

- Table C1, row Advice Elaboration: main effect of advice elaboration on trust in the interaction model
- Table C1, row Need for Cognition: main effect of need for cognition on trust in the interaction model
- text, p. 21: effect of trust on AI reliance (odds ratio)
- text, p. 20: indirect effect of anthropomorphism on AI reliance through trust

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "within_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 16 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | 2023 (p. 16 ✓) |
| period_start_month | 11 |
| period_end_year | 2023 (p. 16 ✓) |
| period_end_month | 11 |
| sample_size | 368 (p. 16 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 16 ✓) |
| focus_topic | "other" [proposed: reliance on AI] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The between-subject part of the online RCT varied the type of AI advice (anthropomorphic vs. non-anthropomorphic, concise vs. elaborate), but the evaluation of the effect of AI assistance on outcomes was within-person (before and after receiving advice)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "diagnostic decision task" |
| task_label | "analytical_problem_solving" (p. 14 ✓) |
| soc_major_group | "29" (p. 13 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "The participants diagnosed clinical cases initially on their own, and then had the opportunity to revise their diagnosis based on the AI advice provided." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-anthropomorphic genAI" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Non-anthropomorphic genAI advice" (p. 14 ✓) |
| arm_notes | "The exact sub-sample size per treatment condition is not provided; the total across the 2x2 conditions is N=368." |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Anthropomorphic genAI" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Anthropomorphic genAI advice" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Concise advice" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Concise genAI advice" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Elaborate advice" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Elaborate genAI advice" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Pre-advice decision" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 21 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Initial decision without AI advice" (p. 21 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Post-advice decision (pooled)" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 368 (p. 16 ✓) |
| arm_description | "Final decision with AI advice (pooled across all AI conditions)" (p. 21 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No comparison (descriptive baseline)" |
| is_baseline | true |
| control_type | "none" (p. 7 ✓) |
| sample_population | "novice physicians" (p. 16 ✓) |
| sample_population_type | "students" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "No comparison (descriptive)" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "manipulation check study" |
| task_label | "evaluating_classifying" (p. 18 ✓) |
| soc_major_group | "29" (p. 18 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | "Participants rated the perceived anthropomorphism of the provided AI advice without making actual diagnostic decisions in this specific study." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "MC Non-anthropomorphic genAI" |
| is_baseline | true |
| control_type | "other_ai" (p. 18 ✓) |
| sample_population | "novice physicians" (p. 18 ✓) |
| sample_population_type | "students" (p. 18 ✓) |
| sample_expertise | "intermediate" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Non-anthropomorphic genAI advice" (p. 18 ✓) |
| arm_notes | "Only aggregate n=40 is provided for the entire sample of the manipulation check study." |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "other" [proposed: rating AI advice] (p. 18 ✓) |
| ai_use_required | "required" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "MC Anthropomorphic genAI" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "novice physicians" (p. 18 ✓) |
| sample_population_type | "students" (p. 18 ✓) |
| sample_expertise | "intermediate" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Anthropomorphic genAI advice" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-1106" (p. 15 ✓) |
| ai_role | "other" [proposed: rating AI advice] (p. 18 ✓) |
| ai_use_required | "required" (p. 18 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

## The assembled record and its checks

2 task(s), 9 arm(s), 31 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 186/186.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Trust in the genAI system | full sample |  | reference | ✓ |  | 4.59 | 1.2 |  |  |  | text |
| T1 | T1 | C | Trust in the genAI system | full sample |  | main | ✓ |  | 4.29 | 1.35 |  |  | 0.002 | text |
| T1 | C2 |  | Trust in the genAI system | full sample |  | reference | ✓ |  | 4.24 | 1.29 |  |  |  | text |
| T1 | T2 | C2 | Trust in the genAI system | full sample |  | main | ✓ |  | 4.64 | 1.26 |  |  | < 0.001 | text |
| T1 | C |  | Perceived cognitive load | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B1, col Estimate, row Anthropomorphism |
| T1 | T1 | C | Perceived cognitive load | full sample |  | main | ✓ |  |  |  | -0.3010 | 0.13 | 0.021 | Table B1, col Estimate, row Anthropomorphism |
| T1 | T1 | C | Perceived cognitive load | full sample |  | supporting |  |  |  |  | -0.2840 | 0.131 | 0.03 | Table B1, col Estimate, row Anthropomorphism |
| T1 | T1 | C | Perceived cognitive load | full sample |  | supporting |  |  |  |  | -0.2700 | 0.131 | 0.039 | Table B1, col Estimate, row Anthropomorphism |
| T1 | T1 | C | Perceived cognitive load | full sample |  | robustness |  |  |  |  | 0.075 |  | 0.021 | text |
| T1 | C2 |  | Trust in the genAI system | low need for cognition |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Trust in the genAI system | low need for cognition |  | main | ✓ |  |  |  | 0.1887 | 0.137 | 0.1618 | text |
| T1 | C2 |  | Trust in the genAI system | high need for cognition |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Trust in the genAI system | high need for cognition |  | main | ✓ |  |  |  | 0.5401 | 0.1318 | < 0.001 | text |
| T1 | T2 | C2 | Trust in the genAI system | high need for cognition vs low need for cognition |  | supporting |  |  |  |  | 0.3721 | 0.1882 | 0.0484 | Table C1, col Estimate, row Advice Elaboration*Need for Cognition |
| T1 | T2 | C2 | Trust in the genAI system | high need for cognition vs low need for cognition |  | supporting |  |  |  |  | 0.4157 | 0.1862 | 0.0259 | Table C1, col Estimate, row Advice Elaboration*Need for Cognition |
| T1 | C2 |  | Trust in the genAI system | high need for cognition vs low need for cognition |  | reference | ✓ |  |  |  |  |  |  | Table C1, col Estimate, row Advice Elaboration*Need for Cognition |
| T1 | T2 | C2 | Trust in the genAI system | high need for cognition vs low need for cognition |  | main | ✓ |  |  |  | 0.3515 | 0.1877 | 0.0616 | Table C1, col Estimate, row Advice Elaboration*Need for Cognition |
| T1 | C3 |  | Decision accuracy | full sample |  | reference | ✓ |  | 55.0 |  |  |  |  | text |
| T1 | T3 | C3 | Decision accuracy | full sample |  | main | ✓ |  | 61.0 |  | 6 |  |  | text |
| T1 | C4 |  | AI reliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C4 | AI reliance | full sample |  | main | ✓ |  | 50.9 |  |  |  |  | text |
| T1 | C4 |  | Correct Self-Reliance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Physician’s Final Decision Correct, row Correct |
| T1 | T3 | C4 | Correct Self-Reliance | full sample |  | main | ✓ |  | 28.2 |  |  |  |  | Table 3, col Physician’s Final Decision Correct, row Correct |
| T1 | C4 |  | Overreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Physician’s Final Decision Incorrect, row Correct |
| T1 | T3 | C4 | Overreliance | full sample |  | main | ✓ |  | 39.2 |  |  |  |  | Table 3, col Physician’s Final Decision Incorrect, row Correct |
| T1 | C4 |  | Correct AI Reliance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Physician’s Final Decision Correct, row Incorrect |
| T1 | T3 | C4 | Correct AI Reliance | full sample |  | main | ✓ |  | 51.6 |  |  |  |  | Table 3, col Physician’s Final Decision Correct, row Incorrect |
| T1 | C4 |  | Underreliance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Physician’s Final Decision Incorrect, row Incorrect |
| T1 | T3 | C4 | Underreliance | full sample |  | main | ✓ |  | 6.8 |  |  |  |  | Table 3, col Physician’s Final Decision Incorrect, row Incorrect |
| T2 | C5 |  | Perceived Anthropomorphism | full sample |  | reference | ✓ |  | 1.75 | 1.17 |  |  |  | text |
| T2 | T4 | C5 | Perceived Anthropomorphism | full sample |  | main | ✓ |  | 5.46 | 1.03 |  |  | < 0.001 | text |

### Checks: 1 failing, 113 warnings

- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 61.0 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 736 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 736 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 736 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 736 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 736 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 736 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 368 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 368 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 368 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 368 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 736 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 736 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 40 is on the cited page but not in the quote
- **warn** `estimates[est_cogload_anthro_m1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table B1', 'panel': None, 'column': 'Estimate', 'row': 'Anthropomorphism', 'page': 39}
- **warn** `estimates[est_cogload_anthro_m2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table B1', 'panel': None, 'column': 'Estimate', 'row': 'Anthropomorphism', 'page': 39}
- **warn** `estimates[est_cogload_anthro_m3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table B1', 'panel': None, 'column': 'Estimate', 'row': 'Anthropomorphism', 'page': 39}
- **warn** `estimates[est_trust_elab_intnfc_m1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table C1', 'panel': None, 'column': 'Estimate', 'row': 'Advice Elaboration*Need for Cognition', 'page': 39}
- **warn** `estimates[est_trust_elab_intnfc_m2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table C1', 'panel': None, 'column': 'Estimate', 'row': 'Advice Elaboration*Need for Cognition', 'page': 39}
- **warn** `estimates[est_trust_elab_intnfc_m3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table C1', 'panel': None, 'column': 'Estimate', 'row': 'Advice Elaboration*Need for Cognition', 'page': 39}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Diagnostic AI Advice” of Table 3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_underreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_correct_ai_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_correct_self_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_underreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_cogload
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_correct_ai_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_correct_self_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_underreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_cogload
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_correct_ai_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_correct_self_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on out_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_underreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_cogload
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_correct_ai_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_correct_self_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on out_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_underreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_cogload
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_correct_ai_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_correct_self_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_reliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on out_overreliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on out_underreliance
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 9 of 9; outcomes 9 of 9
- estimands: 16 in both runs, 0 only here, 0 only in r2
- estimates: 18 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 72/72
- design cells over 0 runs and the primary: 85 agree, 8 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `tasks[0].arms[6].ai_role`: 'none' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[6].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[6].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 29 (1)
- `tasks[1].arms[0].ai_role`: 'other' by 2 of 3 readings; also ai_prepares_inputs (1)
- `tasks[1].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_prepares_inputs (1)
