# Split extraction, a trial — Divergent impacts of explainable AI for dermatological diagnosis on clinicians versus lay people (ndf5e088b3ef)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,507 input and 91,864 output tokens, about $1.40. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Binary classification of skin images | General public participants diagnosing clinical images as melanoma or nevus. | General public | p. 3 ✓ “Study 1 engaged 623 subjects ... from the general public without medical backgrounds, in which participants reviewed clinical images of skin and performed a binary classification task to distinguish melanoma vs. nevus” |
| T2 | Differential diagnosis of skin images (PCPs) | Primary care physicians entering top-3 differential diagnoses for skin conditions. | Primary care physicians (PCPs) | p. 3 ✓ “Study 2 involved 153 PCPs ... They performed a more complex open-ended differential diagnosis with free-text entry.” |
| T3 | Differential diagnosis of skin images (Medical students) | Medical students performing the same top-3 differential diagnosis task as PCPs. | Medical students | p. 4 ✓ “we additionally recruited 320 medical students ... to compare to the cohort reported in Study 2” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_prior | Initial round without AI | No AI assistance (baseline) | All participants |  |  | p. 4 ✓ “the first round without AI” |
| T1 | T1, T2, T3 |  |  | Any AI assistance | Assistance from any of the evaluated AI methods | All participants |  |  | p. 6 ✓ “with AI assistance” |
| T2 | T1, T2, T3 |  |  | Basic AI explanation | Basic AI model predictions and confidence scores | Assigned participants |  |  | p. 4 ✓ “Basic outcomes with model prediction and confidence” |
| T3 | T1, T2, T3 |  |  | GradCAM explanation | AI predictions with GradCAM heatmaps | Assigned participants |  |  | p. 4 ✓ “GradCAM: highlighting which areas contribute to the model prediction” |
| T4 | T1, T2, T3 |  |  | CBIR explanation | AI predictions with Content-Based Image Retrieval examples | Assigned participants |  |  | p. 4 ✓ “CBIR: presenting similar images with the same label as the prediction” |
| T5 | T1, T2, T3 |  |  | LLM explanation | AI predictions with multimodal LLM semantic explanations | Assigned participants |  |  | p. 4 ✓ “multimodal LLM: semantic explanations of the reason for the model prediction” |
| T6 | T1, T2, T3 |  |  | Non-LLM explanations | Assistance from Basic, GradCAM, or CBIR AI methods | Assigned participants |  |  | p. 34 ✓ “non -LLM assisted systems” |
| T7 | T1, T2, T3 |  |  | Human-First paradigm | Participants make an initial diagnosis before seeing AI suggestions | Assigned participants |  |  | p. 4 ✓ “Human-First, where users make a decision first before reviewing AI suggestions” |
| T8 | T1, T2, T3 |  |  | AI-First paradigm | Participants view the AI suggestions simultaneously with the first viewing of the image | Assigned participants |  |  | p. 4 ✓ “AI-First, where users review both images and AI suggestions before making the final decision” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Acc_T1 | Overall diagnostic accuracy | percentage | up | performance | pass_rate | productivity_quality | output | Correct binary classification matched against ground truth | p. 7 ✓ “Accuracy of the general public in detecting nevus, melanoma, and the overall diagnosis” |
| O_Top1 | Top-1 accuracy | percentage | up | performance | pass_rate | productivity_quality | output | First entered free-text diagnosis correctly matching the ground truth | p. 5 ✓ “top -1 (based on the first ent ry” |
| O_Top3 | Top-3 accuracy | percentage | up | performance | pass_rate | productivity_quality | output | Any of the three entered free-text diagnoses matching the ground truth | p. 5 ✓ “top-3 accuracy (based on all three entries)” |
| O_Conf | Diagnostic confidence | scale | up | subjective |  | secondary_outcome | worker | Self-reported confidence rating by the participant on their decision | p. 4 ✓ “rated their confidence in their decisions” |
| O_AC_Consist | Accuracy-confidence consistency | correlation | up | performance | dispersion | performance_dispersion | worker | Pearson correlation coefficient between accuracy and confidence | p. 34 ✓ “overall diagnostic accuracy -confidence consistency” |
| O_Defer | Deference to AI | percentage | neutral | behaviour |  | adoption_usage | worker | Proportion of participants fully compliant with AI suggestions (correct when AI is correct, incorrect when AI is wrong) | p. 11 ✓ “Proportion of participants that defer” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_Acc_Overall | T1 | T1 vs C | O_Acc_T1 | full sample |  | pre_vs_post |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1 | p. 6 ✓ “AI improved average accuracy of the nevus vs. melanoma detection task from 69.7±0.8% to 75.8%±0.7%” |
| E_T1_Acc_Basic | T1 | T2 vs C | O_Acc_T1 | full sample |  | pre_vs_post |  | Fig. 2 | In T1, Basic versus C_prior on O_Acc_T1 | p. 7 ✓ “Diagnostic accuracy changes across different AI explanations (Basic, GradCAM, CBIR, and LLM).” |
| E_T1_Acc_LLM | T1 | T5 vs C | O_Acc_T1 | full sample |  | pre_vs_post |  | Fig. 2 | In T1, LLM versus C_prior on O_Acc_T1 | p. 7 ✓ “Diagnostic accuracy changes across different AI explanations (Basic, GradCAM, CBIR, and LLM).” |
| E_T1_Acc_Skin_Light | T1 | T1 vs C | O_Acc_T1 | light-skinned |  | pre_vs_post |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1, for light-skinned | p. 7 ✓ “Diagnostic accuracy when patients are light-skinned or dark-skinned across two rounds.” |
| E_T1_Acc_Skin_Dark | T1 | T1 vs C | O_Acc_T1 | dark-skinned |  | pre_vs_post |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1, for dark-skinned | p. 7 ✓ “Diagnostic accuracy when patients are light-skinned or dark-skinned across two rounds.” |
| E_T1_Acc_Skin_Gap | T1 | T1 vs C | O_Acc_T1 | light-skinned vs dark-skinned |  | interaction |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1, for light-skinned vs dark-skinned | p. 7 ✓ “balanced diagnosis performance across patient skin tones” |
| E_T1_Acc_AIRight | T1 | T1 vs C | O_Acc_T1 | AI-right |  | pre_vs_post |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1, for AI-right | p. 7 ✓ “Overall accuracy changes under AI -right and AI -wrong conditions.” |
| E_T1_Acc_AIWrong | T1 | T1 vs C | O_Acc_T1 | AI-wrong |  | pre_vs_post |  | Fig. 2 | In T1, AnyAI versus C_prior on O_Acc_T1, for AI-wrong | p. 7 ✓ “Overall accuracy changes under AI -right and AI -wrong conditions.” |
| E_T1_Acc_XAIHigh_Right | T1 | T5 vs C | O_Acc_T1 | high XAI quality ... when AI is right |  | pre_vs_post |  | EFig. 2 | In T1, LLM versus C_prior on O_Acc_T1, for high XAI quality ... when AI is right | p. 33 ✓ “Changes in diagnostic accuracy for the general public under high XAI quality” |
| E_T1_AC_LLM | T1 | T5 vs C | O_AC_Consist | full sample |  | pre_vs_post |  | EFig. 3 | In T1, LLM versus C_prior on O_AC_Consist | p. 34 ✓ “overall diagnostic accuracy -confidence consistency” |
| E_T1_AC_NonLLM | T1 | T6 vs C | O_AC_Consist | full sample |  | pre_vs_post |  | EFig. 3 | In T1, NonLLM versus C_prior on O_AC_Consist | p. 34 ✓ “overall diagnostic accuracy -confidence consistency” |
| E_T1_Acc_Deferential | T1 | T1 vs C | O_Acc_T1 | deferential |  | pre_vs_post |  | Fig. 4 | In T1, AnyAI versus C_prior on O_Acc_T1, for deferential | p. 11 ✓ “accuracy trajectories across two decision rounds for deferential and non -deferential people” |
| E_T1_Defer_LLM | T1 | T5 vs T2 | O_Defer | full sample |  | ai_vs_ai |  | Fig. 4 | In T1, LLM versus Basic on O_Defer | p. 11 ✓ “Proportion of participants that defer for each XAI output.” |
| E_T1_Paradigm_Acc_Rd1 | T1 | T8 vs T7 | O_Acc_T1 | full sample | the first round | ai_variant |  | Fig. 5 | In T1, AIFirst versus HumanFirst on O_Acc_T1, at the first round | p. 12 ✓ “Comparison between “AI-First” and “Human-First” HAI systems on diagnostic accuracy across two rounds.” |
| E_T1_Paradigm_Acc_Rd2 | T1 | T8 vs T7 | O_Acc_T1 | full sample | the second round | ai_variant |  | Fig. 5 | In T1, AIFirst versus HumanFirst on O_Acc_T1, at the second round | p. 12 ✓ “Comparison between “AI-First” and “Human-First” HAI systems on diagnostic accuracy across two rounds.” |
| E_T2_Top1_Overall | T2 | T1 vs C | O_Top1 | full sample |  | pre_vs_post |  | Fig. 3 | In T2, AnyAI versus C_prior on O_Top1 | p. 10 ✓ “Accuracy of PCPs in identifying atopic dermatitis, pityriasis rosea, Lyme disease, CTCL, and the overall performance” |
| E_T2_Top1_Basic | T2 | T2 vs C | O_Top1 | full sample |  | pre_vs_post |  | Fig. 3 | In T2, Basic versus C_prior on O_Top1 | p. 10 ✓ “Diagnostic accuracy changes across different AI explanations.” |
| E_T2_Top1_Skin_Light | T2 | T1 vs C | O_Top1 | light-skinned |  | pre_vs_post |  | Fig. 3 | In T2, AnyAI versus C_prior on O_Top1, for light-skinned | p. 10 ✓ “Diagnostic accuracy when patients are light -skinned or dark -skinned across two rounds.” |
| E_T2_Top1_AIRight | T2 | T1 vs C | O_Top1 | AI-right |  | pre_vs_post |  | Fig. 3 | In T2, AnyAI versus C_prior on O_Top1, for AI-right | p. 10 ✓ “Overall accuracy changes under AI -right and AI -wrong conditions.” |
| E_T2_Top3_Overall | T2 | T1 vs C | O_Top3 | full sample |  | pre_vs_post |  | EFig. 6 | In T2, AnyAI versus C_prior on O_Top3 | p. 37 ✓ “PCP Performance - Top3 Accuracy.” |
| E_T3_Top1_Overall | T3 | T1 vs C | O_Top1 | full sample |  | pre_vs_post |  | EFig. 4 | In T3, AnyAI versus C_prior on O_Top1 | p. 35 ✓ “Medical Student in Human -AI Collaboration . a, Accuracy in identifying atopic dermatitis” |
| E_T3_Top1_LLM_AIWrong | T3 | T5 vs C | O_Top1 | AI-wrong |  | pre_vs_post |  | EFig. 4 | In T3, LLM versus C_prior on O_Top1, for AI-wrong | p. 35 ✓ “Diagnostic accuracy changes under AI-right (f) and AI-wrong (h) predictions for different XAI approaches.” |

## b. The exhibits as printed

### Fig. 1 (p. 6) — Fig. 1 | Study Design and Interface Components of Human -AI Collaborative Diagnostic System. a, Overview of the experimental workflow comprising two studies: Study 1 recruited general public participants for melanoma versus nevus classification tasks, while Study 2 engaged medical experts for open-set differential diagnosis. 12 diagnostic images were randomly drawn from a high -quality image database with an equal skin tone split. Participants completed either human -first or AI -first diagnostic sequences followed by demographics, human -AI collaboration experience, and personality assessment. b, Interface for the binary classification task showing a clinical image for melanoma vs. nevus discrimination. c, Interface for the differential diagnosis task with top-3 free-text entry. To assist user input, the text box has a string-matching-based auto-completion function that covers a comprehensive set of 445 skin diseases. d-g, Four XAI assistance examples with ( d) Basic AI providing straightforward predictions with model confidence, ( e) GradCAM highlighting relevant image regions, ( f) CBIR showing similar reference cases, and ( g) LLM providing natural language explanations. Abbreviations: AI, artificial intelligence; XAI, explainable AI; CBIR, content -based image retrieval; GradCAM, gradient-weighted class activation mapping; LLM, large language model.

Study Design and Interface Components of Human-AI Collaborative Diagnostic System

| label | value |
|---|---|
| diagnostic images | 12 |
| skin diseases | 445 |

Numbers found on the page: 2/2.

### Fig. 2 (p. 7) — Fig. 2 | Overall Diagnostic Performance with AI Assistance for the General Public . a, Accuracy of the general public in detecting nevus, melanoma, and the overall diagnosis in two rounds: Rd. 1 (initial, human accuracy without AI assistance) and Rd. 2 (AI -assisted accuracy). b, Diagnostic accuracy changes across different AI explanations (Basic, GradCAM, CBIR, and LLM). c, Diagnostic accuracy when patients are light-skinned or dark-skinned across two rounds. d, Overall accuracy changes under AI -right and AI -wrong conditions. e, f, Diagnostic accuracy changes of different AI explanations under AI-right (e) and AI-wrong (f) predictions. All error bars in this figure (and the rest of the figures) indicate the standard error of the mean. The same metrics were applied in Fig. 3.

Overall Diagnostic Performance with AI Assistance for the General Public

### Fig. 3 (p. 10) — Fig. 3 | Overall Diagnostic Performance with AI Assistance for PCPs . This figure shows similar analysis results as Fig. 2. a, Accuracy of PCPs in identifying atopic dermatitis, pityriasis rosea, Lyme disease, CTCL, and the overall performance on four main diseases, with results presented for two rounds. b, Diagnostic accuracy changes across different AI explanations. c, Diagnostic accuracy when patients are light -skinned or dark -skinned across two rounds. d, Overall accuracy changes under AI -right and AI -wrong conditions. e, f, Diagnostic accuracy changes of different AI explanations under AI-right (e) and AI-wrong (f) predictions.

Overall Diagnostic Performance with AI Assistance for PCPs

### Fig. 4 (p. 11) — Fig. 4 |  Deference Patterns towards AI in HAI Collaboration.  a-b, Performance comparison between deferential (fully compliant with AI suggestions) and non-deferential general populations. (a) Distribution of correct responses with AI assistance. The blue bars represent instances where both AI predictions and participants were correct, and the red overlays indicate correct responses by participants while AI predictions were incorrect, (b) accuracy trajectories across two decision rounds. c, Proportion of participants that defer for each XAI output. d-f, Equivalent results for PCP participants as (a)-(c).

Deference Patterns towards AI in HAI Collaboration

### Fig. 5 (p. 12) — Fig. 5 | Influence of HAI Paradigm on Diagnostic Performance. a-d, Analysis for the general public. a, Comparison between “AI-First” and “Human-First” HAI systems on diagnostic accuracy across two rounds. b, Accuracy trajectories across two decision rounds for deferential and non -deferential people in the “AI-First” paradigm. c, Comparison of full-deference proportion between two HAI paradigms. d-f, Equivalent results for PCP participants as (a)-(c).

Influence of HAI Paradigm on Diagnostic Performance

### Fig. 6 (p. 13) — Fig. 6 | Case Study Characterizing When AI or Humans Did Better. a, Accuracy proportion of images in Study 1 for the general public, categorized by whether the AI prediction was correct or incorrect. The blue bars represent the proportion of correct human participants’ decisions, while the red overlays indicate their inc orrect decisions. Representative images labeled "AI did Better than Human" (AI-right images with the highest human error rate) and "Human did Better than AI" (AI-wrong images with the highes t human accuracy) are shown to the right. b, Same as ( a) for Study 2 for PCPs. More examples of each category can be found in EFig. 8 - 10.

Case Study Characterizing When AI or Humans Did Better

### EFig. 1 (p. 32) — EFig. 1 | Diagnostic Confidence of the General Public and PCPs. a, Confidence levels of the general public in detecting nevus, melanoma, and the overall diagnosis in two rounds: Rd. 1 (initial, human accuracy without AI assistance) and Rd. 2 (AI-assisted accuracy). b, Confidence levels of PCPs in identifying atopic dermatitis, pityriasis rosea, Lyme disease, CTCL, and the overall performance on four main diseases, with results presented for two rounds.

Diagnostic Confidence of the General Public and PCPs

### EFig. 2 (p. 33) — EFig 2 | Diagnostic Accuracy Under Different XAI Qualities . a, b, Changes in diagnostic accuracy for the general public under high XAI quality, comparing GradCAM, CBIR, and LLM explanations when AI is right ( a) and AI is wrong ( b). c, d, Visualization of diagnostic accuracy changes for the general public under low XAI quality conditions, highlighting the effects of right AI suggestions (c) and wrong suggestions (d) for each XAI approach. e-h, Equivalent results as (a)-(d), shown for top1 diagnostic accuracy of PCP participants.

Diagnostic Accuracy Under Different XAI Qualities

### EFig. 3 (p. 34) — EFig. 3 | Accuracy-Confidence Consistency of the General Public and Top1 Diagnosis of PCPs. a-c, General public’s performance comparison between LLM and non -LLM assisted systems, in (a) overall diagnostic accuracy -confidence consistency (A -C consistency), ( b) A-C consistency with correct AI predictions, and ( c) A-C consistency with wrong AI predictions. d-f, Equivalent results for top1 diagnosis of PCP participants as ( a)-(c). Statistical significance was assessed using Pearson correlation coefficients (r) with associated p -values. Shaded areas represent 95% confidence intervals. Same metrics are used in EFig. 5.

Accuracy-Confidence Consistency of the General Public and Top1 Diagnosis of PCPs

| label | value |
|---|---|
| confidence intervals | 95% |

Numbers found on the page: 1/1.

### EFig. 4 (p. 35) — EFig. 4 | Medical Student in Human -AI Collaboration . a, Accuracy in identifying atopic dermatitis, pityriasis rosea, Lyme disease, CTCL, and the overall performance on four main diseases, with results presented for two rounds. b, Confidence levels of participants in their diagnostic decisions for tasks in (a). c, Diagnostic accuracy improvement across different XAI. d, e, Changes in diagnostic accuracy under good XAI quality (d) and bad XAI quality (e) when AI is right, comparing GradCAM, CBIR, and LLM explanations. f, h Diagnostic accuracy changes under AI-right (f) and AI-wrong (h) predictions for different XAI approaches. g, Overall accuracy changes under AI -right and AI -wrong conditions, integrating the effects of explanation quality and correctness. i, j,  Visualization of diagnostic accuracy changes under AI -wrong conditions, highlighting the effects of good XAI quality (i) and bad XAI quality (j). k-l, Performance comparison between deferential and non-deferential participants. (k) Distribution of correct responses with AI assistance, (l) accuracy trajectories across two decision rounds. m, Proportion of fully deferential participants across different XAI approaches and HAI paradigms.

Medical Student in Human -AI Collaboration

### EFig. 5 (p. 36) — EFig. 5 | Accuracy -Confidence Consistency of Medical Students and Top3 Diagnosis of PCPs. a-c, Medical students’ performance comparison between LLM and non -LLM assisted systems, in (a) overall diagnostic accuracy -confidence consistency (A -C consistency), ( b) A-C consistency with correct AI predictions, and ( c) A-C consistency with wrong AI predictions. d-f, Equivalent results for top3 diagnosis of PCP participants as (a)-(c).

Accuracy -Confidence Consistency of Medical Students and Top3 Diagnosis of PCPs

### EFig. 6 (p. 37) — EFig. 6 | PCP Performance - Top3 Accuracy.  a, Accuracy in identifying atopic dermatitis, pityriasis rosea, Lyme disease, CTCL, and the overall performance on four main diseases, with results presented for two rounds. b, Confidence levels of participants in their diagnostic decisions for tasks in ( a). c, Diagnostic accuracy improvement across different XAI. d, e,  Changes in diagnostic accuracy under good XAI quality (d) and bad XAI quality (e) when AI is right, comparing GradCAM, CBIR, and LLM explanations. f, h Diagnostic accuracy changes under AI-right (f) and AI-wrong (h) predictions for different XAI approaches. g, Overall accuracy changes under AI-right and AI -wrong conditions, integrating the effects of explanation quality and correctness. i, j,  Visualization of diagnostic accuracy changes under AI-wrong conditions, highlighting the effects of good XAI quality (i) and bad XAI quality (j). k-l, Performance comparison between deferential and non -deferential participants. ( k) Distribution of correct responses with AI assistance, ( l) accuracy trajectories across two decision rounds. m, Proportion of fully deferential participants across different XAI approaches and HAI paradigms.

PCP Performance - Top3 Accuracy

### EFig. 7 (p. 38) — EFig. 7 | Correlation Between Accuracy Change with AI Assistance And Personality Test Score. In each subfigure, the blue band (maximum value) and red band (minimum value) indicate the range of accuracy change. The red border around the subfigure represents a significant correlation found (p<0.05).

Correlation Between Accuracy Change with AI Assistance And Personality Test Score

| label | value |
|---|---|
| p | <0.05 |

Numbers found on the page: 1/1.

### EFig. 8 (p. 39) — EFig. 8 | General-Public Case Study. a, AI did a better diagnostic performance than humans. b, Humans did a better performance than AI.

General-Public Case Study

### EFig. 9 (p. 39) — EFig. 9 | PCP Case Study. a, AI had a better diagnostic performance than humans. b, Humans did a better performance than AI.

PCP Case Study

### EFig. 10 (p. 40) — EFig. 10 | Case Studies when AI has Low Diagnostic Performance, and Human Followed the Wrong AI. a, Examples for the general public. b, Examples for the PCPs.

Case Studies when AI has Low Diagnostic Performance, and Human Followed the Wrong AI

### Numbers stated in the text

- p. 3 ✓ “Study 1 engaged 623 subjects (314 females, 305 males, 4 non-binary or others, aged 33±9) from the general public without medical backgrounds, in which participants reviewed clinical images of skin and performed a binary classification task to distinguish melanoma vs. nevus (Fig. 1b).” — Sample size and demographics for Study 1
- p. 3 ✓ “The general public assessed 12 images that were randomly sampled from a pool of 82 images.” — Number of images assessed per participant
- p. 3 ✓ “To ensure consistent assessment of human -AI collaboration while maintaining ecological validity, we preserved AI model outputs while strategically sampling images to maintain a consistent accuracy of 83.3% (always 10 correct and 2 incorrect predictions per participant), which is close to the model’s actual performance (see AI model details below).” — Consistent accuracy designed for the AI model presented to participants
- p. 3 ✓ “Each participant went through 12 clinical images and made two rounds of decisions per image (with/without AI).” — Number of clinical images and decision rounds per participant
- p. 3 ✓ “Study 2 involved 153 PCPs (66 females, 84 males, 3 non-binary or others, aged 34±10, years of practice experience range from 1 to 25 years, average experience 6 years).” — Sample size and demographics for Study 2
- p. 4 ✓ “Each participant evaluated 12 cases, including 2 images for each of the four main conditions with correct AI predictions, 2 images sampled from the four main conditions with incorrect AI predictions, and 2 images sampled from other conditions with a mix of AI correctness (expected 1.5 correct and 0.5 incorrect), resulting in expected AI predictions to be 9.5 correct and 2.5 incorrect (i.e., expected accuracy of 79.2%).” — Task design characteristics and AI accuracy expected in Study 2
- p. 4 ✓ “In order to measure the impact of medical training experience within the same task, we additionally recruited 320 medical students (171 females, 141 males, 8 non -binary or others, aged 28±9) with less expertise in dermatology to compare to the cohort reported in Study 2 (see EFig. 4 & 5).” — Sample size and demographics for recruited medical students
- p. 4 ✓ “Overall, we collected 14,952 diagnostic decisions from the general public (Study 1), 3,672 diagnoses from PCPs, and 7,680 diagnoses from medical students (Study 2).” — Total diagnostic decisions collected for all groups
- p. 4 ✓ “Each participant was randomly assigned to one condition and went through 12 clinical images.” — Arm allocation and number of evaluated images
- p. 5 ✓ “We applied the training strategy of conditional domain adversarial neural network (CDANN) 52 to achieve the fairness constraint and ensure performance balance between skin tones (weighted AUROC of 0.930, accuracy Δ=2.1% between skin tones).” — Model performance metrics ensuring fairness between skin tones
- p. 5 ✓ “In Study 2, we trained a DenseNet -12153 with an AUROC of 0.772, accuracy Δ=5.6% between skin tones.” — DenseNet model performance in Study 2
- p. 5 ✓ “All AI-generated explanations for GradCAM, CBIR, and LLM were evaluated by three dermatologists with at least 2 years of experience and independently scored for correctness (i.e., how accurate the explanation is based on the skin image) and informativeness (i.e., how much this explanation can support diagnosis) on a 5-point Likert scale, achieving fair to moderate interrater reliability (Fleiss' κ=0.42 and 0.37).” — Evaluation metrics and interrater reliability scores for explanations
- p. 7 ✓ “Participants also had a modest increase in diagnosis confidence by 1.5% with AI assistance (β=0.018, 95%CI=[0.010, 0.019], p<0.001, EFig. 1a, STab 10).” — Effect of AI assistance on participant diagnosis confidence
- p. 7 ✓ “With the help of AI model humans achieved a more balanced diagnosis performance across patient skin tones (Round 1: β=0.033, 95%CI=[0.009, 0.057], p=0.007; Round 2: β=0.017, 95%CI=[ -0.007, 0.041], p=0.166, 𝛥!"#=46.9%, Fig. 2c, STab 11).” — Effect of AI models on balanced diagnosis performance across skin tones
- p. 8 ✓ “The LLM explanations provided an improvement of +7.7% (β=0.077, 95%CI=[0.053, 0.101], p<0.001), followed by CBIR (+6.3%, β=0.063, 95%CI=[0.039, 0.087], p<0.001), GradCAM (+5.5%, β=0.054, 95%CI=[0.028, 0.081], p<0.001), and the basic method (+4.8%, β=0.048, 95%CI=[0.023, 0.073], p<0.001), as shown in Fig. 2b and STab 7.” — Improvements in general public accuracy by XAI method
- p. 8 ✓ “However, the general public's diagnostic accuracy improved when AI provided correct predictions, while incorrect predictions reduced the performance significantly (β=-0.233, 95%CI=[-0.307, -0.158], p<0.001, Fig. 2d, STab 12).” — Reduction in performance due to incorrect AI predictions
- p. 8 ✓ “Correct LLM advice (+13.4%) enhanced performance more than other AI explanations (basic method +8.6%, GradCAM +9.5%, CBIR +10.9%, Fig. 2e), and incorrect LLM advice decreased performance most (-21.1%, basic -14.6%, GradCAM -15.3%, and CBIR -17.0%, Fig. 2f).” — Performance changes for the general public based on correct vs incorrect advice
- p. 8 ✓ “Moreover, compared to basic explanation, LLM leds to significantly more reduction of performance when AI becomes inaccurate (i.e., delta of detla, β=-0.048, 95%CI=[-0.093, -0.003], p=0.035, STab 13).” — Reduction of performance when LLM becomes inaccurate compared to basic explanation
- p. 8 ✓ “When AI predictions were correct, participants trusted LLM explanations more than other methods (Fig. 2e), and this was more noticeable when explanations were of low quality (post -hoc pairwise estimated marginal means (EMMs) comparisons, LLM over GradCAM: β=0.117, 95%CI=[0.041, 0.192], p=0.002; LLM over CBIR: β=0.092, 95%CI=[0.021, 0.163], p=0.011, EFig. 2c, STab 15).” — Comparative trust and significance of LLM explanations when AI predictions are correct
- p. 8 ✓ “When AI predictions were incorrect, LLM explanations negatively impacted the alignment between participants’ confidence and accuracy (z=-3.788, p<0.001, two-side Fisher r-to-z test to compare correlation difference, EFig. 3c).” — Negative impact of incorrect LLM explanations on confidence alignment
- p. 9 ✓ “We found 11.5%±1.4% top -1 accuracy and 16.1%±1.8% top -3 accuracy in PCP’s differential diagnoses without AI, which is aligned with the prior work 30.” — PCP differential diagnosis accuracy without AI assistance
- p. 9 ✓ “In contrast to the general public in Study 1, for PCPs,basic AI assistance helped the most(top -1 accuracy β=0.258, 95%CI=[0.168, 0.349], p<0.001, Fig. 3b,STab 16).” — Benefit of basic AI assistance for PCPs
- p. 9 ✓ “Interestingly, we only observed significant confidence increase when PCPs were assisted by GradCAM (β=0.028, 95%CI=[0.005, 0.051], p=0.019) and LLM explanations (β=0.035, 95%CI=[0.012,0.058], p=0.003, EFig. 1b, STab 21).” — Confidence increases for PCPs assisted by specific XAI methods
- p. 9 ✓ “Improvements were significant in all four major diseases (+ 19.9-25.0%, ps<0.001, Fig. 3a, STab 17 -20).” — Significance of improvements across the four major diseases
- p. 9 ✓ “PCPs had disparate performance across skin tones as 4.6% (β=0.046, 95%CI=[0.013, 0.078], p=0.069, Fig. 3c), which was reduced to 2.9% (β=0.029, 95%CI=[-0.018, 0.076], p=0.248, STab 22) after AI assistance.” — PCP performance disparity across skin tones before and after AI
- p. 9 ✓ “In contrast with the general public, incorrect AI predictions had minimal impact on PCPs’ final decisions across all XAI methods (Fig. 3f, EFig. 2d-2f, βs=0-0.021, ps = 0.328-1.000).” — Minimal effect of incorrect AI predictions on PCP decisions
- p. 9 ✓ “Interestingly, for PCPs, LLM explanations were the least helpful method (+17.7%) and were 8.1% lower than the best improvement from the Basic explanations (β=-0.081, 95%CI=[-0.207, 0.044], p = 0.268, Fig. 3b, STab 16).” — Relative lack of helpfulness of LLM explanations for PCPs
- p. 10 ✓ “However, LLM explanations did help improve the alignment between PCP participants’ confidence and accuracy (correlation r=0.494, p=0.010, EFig. 3d, similar findings in top -3 performance, EFig. 5d) over No AI (correlation r=0.084, p=0.415, two -sided Fisher r-to-z test comparing the two correlations: z=2.368, p=0.018, EFig. 3d).” — Improvement in confidence and accuracy alignment for PCPs given LLM explanations
- p. 10 ✓ “This calibration benefit held even with incorrect AI predictions, where non-LLM explanations impaired alignment (Fisher r-to-z test z=2.572, p=0.010, EFig. 3f, similar in top-3 performance, p=0.059, EFig. 5f).” — Confidence calibration benefit holding with incorrect AI predictions
- p. 11 ✓ “Deferential PCPs also had a significantly lower performance in the initial round (β=0.194, 95%CI=[0.079, 0.310], p<0.001, Cohen’s d=1.578, Fig. 4e, STab 29), which could result from a lower level of critical thinking (p=0.028, measured by critical thinking questionnaire49, details see Method).” — Significantly lower initial performance among deferential PCPs
- p. 12 ✓ “LLM explanations led to relatively the largest proportion of fully deferential participants in the general public (Fig. 4c), although no significance between LLM and others was observed (ps=0.169-0.433, STab 30).” — Proportion of deferential general public participants given LLM explanations
- p. 12 ✓ “In contrast, LLM resulted in relatively the lowest proportion of deferential PCPs (Fig. 4f, ps=0.268 -0.587, STab 31).” — Proportion of deferential PCPs for LLM explanations
- p. 12 ✓ “In the second round, after humans received the same amount of information, there was no difference between Human-First and AI-First in either study (round 2, the general public: β=0.005, 95%CI=[ -0.017, 0.026], p=0.650; PCPs: β= -0.020, 95%CI=[ -0.091, 0.050], p=0.572.” — Lack of difference between paradigms in the second round
- p. 13 ✓ “With the AI-First paradigm, non-deferential participants still had better performance, especially at round 2 after reviewing the examples again without AI (the general public: β=0.031, 95%CI=[0.000, 0.062], p=0.049, STab 33; PCPs: β=0.218, 95%CI=[0.009, 0.426], p=0.041, STab 35).” — Performance of non-deferential participants in AI-First paradigm
- p. 13 ✓ “For the general public, the proportion was increased across all XAI methods (average 𝛥=+8.4%, although no significance observed after controlling all confounders, ps=0.067 -0.170, Fig. 5c, STab 36).” — Increase in proportion of deferential general public participants across XAI methods
- p. 13 ✓ “For PCPs, the largest deference increase was observed from LLM explanations (𝛥=+19.0%, Fig. 5f, EFig. 5m, STab 37).” — Largest deference increase observed in PCPs
- p. 14 ✓ “Congruent with previous research 30, PCPs’ diagnostic top -1 and top -3 accuracy are increased by 21.4% and 43.5% from a baseline of 11.5% and 16.1%.” — Baseline and increases in PCP diagnostic accuracy
- p. 14 ✓ “The general public’s performance also increased by 6.1% from 69.7% to 75.8%.” — Increase in general public performance
- p. 14 ✓ “Our fairness-constrained AI model helped humans reduce diagnostic disparities on skin tones, with a relative reduction of 46.9% (accuracy disparity from 3.2% to 1.7%) among the general public and 35.6% (from 4.5% to 2.7%) among PCPs.” — Reductions in diagnostic disparities on skin tones for both groups
- p. 14 ✓ “In line with our results, Groh et al 56 find similar diagnostic disparities across skin tones in PCPs without AI assistance and similar reductions in these disparities when PCPs had access to a similarly high accurate AI assistance tool (79.2% accuracy in this paper and 84.0% accuracy in the treatment DLS in Groh et al 56).” — Comparative diagnostic accuracy with prior study across skin tones
- p. 14 ✓ “However, when the AI assistance tool exhibited moderate performance (the 47.0% accuracy in the control DLS in Groh et al 56), PCP diagnostic disparities across skin tones increased.” — Performance level where PCP diagnostic disparities across skin tones increased
- p. 14 ✓ “While it provided the highest accuracy improvements (+13.4%) when its suggestions were right, it also led to the largest performance decrease ( -21.1%) when wrong.” — Highest accuracy improvement and largest performance decrease related to LLM suggestions
- p. 28 ✓ “Specifically, we combined 16 public and private datasets (see STab. 4 for details of each dataset), resulting in a total of 108,585 images after removing duplicates.” — Total number of datasets and images combined for study
- p. 28 ✓ “These images contain human expert annotated ground truth labels and cover a wide range of skin conditions, including nevus (N=24,746, 22.8%), melanoma (N=8,686, 8.0%), atopic dermatitis (N=1,912, 1.8%), pityriasis rosea (N=609, 0.6%), Lyme disease (N=248, 0.2%), CTCL (N=330, 0.3%), and other skin diseases.” — Frequency distribution of specific skin conditions in the dataset
- p. 28 ✓ “18,265 images (16.8%) also contain expert -annotated Fitzpatrick labels (Fitzpatrick labels 1-4: 15,845 out of 18,265 images, 86.8%; Fitzpatrick labels 5-6: 2,420 images, 13.2%).” — Number and proportions of images with Fitzpatrick labels
- p. 28 ✓ “For the actual user study, we randomly sampled 82 high -quality, expert-annotated images from the image pool for Stud y 1 with the general public (equally distributed between nevus and melanoma, and between Fitzpatrick labels 1 -4/5-6), and 182 images for Study 2 with medical experts (82 atopic dermatitis, 54 pityriasis rosea, 27 Lyme disease, 27 CTCL, and 92 other disease s, equally distributed between skin tones within each category).” — Number of images sampled for the user studies
- p. 28 ✓ “We trained two models, including a primary 5-class classification model (four main diseases and an “other” class) and a secondary 30-class classification model (30 other common diseases).” — Details on the number of classes for the primary and secondary models
- p. 29 ✓ “Our final binary classification model for Study 1 (CDANN, ViT -B/32 pretrained on ImageNet 21k, λ=0.218, learning rate=0.0005) achieved an overall weighted AUROC of 0.930 (light skin 0.933, dark skin 0.898, Δ=0.035) a weighted balanced accuracy of 0.850 (light skin 0.852, dark skin 0.831 , Δ=0.021).” — Performance metrics for the final binary classification model in Study 1
- p. 29 ✓ “Compared to the baseline method ERM (balanced accuracy 0.845, Δ=0.091), our model reduced the performance gap by 76.9%.” — Performance gap reduction compared to the ERM baseline
- p. 29 ✓ “The final secondary model (CDANN, ViT -B/32 pretrained on ImageNet 1k, λ = 0.377, learning rate = 0.00 03) achieved an overall a AUROC of 0.728 (light skin 0.714, dark skin 0.641, Δ=0.073), a weighted AUROC of 0.752 (light skin 0.798, dark skin 0.744, Δ=0.053) a balanced accuracy of 0.141 (light skin 0.157, dark skin 0.092, Δ=0.064).” — Performance metrics for the final secondary classification model
- p. 30 ✓ “After filtering, we collected 623 lay people from the general public for Study 1 and 153 PCPs for Study 2 (320 medical students in addition).” — Sample size collected for lay people, PCPs, and medical students
- p. 30 ✓ “In both studies, each participant evaluated 12 images and provided two rounds of diagnoses per image.” — Number of evaluated images and rounds of diagnoses per participant

## c. The estimates mapped to the estimands

### E_T1_Acc_Overall — In T1, AnyAI versus C_prior on O_Acc_T1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Acc_Overall | main | text | Linear mixed model on accuracy with AI assistance, controlling demographics and covariates. Effect is in proportion, reference mean in percent. |  | 69.7 | 0.8 |  | 75.8 | 0.7 | 14952 | 0.061 | 0.061 | regression_coefficient | outcome_units |  | [0.049, 0.074] |  | <0.001 |  |  | p. 6 ✓ “AI improved average accuracy of the nevus vs. melanoma detection task from 69.7±0.8% to 75.8%±0.7% (effect of AI assistance: β=0.061, 95%CI=[0.049, 0 .074], p<0.001” |  |

*Why est_T1_Acc_Overall is the main estimate:* Main result for the overall effect of AI assistance for the general public on diagnostic accuracy.

### E_T1_Acc_Basic — In T1, Basic versus C_prior on O_Acc_T1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Acc_Basic | main | text | Linear mixed model for Basic AI explanation vs no AI |  |  |  |  |  |  |  | 0.048 | 0.048 | regression_coefficient | outcome_units |  | [0.023, 0.073] |  | <0.001 |  |  | p. 8 ✓ “and the basic method (+4.8%, β=0.048, 95%CI=[0.023, 0.073], p<0.001), as shown in Fig. 2b and STab 7” |  |

*Why est_T1_Acc_Basic is the main estimate:* Subgroup of AI assistance (Basic XAI) presented alongside the main AI effect.

### E_T1_Acc_LLM — In T1, LLM versus C_prior on O_Acc_T1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Acc_LLM | main | text | Linear mixed model for LLM explanation vs no AI |  |  |  |  |  |  |  | 0.077 | 0.077 | regression_coefficient | outcome_units |  | [0.053, 0.101] |  | <0.001 |  |  | p. 8 ✓ “The LLM explanations provided an improvement of +7.7% (β=0.077, 95%CI=[0.053, 0.101], p<0.001)” |  |

*Why est_T1_Acc_LLM is the main estimate:* Subgroup of AI assistance (LLM XAI) presented alongside the main AI effect.

### E_T1_Acc_Skin_Light — In T1, AnyAI versus C_prior on O_Acc_T1, for light-skinned

*No estimate mapped.*

### E_T1_Acc_Skin_Dark — In T1, AnyAI versus C_prior on O_Acc_T1, for dark-skinned

*No estimate mapped.*

### E_T1_Acc_Skin_Gap — In T1, AnyAI versus C_prior on O_Acc_T1, for light-skinned vs dark-skinned

*No estimate mapped.*

### E_T1_Acc_AIRight — In T1, AnyAI versus C_prior on O_Acc_T1, for AI-right

*No estimate mapped.*

### E_T1_Acc_AIWrong — In T1, AnyAI versus C_prior on O_Acc_T1, for AI-wrong

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Acc_AIWrong | main | text | Linear mixed model for AnyAI vs no AI when AI prediction is wrong |  |  |  |  |  |  |  | -0.233 | -0.233 | regression_coefficient | outcome_units |  | [-0.307, -0.158] |  | <0.001 |  |  | p. 8 ✓ “incorrect predictions reduced the performance significantly (β=-0.233, 95%CI=[-0.307, -0.158], p<0.001, Fig. 2d, STab 12)” |  |

*Why est_T1_Acc_AIWrong is the main estimate:* Effect of AI assistance when the AI prediction is incorrect.

### E_T1_Acc_XAIHigh_Right — In T1, LLM versus C_prior on O_Acc_T1, for high XAI quality ... when AI is right

*No estimate mapped.*

### E_T1_AC_LLM — In T1, LLM versus C_prior on O_AC_Consist

*No estimate mapped.*

### E_T1_AC_NonLLM — In T1, NonLLM versus C_prior on O_AC_Consist

*No estimate mapped.*

### E_T1_Acc_Deferential — In T1, AnyAI versus C_prior on O_Acc_T1, for deferential

*No estimate mapped.*

### E_T1_Defer_LLM — In T1, LLM versus Basic on O_Defer

*No estimate mapped.*

### E_T1_Paradigm_Acc_Rd1 — In T1, AIFirst versus HumanFirst on O_Acc_T1, at the first round

*No estimate mapped.*

### E_T1_Paradigm_Acc_Rd2 — In T1, AIFirst versus HumanFirst on O_Acc_T1, at the second round

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Paradigm_Acc_Rd2 | main | text | Linear mixed model comparing AI-First to Human-First in round 2 |  |  |  |  |  |  |  | 0.005 | 0.005 | regression_coefficient | outcome_units |  | [-0.017, 0.026] | 0.65 |  |  |  | p. 12 ✓ “round 2, the general public: β=0.005, 95%CI=[ -0.017, 0.026], p=0.650” |  |

*Why est_T1_Paradigm_Acc_Rd2 is the main estimate:* Comparison of AI-First vs Human-First in the second round for the general public.

### E_T2_Top1_Overall — In T2, AnyAI versus C_prior on O_Top1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Top1_Overall | main | text | Linear mixed model on top-1 accuracy with AI assistance for PCPs |  | 11.5 | 1.4 |  |  |  | 3672 | 0.258 | 0.258 | regression_coefficient | outcome_units |  | [0.17, 0.26] |  | <0.001 |  |  | p. 9 ✓ “with a +21.5% in top -1 accuracy (β=0.258, 95%CI=[0.170, 0.260], p<0.001, Fig. 3a” |  |

*Why est_T2_Top1_Overall is the main estimate:* Main result for PCPs on overall Top-1 diagnostic accuracy with AI assistance.

### E_T2_Top1_Basic — In T2, Basic versus C_prior on O_Top1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Top1_Basic | main | text | Linear mixed model for Basic AI explanation vs no AI on top-1 accuracy for PCPs |  |  |  |  |  |  |  | 0.258 | 0.258 | regression_coefficient | outcome_units |  | [0.168, 0.349] |  | <0.001 |  |  | p. 9 ✓ “basic AI assistance helped the most(top -1 accuracy β=0.258, 95%CI=[0.168, 0.349], p<0.001, Fig. 3b,STab 16)” |  |

*Why est_T2_Top1_Basic is the main estimate:* Effect of the most helpful AI assistance (Basic) for PCPs.

### E_T2_Top1_Skin_Light — In T2, AnyAI versus C_prior on O_Top1, for light-skinned

*No estimate mapped.*

### E_T2_Top1_AIRight — In T2, AnyAI versus C_prior on O_Top1, for AI-right

*No estimate mapped.*

### E_T2_Top3_Overall — In T2, AnyAI versus C_prior on O_Top3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Top3_Overall | main | text | Linear mixed model on top-3 accuracy with AI assistance for PCPs |  | 16.1 | 1.8 |  |  |  | 3672 | 0.450 | 0.45 | regression_coefficient | outcome_units |  | [0.352, 0.548] |  | <0.001 |  |  | p. 9 ✓ “and a +43.5% in top -3 accuracy (β=0.450, 95%CI=[0.352, 0.548], p<0.001, EFig. 6a, STab 16)” |  |

*Why est_T2_Top3_Overall is the main estimate:* Main result for PCPs on overall Top-3 diagnostic accuracy with AI assistance.

### E_T3_Top1_Overall — In T3, AnyAI versus C_prior on O_Top1

*No estimate mapped.*

### E_T3_Top1_LLM_AIWrong — In T3, LLM versus C_prior on O_Top1, for AI-wrong

*No estimate mapped.*

### Estimands without a number

- E_T1_Acc_Skin_Light: The text discusses the reduction in the performance gap between skin tones but does not print the point estimate for the effect of AI on light-skinned participants alone.
- E_T1_Acc_Skin_Dark: The text discusses the reduction in the performance gap between skin tones but does not print the point estimate for the effect of AI on dark-skinned participants alone.
- E_T1_Acc_Skin_Gap: The text gives the disparities at round 1 and round 2, and states a 46.9% relative reduction, but does not provide the direct difference-in-differences point estimate.
- E_T1_Acc_AIRight: The text lists the specific effects for Basic, GradCAM, CBIR, and LLM when AI is right, but not the overall AnyAI effect.
- E_T1_Acc_XAIHigh_Right: The figure prints no numbers and the text only mentions LLM vs GradCAM/CBIR under low XAI quality conditions.
- E_T1_AC_LLM: No number is printed for the overall effect of LLM on the accuracy-confidence consistency in T1.
- E_T1_AC_NonLLM: No number is printed for the overall effect of NonLLM on the accuracy-confidence consistency in T1.
- E_T1_Acc_Deferential: The text reports an observational difference without AI between deferential and non-deferential, but not the effect of AnyAI for deferential.
- E_T1_Defer_LLM: The figure prints no numbers and the text only notes that LLM led to the largest proportion without a point estimate for LLM vs Basic.
- E_T1_Paradigm_Acc_Rd1: The text mentions significantly better performance in the first round but prints no point estimate.
- E_T2_Top1_Skin_Light: The text mentions a reduction in the gap but no point estimate for the effect on light-skinned participants alone.
- E_T2_Top1_AIRight: No numbers printed in figures or text for this subgroup effect.
- E_T3_Top1_Overall: No numbers printed in figures or text for this estimand for medical students.
- E_T3_Top1_LLM_AIWrong: No numbers printed in figures or text for this estimand for medical students.

### Effect estimates in the exhibits that belong to no estimand

- text, PCPs: β= -0.020: task T2, AIFirst vs HumanFirst on O_Acc_T1 at second round
- text, +17.7%: task T2, LLM vs C_prior on O_Top1
- text, β=-0.081: task T2, LLM vs Basic on O_Top1
- text, β=0.018: task T1, AnyAI vs C_prior on O_Conf
- text, β=0.028: task T2, GradCAM vs C_prior on O_Conf
- text, β=0.035: task T2, LLM vs C_prior on O_Conf
- text, r=0.494: task T2, LLM vs C_prior on O_AC_Consist (post-AI correlation)
- text, β=0.031: task T1, non-deferential vs deferential on O_Acc_T1 in AIFirst round 2
- text, β=0.218: task T2, non-deferential vs deferential on O_Top1 in AIFirst round 2
- text, 𝛥=+8.4%: task T1, AIFirst vs HumanFirst on O_Defer
- text, 𝛥=+19.0%: task T2, AIFirst vs HumanFirst for LLM on O_Defer
- text, +13.4%: task T1, LLM vs C_prior on O_Acc_T1 for AI-right
- text, -21.1%: task T1, LLM vs C_prior on O_Acc_T1 for AI-wrong
- text, β=0.117: task T1, LLM vs GradCAM on O_Acc_T1 for AI-right Low XAI
- text, β=0.092: task T1, LLM vs CBIR on O_Acc_T1 for AI-right Low XAI
- text, β=-0.048: task T1, LLM vs Basic on O_Acc_T1 for AI-wrong minus AI-right (delta of delta)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 30 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 30 ✓) |
| period_end_month | 9 |
| sample_size | 1096 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | ["productivity", "inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper comprises essentially three samples (general public, primary care physicians, and medical students) each doing respective skin diagnosis tasks across varying XAI and sequence paradigms." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Binary classification of skin images" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Initial round without AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No AI assistance (baseline)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Any AI assistance" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Assistance from any of the evaluated AI methods" (p. 6 ✓) |
| arm_notes | "Aggregated condition." |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Basic AI explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic AI model predictions and confidence scores" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "GradCAM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with GradCAM heatmaps" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "CBIR explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with Content-Based Image Retrieval examples" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "LLM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with multimodal LLM semantic explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4V" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Non-LLM explanations" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "Assistance from Basic, GradCAM, or CBIR AI methods" (p. 34 ✓) |
| arm_notes | "Aggregated condition representing non-semantic explanations." |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Human-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants make an initial diagnosis before seeing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "AI-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public without medical backgrounds" (p. 30 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants view the AI suggestions simultaneously with the first viewing of the image" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ViT-B/32" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "open-ended differential diagnosis of skin diseases" |
| task_label | "analytical_problem_solving" (p. 4 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Initial round without AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No AI assistance (baseline)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Any AI assistance" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Assistance from any of the evaluated AI methods" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Basic AI explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic AI model predictions and confidence scores" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "GradCAM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with GradCAM heatmaps" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "CBIR explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with Content-Based Image Retrieval examples" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "LLM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with multimodal LLM semantic explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4V" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Non-LLM explanations" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "Assistance from Basic, GradCAM, or CBIR AI methods" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Human-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants make an initial diagnosis before seeing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "AI-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians, PCPs" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants view the AI suggestions simultaneously with the first viewing of the image" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "open-ended differential diagnosis of skin diseases" |
| task_label | "analytical_problem_solving" (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Initial round without AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No AI assistance (baseline)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Any AI assistance" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Assistance from any of the evaluated AI methods" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Basic AI explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic AI model predictions and confidence scores" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "GradCAM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with GradCAM heatmaps" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "CBIR explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with Content-Based Image Retrieval examples" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "LLM explanation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI predictions with multimodal LLM semantic explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4V" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Non-LLM explanations" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "Assistance from Basic, GradCAM, or CBIR AI methods" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Human-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants make an initial diagnosis before seeing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "AI-First paradigm" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants view the AI suggestions simultaneously with the first viewing of the image" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DenseNet-121" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 30 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 30 ✓) |
| ai_measure | "experimental_access" (p. 30 ✓) |

## The assembled record and its checks

3 task(s), 27 arm(s), 13 result row(s) (5 reference-arm rows, 13 marked main). Quotes found: 395/396.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall diagnostic accuracy | full sample |  | reference | ✓ |  | 69.7 | 0.8 |  |  |  | text |
| T1 | T1 | C | Overall diagnostic accuracy | full sample |  | main | ✓ |  | 75.8 | 0.7 | 0.061 |  | <0.001 | text |
| T1 | T2 | C | Overall diagnostic accuracy | full sample |  | main | ✓ |  |  |  | 0.048 |  | <0.001 | text |
| T1 | T5 | C | Overall diagnostic accuracy | full sample |  | main | ✓ |  |  |  | 0.077 |  | <0.001 | text |
| T1 | C |  | Overall diagnostic accuracy | AI-wrong |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall diagnostic accuracy | AI-wrong |  | main | ✓ |  |  |  | -0.233 |  | <0.001 | text |
| T1 | T7 |  | Overall diagnostic accuracy | full sample | the second round | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T8 | T7 | Overall diagnostic accuracy | full sample | the second round | main | ✓ |  |  |  | 0.005 |  | 0.65 | text |
| T2 | C |  | Top-1 accuracy | full sample |  | reference | ✓ |  | 11.5 | 1.4 |  |  |  | text |
| T2 | T1 | C | Top-1 accuracy | full sample |  | main | ✓ |  |  |  | 0.258 |  | <0.001 | text |
| T2 | T2 | C | Top-1 accuracy | full sample |  | main | ✓ |  |  |  | 0.258 |  | <0.001 | text |
| T2 | C |  | Top-3 accuracy | full sample |  | reference | ✓ |  | 16.1 | 1.8 |  |  |  | text |
| T2 | T1 | C | Top-3 accuracy | full sample |  | main | ✓ |  |  |  | 0.450 |  | <0.001 | text |

### Checks: 2 failing, 47 warnings

- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 3): "review clinical images... digital studies"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 1096 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 14952 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 3672 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[4].effect:n_obs` n_not_in_quote: n_obs = 3672 is not in the quote (counts are often stated elsewhere)
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Acc_T1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O_Acc_T1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T6 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T6 vs C on O_Acc_T1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T7 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T7 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T7 vs C on O_Acc_T1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T8 vs C on O_Defer
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T8 vs C on O_AC_Consist
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T8 vs C on O_Acc_T1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T6 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T6 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T7 vs C on O_Top3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T8 vs C on O_Top1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T8 vs C on O_Top3
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C on O_Top1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T3 vs C on O_Top1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T4 vs C on O_Top1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T6 vs C on O_Top1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T7 vs C on O_Top1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T8 vs C on O_Top1
- **warn** `estimates[est_T1_Acc_Overall]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **info** `estimates[est_T1_Acc_Basic]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Acc_LLM]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Acc_AIWrong]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T1_Paradigm_Acc_Rd2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T2_Top1_Basic]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 9 of 9; outcomes 6 of 6
- estimands: 22 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 10/12, arms 196/216
- design cells over 0 runs and the primary: 238 agree, 3 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality', 'productivity') (1), ('productivity',) (1), () (1)
- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[2].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also evaluating_classifying (1)
