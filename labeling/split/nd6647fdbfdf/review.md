# Split extraction, a trial — Explainable AI as a Double-Edged Sword in Dermatology: The Impact on Clinicians versus The Public (nd6647fdbfdf)

Four passes run 2026-12-03 06:17 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 458,933 input and 142,399 output tokens, about $2.63. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | General public melanoma vs. nevus classification | Participants reviewed clinical images of skin and performed a binary classification task to distinguish melanoma vs. nevus. | 623 lay people | p. 3 ✓ “Study 1 engaged 623 subjects (314 females, 305 males, 4 non-binary or others, aged 33±9) from the general public without medical backgrounds, in which participants reviewed clinical images of skin and performed a binary classification task to distinguish melanoma vs. nevus (Fig. 1b).” |
| T2 | PCP differential diagnosis | Primary care physicians performed an open-ended differential diagnosis of skin diseases with free-text entry. | 153 primary care physicians | p. 4 ✓ “Study 2 involved 153 PCPs (66 females, 84 males, 3 non-binary or others, aged 34±10, years of practice experience range from 1 to 25 years, average experience 6 years). They performed a more complex open-ended differential diagnosis with free-text entry.” |
| T3 | Medical student differential diagnosis | Medical students performed the same open-ended differential diagnosis task as Study 2. | 320 medical students | p. 4 ✓ “we additionally recruited 320 medical students (171 females, 141 males, 8 non-binary or others, aged 28±9) with less expertise in dermatology to compare to the cohort reported in Study 2” |
| T4 | Pooled PCP and Medical Student deference comparison | Pooled over T2 and T3 to compare deferential behavior between PCPs and medical students. | 153 PCPs and 320 medical students | p. 15 ✓ “To isolate the impact of task difficulty levels, we compared medical students to PCPs and found that students are more easily misled by LLM than PCPs.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_prior | Without AI Assistance | Participants made unassisted initial diagnoses | All participants in the Human-First paradigm (Round 1) |  |  | p. 30 ✓ “In the Human-First paradigm, participants made unassisted initial diagnoses and reported their confidence before receiving AI input at Round 1.” |
| C2 | T1, T2, T3 | yes | other_ai | Basic AI | Basic outcomes with model prediction and confidence | Participants assigned to Basic AI condition |  |  | p. 4 ✓ “four XAI methods (Basic outcomes with model prediction and confidence” |
| T1 | T1, T2, T3 |  |  | GradCAM | GradCAM: highlighting which areas contribute to the model prediction | Participants assigned to GradCAM condition |  |  | p. 4 ✓ “GradCAM: highlighting which areas contribute to the model prediction” |
| T2 | T1, T2, T3 |  |  | CBIR | CBIR: presenting similar images with the same label as the prediction | Participants assigned to CBIR condition |  |  | p. 4 ✓ “CBIR: presenting similar images with the same label as the prediction” |
| T3 | T1, T2, T3 |  |  | LLM | multimodal LLM: semantic explanations of the reason for the model prediction | Participants assigned to LLM condition |  |  | p. 4 ✓ “multimodal LLM: semantic explanations of the reason for the model prediction” |
| T4 | T1, T2, T3 |  |  | AI Assistance | Participants made decisions with the help of AI model outcomes and explanations | All participants receiving AI assistance |  |  | p. 4 ✓ “participants also made two decision rounds in AI-First: after making the first round of decision with AI” |
| C3 | T1, T2, T3 | yes | other | AI-First | AI-First, where users review both images and AI suggestions before making the final decision | Participants assigned to AI-First condition |  |  | p. 4 ✓ “AI-First, where users review both images and AI suggestions before making the final decision” |
| T5 | T1, T2, T3 |  |  | Human-First | Human-First, where users make a decision first before reviewing AI suggestions | Participants assigned to Human-First condition |  |  | p. 4 ✓ “Human-First, where users make a decision first before reviewing AI suggestions” |
| C4 | T4 | yes | other | Medical Students | Medical students performing the diagnosis task | Medical students | 320 | p. 4 ✓ “we additionally recruited 320 medical students” | p. 4 ✓ “we additionally recruited 320 medical students (171 females, 141 males, 8 non-binary or others, aged 28±9)” |
| T6 | T4 |  |  | PCPs | Primary care physicians performing the diagnosis task | Primary care physicians | 153 | p. 4 ✓ “Study 2 involved 153 PCPs” | p. 4 ✓ “Study 2 involved 153 PCPs (66 females, 84 males, 3 non-binary or others, aged 34±10, years of practice experience range from 1 to 25 years, average experience 6 years).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Acc | diagnostic accuracy | percent | up | performance | pass_rate | productivity_quality | worker | Responses for Study 1 were evaluated using standard binary outcome measures. | p. 5 ✓ “Responses for Study 1 were evaluated using standard binary outcome measures.” |
| O_Top1 | top-1 accuracy | percent | up | performance | pass_rate | productivity_quality | worker | manually evaluated all text entered in the “Diagnosis” section to determine the top-1 (based on the first entry) compared to the ground truth. | p. 5 ✓ “two authors with medical expertise manually evaluated all text entered in the “Diagnosis” section to determine the top-1 (based on the first entry) and top-3 accuracy” |
| O_Top3 | top-3 accuracy | percent | up | performance | pass_rate | productivity_quality | worker | manually evaluated all text entered in the “Diagnosis” section to determine top-3 accuracy (based on all three entries) compared to the ground truth. | p. 5 ✓ “determine the top-1 (based on the first entry) and top-3 accuracy (based on all three entries) compared to the ground truth.” |
| O_Conf | diagnosis confidence | percent | up | subjective |  | secondary_outcome | worker | Besides decisions, participants also rated their confidence in their decisions at each round. | p. 5 ✓ “Besides decisions, participants also rated their confidence in their decisions at each round.” |
| O_Deference | proportion of deferential participants | proportion | neutral | behaviour |  | other | worker | calculated proportion of participants who only answered correctly when AI was correct, and therefore answered incorrectly when AI was wrong | p. 9 ✓ “We term participants who only answered correctly when AI was correct, and therefore answered incorrectly when AI was wrong, as “deferential participants”.” |
| O_Consistency | accuracy-confidence consistency | correlation coefficient | up | performance | dispersion | performance_dispersion | worker | two-side Fisher r-to-z test to compare correlation difference | p. 10 ✓ “two-sided Fisher r-to-z test comparing the two correlations: z=2.368, p=0.018, EFig. 3d” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T4 vs C | O_Acc | full sample |  | pre_vs_post |  | Fig. 2, STable 7 | In T1, T_AnyAI versus C_NoAI on O_Acc | p. 6 ✓ “AI improved average accuracy of the nevus vs. melanoma detection task from 69.7±0.8% to 75.8%±0.7%” |
| E2 | T1 | T4 vs C | O_Acc | Nevus |  | pre_vs_post |  | Fig. 2, STable 8 | In T1, T_AnyAI versus C_NoAI on O_Acc, for Nevus | p. 7 ✓ “the majority of the improvement came from nevus classification” |
| E3 | T1 | T4 vs C | O_Acc | Melanoma |  | pre_vs_post |  | Fig. 2, STable 9 | In T1, T_AnyAI versus C_NoAI on O_Acc, for Melanoma | p. 60 ✓ “STable 9 \| Linear Mixed Model Results on Overall Diagnostic Performance in General Public (Target Outcome: Accuracy, Melanoma Group)” |
| E4 | T1 | T4 vs C | O_Acc | Light vs. Dark skin |  | interaction |  | Fig. 2, STable 11 | In T1, T_AnyAI versus C_NoAI on O_Acc, for Light vs. Dark skin | p. 7 ✓ “With the help of AI model humans achieved a more balanced diagnosis performance across patient skin tones” |
| E5 | T1 | T4 vs C | O_Acc | AI Right |  | pre_vs_post |  | Fig. 2 | In T1, T_AnyAI versus C_NoAI on O_Acc, for AI Right | p. 8 ✓ “general public's diagnostic accuracy improved when AI provided correct predictions” |
| E6 | T1 | T4 vs C | O_Acc | AI Wrong |  | pre_vs_post |  | Fig. 2 | In T1, T_AnyAI versus C_NoAI on O_Acc, for AI Wrong | p. 8 ✓ “while incorrect predictions reduced the performance significantly” |
| E7 | T1 | T2 vs C2 | O_Acc | full sample |  | ai_variant |  | Fig. 2, STable 7 | In T1, T_CBIR versus C_Basic on O_Acc | p. 8 ✓ “followed by CBIR (+6.3%, β=0.063, 95%CI=[0.039, 0.087], p<0.001)” |
| E8 | T1 | T1 vs C2 | O_Acc | full sample |  | ai_variant |  | Fig. 2, STable 7 | In T1, T_GradCAM versus C_Basic on O_Acc | p. 8 ✓ “GradCAM (+5.5%, β=0.054, 95%CI=[0.028, 0.081], p<0.001)” |
| E9 | T1 | T3 vs C2 | O_Acc | full sample |  | ai_variant |  | Fig. 2, STable 7 | In T1, T_LLM versus C_Basic on O_Acc | p. 8 ✓ “The LLM explanations provided an improvement of +7.7% (β=0.077, 95%CI=[0.053, 0.101], p<0.001)” |
| E10 | T1 | T4 vs C | O_Conf | full sample |  | pre_vs_post |  | EFig. 1, STable 10 | In T1, T_AnyAI versus C_NoAI on O_Conf | p. 7 ✓ “Participants also had a modest increase in diagnosis confidence by 1.5% with AI assistance” |
| E11 | T1 | T3 vs C2 | O_Acc | AI Right |  | ai_variant |  | Fig. 2, STable 12 | In T1, T_LLM versus C_Basic on O_Acc, for AI Right | p. 8 ✓ “Correct LLM advice (+13.4%) enhanced performance more than other AI explanations” |
| E12 | T1 | T3 vs C2 | O_Acc | AI Wrong |  | ai_variant |  | Fig. 2, STable 12 | In T1, T_LLM versus C_Basic on O_Acc, for AI Wrong | p. 8 ✓ “incorrect LLM advice decreased performance most (-21.1%, basic -14.6%, GradCAM -15.3%, and CBIR -17.0%, Fig. 2f)” |
| E13 | T1 | T3 vs C2 | O_Acc | AI Right, Low XAI Quality |  | ai_variant |  | EFig. 2, STable 14, STable 15 | In T1, T_LLM versus C_Basic on O_Acc, for AI Right, Low XAI Quality | p. 8 ✓ “this was more noticeable when explanations were of low quality” |
| E14 | T1 | T3 vs C | O_Consistency | full sample |  | ai_vs_no_ai |  | EFig. 3 | In T1, T_LLM versus C_NoAI on O_Consistency | p. 8 ✓ “When AI predictions were incorrect, LLM explanations negatively impacted the alignment between participants’ confidence and accuracy” |
| E15 | T1 | T4 vs C | O_Acc | Deferential vs Non-deferential |  | interaction |  | STable 28 | In T1, T_AnyAI versus C_NoAI on O_Acc, for Deferential vs Non-deferential | p. 11 ✓ “deferential participants had significantly lower initial diagnostic accuracy (65.8%) compared to non-deferential participants (72.5%) before receiving AI suggestions” |
| E16 | T1 | T3 vs C2 | O_Deference | full sample |  | ai_variant |  | Fig. 4, STable 30 | In T1, T_LLM versus C_Basic on O_Deference | p. 12 ✓ “LLM explanations led to relatively the largest proportion of fully deferential participants in the general public (Fig. 4c)” |
| E17 | T1 | T5 vs C3 | O_Acc | full sample | Round 1 | other |  | Fig. 5, STable 32 | In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 1 | p. 12 ✓ “both the general public and PCPs had significantly better performance in the first round with AI-First (ps<0.001, Fig. 5a & d)” |
| E18 | T1 | T5 vs C3 | O_Acc | full sample | Round 2 | other |  | Fig. 5, STable 32 | In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 2 | p. 12 ✓ “In the second round, after humans received the same amount of information, there was no difference between Human-First and AI-First in either study” |
| E19 | T1 | T5 vs C3 | O_Deference | full sample |  | other |  | Fig. 5, STable 36 | In T1, T_HumanFirst versus C_AIFirst on O_Deference | p. 13 ✓ “putting AI suggestions ahead increased the proportion of deferential participants in most cases (Fig. 5c, f).” |
| E20 | T2 | T4 vs C | O_Top1 | full sample |  | pre_vs_post |  | Fig. 3, STable 16 | In T2, T_AnyAI versus C_NoAI on O_Top1 | p. 9 ✓ “The performance was significantly improved with AI suggestions, with a +21.5% in top-1 accuracy” |
| E21 | T2 | T4 vs C | O_Top3 | full sample |  | pre_vs_post |  | EFig. 6, STable 16 | In T2, T_AnyAI versus C_NoAI on O_Top3 | p. 9 ✓ “and a +43.5% in top-3 accuracy” |
| E22 | T2 | T4 vs C | O_Top1 | Atopic Dermatitis |  | pre_vs_post |  | Fig. 3, STable 17 | In T2, T_AnyAI versus C_NoAI on O_Top1, for Atopic Dermatitis | p. 9 ✓ “Improvements were significant in all four major diseases (+19.9-25.0%, ps<0.001, Fig. 3a, STab 17-20).” |
| E23 | T2 | T4 vs C | O_Top1 | Pityriasis Rosea |  | pre_vs_post |  | Fig. 3, STable 18 | In T2, T_AnyAI versus C_NoAI on O_Top1, for Pityriasis Rosea | p. 73 ✓ “Target Outcome: Top-1 Accuracy, Pityriasis Rosea Group” |
| E24 | T2 | T4 vs C | O_Top1 | Lyme disease |  | pre_vs_post |  | Fig. 3, STable 19 | In T2, T_AnyAI versus C_NoAI on O_Top1, for Lyme disease | p. 74 ✓ “Target Outcome: Top-1 Accuracy, Lyme Group” |
| E25 | T2 | T4 vs C | O_Top1 | CTCL |  | pre_vs_post |  | Fig. 3, STable 20 | In T2, T_AnyAI versus C_NoAI on O_Top1, for CTCL | p. 76 ✓ “Target Outcome: Top-1 Accuracy, CTCL Group” |
| E26 | T2 | T4 vs C | O_Top1 | Light vs. Dark skin |  | interaction |  | Fig. 3, STable 22 | In T2, T_AnyAI versus C_NoAI on O_Top1, for Light vs. Dark skin | p. 9 ✓ “PCPs had disparate performance across skin tones as 4.6% (β=0.046, 95%CI=[0.013, 0.078], p=0.069, Fig. 3c), which was reduced to 2.9%” |
| E27 | T2 | T3 vs C2 | O_Top1 | full sample |  | ai_variant |  | Fig. 3, STable 16 | In T2, T_LLM versus C_Basic on O_Top1 | p. 9 ✓ “LLM explanations were the least helpful method (+17.7%) and were 8.1% lower than the best improvement from the Basic explanations” |
| E28 | T2 | T3 vs C2 | O_Conf | full sample |  | ai_variant |  | EFig. 1, STable 21 | In T2, T_LLM versus C_Basic on O_Conf | p. 9 ✓ “we only observed significant confidence increase when PCPs were assisted by GradCAM (β=0.028, 95%CI=[0.005, 0.051], p=0.019) and LLM explanations” |
| E29 | T2 | T3 vs C2 | O_Top1 | AI Wrong |  | ai_variant |  | Fig. 3, STable 23, STable 24 | In T2, T_LLM versus C_Basic on O_Top1, for AI Wrong | p. 9 ✓ “incorrect AI predictions had minimal impact on PCPs’ final decisions across all XAI methods (Fig. 3f, EFig. 2d-2f, βs=0-0.021, ps = 0.328-1.000).” |
| E30 | T2 | T3 vs C | O_Consistency | full sample |  | ai_vs_no_ai |  | EFig. 3 | In T2, T_LLM versus C_NoAI on O_Consistency | p. 10 ✓ “LLM explanations did help improve the alignment between PCP participants’ confidence and accuracy (correlation r=0.494, p=0.010, EFig. 3d” |
| E31 | T2 | T4 vs C | O_Top1 | Deferential vs Non-deferential |  | interaction |  | Fig. 4, STable 29 | In T2, T_AnyAI versus C_NoAI on O_Top1, for Deferential vs Non-deferential | p. 11 ✓ “Deferential PCPs also had a significantly lower performance in the initial round” |
| E32 | T2 | T3 vs C2 | O_Deference | full sample |  | ai_variant |  | Fig. 4, STable 31 | In T2, T_LLM versus C_Basic on O_Deference | p. 12 ✓ “LLM resulted in relatively the lowest proportion of deferential PCPs” |
| E33 | T2 | T5 vs C3 | O_Top1 | full sample | Round 2 | other |  | Fig. 5, STable 34 | In T2, T_HumanFirst versus C_AIFirst on O_Top1, at Round 2 | p. 12 ✓ “PCPs: β=-0.020, 95%CI=[-0.091, 0.050], p=0.572. Linear mixed models on accuracy with human-AI collaboration paradigm” |
| E34 | T4 | T6 vs C4 | O_Deference | full sample |  | association |  | STable 25, EFig. 4 | In T_pooled, T_PCP versus C_MedStudent on O_Deference | p. 82 ✓ “Linear Mixed Model Results on Differential Portion Across Medical Expertise among PCPs and Medical Students” |

## b. The exhibits as printed

### STable 7 (p. 58) — Linear Mixed Model Results on Overall Diagnostic Performance in General Public (Target Outcome: Accuracy)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.669 | 0.0009 | <0.001 | (0.607, 0.731) | ∗∗∗ |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.048 | 0.0002 | <0.001 | (0.023, 0.073) | ∗∗∗ |
| Explanation Group (Ref: Basic AI) |  |  |  |  |  |
| CBIR | -0.015 | 0.0004 | 0.500 | (-0.057, 0.028) |  |
| GradCAM | 0.025 | 0.0005 | 0.272 | (-0.020, 0.071) |  |
| LLM | -0.015 | 0.0005 | 0.494 | (-0.057, 0.028) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.008 | 0.0004 | 0.712 | (-0.046, 0.031) |  |
| 35 - 44 | -0.022 | 0.0005 | 0.708 | (-0.051, 0.034) |  |
| 45 - 54 | 0.048 | 0.0023 | 0.218 | (-0.028, 0.123) |  |
| 55 - 64 | 0.051 | 0.0023 | 0.285 | (-0.042, 0.144) |  |
| 65 or older | 0.044 | 0.0085 | 0.629 | (-0.136, 0.225) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.038 | 0.0002 | 0.010 | (-0.066, -0.009) | ∗ |
| Other | -0.016 | 0.0059 | 0.834 | (-0.167, 0.135) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.077 | 0.0014 | 0.042 | (0.003, 0.152) | ∗ |
| Black/African American | 0.035 | 0.0013 | 0.343 | (-0.037, 0.106) |  |
| Hispanic/Latino/Spanish Origin | 0.079 | 0.0015 | 0.042 | (0.003, 0.155) | ∗ |
| Native Hawaiian/Other Pacific Islander | 0.030 | 0.0038 | 0.628 | (-0.092, 0.152) |  |
| Other | 0.044 | 0.0014 | 0.243 | (-0.030, 0.117) |  |
| White | 0.037 | 0.0006 | 0.124 | (-0.010, 0.084) |  |
| Skin Disease Experience (Ref: No) |  |  |  |  |  |
| Yes | -0.002 | 0.0001 | 0.913 | (-0.032, 0.029) |  |
| Other Covariates |  |  |  |  |  |
| HAI Collaboration Experience | 0.005 | <0.0001 | 0.002 | (0.002, 0.009) | ∗∗ |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Explanation Group CBIR | 0.015 | 0.0003 | 0.385 | (-0.019, 0.050) |  |
| Decision Rd. 2 : Explanation Group GradCAM | 0.007 | 0.0003 | 0.725 | (-0.030, 0.044) |  |
| Decision Rd. 2 : Explanation Group LLM | 0.029 | 0.0003 | 0.102 | (0.006, 0.064) |  |
| Post-hoc Pairwise Estimated Marginal Means (EMMs) Comparisons – Rd. 1 vs. Rd. 2 (across all XAI methods) |  |  |  |  |  |
| Rd. 1 vs. Rd. 2 | 0.061 | 0.0064 | <0.001 | (0.049, 0.074) | ∗∗∗ |
| Post-hoc Pairwise Estimated Marginal Means (EMMs) Comparisons – XAI Explanations (Rd. 1 vs. Rd. 2) |  |  |  |  |  |
| Basic AI (Rd. 1 vs. Rd. 2) | 0.048 | 0.0001 | <0.001 | (0.023, 0.073) | ∗∗∗ |
| CBIR (Rd. 1 vs. Rd. 2) | 0.063 | 0.0001 | <0.001 | (0.039, 0.087) | ∗∗∗ |
| GradCAM (Rd. 1 vs. Rd. 2) | 0.054 | 0.0002 | <0.001 | (0.028, 0.081) | ∗∗∗ |
| LLM (Rd. 1 vs. Rd. 2) | 0.077 | 0.0001 | <0.001 | (0.053, 0.101) | ∗∗∗ |

### STable 10 (p. 61) — Linear Mixed Model Results on Overall Diagnostic Confidence in General Public (Target Outcome: Confidence)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.743 | 0.001 | <0.001 | (0.680, 0.805) | ∗∗∗ |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.018 | <0.0001 | <0.001 | (0.010, 0.027) | ∗∗∗ |
| Explanation Group (Ref: Basic AI) |  |  |  |  |  |
| CBIR | 0.024 | 0.0005 | 0.246 | (-0.016, 0.064) |  |
| GradCAM | 0.026 | 0.0005 | 0.243 | (-0.017, 0.069) |  |
| LLM | -0.004 | 0.0005 | 0.834 | (-0.045, 0.036) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | 0.004 | 0.0004 | 0.841 | (-0.035, 0.043) |  |
| 35 - 44 | 0.007 | 0.0005 | 0.743 | (-0.036, 0.051) |  |
| 45 - 54 | 0.101 | 0.0016 | 0.011 | (0.017, 0.185) | ∗ |
| 55 - 64 | 0.110 | 0.0058 | 0.025 | (0.014, 0.205) | ∗ |
| 65 or older | -0.026 | 0.0090 | 0.786 | (-0.211, 0.160) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | 0.013 | 0.0002 | 0.382 | (-0.016, 0.042) |  |
| Other | -0.138 | 0.0062 | 0.081 | (-0.294, 0.017) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | -0.018 | 0.0014 | 0.643 | (-0.094, 0.058) |  |
| Black/African American | 0.001 | 0.0014 | 0.985 | (-0.073, 0.074) |  |
| Hispanic/Latino/Spanish Origin | 0.044 | 0.0016 | 0.271 | (-0.034, 0.122) |  |
| Native Hawaiian/Other Pacific Islander | 0.002 | 0.0036 | 0.970 | (-0.123, 0.128) |  |
| Other | 0.007 | 0.0016 | 0.858 | (-0.069, 0.082) |  |
| White | 0.018 | 0.0006 | 0.476 | (-0.031, 0.066) |  |
| Skin Disease Experience (Ref: No) |  |  |  |  |  |
| Yes | 0.067 | 0.0003 | <0.001 | (0.036, 0.099) | ∗∗∗ |
| Other Covariates |  |  |  |  |  |
| HAI Collaboration Experience | 0.002 | <0.0001 | 0.165 | (-0.001, 0.006) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Explanation Group CBIR | -0.006 | <0.0001 | 0.351 | (-0.018, 0.006) |  |
| Decision Rd. 2 : Explanation Group GradCAM | -0.010 | <0.0001 | 0.132 | (-0.023, 0.003) |  |
| Decision Rd. 2 : Explanation Group LLM | 0.001 | <0.0001 | 0.915 | (-0.012, 0.013) |  |
| Post-hoc Pairwise EMMs Comparisons – XAI Explanations (Rd. 1 vs. Rd. 2) |  |  |  |  |  |
| Basic AI (Rd. 1 vs. Rd. 2) | 0.019 | 0.0002 | <0.001 | (0.023, 0.073) | ∗∗∗ |
| CBIR (Rd. 1 vs. Rd. 2) | 0.013 | 0.0002 | 0.004 | (0.039, 0.087) | ∗∗ |
| GradCAM (Rd. 1 vs. Rd. 2) | 0.008 | 0.0002 | 0.083 | (0.028, 0.081) |  |
| LLM (Rd. 1 vs. Rd. 2) | 0.019 | 0.0002 | <0.001 | (0.053, 0.101) | ∗∗∗ |

### STable 11 (p. 62) — Linear Mixed Model Results on Diagnostic Performance Across Skin Tones in General Public before AI assistance (Target Outcome: Accuracy)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.649 | 0.0008 | <0.001 | (0.594, 0.705) | ∗∗∗ |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.069 | 0.0001 | <0.001 | (0.045, 0.093) | ∗∗∗ |
| Skin Tone (Ref: Dark) |  |  |  |  |  |
| Light | 0.033 | 0.0001 | 0.007 | (0.009, 0.057) | ∗∗ |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.008 | 0.0004 | 0.699 | (-0.046, 0.031) |  |
| 35 - 44 | -0.022 | 0.0005 | 0.686 | (-0.068, 0.024) |  |
| 45 - 54 | 0.046 | 0.0019 | 0.231 | (-0.029, 0.122) |  |
| 55 - 64 | 0.044 | 0.0022 | 0.350 | (-0.048, 0.137) |  |
| 65 or older | 0.050 | 0.0085 | 0.585 | (-0.130, 0.230) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.039 | 0.0002 | 0.007 | (-0.067, -0.011) | ∗∗ |
| Other | -0.015 | 0.0059 | 0.842 | (-0.166, 0.135) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.072 | 0.0014 | 0.055 | (-0.002, 0.145) |  |
| Black/African American | 0.040 | 0.0014 | 0.272 | (-0.031, 0.111) |  |
| Hispanic/Latino/Spanish Origin | 0.082 | 0.0015 | 0.035 | (0.006, 0.158) | ∗ |
| Native Hawaiian/Other Pacific Islander | 0.026 | 0.0038 | 0.667 | (-0.094, 0.147) |  |
| Other | 0.043 | 0.0014 | 0.248 | (-0.030, 0.116) |  |
| White | 0.038 | 0.0009 | 0.115 | (-0.009, 0.084) |  |
| Skin Disease Experience (Ref: No) |  |  |  |  |  |
| Yes | 0.001 | 0.0002 | 0.944 | (-0.029, 0.031) |  |
| Other Covariates |  |  |  |  |  |
| HAI Collaboration Experience | 0.006 | <0.0001 | 0.001 | (0.002, 0.009) | ∗∗ |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Skin Tone Light | 0.006 | <0.0001 | 0.356 | (-0.008, 0.019) |  |
| Post-hoc Pairwise EMMs Comparisons – Decision Rounds (LIght vs. Dark Skins) |  |  |  |  |  |
| Rd. 1 (Light vs. Dark Skins) | 0.033 | 0.0001 | 0.007 | (0.009, 0.057) | ∗∗ |
| Rd. 2 (Light vs. Dark Skins) | 0.017 | 0.0001 | 0.166 | (-0.007, 0.041) |  |

### STable 12 (p. 64) — Linear Mixed Model Results on Diagnostic Performance Across AI Correctness and Explanations in General Public (Target Outcome: Accuracy Change after AI Assistance)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.082 | 0.0023 | 0.085 | (-0.011, 0.176) |  |
| AI correctness (Ref: Correct) |  |  |  |  |  |
| Wrong | -0.233 | 0.0014 | <0.001 | (-0.307, -0.158) | ∗∗∗ |
| Explanation (Ref: Basic) |  |  |  |  |  |
| CBIR | 0.018 | 0.0023 | 0.637 | (-0.057, 0.093) |  |
| GradCAM | 0.010 | 0.0017 | 0.803 | (-0.070, 0.090) |  |
| LLM | 0.051 | 0.0014 | 0.183 | (-0.024, 0.126) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | <0.001 | 0.0028 | 0.994 | (-0.104, 0.105) |  |
| Black/African American | 0.049 | 0.0026 | 0.343 | (-0.052, 0.149) |  |
| Hispanic/Latino/Spanish Origin | <0.001 | 0.0030 | 0.998 | (-0.105, 0.105) |  |
| Native Hawaiian/Other Pacific Islander | -0.054 | 0.0077 | 0.541 | (-0.226, 0.119) |  |
| Other | 0.037 | 0.0049 | 0.478 | (-0.066, 0.141) |  |
| White | 0.009 | 0.0012 | 0.798 | (-0.058, 0.075) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | 0.003 | 0.0008 | 0.909 | (-0.051, 0.057) |  |
| 35 - 44 | 0.015 | 0.0009 | 0.621 | (-0.045, 0.075) |  |
| 45 - 54 | 0.012 | 0.0029 | 0.832 | (-0.095, 0.118) |  |
| 55 - 64 | 0.013 | 0.0045 | 0.845 | (-0.118, 0.144) |  |
| 65 or older | 0.023 | 0.0169 | 0.857 | (-0.231, 0.278) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | 0.019 | 0.0004 | 0.354 | (-0.021, 0.059) |  |
| Other | 0.026 | 0.0119 | 0.811 | (-0.187, 0.239) |  |
| Skin Disease Experience (Ref: No) |  |  |  |  |  |
| Yes | -0.029 | 0.0005 | 0.186 | (-0.072, 0.014) |  |
| Interaction Terms |  |  |  |  |  |
| AI correctness wrong : explanation CBIR | -0.047 | 0.0027 | 0.367 | (-0.150, 0.055) |  |
| AI correctness wrong : explanation GradCAM | -0.016 | 0.0031 | 0.778 | (-0.125, 0.093) |  |
| AI correctness wrong : explanation LLM | -0.113 | 0.0028 | 0.032 | (-0.216, -0.010) | ∗ |
| Other Covariates |  |  |  |  |  |
| HAI Collaboration Experience | -0.004 | <0.0001 | 0.084 | (-0.009, 0.001) |  |
| Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions |  |  |  |  |  |
| AI Right (LLM vs. Basic AI) | 0.051 | 0.0015 | 0.183 | (-0.024, 0.126) |  |
| AI Right (LLM vs. CBIR) | 0.033 | 0.0014 | 0.382 | (-0.041, 0.107) |  |
| AI Right (LLM vs. GradCAM) | 0.041 | 0.0016 | 0.308 | (-0.038, 0.119) |  |
| AI Wrong (LLM vs. Basic AI) | -0.062 | 0.0152 | 0.108 | (-0.137, 0.013) |  |
| AI Wrong (LLM vs. CBIR) | -0.032 | 0.0014 | 0.389 | (-0.106, 0.041) |  |
| AI Wrong (LLM vs. GradCAM) | –0.056 | 0.0016 | 0.160 | (-0.135, 0.022) |  |

### STable 16 (p. 68) — Linear Mixed Model Results on Overall Diagnostic Performance in PCPs (Target Outcome: Top-1 Accuracy)

Cells found on the page: 60/60 (table_cells).

**Panel Target Outcome: Top-1 Accuracy**

**Target Outcome: Top-1 Accuracy**
| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.020 | 0.0595 | 0.934 | (-0.458, 0.498) |  |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.258 | 0.0021 | <0.001 | (0.168, 0.349) | ∗∗∗ |
| Explanation Group (Ref: Basic AI) |  |  |  |  |  |
| CBIR | 0.074 | 0.0041 | 0.252 | (-0.052, 0.200) |  |
| GradCAM | 0.060 | 0.0038 | 0.330 | (-0.061, 0.181) |  |
| LLM | 0.070 | 0.0037 | 0.251 | (-0.049, 0.189) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.122 | 0.0125 | 0.108 | (-0.271, 0.027) |  |
| 35 - 44 | -0.169 | 0.0106 | 0.100 | (-0.371, 0.032) |  |
| 45 - 54 | -0.124 | 0.0156 | 0.364 | (-0.393, 0.144) |  |
| 55 - 64 | 0.061 | 0.0600 | 0.806 | (-0.423, 0.544) |  |
| 65 or older | 0.158 | 0.0784 | 0.582 | (-0.404, 0.720) |  |
| Under 18 | -0.317 | 0.1089 | 0.215 | (-0.818, 0.184) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.070 | 0.0028 | 0.087 | (-0.170, 0.031) |  |
| Other | -0.078 | 0.0154 | 0.543 | (-0.329, 0.173) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.088 | 0.0353 | 0.638 | (-0.279, 0.455) |  |
| Black/African American | 0.116 | 0.038 | 0.554 | (-0.277, 0.510) |  |
| Hispanic/Latino/Spanish Origin | 0.006 | 0.0441 | 0.977 | (-0.403, 0.415) |  |
| Other | 0.100 | 0.0361 | 0.603 | (-0.278, 0.479) |  |
| White | 0.109 | 0.038 | 0.575 | (-0.273, 0.492) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.049 | 0.0085 | 0.596 | (-0.132, 0.229) |  |
| 5 - 10 y | 0.037 | 0.0025 | 0.452 | (-0.060, 0.134) |  |
| 0 - 5 y | 0.063 | 0.0036 | 0.615 | (-0.115, 0.194) |  |
| < 1 y | 0.063 | 0.0037 | 0.303 | (-0.056, 0.182) |  |
| > 20 y | -0.218 | 0.0484 | 0.326 | (-0.652, 0.217) |  |
| Skin Disease Experience (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | 0.043 | 0.0015 | 0.265 | (-0.033, 0.120) |  |
| Other Covariates |  |  |  |  |  |
| HAI | 0.010 | <0.0001 | 0.051 | (0.001, 0.019) |  |
| XAI | 0.006 | <0.0001 | 0.267 | (-0.004, 0.017) |  |
| AOT | -0.003 | <0.0001 | 0.420 | (-0.012, 0.005) |  |
| CRT | 0.006 | 0.0003 | 0.315 | (-0.015, 0.027) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Explanation Group CBIR | -0.049 | 0.0041 | 0.472 | (-0.182, 0.084) |  |
| Decision Rd. 2 : Explanation Group GradCAM | -0.065 | 0.0042 | 0.514 | (-0.199, 0.085) |  |
| Decision Rd. 2 : Explanation Group LLM | -0.081 | 0.0041 | 0.205 | (-0.207, 0.044) |  |
| Post-hoc Pairwise EMMs Comparisons – XAI Explanations (Rd. 1 vs. Rd. 2) |  |  |  |  |  |
| Basic AI (Rd. 1 vs. Rd. 2) | 0.258 | 0.0021 | <0.001 | (0.168, 0.349) | ∗∗∗ |
| CBIR (Rd. 1 vs. Rd. 2) | 0.210 | 0.0025 | <0.001 | (0.112, 0.307) | ∗∗∗ |
| GradCAM (Rd. 1 vs. Rd. 2) | 0.216 | 0.0021 | <0.001 | (0.127, 0.305) | ∗∗∗ |
| LLM (Rd. 1 vs. Rd. 2) | 0.177 | 0.0020 | <0.001 | (0.090, 0.264) | ∗∗∗ |

**Panel Target Outcome: Top-3 Accuracy**

**Target Outcome: Top-3 Accuracy**
| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.024 | 0.0529 | 0.916 | (-0.427, 0.476) |  |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.450 | 0.0025 | <0.001 | ( 0.352, 0.548) | ∗∗∗ |
| Explanation Group (Ref: Basic AI) |  |  |  |  |  |
| CBIR | 0.043 | 0.0040 | 0.496 | (-0.081, 0.167) |  |
| GradCAM | 0.076 | 0.0037 | 0.207 | (-0.042, 0.195) |  |
| LLM | 0.090 | 0.0036 | 0.132 | (-0.027, 0.208) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.074 | 0.0050 | 0.299 | (-0.214, 0.066) |  |
| 35 - 44 | -0.087 | 0.0094 | 0.368 | (-0.277, 0.103) |  |
| 45 - 54 | -0.138 | 0.0166 | 0.284 | (-0.392, 0.115) |  |
| 55 - 64 | 0.267 | 0.0543 | 0.250 | (-0.189, 0.724) |  |
| 65 or older | 0.285 | 0.0729 | 0.291 | (-0.245, 0.815) |  |
| Under 18 | -0.509 | 0.0581 | 0.035 | (-0.982,-0.036) | ∗ |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.055 | 0.0015 | 0.154 | (-0.132, 0.021) |  |
| Other | -0.173 | 0.0146 | 0.151 | (-0.410, 0.063) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | -0.014 | 0.0313 | 0.936 | (-0.360, 0.332) |  |
| Black/African American | 0.058 | 0.0339 | 0.754 | (-0.303, 0.419) |  |
| Hispanic/Latino/Spanish Origin | 0.019 | 0.0388 | 0.923 | (-0.367, 0.405) |  |
| Other | 0.004 | 0.0331 | 0.983 | (-0.353, 0.361) |  |
| White | -0.012 | 0.0339 | 0.948 | (-0.373, 0.349) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.047 | 0.0076 | 0.585 | (-0.123, 0.218) |  |
| 5 - 10 y | 0.058 | 0.0022 | 0.218 | (-0.034, 0.149) |  |
| 0 - 5 y | 0.093 | 0.0055 | 0.211 | (-0.053, 0.239) |  |
| < 1 y | 0.091 | 0.0032 | 0.113 | (-0.021, 0.203) |  |
| > 20 y | -0.267 | 0.0437 | 0.201 | (-0.677, 0.142) |  |
| Skin Disease Knowledge (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | 0.025 | 0.0014 | 0.499 | (-0.047, 0.097) |  |
| Other Covariates |  |  |  |  |  |
| HAI | -0.012 | 0.0053 | 0.871 | (-0.155, 0.131) |  |
| XAI | 0.038 | 0.0049 | 0.587 | (-0.099, 0.175) |  |
| AOT | -0.081 | 0.0048 | 0.244 | (-0.217, 0.055) |  |
| CRT | 0.005 | 0.0000 | 0.307 | (-0.004, 0.014) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Explanation Group CBIR | 0.006 | 0.0000 | 0.228 | (-0.004, 0.017) |  |
| Decision Rd. 2 : Explanation Group GradCAM | -0.001 | 0.0000 | 0.769 | (-0.009, 0.007) |  |
| Decision Rd. 2 : Explanation Group LLM | 0.032 | 0.0002 | 0.037 | ( 0.002, 0.062) | ∗ |
| Post-hoc Pairwise EMMs Comparisons – XAI Explanations (Rd. 1 vs. Rd. 2) |  |  |  |  |  |
| Basic AI (Rd. 1 vs. Rd. 2) | 0.450 | 0.0025 | <0.001 | (0.352, 0.548) | ∗∗∗ |
| CBIR (Rd. 1 vs. Rd. 2) | 0.438 | 0.0025 | <0.001 | (0.333, 0.543) | ∗∗∗ |
| GradCAM (Rd. 1 vs. Rd. 2) | 0.488 | 0.0024 | <0.001 | (0.392, 0.584) | ∗∗∗ |
| LLM (Rd. 1 vs. Rd. 2) | 0.369 | 0.0023 | <0.001 | (0.275, 0.463) | ∗∗∗ |

### STable 21 (p. 77) — Linear Mixed Model Results on Overall Diagnostic Performance in PCP (Target Outcome: Confidence)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.388 | 0.0520 | 0.089 | (-0.059, 0.834) |  |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.018 | 0.0001 | 0.131 | (-0.005, 0.042) |  |
| Explanation Group (Ref: Basic AI) |  |  |  |  |  |
| CBIR | -0.031 | 0.0025 | 0.547 | (-0.134, 0.071) |  |
| GradCAM | 0.035 | 0.0030 | 0.487 | (-0.063, 0.133) |  |
| LLM | 0.032 | 0.0023 | 0.513 | (-0.064, 0.129) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.073 | 0.0127 | 0.083 | (-0.263, 0.016) |  |
| 35 - 44 | -0.140 | 0.0117 | 0.147 | (-0.329, 0.049) |  |
| 45 - 54 | -0.210 | 0.0441 | 0.102 | (-0.465, 0.042) |  |
| 55 - 64 | -0.231 | 0.0534 | 0.318 | (-0.685, 0.223) |  |
| 65 or older | -0.565 | 0.0620 | 0.036 | (-1.093, -0.038) | ∗ |
| Under 18 | -0.376 | 0.0600 | 0.118 | (-0.846, 0.095) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | 0.095 | 0.0058 | 0.014 | (0.020, 0.171) | ∗ |
| Other | -0.191 | 0.0365 | 0.111 | (-0.427, 0.044) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | -0.004 | 0.0276 | 0.980 | (-0.349, 0.340) |  |
| Black/African American | -0.002 | 0.0335 | 0.992 | (-0.361, 0.358) |  |
| Hispanic/Latino/Spanish Origin | -0.084 | 0.0376 | 0.667 | (-0.468, 0.300) |  |
| Other | -0.032 | 0.0296 | 0.860 | (-0.327, 0.263) |  |
| White | -0.181 | 0.0324 | 0.522 | (-0.577, 0.215) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.061 | 0.0074 | 0.477 | (-0.108, 0.231) |  |
| 5 - 10 y | -0.003 | 0.0056 | 0.726 | (-0.107, 0.102) |  |
| 0 - 5 y | -0.083 | 0.0055 | 0.263 | (-0.228, 0.062) |  |
| < 1 y | 0.049 | 0.0049 | 0.386 | (-0.062, 0.161) |  |
| > 20 y | 0.189 | 0.0437 | 0.363 | (-0.219, 0.597) |  |
| Skin Disease Knowledge (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | 0.137 | 0.0013 | <0.001 | (0.065, 0.208) | ∗∗∗ |
| Other Covariates |  |  |  |  |  |
| HAI | 0.003 | <0.0001 | 0.505 | (-0.006, 0.012) |  |
| XAI | 0.004 | <0.0001 | 0.432 | (-0.006, 0.014) |  |
| AOT | 0.012 | <0.0001 | 0.002 | (0.005, 0.020) | ∗∗ |
| CRT | -0.016 | <0.0001 | 0.280 | (-0.046, 0.013) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Explanation Group CBIR | 0.005 | 0.0003 | 0.758 | (-0.029, 0.040) |  |
| Decision Rd. 2 : Explanation Group GradCAM | 0.010 | 0.0003 | 0.569 | (-0.024, 0.043) |  |
| Decision Rd. 2 : Explanation Group LLM | 0.017 | 0.0003 | 0.322 | (-0.016, 0.050) |  |
| Post-hoc Pairwise EMMs Comparisons – XAI Explanations (Rd. 1 vs. Rd. 2) |  |  |  |  |  |
| Basic AI (Rd. 1 vs. Rd. 2) | 0.018 | 0.0001 | 0.131 | (-0.005, 0.042) |  |
| CBIR (Rd. 1 vs. Rd. 2) | 0.024 | 0.0001 | 0.066 | (-0.002, 0.049) |  |
| GradCAM (Rd. 1 vs. Rd. 2) | 0.028 | 0.0001 | 0.019 | (0.005, 0.051) | ∗ |
| LLM (Rd. 1 vs. Rd. 2) | 0.035 | 0.0001 | 0.003 | (0.012, 0.058) | ∗∗ |

### STable 22 (p. 78) — Linear Mixed Model Results on Diagnostic Performance Across Skin Tones in PCP (Target Outcome: Top-1 Accuracy)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.041 | 0.0548 | 0.862 | (-0.419, 0.500) |  |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.223 | 0.0006 | <0.001 | (0.173, 0.272) | ∗∗∗ |
| Skin Tone (Ref: Dark Skin) |  |  |  |  |  |
| Light | 0.046 | 0.0006 | 0.069 | (-0.004, 0.095) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.125 | 0.0055 | 0.091 | (-0.270, 0.020) |  |
| 35 - 44 | -0.176 | 0.0102 | 0.076 | (-0.369, 0.018) |  |
| 45 - 54 | -0.147 | 0.0177 | 0.269 | (-0.407, 0.113) |  |
| 55 - 64 | 0.016 | 0.0557 | 0.945 | (-0.448, 0.480) |  |
| 65 or older | 0.121 | 0.0724 | 0.665 | (-0.426, 0.668) |  |
| Under 18 | -0.311 | 0.1089 | 0.202 | (-0.788, 0.166) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.067 | 0.0045 | 0.090 | (-0.143, 0.010) |  |
| Other | -0.066 | 0.0156 | 0.596 | (-0.310, 0.178) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.078 | 0.0331 | 0.669 | (-0.279, 0.435) |  |
| Black/African American | 0.100 | 0.0369 | 0.603 | (-0.276, 0.476) |  |
| Hispanic/Latino/Spanish Origin | 0.008 | 0.0400 | 0.967 | (-0.385, 0.400) |  |
| Other | 0.091 | 0.0353 | 0.629 | (-0.278, 0.479) |  |
| White | 0.104 | 0.0376 | 0.585 | (-0.270, 0.478) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.065 | 0.0079 | 0.464 | (-0.109, 0.239) |  |
| 5 - 10 y | 0.045 | 0.002 | 0.351 | (-0.049, 0.139) |  |
| 0 - 5 y | 0.048 | 0.0023 | 0.525 | (-0.100, 0.196) |  |
| < 1 y | 0.071 | 0.0035 | 0.225 | (-0.044, 0.187) |  |
| > 20 y | -0.170 | 0.0441 | 0.417 | (-0.581, 0.241) |  |
| Skin Disease Knowledge (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | 0.042 | 0.0014 | 0.252 | (-0.030, 0.115) |  |
| Other Covariates |  |  |  |  |  |
| HAI | 0.009 | <0.0001 | 0.070 | (-0.001, 0.018) |  |
| XAI | 0.006 | <0.0001 | 0.216 | (-0.004, 0.017) |  |
| AOT | -0.003 | <0.0001 | 0.448 | (-0.011, 0.005) |  |
| CRT | 0.017 | 0.0003 | 0.283 | (-0.014, 0.048) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : Skin Tone Light | -0.017 | 0.0013 | 0.641 | (-0.087, 0.053) |  |
| Post-hoc Pairwise EMMs Comparisons – Decision Rounds (Light vs. Dark Skins) |  |  |  |  |  |
| Rd. 1 (Light vs. Dark Skins) | 0.046 | 0.0006 | 0.069 | (-0.004, 0.095) |  |
| Rd. 2 (Light vs. Dark Skins) | 0.029 | 0.0006 | 0.248 | (-0.020, 0.079) |  |

### STable 23 (p. 80) — Linear Mixed Model Results on Diagnostic Performance Across AI Correctness and Explanations in PCP (Target Outcome: Top-1 Accuracy Change after AI Assistance)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | -0.011 | 0.0437 | 0.960 | (-0.440, 0.418) |  |
| AI Correctness (Ref: Correct) |  |  |  |  |  |
| Wrong | -0.349 | 0.0035 | <0.001 | (-0.464, -0.234) | ∗∗∗ |
| Explanation (Ref: Basic) |  |  |  |  |  |
| CBIR | -0.048 | 0.0031 | 0.462 | (-0.176, 0.080) |  |
| GradCAM | -0.035 | 0.0038 | 0.570 | (-0.158, 0.087) |  |
| LLM | -0.100 | 0.0038 | 0.106 | (-0.221, 0.021) |  |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.360 | 0.0279 | 0.031 | (0.032, 0.688) | ∗ |
| Black/African American | 0.380 | 0.0306 | 0.029 | (0.038, 0.723) | ∗ |
| Hispanic/Latino/Spanish Origin | 0.392 | 0.0313 | 0.036 | (0.036, 0.757) | ∗ |
| Other | 0.352 | 0.0296 | 0.041 | (0.014, 0.690) | ∗ |
| White | 0.360 | 0.0306 | 0.039 | (0.018, 0.702) | ∗ |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.019 | 0.0014 | 0.613 | (-0.087, 0.054) |  |
| Other | 0.006 | 0.0132 | 0.956 | (-0.218, 0.231) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.069 | 0.0077 | 0.308 | (-0.202, 0.064) |  |
| 35 - 44 | -0.138 | 0.0085 | 0.132 | (-0.318, 0.042) |  |
| 45 - 54 | -0.128 | 0.0150 | 0.297 | (-0.368, 0.112) |  |
| 55 - 64 | 0.010 | 0.0493 | 0.964 | (-0.422, 0.442) |  |
| 65 or older | -0.078 | 0.0655 | 0.760 | (-0.397, 0.242) |  |
| Under 18 | 0.038 | 0.0524 | 0.868 | (-0.410, 0.486) |  |
| Skin Disease Knowledge (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | -0.026 | 0.0012 | 0.453 | (-0.094, 0.042) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.092 | 0.0067 | 0.265 | (-0.070, 0.253) |  |
| 5 - 10 y | 0.007 | 0.0020 | 0.883 | (-0.088, 0.093) |  |
| 0 - 5 y | 0.092 | 0.0051 | 0.190 | (-0.046, 0.231) |  |
| < 1 y | -0.003 | 0.0030 | 0.952 | (-0.110, 0.103) |  |
| > 20 y | -0.065 | 0.0384 | 0.741 | (-0.454, 0.323) |  |
| Interaction Terms |  |  |  |  |  |
| AI correctness wrong : explanation CBIR | 0.087 | 0.0074 | 0.312 | (-0.082, 0.256) |  |
| AI correctness wrong : explanation GradCAM | 0.079 | 0.0067 | 0.338 | (-0.083, 0.240) |  |
| AI correctness wrong : explanation LLM | 0.128 | 0.0067 | 0.117 | (0.011, 0.245) |  |
| Other Covariates |  |  |  |  |  |
| HAI | 0.008 | <0.0001 | 0.071 | (0.001, 0.017) |  |
| XAI | 0.006 | <0.0001 | 0.196 | (-0.003, 0.016) |  |
| AOT | -0.020 | <0.0001 | 0.672 | (-0.048, -0.003) |  |
| CRT | 0.002 | <0.0001 | 0.175 | (-0.009, 0.012) |  |

### STable 32 (p. 91) — Linear Mixed Model Results on Diagnostic Performance Across HAI Paradigm in General Public (Target Outcome: Accuracy, AI-First vs. Human-First)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.737 | 0.0006 | <0.001 | (0.690, 0.783) | ∗∗∗ |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.002 | <0.0001 | 0.699 | (-0.009, 0.013) |  |
| HAI Paradigm (Ref: AI First) |  |  |  |  |  |
| Human First | -0.054 | 0.0001 | <0.001 | (-0.076, -0.033) | ∗∗∗ |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | 0.053 | 0.0008 | 0.006 | (-0.002, 0.107) |  |
| Black/African American | 0.004 | 0.0007 | 0.867 | (-0.046, 0.055) |  |
| Hispanic/Latino/Spanish Origin | 0.042 | 0.0010 | 0.174 | (-0.039, 0.122) |  |
| Native Hawaiian/Other Pacific Islander | -0.019 | 0.0014 | 0.620 | (-0.094, 0.056) |  |
| Other | 0.037 | 0.0014 | 0.174 | (-0.016, 0.090) |  |
| White | 0.030 | 0.0004 | 0.106 | (-0.006, 0.067) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.011 | 0.0002 | 0.460 | (-0.042, 0.019) |  |
| 35 - 44 | -0.011 | 0.0003 | 0.477 | (-0.042, 0.020) |  |
| 45 - 54 | 0.044 | 0.0007 | 0.090 | (-0.007, 0.096) |  |
| 55 - 64 | 0.035 | 0.0016 | 0.379 | (-0.043, 0.112) |  |
| 65 or older | -0.031 | 0.0039 | 0.637 | (-0.158, 0.097) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.034 | 0.0006 | 0.001 | (-0.054, -0.013) | ∗∗ |
| Other | 0.019 | 0.0042 | 0.772 | (-0.109, 0.146) |  |
| Skin Disease Experience (Ref: No) |  |  |  |  |  |
| Yes | -0.008 | 0.0001 | 0.446 | (-0.030, 0.013) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : HAI Paradigm Human First | 0.059 | <0.0001 | <0.001 | (0.045, 0.074) | ∗∗∗ |
| Other Covariates |  |  |  |  |  |
| HAI Collaboration Experience | 0.005 | <0.0001 | < 0.001 | (0.002, 0.007) | ∗∗∗ |
| Decision Time (in minute) | 0.001 | <0.0001 | 0.909 | (-0.014, 0.016) |  |
| Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First) |  |  |  |  |  |
| Round 1 (Human-First vs. AI-First) | -0.054 | 0.0001 | <0.001 | (-0.076, -0.033) | ∗∗∗ |
| Round 2 (Human-First vs. AI-First) | 0.005 | 0.0001 | 0.650 | (-0.017, 0.026) |  |

### STable 34 (p. 93) — Linear Mixed Model Results on Diagnostic Performance Across HAI Paradigm in PCP (Target Outcome: Top-1 Accuracy, AI-First vs. Human-First)

Cells found on the page: 60/60 (table_cells).

| Variables | β | σ2 | p-value | 95% CI for β | Sig. Level |
|---|---|---|---|---|---|
| Intercept | 0.389 | 0.0384 | 0.047 | (0.005, 0.774) | ∗ |
| Decision (Ref: Rd. 1 without AI) |  |  |  |  |  |
| Rd. 2 with AI Assistance | 0.023 | 0.0005 | 0.468 | (-0.038, 0.084) |  |
| HAI Paradigm (Ref: AI First) |  |  |  |  |  |
| Human First | -0.226 | 0.0013 | <0.001 | (-0.297, -0.154) | ∗∗∗ |
| Race (Ref: American Indian) |  |  |  |  |  |
| Asian | -0.150 | 0.0210 | 0.302 | (-0.435, 0.135) |  |
| Black/African American | -0.083 | 0.0231 | 0.586 | (-0.380, 0.215) |  |
| Hispanic/Latino/Spanish Origin | -0.098 | 0.0266 | 0.550 | (-0.418, 0.223) |  |
| Other | -0.125 | 0.0237 | 0.403 | (-0.419, 0.169) |  |
| White | -0.117 | 0.0222 | 0.433 | (-0.409, 0.175) |  |
| Gender (Ref: Female) |  |  |  |  |  |
| Male | -0.013 | 0.0014 | 0.695 | (-0.080, 0.054) |  |
| Other | 0.019 | 0.0135 | 0.874 | (-0.210, 0.247) |  |
| Age (Ref: 18-24) |  |  |  |  |  |
| 25 - 34 | -0.046 | 0.0053 | 0.533 | (-0.190, 0.098) |  |
| 35 - 44 | -0.083 | 0.0086 | 0.376 | (-0.266, 0.101) |  |
| 45 - 54 | -0.061 | 0.0135 | 0.603 | (-0.289, 0.168) |  |
| 55 - 64 | 0.081 | 0.0313 | 0.646 | (-0.260, 0.428) |  |
| 65 or older | 0.076 | 0.0484 | 0.719 | (-0.302, 0.492) |  |
| Under 18 | -0.440 | 0.0590 | 0.070 | (-0.917, 0.037) |  |
| Skin Disease Knowledge (Ref: Less Knowledgeable) |  |  |  |  |  |
| More Knowledgeable | 0.052 | 0.0011 | 0.109 | (-0.012, 0.117) |  |
| Year of Medical Experience (Ref: 1-3 y) |  |  |  |  |  |
| 10 - 20 y | 0.031 | 0.0067 | 0.702 | (-0.129, 0.191) |  |
| 5 - 10 y | 0.011 | 0.0018 | 0.791 | (-0.073, 0.096) |  |
| 0 - 5 y | 0.016 | 0.0039 | 0.790 | (-0.104, 0.137) |  |
| < 1 y | 0.062 | 0.0031 | 0.222 | (-0.038, 0.162) |  |
| > 20 y | -0.065 | 0.0266 | 0.688 | (-0.385, 0.254) |  |
| Interaction Terms |  |  |  |  |  |
| Decision Rd. 2 : HAI Paradigm Human First | 0.205 | 0.0004 | <0.001 | (0.145, 0.266) | ∗∗∗ |
| Other Covariates |  |  |  |  |  |
| HAI | 0.010 | <0.0001 | 0.010 | (0.002, 0.018) | ∗ |
| XAI | 0.004 | <0.0001 | 0.330 | (-0.004, 0.013) |  |
| CRT | 0.012 | 0.0002 | 0.430 | (-0.017, 0.040) |  |
| AOT | -0.001 | <0.0001 | 0.871 | (-0.008, 0.007) |  |
| Decision Time (in minute) | <0.001 | <0.0001 | 0.303 | (-0.000, 0.001) |  |
| Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First) |  |  |  |  |  |
| Round 1 (Human-First vs. AI-First) | -0.226 | 0.0013 | <0.001 | (-0.297, -0.154) | ∗∗∗ |
| Round 2 (Human-First vs. AI-First) | -0.020 | 0.0013 | 0.572 | (-0.091, 0.050) |  |

### Fig. 1 (p. 6) — Study Design and Interface Components of Human-AI Collaborative Diagnostic System.

A flow chart and examples of human-AI collaboration system interface displaying clinical cases and various XAI methods.

### Fig. 2 (p. 7) — Overall Diagnostic Performance with AI Assistance for the General Public.

Bar charts depicting diagnosis accuracy improvements across different conditions like AI-right/wrong and explanation types.

### Fig. 3 (p. 10) — Overall Diagnostic Performance with AI Assistance for PCPs.

Bar charts portraying diagnostic accuracy increments for PCPs across various XAI explanation types and AI correctness.

### Fig. 4 (p. 11) — Deference Patterns towards AI in HAI Collaboration.

Analysis describing performance distributions and accuracy trajectories for deferential and non-deferential participants.

### Fig. 5 (p. 12) — Influence of HAI Paradigm on Diagnostic Performance.

Bar and line charts showing comparisons of AI-First vs. Human-First paradigm impacts on diagnostic accuracy.

### Fig. 6 (p. 13) — Case Study Characterizing When AI or Humans Did Better.

Accuracy proportions and visual examples of when humans outperformed AI and vice versa.

### EFig. 1 (p. 32) — Diagnostic Confidence of the General Public and PCPs.

Confidence level bar charts comparing Round 1 and Round 2 for public and PCPs.

### EFig. 2 (p. 33) — Diagnostic Accuracy Under Different XAI Qualities.

Bar graphs breaking down diagnostic accuracy changes across XAI qualities.

### EFig. 3 (p. 34) — Accuracy-Confidence Consistency of the General Public and Top1 Diagnosis of PCPs.

Scatter plots with correlation lines indicating relationship between confidence and accuracy.

### EFig. 4 (p. 35) — Medical Student in Human-AI Collaboration.

Bar graphs indicating the AI deference and diagnostic performance among medical students.

### EFig. 5 (p. 36) — Accuracy-Confidence Consistency of Medical Students and Top3 Diagnosis of PCPs.

Scatter plots representing consistency analyses.

### EFig. 6 (p. 37) — PCP Performance - Top3 Accuracy.

Top-3 accuracy measurements for PCPs across experimental variables.

### EFig. 7 (p. 38) — Correlation Between Accuracy Change with AI Assistance And Personality Test Score.

Plots correlating accuracy change bounds with participant personality scores.

### EFig. 8 (p. 39) — General-Public Case Study.

Qualitative image examples representing cases where AI or humans did better.

### EFig. 9 (p. 40) — PCP Case Study.

Image examples presenting cases in which PCP or AI performed better.

### EFig. 10 (p. 41) — Case Studies when AI has Low Diagnostic Performance, and Human Followed the Wrong AI.

Examples where erroneous LLM text misled the public or PCPs.

### Numbers stated in the text

- p. 3 ✓ “Study 1 engaged 623 subjects (314 females, 305 males, 4 non-binary or others, aged 33±9) from the general public without medical backgrounds, in which participants reviewed clinical images of skin and performed a binary classification task to distinguish melanoma vs. nevus (Fig. 1b).” — Study 1 demographics and sample size
- p. 3 ✓ “The general public assessed 12 images that were randomly sampled from a pool of 82 images.” — Number of images evaluated
- p. 3 ✓ “To ensure consistent assessment of human-AI collaboration while maintaining ecological validity, we preserved AI model outputs while strategically sampling images to maintain a consistent accuracy of 83.3% (always 10 correct and 2 incorrect predictions per participant), which is close to the model’s actual performance (see AI model details below).” — Expected AI prediction accuracy
- p. 3 ✓ “Each participant went through 12 clinical images and made two rounds of decisions per image (with/without AI).” — Experimental design per participant
- p. 4 ✓ “Study 2 involved 153 PCPs (66 females, 84 males, 3 non-binary or others, aged 34±10, years of practice experience range from 1 to 25 years, average experience 6 years).” — Study 2 demographics and sample size
- p. 4 ✓ “These four conditions were mixed with the other 30 common skin conditions.” — Number of skin conditions evaluated
- p. 4 ✓ “Text entry was assisted by auto-completion based on string matching from a comprehensive list of 445 skin diseases.” — Size of diagnosis auto-complete list
- p. 4 ✓ “Each participant evaluated 12 cases, including 2 images for each of the four main conditions with correct AI predictions, 2 images sampled from the four main conditions with incorrect AI predictions, and 2 images sampled from other conditions with a mix of AI correctness (expected 1.5 correct and 0.5 incorrect), resulting in expected AI predictions to be 9.5 correct and 2.5 incorrect (i.e., expected accuracy of 79.2%).” — Composition of the image sets for PCPs
- p. 4 ✓ “In order to measure the impact of medical training experience within the same task, we additionally recruited 320 medical students (171 females, 141 males, 8 non-binary or others, aged 28±9) with less expertise in dermatology to compare to the cohort reported in Study 2 (see EFig. 4 & 5).” — Demographics and sample size of medical students
- p. 4 ✓ “Overall, we collected 14,952 diagnostic decisions from the general public (Study 1), 3,672 diagnoses from PCPs, and 7,680 diagnoses from medical students (Study 2).” — Total count of diagnoses obtained across cohorts
- p. 4 ✓ “For both studies, we adopted a between-subject factorial design with 4 x 2 conditions: including four XAI methods...” — Experimental factorial design layout
- p. 4 ✓ “Each participant was randomly assigned to one condition and went through 12 clinical images.” — Experimental assignment details
- p. 5 ✓ “We applied the training strategy of conditional domain adversarial neural network (CDANN) 52 to achieve the fairness constraint and ensure performance balance between skin tones (weighted AUROC of 0.930, accuracy Δ=2.1% between skin tones).” — AI fairness constraints and baseline performance for public task
- p. 5 ✓ “In Study 2, we trained a DenseNet-121 53 with an AUROC of 0.772, accuracy Δ=5.6% between skin tones.” — AI fairness constraints and baseline performance for PCP task
- p. 5 ✓ “All AI-generated explanations for GradCAM, CBIR, and LLM were evaluated by three dermatologists with at least 2 years of experience and independently scored for correctness (i.e., how accurate the explanation is based on the skin image) and informativeness (i.e., how much this explanation can support diagnosis) on a 5-point Likert scale, achieving fair to moderate interrater reliability (Fleiss' κ=0.42 and 0.37).” — Expert rating protocol and reliability scores
- p. 7 ✓ “effect of AI assistance: β=0.061, 95%CI=[0.049, 0.074], p<0.001, linear mixed model on accuracy, with AI assistance, XAI methods, and their interaction as the main factor, controlling gender, age, race, skin disease experience, and the covariate of self-reported human-AI collaboration experience” — Improvement in average accuracy with AI
- p. 7 ✓ “...and the majority of the improvement came from nevus classification (β=0.111, 95%CI=[0.091, 0.132], p<0.001, STab 8, Fig. 2a)...” — Effect of AI on nevus classification
- p. 7 ✓ “Participants also had a modest increase in diagnosis confidence by 1.5% with AI assistance (β=0.018, 95%CI=[0.010, 0.019], p<0.001, EFig. 1a, STab 10).” — Increase in diagnostic confidence from AI
- p. 7 ✓ “With the help of AI model humans achieved a more balanced diagnosis performance across patient skin tones (Round 1: β=0.033, 95%CI=[0.009, 0.057], p=0.007; Round 2: β=0.017, 95%CI=[-0.007, 0.041], p=0.166, ∆rel=46.9%, Fig. 2c, STab 11).” — Mitigation of diagnostic bias across skin tones
- p. 8 ✓ “The LLM explanations provided an improvement of +7.7% (β=0.077, 95%CI=[0.053, 0.101], p<0.001), followed by CBIR (+6.3%, β=0.063, 95%CI=[0.039, 0.087], p<0.001), GradCAM (+5.5%, β=0.054, 95%CI=[0.028, 0.081], p<0.001), and the basic method (+4.8%, β=0.048, 95%CI=[0.023, 0.073], p<0.001), as shown in Fig. 2b and STab 7.” — Diagnostic accuracy improvement by XAI method
- p. 8 ✓ “However, the general public's diagnostic accuracy improved when AI provided correct predictions, while incorrect predictions reduced the performance significantly (β=-0.233, 95%CI=[-0.307, -0.158], p<0.001, Fig. 2d, STab 12).” — Reduction of diagnostic performance on incorrect AI predictions
- p. 8 ✓ “Correct LLM advice (+13.4%) enhanced performance more than other AI explanations (basic method +8.6%, GradCAM +9.5%, CBIR +10.9%, Fig. 2e), and incorrect LLM advice decreased performance most (-21.1%, basic -14.6%, GradCAM -15.3%, and CBIR -17.0%, Fig. 2f).” — Effect of AI correctness and specific explanation methods on accuracy
- p. 8 ✓ “Moreover, compared to basic explanation, LLM leds to significantly more reduction of performance when AI becomes inaccurate (i.e., delta of detla, β=-0.048, 95%CI=[-0.093, -0.003], p=0.035, STab 13).” — Drop in performance specifically related to inaccurate LLMs
- p. 8 ✓ “When AI predictions were correct, participants trusted LLM explanations more than other methods (Fig. 2e), and this was more noticeable when explanations were of low quality (post-hoc pairwise estimated marginal means (EMMs) comparisons, LLM over GradCAM: β=0.117, 95%CI=[0.041, 0.192], p=0.002; LLM over CBIR: β=0.092, 95%CI=[0.021, 0.163], p=0.011, EFig. 2c, STab 15).” — Participants' misplaced trust in low quality LLM explanations
- p. 8 ✓ “When AI predictions were incorrect, LLM explanations negatively impacted the alignment between participants’ confidence and accuracy (z=-3.788, p<0.001, two-side Fisher r-to-z test to compare correlation difference, EFig. 3c).” — Negative impact of incorrect LLM explanations on calibration
- p. 9 ✓ “We found 11.5%±1.4% top-1 accuracy and 16.1%±1.8% top-3 accuracy in PCP’s differential diagnoses without AI, which is aligned with the prior work 30.” — Baseline Top-1 and Top-3 accuracy for PCPs
- p. 9 ✓ “The performance was significantly improved with AI suggestions, with a +21.5% in top-1 accuracy (β=0.258, 95%CI=[0.170, 0.260], p<0.001, Fig. 3a, linear mixed model on accuracy with AI assistance, XAI methods, and their interaction as the main factor, controlling gender, age, race, and medical expertise in skin, year of experience, and personality traits.” — Improvement in Top-1 accuracy for PCPs with AI assistance
- p. 9 ✓ “...and a +43.5% in top-3 accuracy (β=0.450, 95%CI=[0.352, 0.548], p<0.001, EFig. 6a, STab 16).” — Improvement in Top-3 accuracy for PCPs with AI
- p. 9 ✓ “In contrast to the general public in Study 1, for PCPs,basic AI assistance helped the most(top-1 accuracy β=0.258, 95%CI=[0.168, 0.349], p<0.001, Fig. 3b,STab 16).” — PCP accuracy improvements grouped by basic AI setup
- p. 9 ✓ “Interestingly, we only observed significant confidence increase when PCPs were assisted by GradCAM (β=0.028, 95%CI=[0.005, 0.051], p=0.019) and LLM explanations (β=0.035, 95%CI=[0.012,0.058], p=0.003, EFig. 1b, STab 21).” — PCP confidence increases by XAI type
- p. 9 ✓ “Improvements were significant in all four major diseases (+19.9-25.0%, ps<0.001, Fig. 3a, STab 17-20).” — Accuracy improvements in identifying major specific diseases
- p. 9 ✓ “PCPs had disparate performance across skin tones as 4.6% (β=0.046, 95%CI=[0.013, 0.078], p=0.069, Fig. 3c), which was reduced to 2.9% (β=0.029, 95%CI=[-0.018, 0.076], p=0.248, STab 22) after AI assistance.” — Effect of AI on PCP performance disparities across skin tones
- p. 9 ✓ “In contrast with the general public, incorrect AI predictions had minimal impact on PCPs’ final decisions across all XAI methods (Fig. 3f, EFig. 2d-2f, βs=0-0.021, ps = 0.328-1.000).” — Resilience of PCPs against incorrect AI predictions
- p. 9 ✓ “We observe that the proportion of deferential participants are higher among medical students than PCPs (linear mixed model on the proportion of deferential participants, with medical role and medical expertise in skin as the main factor, controlling other confounders, main effect of medical role: β=0.067, 95%CI=[0.004, 0.130], p = 0.037; main effect of skin expertise: β=0.073, 95%CI=[0.022, 0.124], p = 0.005, STab 25).” — Difference in AI deference between medical students and PCPs
- p. 9 ✓ “Interestingly, for PCPs, LLM explanations were the least helpful method (+17.7%) and were 8.1% lower than the best improvement from the Basic explanations (β=-0.081, 95%CI=[-0.207, 0.044], p = 0.268, Fig. 3b, STab 16).” — Poor relative helpfulness of LLM explanations for PCPs
- p. 10 ✓ “However, LLM explanations did help improve the alignment between PCP participants’ confidence and accuracy (correlation r=0.494, p=0.010, EFig. 3d, similar findings in top-3 performance, EFig. 5d) over No AI (correlation r=0.084, p=0.415, two-sided Fisher r-to-z test comparing the two correlations: z=2.368, p=0.018, EFig. 3d).” — Calibration improvements of confidence versus accuracy for PCPs using LLM
- p. 10 ✓ “This calibration benefit held even with incorrect AI predictions, where non-LLM explanations impaired alignment (Fisher r-to-z test z=2.572, p=0.010, EFig. 3f, similar in top-3 performance, p=0.059, EFig. 5f).” — Resilient calibration benefit via LLM for PCPs amidst incorrect AI
- p. 11 ✓ “While the general public had similar performance after AI assistance, deferential participants had significantly lower initial diagnostic accuracy (65.8%) compared to non-deferential participants (72.5%) before receiving AI suggestions (β=0.082, 95%CI=[0.074, 0.111], p<0.001, Cohen’s d=0.462 Fig. 4b, linear mixed model with deferential group as the main factor, controlling the same confounders as Study 1 analysis, see STab 28).” — Relationship between baseline general public accuracy and subsequent AI deference
- p. 11 ✓ “Deferential PCPs also had a significantly lower performance in the initial round (β=0.194, 95%CI=[0.079, 0.310], p<0.001, Cohen’s d=1.578, Fig. 4e, STab 29), which could result from a lower level of critical thinking (p=0.028, measured by critical thinking questionnaire 49, details see Method).” — Relationship between baseline PCP accuracy and subsequent AI deference
- p. 12 ✓ “LLM explanations led to relatively the largest proportion of fully deferential participants in the general public (Fig. 4c), although no significance between LLM and others was observed (ps=0.169-0.433, STab 30).” — Proportion of general public who deferred fully under LLM explanations
- p. 12 ✓ “In contrast, LLM resulted in relatively the lowest proportion of deferential PCPs (Fig. 4f, ps=0.268-0.587, STab 31).” — Proportion of PCPs who deferred fully under LLM explanations
- p. 12 ✓ “We found that both the general public and PCPs had significantly better performance in the first round with AI-First (ps<0.001, Fig. 5a & d), which is not surprising due to superior AI performance.” — Impact of AI-First paradigm on initial accuracy
- p. 12 ✓ “In the second round, after humans received the same amount of information, there was no difference between Human-First and AI-First in either study (round 2, the general public: β=0.005, 95%CI=[-0.017, 0.026], p=0.650; PCPs: β=-0.020, 95%CI=[-0.091, 0.050], p=0.572.” — Final performance comparison between AI-First and Human-First paradigms
- p. 13 ✓ “With the AI-First paradigm, non-deferential participants still had better performance, especially at round 2 after reviewing the examples again without AI (the general public: β=0.031, 95%CI=[0.000, 0.062], p=0.049, STab 33; PCPs: β=0.218, 95%CI=[0.009, 0.426], p=0.041, STab 35).” — Performance of non-deferential participants evaluating answers blindly
- p. 13 ✓ “For the general public, the proportion was increased across all XAI methods (average ∆=+8.4%, although no significance observed after controlling all confounders, ps=0.067-0.170, Fig. 5c, STab 36).” — Increase in deference proportion given an AI-First paradigm in general public
- p. 13 ✓ “For PCPs, the largest deference increase was observed from LLM explanations (∆=+19.0%, Fig. 5f, EFig. 5m, STab 37).” — Increase in deference proportion given an AI-First paradigm via LLM in PCPs

## c. The estimates mapped to the estimands

### E1 — In T1, T_AnyAI versus C_NoAI on O_Acc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | STable 7, panel Post-hoc Pairwise Estimated Marginal Means (EMMs) Comparisons – Rd. 1 vs. Rd. 2 (across all XAI methods), col β, row Rd. 1 vs. Rd. 2 | Linear mixed model on accuracy with AI assistance |  | 0.669 |  |  |  |  |  | 0.061 | 0.061 | regression_coefficient | percentage_points |  | [0.049, 0.074] |  | <0.001 |  |  | p. 58 ✓ “Rd. 1 vs. Rd. 2 \| 0.061 \| 0.0064 \| <0.001 \| (0.049, 0.074) \| ∗∗∗” | p. 7 ✓ “effect of AI assistance: β=0.061, 95%CI=[0.049, 0.074], p<0.001” |

*Why E1_1 is the main estimate:* Primary estimate of the overall AI assistance effect on diagnostic accuracy for the general public.

### E2 — In T1, T_AnyAI versus C_NoAI on O_Acc, for Nevus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | STable 8, panel Decision (Ref: Rd. 1), col β, row Rd. 2 with AI Assistance | Linear mixed model on accuracy for the Nevus group |  | 0.452 |  |  |  |  |  | 0.111 | 0.111 | regression_coefficient | percentage_points |  | [0.091, 0.132] |  | <0.001 |  |  | p. 59 ✓ “Rd. 2 with AI Assistance \| 0.111 \| 0.0001 \| <0.001 \| (0.091, 0.132) \| ∗∗∗” | p. 7 ✓ “majority of the improvement came from nevus classification (β=0.111, 95%CI=[0.091, 0.132], p<0.001, STab 8” |

*Why E2_1 is the main estimate:* Primary estimate of the AI assistance effect for the Nevus subgroup.

### E3 — In T1, T_AnyAI versus C_NoAI on O_Acc, for Melanoma

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | STable 9, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model on accuracy for the Melanoma group |  | 0.828 |  |  |  |  |  | 0.005 | 0.005 | regression_coefficient | percentage_points |  | [-0.012, 0.023] | 0.553 | 0.553 |  |  | p. 60 ✓ “Rd. 2 with AI Assistance \| 0.005 \| <0.0001 \| 0.553 \| (-0.012, 0.023) \|” |  |

*Why E3_1 is the main estimate:* Primary estimate of the AI assistance effect for the Melanoma subgroup.

### E4 — In T1, T_AnyAI versus C_NoAI on O_Acc, for Light vs. Dark skin

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | STable 11, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light | Linear mixed model analyzing diagnostic performance across skin tones |  | 0.649 |  |  |  |  |  | 0.006 | 0.006 | interaction | percentage_points |  | [-0.008, 0.019] | 0.356 | 0.356 |  |  | p. 63 ✓ “Decision Rd. 2 : Skin Tone Light \| 0.006 \| <0.0001 \| 0.356 \| (-0.008, 0.019) \|” |  |

*Why E4_1 is the main estimate:* Main estimate of the interaction between AI assistance and skin tone.

### E5 — In T1, T_AnyAI versus C_NoAI on O_Acc, for AI Right

*No estimate mapped.*

### E6 — In T1, T_AnyAI versus C_NoAI on O_Acc, for AI Wrong

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | STable 12, panel AI correctness (Ref: Correct), col β, row Wrong | Linear mixed model on accuracy change comparing AI Wrong versus AI Right |  | 0.082 |  |  |  |  |  | -0.233 | -0.233 | regression_coefficient | percentage_points |  | [-0.307, -0.158] |  | <0.001 |  |  | p. 64 ✓ “Wrong \| -0.233 \| 0.0014 \| <0.001 \| (-0.307, -0.158) \| ∗∗∗” | p. 8 ✓ “incorrect predictions reduced the performance significantly (β=-0.233, 95%CI=[-0.307, -0.158], p<0.001, Fig. 2d, STab 12)” |

*Why E6_1 is the main estimate:* Main estimate of the performance reduction due to incorrect AI predictions.

### E7 — In T1, T_CBIR versus C_Basic on O_Acc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | STable 7, panel Explanation Group (Ref: Basic AI), col β, row CBIR | Linear mixed model examining specific explanation groups against Basic AI |  |  |  |  |  |  |  | -0.015 | -0.015 | regression_coefficient | percentage_points |  | [-0.057, 0.028] | 0.5 | 0.500 |  |  | p. 58 ✓ “CBIR \| -0.015 \| 0.0004 \| 0.500 \| (-0.057, 0.028) \|” |  |

*Why E7_1 is the main estimate:* Direct comparison of CBIR versus Basic AI.

### E8 — In T1, T_GradCAM versus C_Basic on O_Acc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | STable 7, panel Explanation Group (Ref: Basic AI), col β, row GradCAM | Linear mixed model examining specific explanation groups against Basic AI |  |  |  |  |  |  |  | 0.025 | 0.025 | regression_coefficient | percentage_points |  | [-0.02, 0.071] | 0.272 | 0.272 |  |  | p. 58 ✓ “GradCAM \| 0.025 \| 0.0005 \| 0.272 \| (-0.020, 0.071) \|” |  |

*Why E8_1 is the main estimate:* Direct comparison of GradCAM versus Basic AI.

### E9 — In T1, T_LLM versus C_Basic on O_Acc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | STable 7, panel Explanation Group (Ref: Basic AI), col β, row LLM | Linear mixed model examining specific explanation groups against Basic AI |  |  |  |  |  |  |  | -0.015 | -0.015 | regression_coefficient | percentage_points |  | [-0.057, 0.028] | 0.494 | 0.494 |  |  | p. 58 ✓ “LLM \| -0.015 \| 0.0005 \| 0.494 \| (-0.057, 0.028) \|” |  |

*Why E9_1 is the main estimate:* Direct comparison of LLM versus Basic AI.

### E10 — In T1, T_AnyAI versus C_NoAI on O_Conf

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | STable 10, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model evaluating overall diagnostic confidence |  | 0.743 |  |  |  |  |  | 0.018 | 0.018 | regression_coefficient | percentage_points |  | [0.01, 0.027] |  | <0.001 |  |  | p. 61 ✓ “Rd. 2 with AI Assistance \| 0.018 \| <0.0001 \| <0.001 \| (0.010, 0.027) \| ∗∗∗” | p. 7 ✓ “Participants also had a modest increase in diagnosis confidence by 1.5% with AI assistance (β=0.018, 95%CI=[0.010, 0.019], p<0.001” |

*Why E10_1 is the main estimate:* Main estimate of the impact of AI assistance on overall diagnostic confidence.

### E11 — In T1, T_LLM versus C_Basic on O_Acc, for AI Right

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Right (LLM vs. Basic AI) | Post-hoc pairwise EMMs comparisons |  |  |  |  |  |  |  | 0.051 | 0.051 | regression_coefficient | percentage_points |  | [-0.024, 0.126] | 0.183 | 0.183 |  |  | p. 65 ✓ “AI Right (LLM vs. Basic AI) \| 0.051 \| 0.0015 \| 0.183 \| (-0.024, 0.126) \|” |  |

*Why E11_1 is the main estimate:* Estimate for LLM vs Basic AI isolated to conditions where AI predictions were correct.

### E12 — In T1, T_LLM versus C_Basic on O_Acc, for AI Wrong

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Wrong (LLM vs. Basic AI) | Post-hoc pairwise EMMs comparisons |  |  |  |  |  |  |  | -0.062 | -0.062 | regression_coefficient | percentage_points |  | [-0.137, 0.013] | 0.108 | 0.108 |  |  | p. 65 ✓ “AI Wrong (LLM vs. Basic AI) \| -0.062 \| 0.0152 \| 0.108 \| (-0.137, 0.013) \|” |  |

*Why E12_1 is the main estimate:* Estimate for LLM vs Basic AI isolated to conditions where AI predictions were wrong.

### E13 — In T1, T_LLM versus C_Basic on O_Acc, for AI Right, Low XAI Quality

*No estimate mapped.*

### E14 — In T1, T_LLM versus C_NoAI on O_Consistency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Two-side Fisher r-to-z test comparing correlation difference |  |  |  |  |  |  |  |  |  | other | correlation_difference |  |  | 0.001 | <0.001 | z=-3.788 |  | p. 8 ✓ “z=-3.788, p<0.001” |  |

*Why E14_1 is the main estimate:* Sole reported estimate detailing LLM's impact on accuracy-confidence consistency relative to no AI.

### E15 — In T1, T_AnyAI versus C_NoAI on O_Acc, for Deferential vs Non-deferential

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | STable 28, panel Interaction Terms, col β, row Deferential Group Non-Deferential : Decision Rd. 2 | Linear mixed model interacting deferential group with AI assistance |  | 0.614 |  |  |  |  |  | -0.055 | -0.055 | interaction | percentage_points |  | [-0.079, -0.03] |  | <0.001 |  |  | p. 86 ✓ “Deferential Group Non-Deferential : Decision Rd. 2 \| -0.055 \| 0.0002 \| <0.001 \| (-0.079, -0.030) \| ∗∗∗” |  |

*Why E15_1 is the main estimate:* Estimate measuring how performance gains vary between deferential and non-deferential participants.

### E16 — In T1, T_LLM versus C_Basic on O_Deference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | STable 30, panel Explanation Group (Ref: LLM), col β, row Basic AI | Linear mixed model analyzing deferential proportion across explanations |  | 0.31 |  |  |  |  |  | -0.071 | -0.071 | regression_coefficient | percentage_points |  | [-0.173, 0.03] | 0.169 | 0.169 |  |  | p. 88 ✓ “Basic AI \| -0.071 \| 0.0027 \| 0.169 \| (-0.173, 0.030) \|” |  |

*Why E16_1 is the main estimate:* Comparison capturing deference proportion of Basic AI versus LLM.

### E17 — In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 1 (Human-First vs. AI-First) | Post-hoc pairwise EMMs comparisons analyzing paradigm influence |  | 0.737 |  |  |  |  |  | -0.054 | -0.054 | regression_coefficient | percentage_points |  | [-0.076, -0.033] |  | <0.001 |  |  | p. 92 ✓ “Round 1 (Human-First vs. AI-First) \| -0.054 \| 0.0001 \| <0.001 \| (-0.076, -0.033) \| ∗∗∗” | p. 12 ✓ “We found that both the general public and PCPs had significantly better performance in the first round with AI-First (ps<0.001, Fig. 5a & d)” |

*Why E17_1 is the main estimate:* Assessment of how the Human-First paradigm impacts accuracy at Round 1 relative to AI-First.

### E18 — In T1, T_HumanFirst versus C_AIFirst on O_Acc, at Round 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) | Post-hoc pairwise EMMs comparisons analyzing paradigm influence |  | 0.737 |  |  |  |  |  | 0.005 | 0.005 | regression_coefficient | percentage_points |  | [-0.017, 0.026] | 0.65 | 0.650 |  |  | p. 92 ✓ “Round 2 (Human-First vs. AI-First) \| 0.005 \| 0.0001 \| 0.650 \| (-0.017, 0.026) \|” | p. 12 ✓ “the general public: β=0.005, 95%CI=[-0.017, 0.026], p=0.650” |

*Why E18_1 is the main estimate:* Assessment of how the Human-First paradigm impacts accuracy at Round 2 relative to AI-First.

### E19 — In T1, T_HumanFirst versus C_AIFirst on O_Deference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | STable 36, panel HAI Paradigm (Ref: AI First), col β, row Human First | Linear mixed model on deferential proportion comparing HAI paradigms |  | 0.485 |  |  |  |  |  | -0.097 | -0.097 | regression_coefficient | percentage_points |  | [-0.21, 0.017] | 0.17 | 0.170 |  |  | p. 96 ✓ “Human First \| -0.097 \| 0.0034 \| 0.170 \| (-0.210, 0.017) \|” |  |

*Why E19_1 is the main estimate:* Estimate testing whether placing human decisions first impacts the rate of deference.

### E20 — In T2, T_AnyAI versus C_NoAI on O_Top1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model on Top-1 accuracy controlling for medical expertise and covariates |  | 0.02 |  |  |  |  |  | 0.258 | 0.258 | regression_coefficient | percentage_points |  | [0.168, 0.349] |  | <0.001 |  |  | p. 69 ✓ “Rd. 2 with AI Assistance \| 0.258 \| 0.0021 \| <0.001 \| (0.168, 0.349) \| ∗∗∗” | p. 9 ✓ “with a +21.5% in top-1 accuracy (β=0.258, 95%CI=[0.170, 0.260], p<0.001” |

*Why E20_1 is the main estimate:* Primary estimate of the overall AI assistance effect on Top-1 accuracy for PCPs.

### E21 — In T2, T_AnyAI versus C_NoAI on O_Top3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model on Top-3 accuracy with covariates |  | 0.024 |  |  |  |  |  | 0.450 | 0.45 | regression_coefficient | percentage_points |  | [0.352, 0.548] |  | <0.001 |  |  | p. 70 ✓ “Rd. 2 with AI Assistance \| 0.450 \| 0.0025 \| <0.001 \| ( 0.352, 0.548) \| ∗∗∗” | p. 9 ✓ “and a +43.5% in top-3 accuracy (β=0.450, 95%CI=[0.352, 0.548], p<0.001, EFig. 6a, STab 16).” |

*Why E21_1 is the main estimate:* Primary estimate of the overall AI assistance effect on Top-3 accuracy for PCPs.

### E22 — In T2, T_AnyAI versus C_NoAI on O_Top1, for Atopic Dermatitis

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | STable 17, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model isolated to the Atopic Dermatitis subgroup |  | -0.407 |  |  |  |  |  | 0.340 | 0.34 | regression_coefficient | percentage_points |  | [0.213, 0.468] |  | <0.001 |  |  | p. 72 ✓ “Rd. 2 with AI Assistance \| 0.340 \| 0.0036 \| <0.001 \| (0.213, 0.468) \| ∗∗∗” |  |

*Why E22_1 is the main estimate:* Estimate mapping the AI impact specifically onto Atopic Dermatitis.

### E23 — In T2, T_AnyAI versus C_NoAI on O_Top1, for Pityriasis Rosea

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | STable 18, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model isolated to the Pityriasis Rosea subgroup |  | 0.475 |  |  |  |  |  | 0.271 | 0.271 | regression_coefficient | percentage_points |  | [0.152, 0.39] |  | <0.001 |  |  | p. 73 ✓ “Rd. 2 with AI Assistance \| 0.271 \| 0.0037 \| <0.001 \| (0.152, 0.390) \| ∗∗∗” |  |

*Why E23_1 is the main estimate:* Estimate mapping the AI impact specifically onto Pityriasis Rosea.

### E24 — In T2, T_AnyAI versus C_NoAI on O_Top1, for Lyme disease

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | STable 19, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model isolated to the Lyme disease subgroup |  | -0.136 |  |  |  |  |  | 0.260 | 0.26 | regression_coefficient | percentage_points |  | [0.137, 0.384] |  | <0.001 |  |  | p. 74 ✓ “Rd. 2 with AI Assistance \| 0.260 \| 0.0039 \| <0.001 \| (0.137, 0.384) \| ∗∗∗” |  |

*Why E24_1 is the main estimate:* Estimate mapping the AI impact specifically onto Lyme disease.

### E25 — In T2, T_AnyAI versus C_NoAI on O_Top1, for CTCL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | STable 20, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance | Linear mixed model isolated to the CTCL subgroup |  | -0.331 |  |  |  |  |  | 0.212 | 0.212 | regression_coefficient | percentage_points |  | [0.085, 0.338] | 0.001 | 0.001 |  |  | p. 76 ✓ “Rd. 2 with AI Assistance \| 0.212 \| 0.0042 \| 0.001 \| (0.085, 0.338) \| ∗∗” |  |

*Why E25_1 is the main estimate:* Estimate mapping the AI impact specifically onto CTCL.

### E26 — In T2, T_AnyAI versus C_NoAI on O_Top1, for Light vs. Dark skin

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | STable 22, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light | Linear mixed model mapping performance across skin tones for PCPs |  | 0.041 |  |  |  |  |  | -0.017 | -0.017 | interaction | percentage_points |  | [-0.087, 0.053] | 0.641 | 0.641 |  |  | p. 79 ✓ “Decision Rd. 2 : Skin Tone Light \| -0.017 \| 0.0013 \| 0.641 \| (-0.087, 0.053) \|” |  |

*Why E26_1 is the main estimate:* Estimate evaluating the interaction of AI assistance with light versus dark skin for PCPs.

### E27 — In T2, T_LLM versus C_Basic on O_Top1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | STable 16, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM | Linear mixed model interacting decision round with explanation groups |  |  |  |  |  |  |  | -0.081 | -0.081 | interaction | percentage_points |  | [-0.207, 0.044] | 0.205 | 0.205 |  |  | p. 70 ✓ “Decision Rd. 2 : Explanation Group LLM \| -0.081 \| 0.0041 \| 0.205 \| (-0.207, 0.044) \|” | p. 9 ✓ “LLM explanations were the least helpful method (+17.7%) and were 8.1% lower than the best improvement from the Basic explanations (β=-0.081, 95%CI=[-0.207, 0.044], p = 0.268” |

*Why E27_1 is the main estimate:* Estimate of LLM explanation variant performance over Basic AI for Top-1 accuracy in PCPs.

### E28 — In T2, T_LLM versus C_Basic on O_Conf

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | STable 21, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM | Linear mixed model examining specific interactions impacting PCP diagnostic confidence |  |  |  |  |  |  |  | 0.017 | 0.017 | interaction | percentage_points |  | [-0.016, 0.05] | 0.322 | 0.322 |  |  | p. 78 ✓ “Decision Rd. 2 : Explanation Group LLM \| 0.017 \| 0.0003 \| 0.322 \| (-0.016, 0.050) \|” |  |

*Why E28_1 is the main estimate:* Estimate characterizing LLM vs Basic AI interaction specifically with respect to PCP confidence.

### E29 — In T2, T_LLM versus C_Basic on O_Top1, for AI Wrong

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | STable 24, panel AI Incorrect (LLM Compared with:), col β, row Basic AI | Post-hoc pairwise EMMs comparisons under conditions of AI incorrectness |  |  |  |  |  |  |  | 0.028 | 0.028 | regression_coefficient | percentage_points |  | [-0.093, 0.149] | 0.649 | 0.649 |  |  | p. 82 ✓ “Basic AI \| 0.028 \| 0.0038 \| 0.649 \| (-0.093, 0.149) \|” |  |

*Why E29_1 is the main estimate:* Estimate for LLM vs Basic AI isolated to occurrences of incorrect AI assistance for PCPs.

### E30 — In T2, T_LLM versus C_NoAI on O_Consistency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Two-sided Fisher r-to-z test comparing the two correlations |  |  |  |  |  |  |  |  |  | other | correlation_difference |  |  | 0.018 | 0.018 | z=2.368 |  | p. 10 ✓ “z=2.368, p=0.018” |  |

*Why E30_1 is the main estimate:* Only reported estimate detailing LLM's impact on accuracy-confidence consistency relative to no AI for PCPs.

### E31 — In T2, T_AnyAI versus C_NoAI on O_Top1, for Deferential vs Non-deferential

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | STable 29, panel Interaction Terms, col β, row Decision Rd. 2 : Deferential Group Non-Deferential | Linear mixed model with deferential group interaction |  |  |  |  |  |  |  | -0.118 | -0.118 | interaction | percentage_points |  | [-0.234, -0.002] | 0.047 | 0.047 |  |  | p. 88 ✓ “Decision Rd. 2 : Deferential Group Non-Deferential \| -0.118 \| 0.0035 \| 0.047 \| (-0.234, -0.002) \| ∗” |  |

*Why E31_1 is the main estimate:* Estimate evaluating the divergence in performance gains for deferential versus non-deferential PCPs.

### E32 — In T2, T_LLM versus C_Basic on O_Deference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | STable 31, panel Explanation Group (Ref: LLM), col β, row Basic AI | Linear mixed model analyzing deferential proportions across PCP subgroups |  | 0.154 |  |  |  |  |  | 0.082 | 0.082 | regression_coefficient | percentage_points |  | [-0.063, 0.228] | 0.268 | 0.268 |  |  | p. 89 ✓ “Basic AI \| 0.082 \| 0.0055 \| 0.268 \| (-0.063, 0.228) \|” |  |

*Why E32_1 is the main estimate:* Estimate of deference proportion attributed to LLMs over Basic AI for PCPs.

### E33 — In T2, T_HumanFirst versus C_AIFirst on O_Top1, at Round 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | STable 34, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) | Post-hoc pairwise EMMs comparisons analyzing decision round dynamics |  |  |  |  |  |  |  | -0.020 | -0.02 | regression_coefficient | percentage_points |  | [-0.091, 0.05] | 0.572 | 0.572 |  |  | p. 94 ✓ “Round 2 (Human-First vs. AI-First) \| -0.020 \| 0.0013 \| 0.572 \| (-0.091, 0.050) \|” | p. 12 ✓ “PCPs: β=-0.020, 95%CI=[-0.091, 0.050], p=0.572” |

*Why E33_1 is the main estimate:* Estimate identifying the impact of the Human-First paradigm on Round 2 accuracy relative to AI-First for PCPs.

### E34 — In T_pooled, T_PCP versus C_MedStudent on O_Deference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | STable 25, panel Medical Role (Ref: Medical Student), col β, row PCP | Linear mixed model assessing deference portion across medical roles |  | 0.515 |  |  |  |  |  | -0.067 | -0.067 | regression_coefficient | percentage_points |  | [-0.13, -0.004] | 0.037 | 0.037 |  |  | p. 82 ✓ “PCP \| -0.067 \| 0.0010 \| 0.037 \| (-0.130, -0.004) \| ∗” | p. 9 ✓ “main effect of medical role: β=0.067, 95%CI=[0.004, 0.130], p = 0.037” |

*Why E34_1 is the main estimate:* Primary estimate comparing deference behavior between PCPs and Medical Students.

### Estimands without a number

- E5: The paper estimates the difference in accuracy change between AI Wrong and AI Correct, but does not present the absolute accuracy change for AnyAI vs NoAI for the AI Right subgroup alone.
- E13: The exhibits report comparisons between LLM and CBIR or GradCAM for Low XAI Quality, but Basic AI does not have quality ratings and is thus not compared to LLM under this subgroup.

### Effect estimates in the exhibits that belong to no estimand

- STable 15, Row CBIR, panel AI Correct, AI Explanation Quality High: Difference in accuracy between LLM and CBIR when AI is correct and explanation quality is high
- STable 15, Row GradCAM, panel AI Correct, AI Explanation Quality High: Difference in accuracy between LLM and GradCAM when AI is correct and explanation quality is high
- STable 13, Row LLM, panel Explanation (Ref: Basic): Difference of accuracy change between AI Right and AI Wrong for LLM compared to Basic AI

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 30 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "within_person" (p. 30 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 30 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 30 ✓) |
| period_end_month | 9 |
| sample_size | 1096 (p. 30 ✓) |
| preregistered | "not_stated" (p. 29 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 30 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | ["inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Sample size is the sum of general public participants (623), PCPs (153), and medical students (320) across all studies within the experimental trials." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "General public melanoma vs. nevus classification" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "closed" (p. 28 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "Participants made two rounds of decisions, providing a within-person design for AI comparison." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI Assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 30 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "Participants made unassisted initial diagnoses" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Basic AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic outcomes with model prediction and confidence" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GradCAM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GradCAM: highlighting which areas contribute to the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "CBIR" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "CBIR: presenting similar images with the same label as the prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "multimodal LLM: semantic explanations of the reason for the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k and GPT-4V" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI Assistance" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants made decisions with the help of AI model outcomes and explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 3 ✗) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "AI-First" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI-First, where users review both images and AI suggestions before making the final decision" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Human-First" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "general public" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 30 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Human-First, where users make a decision first before reviewing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, ViT-B/32 pretrained on ImageNet 21k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "PCP differential diagnosis" |
| task_label | "analytical_problem_solving" (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "PCPs evaluated 12 images performing differential diagnosis." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI Assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 30 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "Participants made unassisted initial diagnoses" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Basic AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic outcomes with model prediction and confidence" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GradCAM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GradCAM: highlighting which areas contribute to the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "CBIR" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "CBIR: presenting similar images with the same label as the prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "multimodal LLM: semantic explanations of the reason for the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI Assistance" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants made decisions with the help of AI model outcomes and explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 3 ✗) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "AI-First" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI-First, where users review both images and AI suggestions before making the final decision" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Human-First" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Human-First, where users make a decision first before reviewing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Medical student differential diagnosis" |
| task_label | "analytical_problem_solving" (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "Same task as Study 2 for PCPs, but performed by medical students." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI Assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 30 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "Participants made unassisted initial diagnoses" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Basic AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Basic outcomes with model prediction and confidence" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GradCAM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GradCAM: highlighting which areas contribute to the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "CBIR" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "CBIR: presenting similar images with the same label as the prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "multimodal LLM: semantic explanations of the reason for the model prediction" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 6 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI Assistance" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants made decisions with the help of AI model outcomes and explanations" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 3 ✗) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "AI-First" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "AI-First, where users review both images and AI suggestions before making the final decision" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Human-First" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Human-First, where users make a decision first before reviewing AI suggestions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled PCP and Medical Student deference comparison" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "A pooled analysis across Study 2 populations comparing deferential behavior based on expertise." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Medical Students" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "medical students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | 320 (p. 4 ✓) |
| arm_description | "Medical students performing the diagnosis task" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 3 ✗) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "PCPs" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primary care physicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 30 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | 153 (p. 4 ✓) |
| arm_description | "Primary care physicians performing the diagnosis task" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "CDANN, DenseNet-121 pretrained on ImageNet 1k" (p. 29 ✓) |
| ai_role | "ai_advice" (p. 3 ✗) |
| ai_use_required | "required" (p. 30 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

4 task(s), 26 arm(s), 62 result row(s) (30 reference-arm rows, 62 marked main). Quotes found: 461/466.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | diagnostic accuracy | full sample |  | reference | ✓ |  | 0.669 |  |  |  |  | STable 7, panel Post-hoc Pairwise Estimated Marginal Means (EMMs) Comparisons – Rd. 1 vs. Rd. 2 (across all XAI methods), col β, row Rd. 1 vs. Rd. 2 |
| T1 | T4 | C | diagnostic accuracy | full sample |  | main | ✓ |  |  |  | 0.061 |  | <0.001 | STable 7, panel Post-hoc Pairwise Estimated Marginal Means (EMMs) Comparisons – Rd. 1 vs. Rd. 2 (across all XAI methods), col β, row Rd. 1 vs. Rd. 2 |
| T1 | C |  | diagnostic accuracy | Nevus |  | reference | ✓ |  | 0.452 |  |  |  |  | STable 8, panel Decision (Ref: Rd. 1), col β, row Rd. 2 with AI Assistance |
| T1 | T4 | C | diagnostic accuracy | Nevus |  | main | ✓ |  |  |  | 0.111 |  | <0.001 | STable 8, panel Decision (Ref: Rd. 1), col β, row Rd. 2 with AI Assistance |
| T1 | C |  | diagnostic accuracy | Melanoma |  | reference | ✓ |  | 0.828 |  |  |  |  | STable 9, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T1 | T4 | C | diagnostic accuracy | Melanoma |  | main | ✓ |  |  |  | 0.005 |  | 0.553 | STable 9, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T1 | C |  | diagnostic accuracy | Light vs. Dark skin |  | reference | ✓ |  | 0.649 |  |  |  |  | STable 11, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light |
| T1 | T4 | C | diagnostic accuracy | Light vs. Dark skin |  | main | ✓ |  |  |  | 0.006 |  | 0.356 | STable 11, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light |
| T1 | C |  | diagnostic accuracy | AI Wrong |  | reference | ✓ |  | 0.082 |  |  |  |  | STable 12, panel AI correctness (Ref: Correct), col β, row Wrong |
| T1 | T4 | C | diagnostic accuracy | AI Wrong |  | main | ✓ |  |  |  | -0.233 |  | <0.001 | STable 12, panel AI correctness (Ref: Correct), col β, row Wrong |
| T1 | C2 |  | diagnostic accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | STable 7, panel Explanation Group (Ref: Basic AI), col β, row CBIR |
| T1 | T2 | C2 | diagnostic accuracy | full sample |  | main | ✓ |  |  |  | -0.015 |  | 0.5 | STable 7, panel Explanation Group (Ref: Basic AI), col β, row CBIR |
| T1 | T1 | C2 | diagnostic accuracy | full sample |  | main | ✓ |  |  |  | 0.025 |  | 0.272 | STable 7, panel Explanation Group (Ref: Basic AI), col β, row GradCAM |
| T1 | T3 | C2 | diagnostic accuracy | full sample |  | main | ✓ |  |  |  | -0.015 |  | 0.494 | STable 7, panel Explanation Group (Ref: Basic AI), col β, row LLM |
| T1 | C |  | diagnosis confidence | full sample |  | reference | ✓ |  | 0.743 |  |  |  |  | STable 10, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T1 | T4 | C | diagnosis confidence | full sample |  | main | ✓ |  |  |  | 0.018 |  | <0.001 | STable 10, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T1 | C2 |  | diagnostic accuracy | AI Right |  | reference | ✓ |  |  |  |  |  |  | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Right (LLM vs. Basic AI) |
| T1 | T3 | C2 | diagnostic accuracy | AI Right |  | main | ✓ |  |  |  | 0.051 |  | 0.183 | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Right (LLM vs. Basic AI) |
| T1 | C2 |  | diagnostic accuracy | AI Wrong |  | reference | ✓ |  |  |  |  |  |  | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Wrong (LLM vs. Basic AI) |
| T1 | T3 | C2 | diagnostic accuracy | AI Wrong |  | main | ✓ |  |  |  | -0.062 |  | 0.108 | STable 12, panel Post-hoc Pairwise EMMs Comparisons – XAI Methods in AI Correctness Conditions, col β, row AI Wrong (LLM vs. Basic AI) |
| T1 | C |  | accuracy-confidence consistency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | accuracy-confidence consistency | full sample |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T1 | C |  | diagnostic accuracy | Deferential vs Non-deferential |  | reference | ✓ |  | 0.614 |  |  |  |  | STable 28, panel Interaction Terms, col β, row Deferential Group Non-Deferential : Decision Rd. 2 |
| T1 | T4 | C | diagnostic accuracy | Deferential vs Non-deferential |  | main | ✓ |  |  |  | -0.055 |  | <0.001 | STable 28, panel Interaction Terms, col β, row Deferential Group Non-Deferential : Decision Rd. 2 |
| T1 | C2 |  | proportion of deferential participants | full sample |  | reference | ✓ |  | 0.31 |  |  |  |  | STable 30, panel Explanation Group (Ref: LLM), col β, row Basic AI |
| T1 | T3 | C2 | proportion of deferential participants | full sample |  | main | ✓ |  |  |  | -0.071 |  | 0.169 | STable 30, panel Explanation Group (Ref: LLM), col β, row Basic AI |
| T1 | C3 |  | diagnostic accuracy | full sample | Round 1 | reference | ✓ |  | 0.737 |  |  |  |  | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 1 (Human-First vs. AI-First) |
| T1 | T5 | C3 | diagnostic accuracy | full sample | Round 1 | main | ✓ |  |  |  | -0.054 |  | <0.001 | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 1 (Human-First vs. AI-First) |
| T1 | C3 |  | diagnostic accuracy | full sample | Round 2 | reference | ✓ |  | 0.737 |  |  |  |  | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) |
| T1 | T5 | C3 | diagnostic accuracy | full sample | Round 2 | main | ✓ |  |  |  | 0.005 |  | 0.65 | STable 32, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) |
| T1 | C3 |  | proportion of deferential participants | full sample |  | reference | ✓ |  | 0.485 |  |  |  |  | STable 36, panel HAI Paradigm (Ref: AI First), col β, row Human First |
| T1 | T5 | C3 | proportion of deferential participants | full sample |  | main | ✓ |  |  |  | -0.097 |  | 0.17 | STable 36, panel HAI Paradigm (Ref: AI First), col β, row Human First |
| T2 | C |  | top-1 accuracy | full sample |  | reference | ✓ |  | 0.02 |  |  |  |  | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-1 accuracy | full sample |  | main | ✓ |  |  |  | 0.258 |  | <0.001 | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-3 accuracy | full sample |  | reference | ✓ |  | 0.024 |  |  |  |  | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-3 accuracy | full sample |  | main | ✓ |  |  |  | 0.450 |  | <0.001 | STable 16, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-1 accuracy | Atopic Dermatitis |  | reference | ✓ |  | -0.407 |  |  |  |  | STable 17, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-1 accuracy | Atopic Dermatitis |  | main | ✓ |  |  |  | 0.340 |  | <0.001 | STable 17, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-1 accuracy | Pityriasis Rosea |  | reference | ✓ |  | 0.475 |  |  |  |  | STable 18, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-1 accuracy | Pityriasis Rosea |  | main | ✓ |  |  |  | 0.271 |  | <0.001 | STable 18, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-1 accuracy | Lyme disease |  | reference | ✓ |  | -0.136 |  |  |  |  | STable 19, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-1 accuracy | Lyme disease |  | main | ✓ |  |  |  | 0.260 |  | <0.001 | STable 19, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-1 accuracy | CTCL |  | reference | ✓ |  | -0.331 |  |  |  |  | STable 20, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | T4 | C | top-1 accuracy | CTCL |  | main | ✓ |  |  |  | 0.212 |  | 0.001 | STable 20, panel Decision (Ref: Rd. 1 without AI), col β, row Rd. 2 with AI Assistance |
| T2 | C |  | top-1 accuracy | Light vs. Dark skin |  | reference | ✓ |  | 0.041 |  |  |  |  | STable 22, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light |
| T2 | T4 | C | top-1 accuracy | Light vs. Dark skin |  | main | ✓ |  |  |  | -0.017 |  | 0.641 | STable 22, panel Interaction Terms, col β, row Decision Rd. 2 : Skin Tone Light |
| T2 | C2 |  | top-1 accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | STable 16, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM |
| T2 | T3 | C2 | top-1 accuracy | full sample |  | main | ✓ |  |  |  | -0.081 |  | 0.205 | STable 16, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM |
| T2 | C2 |  | diagnosis confidence | full sample |  | reference | ✓ |  |  |  |  |  |  | STable 21, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM |
| T2 | T3 | C2 | diagnosis confidence | full sample |  | main | ✓ |  |  |  | 0.017 |  | 0.322 | STable 21, panel Interaction Terms, col β, row Decision Rd. 2 : Explanation Group LLM |
| T2 | C2 |  | top-1 accuracy | AI Wrong |  | reference | ✓ |  |  |  |  |  |  | STable 24, panel AI Incorrect (LLM Compared with:), col β, row Basic AI |
| T2 | T3 | C2 | top-1 accuracy | AI Wrong |  | main | ✓ |  |  |  | 0.028 |  | 0.649 | STable 24, panel AI Incorrect (LLM Compared with:), col β, row Basic AI |
| T2 | C |  | accuracy-confidence consistency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C | accuracy-confidence consistency | full sample |  | main | ✓ |  |  |  |  |  | 0.018 | text |
| T2 | C |  | top-1 accuracy | Deferential vs Non-deferential |  | reference | ✓ |  |  |  |  |  |  | STable 29, panel Interaction Terms, col β, row Decision Rd. 2 : Deferential Group Non-Deferential |
| T2 | T4 | C | top-1 accuracy | Deferential vs Non-deferential |  | main | ✓ |  |  |  | -0.118 |  | 0.047 | STable 29, panel Interaction Terms, col β, row Decision Rd. 2 : Deferential Group Non-Deferential |
| T2 | C2 |  | proportion of deferential participants | full sample |  | reference | ✓ |  | 0.154 |  |  |  |  | STable 31, panel Explanation Group (Ref: LLM), col β, row Basic AI |
| T2 | T3 | C2 | proportion of deferential participants | full sample |  | main | ✓ |  |  |  | 0.082 |  | 0.268 | STable 31, panel Explanation Group (Ref: LLM), col β, row Basic AI |
| T2 | C3 |  | top-1 accuracy | full sample | Round 2 | reference | ✓ |  |  |  |  |  |  | STable 34, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) |
| T2 | T5 | C3 | top-1 accuracy | full sample | Round 2 | main | ✓ |  |  |  | -0.020 |  | 0.572 | STable 34, panel Post-hoc Pairwise EMMs Comparisons – Decision Round (Human-First vs. AI-First), col β, row Round 2 (Human-First vs. AI-First) |
| T4 | C4 |  | proportion of deferential participants | full sample |  | reference | ✓ |  | 0.515 |  |  |  |  | STable 25, panel Medical Role (Ref: Medical Student), col β, row PCP |
| T4 | T6 | C4 | proportion of deferential participants | full sample |  | main | ✓ |  |  |  | -0.067 |  | 0.037 | STable 25, panel Medical Role (Ref: Medical Student), col β, row PCP |

### Checks: 40 failing, 236 warnings

- **fail** `tasks[0].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "AI Assistance; got: Participants made decisions with the help of AI model outcomes and explanations"
- **fail** `tasks[1].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "Participants made decisions with the help of AI model outcomes and explanations"
- **fail** `tasks[2].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "Participants made decisions with the help of AI model outcomes and explanations"
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "Participants made decisions with the help of AI model outcomes and explanations"
- **fail** `tasks[3].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "Participants made decisions with the help of AI model outcomes and explanations"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 1096 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.669 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 0.452 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 0.828 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 0.649 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.082 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.743 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 0.614 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.31 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.737 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.737 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.485 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 0.024 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = -0.407 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 0.475 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = -0.136 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = -0.331 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 0.041 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 0.154 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.515 does not appear in its quote
- **fail** `estimates[E2_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 8', 'panel': 'Decision (Ref: Rd. 1)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 59}
- **fail** `estimates[E3_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 9', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 60}
- **fail** `estimates[E15_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 28', 'panel': 'Interaction Terms', 'column': 'β', 'row': 'Deferential Group Non-Deferential : Decision Rd. 2', 'page': 86}
- **fail** `estimates[E16_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 30', 'panel': 'Explanation Group (Ref: LLM)', 'column': 'β', 'row': 'Basic AI', 'page': 88}
- **fail** `estimates[E19_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 36', 'panel': 'HAI Paradigm (Ref: AI First)', 'column': 'β', 'row': 'Human First', 'page': 96}
- **fail** `estimates[E21_1]` source_cell_mismatch: effect 0.45 is not printed in the cited cell “0.258” (STable 16, row “Rd. 2 with AI Assistance”, column “β”)
- **fail** `estimates[E22_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 17', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 72}
- **fail** `estimates[E23_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 18', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 73}
- **fail** `estimates[E24_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 19', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 74}
- **fail** `estimates[E25_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 20', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 76}
- **fail** `estimates[E29_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 24', 'panel': 'AI Incorrect (LLM Compared with:)', 'column': 'β', 'row': 'Basic AI', 'page': 82}
- **fail** `estimates[E31_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 29', 'panel': 'Interaction Terms', 'column': 'β', 'row': 'Decision Rd. 2 : Deferential Group Non-Deferential', 'page': 88}
- **fail** `estimates[E32_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 31', 'panel': 'Explanation Group (Ref: LLM)', 'column': 'β', 'row': 'Basic AI', 'page': 89}
- **fail** `estimates[E34_1]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'STable 25', 'panel': 'Medical Role (Ref: Medical Student)', 'column': 'β', 'row': 'PCP', 'page': 82}
- **fail** `estimates[E20_1]` duplicate_source_cell: 2 estimates cite the same cell (STable 16, row 2, column 1): E20_1, E21_1
- **warn** `tasks[0].arms[6].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[1].arms[6].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[2].arms[6].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[3].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 0.669 is not in the cited row “Rd. 1 vs. Rd. 2” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 0.649 is not in the cited row “Decision Rd. 2 : Skin Tone Light” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: mean_ref = 0.082 is not in the cited row “Wrong” nor its SE row
- **warn** `estimates[E10_1]` number_not_in_source_row: mean_ref = 0.743 is not in the cited row “Rd. 2 with AI Assistance” nor its SE row
- **warn** `estimates[E17_1]` number_not_in_source_row: mean_ref = 0.737 is not in the cited row “Round 1 (Human-First vs. AI-First)” nor its SE row
- **warn** `estimates[E18_1]` number_not_in_source_row: mean_ref = 0.737 is not in the cited row “Round 2 (Human-First vs. AI-First)” nor its SE row
- **warn** `estimates[E20_1]` number_not_in_source_row: mean_ref = 0.02 is not in the cited row “Rd. 2 with AI Assistance” nor its SE row
- **warn** `estimates[E21_1]` source_page_off: source page off: {'exhibit': 'STable 16', 'panel': 'Decision (Ref: Rd. 1 without AI)', 'column': 'β', 'row': 'Rd. 2 with AI Assistance', 'page': 70}
- **warn** `estimates[E21_1]` number_not_in_source_row: ci_low = 0.352 is not in the cited row “Rd. 2 with AI Assistance” nor its SE row
- **warn** `estimates[E21_1]` number_not_in_source_row: ci_high = 0.548 is not in the cited row “Rd. 2 with AI Assistance” nor its SE row
- **warn** `estimates[E21_1]` number_not_in_source_row: mean_ref = 0.024 is not in the cited row “Rd. 2 with AI Assistance” nor its SE row
- **warn** `estimates[E26_1]` number_not_in_source_row: mean_ref = 0.041 is not in the cited row “Decision Rd. 2 : Skin Tone Light” nor its SE row
- **warn** `estimates[E27_1]` source_page_off: source page off: {'exhibit': 'STable 16', 'panel': 'Interaction Terms', 'column': 'β', 'row': 'Decision Rd. 2 : Explanation Group LLM', 'page': 70}
- **warn** `exhibits[STable 7].panels[0].rows[0]` exhibit_row_unreferenced: row “Intercept” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Rd. 2 with AI Assistance” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[12]` exhibit_row_unreferenced: row “65 or older” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[15]` exhibit_row_unreferenced: row “Other” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[22]` exhibit_row_unreferenced: row “White” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[24]` exhibit_row_unreferenced: row “Yes” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[26]` exhibit_row_unreferenced: row “HAI Collaboration Experience” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].rows[30]` exhibit_row_unreferenced: row “Decision Rd. 2 : Explanation Group LLM” of STable 7 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 7].panels[0].header[2]` exhibit_column_unreferenced: column “σ2” of STable 7 is never cited although the panel is in use
- **warn** `exhibits[STable 7].panels[0].header[5]` exhibit_column_unreferenced: column “Sig. Level” of STable 7 is never cited although the panel is in use
- **warn** `exhibits[STable 10].panels[0].rows[0]` exhibit_row_unreferenced: row “Intercept” of STable 10 carries coefficients but no estimate cites it
- **info** `exhibits[STable 10].panels[0].rows[6]` exhibit_row_unreferenced: row “LLM” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[12]` exhibit_row_unreferenced: row “65 or older” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[15]` exhibit_row_unreferenced: row “Other” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[22]` exhibit_row_unreferenced: row “White” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[24]` exhibit_row_unreferenced: row “Yes” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[26]` exhibit_row_unreferenced: row “HAI Collaboration Experience” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].rows[30]` exhibit_row_unreferenced: row “Decision Rd. 2 : Explanation Group LLM” of STable 10 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 10].panels[0].header[2]` exhibit_column_unreferenced: column “σ2” of STable 10 is never cited although the panel is in use
- **warn** `exhibits[STable 10].panels[0].header[5]` exhibit_column_unreferenced: column “Sig. Level” of STable 10 is never cited although the panel is in use
- **warn** `exhibits[STable 11].panels[0].rows[0]` exhibit_row_unreferenced: row “Intercept” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[2]` exhibit_row_unreferenced: row “Rd. 2 with AI Assistance” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[4]` exhibit_row_unreferenced: row “Light” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[10]` exhibit_row_unreferenced: row “65 or older” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[13]` exhibit_row_unreferenced: row “Other” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[20]` exhibit_row_unreferenced: row “White” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[22]` exhibit_row_unreferenced: row “Yes” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].rows[24]` exhibit_row_unreferenced: row “HAI Collaboration Experience” of STable 11 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 11].panels[0].header[2]` exhibit_column_unreferenced: column “σ2” of STable 11 is never cited although the panel is in use
- **warn** `exhibits[STable 11].panels[0].header[5]` exhibit_column_unreferenced: column “Sig. Level” of STable 11 is never cited although the panel is in use
- **warn** `exhibits[STable 12].panels[0].rows[0]` exhibit_row_unreferenced: row “Intercept” of STable 12 carries coefficients but no estimate cites it
- **info** `exhibits[STable 12].panels[0].rows[6]` exhibit_row_unreferenced: row “LLM” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[13]` exhibit_row_unreferenced: row “White” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[19]` exhibit_row_unreferenced: row “65 or older” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[22]` exhibit_row_unreferenced: row “Other” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[24]` exhibit_row_unreferenced: row “Yes” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[28]` exhibit_row_unreferenced: row “AI correctness wrong : explanation LLM” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].rows[30]` exhibit_row_unreferenced: row “HAI Collaboration Experience” of STable 12 carries coefficients but no estimate cites it
- **warn** `exhibits[STable 12].panels[0].header[2]` exhibit_column_unreferenced: column “σ2” of STable 12 is never cited although the panel is in use
- **warn** `exhibits[STable 12].panels[0].header[5]` exhibit_column_unreferenced: column “Sig. Level” of STable 12 is never cited although the panel is in use
- **warn** `exhibits[STable 16].panels[0].rows[0]` exhibit_row_unreferenced: row “Intercept” of STable 16 Target Outcome: Top-1 Accuracy carries coefficients but no estimate cites it
- **info** `exhibits[STable 16].panels[0].rows[6]` exhibit_row_unreferenced: row “LLM” of STable 16 Target Outcome: Top-1 Accuracy carries coefficients but no estimate cites it
- **warn** `exhibits[STable 16].panels[0].rows[13]` exhibit_row_unreferenced: row “Under 18” of STable 16 Target Outcome: Top-1 Accuracy carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 10 of 10; outcomes 6 of 6
- estimands: 34 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 15/16, arms 177/208
- design cells over 0 runs and the primary: 224 agree, 11 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 1096 by 2 of 3 readings; also 623 (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[2].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[3].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[4].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[5].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[6].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[7].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[2].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[3].task_label`: 3 readings, no majority: None (1), analytical_problem_solving (1), evaluating_classifying (1)
