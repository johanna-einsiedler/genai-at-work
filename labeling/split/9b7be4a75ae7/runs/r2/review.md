# Split extraction, a trial — How Large Language Models Can Affect Clinical Reasoning: A Randomized Clinical Trial (9b7be4a75ae7)

Four passes run 2026-11-04 05:51 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 35,759 input and 11,413 output tokens, about $0.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Indonesia Clinical Patient Vignettes | Physicians provided open-ended responses for fictional patient vignettes to evaluate the quality of clinical reasoning. | 81 physicians in Indonesia | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T2 | Kenya Clinical Patient Vignettes | Physicians provided open-ended responses for fictional patient vignettes to evaluate the quality of clinical reasoning. | 60 physicians in Kenya | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T3 | Netherlands Clinical Patient Vignettes | Physicians provided open-ended responses for fictional patient vignettes to evaluate the quality of clinical reasoning. | 108 physicians in the Netherlands | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Indonesia Control | Conducted the clinical reasoning process without support. | Physicians in Indonesia | 40 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “Participants in the control group did not have access to the LLM.” |
| T1 | T1 |  |  | Indonesia Intervention | Provided integrated access to ChatGPT-4o to assist their clinical reasoning. | Physicians in Indonesia | 41 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “For the intervention group, the survey provided integrated access to ChatGPT-4o, with the LLM hard-coded to ensure the same model was used throughout the study.” |
| T2 | T2 | yes | no_ai_concurrent | Kenya Control | Conducted the clinical reasoning process without support. | Physicians in Kenya | 30 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “Participants in the control group did not have access to the LLM.” |
| T3 | T2 |  |  | Kenya Intervention | Provided integrated access to ChatGPT-4o to assist their clinical reasoning. | Physicians in Kenya | 30 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “For the intervention group, the survey provided integrated access to ChatGPT-4o, with the LLM hard-coded to ensure the same model was used throughout the study.” |
| T4 | T3 | yes | no_ai_concurrent | Netherlands Control | Conducted the clinical reasoning process without support. | Physicians in the Netherlands | 58 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “Participants in the control group did not have access to the LLM.” |
| T5 | T3 |  |  | Netherlands Intervention | Provided integrated access to ChatGPT-4o to assist their clinical reasoning. | Physicians in the Netherlands | 50 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups” | p. 6 ✓ “For the intervention group, the survey provided integrated access to ChatGPT-4o, with the LLM hard-coded to ensure the same model was used throughout the study.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_diag | Diagnostic Steps Score | % | up | performance | rating | productivity_quality | output | Quality-of-care score assessed by expert reviewers comparing responses to an expert rubric. | p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” |
| out_inv | Investigative Steps Score | % | up | performance | rating | productivity_quality | output | Quality-of-care score assessed by expert reviewers comparing responses to an expert rubric. | p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” |
| out_man | Management Steps Score | % | up | performance | rating | productivity_quality | output | Quality-of-care score assessed by expert reviewers comparing responses to an expert rubric. | p. 8 ✓ “management steps (vignette steps 8 and 9) measure the quality of management reasoning” |
| out_qpa | Quality Per Answer | average rubric weight | up | performance | rating | productivity_quality | output | Average rubric weight of present answers as assessed by expert reviewers. | p. 8 ✓ “First, we measure the Quality Per Answer as the average rubric weight of present answers.” |
| out_noa | Number of Answers | count | up | performance | rating | productivity_quality | output | Sum of rubric answers assessed as present by expert reviewers. | p. 8 ✓ “Second, we measure the Number of Answers as the sum of present answers.” |
| out_loa | Less Obvious Answers | count | up | performance | rating | productivity_quality | output | Sum of rare but correct answers identified by expert reviewers. | p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_diag_full | T1 | T1 vs C | out_diag | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ind_inv_full | T1 | T1 vs C | out_inv | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ind_man_full | T1 | T1 vs C | out_man | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ken_diag_full | T2 | T3 vs T2 | out_diag | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ken_inv_full | T2 | T3 vs T2 | out_inv | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ken_man_full | T2 | T3 vs T2 | out_man | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_nl_diag_full | T3 | T5 vs T4 | out_diag | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Diagnostic Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_nl_inv_full | T3 | T5 vs T4 | out_inv | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Investigative Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_nl_man_full | T3 | T5 vs T4 | out_man | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Management Steps Score, for Full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| est_ind_diag_std | T1 | T1 vs C | out_diag | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_diag_int | T1 | T1 vs C | out_diag | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_inv_std | T1 | T1 vs C | out_inv | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_inv_int | T1 | T1 vs C | out_inv | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_man_std | T1 | T1 vs C | out_man | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_man_int | T1 | T1 vs C | out_man | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_diag_std | T2 | T3 vs T2 | out_diag | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_diag_int | T2 | T3 vs T2 | out_diag | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_inv_std | T2 | T3 vs T2 | out_inv | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_inv_int | T2 | T3 vs T2 | out_inv | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_man_std | T2 | T3 vs T2 | out_man | Standard Vignettes |  | ai_vs_no_ai | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ken_man_int | T2 | T3 vs T2 | out_man | Cognitively Demanding Case vs Standard Vignettes |  | interaction | itt | Table 3 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Cognitively Demanding Case vs Standard Vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| est_ind_qpa | T1 | T1 vs C | out_qpa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Quality Per Answer, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_ind_noa | T1 | T1 vs C | out_noa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Number of Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_ind_loa | T1 | T1 vs C | out_loa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Less Obvious Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_ken_qpa | T2 | T3 vs T2 | out_qpa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Quality Per Answer, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_ken_noa | T2 | T3 vs T2 | out_noa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Number of Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_ken_loa | T2 | T3 vs T2 | out_loa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Less Obvious Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_nl_qpa | T3 | T5 vs T4 | out_qpa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Quality Per Answer, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_nl_noa | T3 | T5 vs T4 | out_noa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Number of Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| est_nl_loa | T3 | T5 vs T4 | out_loa | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Less Obvious Answers, for Full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |

## b. The exhibits as printed

### Table 1 (p. 19) — Table 1: Comparison of Baseline Characteristics between Control and Intervention groups

Cells found on the page: 60/60 (table_cells).

|  | Indonesia Overall | Indonesia Control | Indonesia Intervention | Kenya Overall | Kenya Control | Kenya Intervention | Netherlands Overall | Netherlands Control | Netherlands Intervention |
|---|---|---|---|---|---|---|---|---|---|
| Physicians | 81 | 40 | 41 | 60 | 30 | 30 | 108 | 58 | 50 |
| Career Stage |  |  |  |  |  |  |  |  |  |
| Attending | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 17(16%) | 9(16%) | 8(16%) |
| Resident | 81(100%) | 40(100%) | 41(100%) | 60(100%) | 30(100%) | 30(100%) | 91(84%) | 49(84%) | 42(84%) |
| Speciality |  |  |  |  |  |  |  |  |  |
| Medical Specialty | 81(100%) | 40(100%) | 41(100%) | 27(45%) | 9(30%) | 18(60%) | 108(100%) | 58(100%) | 50(100%) |
| Other Speciality | 0(0%) | 0(0%) | 0(0%) | 33(55%) | 21(70%) | 12(40%) | 0(0%) | 0(0%) | 0(0%) |
| Years Since Start of Medical Education |  |  |  |  |  |  |  |  |  |
| Mean | 13(3.2) | 13(3.5) | 12.9(3) | 11.8(3.5) | 11.8(3.9) | 11.8(3) | 13.9(8.4) | 13.3(8) | 14.6(8.8) |
| Median | 13(12-15) | 13(11.5-14) | 13(12-15) | 11(10-13) | 11(9-13) | 11(10-13) | 11(9-14) | 11(9-13) | 11(9-15) |
| Previous GenAI Use |  |  |  |  |  |  |  |  |  |
| Daily | 18(22%) | 10(25%) | 8(20%) | 12(20%) | 6(20%) | 6(20%) | 2(2%) | 1(2%) | 1(2%) |
| Weekly | 29(36%) | 16(40%) | 13(32%) | 27(45%) | 10(33%) | 17(57%) | 12(11%) | 7(12%) | 5(10%) |
| Monthly | 14(17%) | 5(13%) | 9(22%) | 13(22%) | 9(30%) | 4(13%) | 13(12%) | 9(16%) | 4(8%) |
| Rarely | 12(15%) | 5(13%) | 7(17%) | 4(7%) | 3(10%) | 1(3%) | 40(37%) | 17(29%) | 23(46%) |
| Never | 8(10%) | 4(10%) | 4(10%) | 4(7%) | 2(7%) | 2(7%) | 41(38%) | 24(41%) | 17(34%) |

### Table 2 (p. 20) — Table 2 – Effect of LLM access on physicians performance on aspects of clinical reasoning

Cells found on the page: 36/36 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 7.9 | (4.0 to 11.8) | <0.001 | 1296 |
| Investigative Steps | 10.7 | (4.2 to 17.1) | 0.004 | 972 |
| Management Steps | 15.7 | (8.6 to 22.9) | <0.001 | 648 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 15.1 | (10.2 to 19.9) | <0.001 | 960 |
| Investigative Steps | 17.1 | (10.3 to 23.9) | <0.001 | 720 |
| Management Steps | 27.3 | (19.9 to 34.7) | <0.001 | 480 |

**Panel Netherlands**

**Netherlands**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 1.4 | (-1.6 to 4.4) | 1.00 | 1728 |
| Investigative Steps | 11.9 | (7.7 to 16.1) | <0.001 | 1296 |
| Management Steps | 12.3 | (7.1 to 17.5) | <0.001 | 864 |

### Table 3 (p. 21) — Table 3

Cells found on the page: 60/60 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps |  |  |  |  |
| Intervention: Using LLM | 7.7 | (3.8 to 11.7) | <0.001 | 1620 |
| Cognitively Demanding Case | -25.0 | (-29.2 to -20.8) | <0.001 | 1620 |
| Intervention*Cognitively Demanding Case | 5.8 | (0.0 to 11.5) | 0.14 | 1620 |
| Investigative Steps |  |  |  |  |
| Intervention: Using LLM | 10.7 | (4.2 to 17.1) | 0.005 | 1215 |
| Cognitively Demanding Case | -11.9 | (-14.9 to -8.9) | <0.001 | 1215 |
| Intervention*Cognitively Demanding Case | -1.4 | (-7.1 to 4.3) | 1.00 | 1215 |
| Management Steps |  |  |  |  |
| Intervention: Using LLM | 15.8 | (8.6 to 22.9) | <0.001 | 810 |
| Cognitively Demanding Case | -22.3 | (-27.0 to -17.7) | <0.001 | 810 |
| Intervention*Cognitively Demanding Case | -14.1 | (-21.4 to -6.8) | <0.001 | 810 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps |  |  |  |  |
| Intervention: Using LLM | 14.8 | (10.0 to 19.5) | <0.001 | 1200 |
| Cognitively Demanding Case | -32.4 | (-37.8 to -27.1) | <0.001 | 1200 |
| Intervention*Cognitively Demanding Case | 13.2 | (6.6 to 19.8) | <0.001 | 1200 |
| Investigative Steps |  |  |  |  |
| Intervention: Using LLM | 16.8 | (10.1 to 23.6) | <0.001 | 900 |
| Cognitively Demanding Case | -29.2 | (-33.4 to -25.0) | <0.001 | 900 |
| Intervention*Cognitively Demanding Case | 0.5 | (-5.4 to 6.3) | 1.00 | 900 |
| Management Steps |  |  |  |  |
| Intervention: Using LLM | 27.1 | (19.8 to 34.4) | <0.001 | 600 |
| Cognitively Demanding Case | -26.2 | (-30.7 to -21.8) | <0.001 | 600 |
| Intervention*Cognitively Demanding Case | -12.1 | (-19.6 to -4.6) | 0.006 | 600 |

### Table 4 (p. 22) — Table 4

Cells found on the page: 36/36 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.008 | (-0.018 to 0.003) | 0.16 | 2588 |
| Number of Answers | 0.491 | (0.256 to 0.725) | <0.001 | 2916 |
| Less Obvious Answers | 0.294 | (0.194 to 0.394) | <0.001 | 2916 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.002 | (-0.012 to 0.009) | 0.77 | 2028 |
| Number of Answers | 0.800 | (0.544 to 1.055) | <0.001 | 2160 |
| Less Obvious Answers | 0.259 | (0.184 to 0.334) | <0.001 | 2160 |

**Panel Netherlands**

**Netherlands**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.006 | (-0.015 to 0.002) | 0.11 | 3720 |
| Number of Answers | 0.359 | (0.213 to 0.506) | <0.001 | 3888 |
| Less Obvious Answers | 0.146 | (0.106 to 0.185) | <0.001 | 3888 |

### Numbers stated in the text

- p. 1 ✓ “Findings: In a randomized clinical trial including 249 physicians in Indonesia, Kenya, and the Netherlands, access to an LLM significantly enhanced clinical reasoning performance in information gathering and management reasoning across all countries, and diagnostic reasoning in Kenya and Indonesia.” — Number of physicians in the sample
- p. 4 ✓ “This was supplemented by physicians not specialising in internal or family medicine in Kenya (33) and attending physicians specialising in family medicine in the Netherlands (16).” — Number of supplementing physicians in sample
- p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” — Number of physicians completing the study by country
- p. 4 ✓ “Participants were presented with four to five fictional patient vignettes, each measuring quality of care using Peabody’s 15–17  framework.” — Number of vignettes presented to participants
- p. 6 ✓ “We assigned up to 1 point for each item on the rubric.” — Points assigned per item
- p. 6 ✓ “More important items were given a higher weight, i.e., 1, compared to 0.5 and 0.33 for less important items.” — Weights assigned to rubric items
- p. 6 ✓ “The fifth, more demanding, vignette was always presented last, to impose a maximum cognitive burden.” — Order of fifth demanding vignette
- p. 7 ✓ “All participants were given a two-hour window for the complete experiment but not forced to complete the task within this time frame.” — Time window for the experiment
- p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” — Number of diagnostic steps combined
- p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” — Number of information gathering steps
- p. 8 ✓ “management steps (vignette steps 8 and 9) measure the quality of management reasoning” — Number of management steps combined
- p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” — Threshold for less obvious answers
- p. 8 ✓ “We predetermined minimal sample sizes of 50 participants with a power analysis on the primary outcome, using Stata software, version 17 (StataCorp).” — Minimal sample size predetermined
- p. 8 ✓ “The power analysis demonstrated that there was greater than 80% power to detect a score difference of 4.1%, assuming a two-sided significance level (α) of 0.05 and 5 completed vignettes.” — Power analysis assumptions and detectable difference
- p. 8 ✓ “The power analysis was clustered at the participant level, incorporating an intraclass correlation coefficient (ICC) of 0.9 and a standard deviation of 5.4%.” — ICC and standard deviation for power analysis
- p. 9 ✓ “Bonferroni corrections were applied to adjust for multiple comparisons and control family-wise type I error ( α=.05) for all outcome variables.” — Family-wise type I error rate
- p. 9 ✓ “The study included 249 practicing physicians specialising in internal medicine and family medicine, and physicians with training in internal and family medicine, but pre-residency and specialising in other fields.” — Total number of practicing physicians
- p. 9 ✓ “We had 81 participants in Indonesia, 60 participants in Kenya, and 108 participants in the Netherlands.” — Number of participants by country
- p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI:  4.2% to 17.1%, p=.004), Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001), and the Netherlands ( b=11.9%, CI:  7.7% to 16.1%, p<.001).” — Effect of LLM access on investigative steps
- p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001; Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001; the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” — Effect of LLM access on management steps scores
- p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya, with the strongest difference occurring in diagnostic steps in Indonesia ( b=-25.0%, CI: -29.2% to -20.8%, p<.001) and Kenya ( b=-32.4%, CI: -37.8% to -27.1%, p<.001).” — Effect of cognitively demanding vignette on diagnostic steps
- p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001) when compared to their performance on the standard vignettes.” — Interaction effect of LLM on demanding case in Indonesia
- p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001), no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” — Interaction effect of LLM on demanding case in Kenya
- p. 11 ✓ “The Cohen κ value for rubric items assessed as present between the two initial reviewers was 0.72 (Indonesia: 0.68; Kenya: 0.68; Netherlands: 0.79) indicating substantial agreement between reviewers 20 .” — Cohen kappa value for reviewer agreement
- p. 11 ✓ “One-way random-effects intraclass correlation coefficient (ICC) for our primary outcome was 0.905 (95% CI: .902 to .909; p<.001), indicating excellent agreement in composite scores between graders 21 .” — Intraclass correlation coefficient for composite scores

## c. The estimates mapped to the estimands

### est_ind_diag_full — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_diag_full_main | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1296 | 7.9 | 7.9 | regression_coefficient | percentage points |  | [4.0, 11.8] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 7.9 \| (4.0 to 11.8) \| <0.001 \| 1296” | p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001)” |

*Why est_ind_diag_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ind_inv_full — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_inv_full_main | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 972 | 10.7 | 10.7 | regression_coefficient | percentage points |  | [4.2, 17.1] | 0.004 |  |  | participant | p. 20 ✓ “Investigative Steps \| 10.7 \| (4.2 to 17.1) \| 0.004 \| 972” | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI:  4.2% to 17.1%, p=.004)” |

*Why est_ind_inv_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ind_man_full — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_man_full_main | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 648 | 15.7 | 15.7 | regression_coefficient | percentage points |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 15.7 \| (8.6 to 22.9) \| <0.001 \| 648” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001” |

*Why est_ind_man_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ken_diag_full — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_full_main | main | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 960 | 15.1 | 15.1 | regression_coefficient | percentage points |  | [10.2, 19.9] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 15.1 \| (10.2 to 19.9) \| <0.001 \| 960” | p. 10 ✓ “and Kenya ( b= 15.1%, CI:  10.2% to 19.9%, p<.001)” |

*Why est_ken_diag_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ken_inv_full — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_inv_full_main | main | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 720 | 17.1 | 17.1 | regression_coefficient | percentage points |  | [10.3, 23.9] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 17.1 \| (10.3 to 23.9) \| <0.001 \| 720” | p. 10 ✓ “Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001)” |

*Why est_ken_inv_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ken_man_full — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_man_full_main | main | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 480 | 27.3 | 27.3 | regression_coefficient | percentage points |  | [19.9, 34.7] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 27.3 \| (19.9 to 34.7) \| <0.001 \| 480” | p. 10 ✓ “Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001” |

*Why est_ken_man_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_nl_diag_full — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Diagnostic Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_diag_full_main | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1728 | 1.4 | 1.4 | regression_coefficient | percentage points |  | [-1.6, 4.4] | 1.0 |  |  | participant | p. 20 ✓ “Diagnostic Steps \| 1.4 \| (-1.6 to 4.4) \| 1.00 \| 1728” | p. 10 ✓ “but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” |

*Why est_nl_diag_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_nl_inv_full — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Investigative Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_inv_full_main | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1296 | 11.9 | 11.9 | regression_coefficient | percentage points |  | [7.7, 16.1] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 11.9 \| (7.7 to 16.1) \| <0.001 \| 1296” | p. 10 ✓ “and the Netherlands ( b=11.9%, CI:  7.7% to 16.1%, p<.001).” |

*Why est_nl_inv_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_nl_man_full — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Management Steps Score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_man_full_main | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps | Multivariate linear regression, controls for vignette and vignette-step strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 864 | 12.3 | 12.3 | regression_coefficient | percentage points |  | [7.1, 17.5] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 12.3 \| (7.1 to 17.5) \| <0.001 \| 864” | p. 10 ✓ “the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” |

*Why est_nl_man_full_main is the main estimate:* Primary estimate of the intervention effect for this outcome and sample, reported in Table 2.

### est_ind_diag_std — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_diag_std_main | main | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1620 | 7.7 | 7.7 | regression_coefficient | percentage points |  | [3.8, 11.7] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 7.7 \| (3.8 to 11.7) \| <0.001 \| 1620” |  |

*Why est_ind_diag_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ind_diag_int — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Diagnostic Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_diag_int_main | main | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1620 | 5.8 | 5.8 | regression_coefficient | percentage points |  | [0.0, 11.5] | 0.14 |  |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 5.8 \| (0.0 to 11.5) \| 0.14 \| 1620” |  |

*Why est_ind_diag_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ind_inv_std — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_inv_std_main | main | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1215 | 10.7 | 10.7 | regression_coefficient | percentage points |  | [4.2, 17.1] | 0.005 |  |  | participant | p. 21 ✓ “Intervention: Using LLM \| 10.7 \| (4.2 to 17.1) \| 0.005 \| 1215” |  |

*Why est_ind_inv_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ind_inv_int — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Investigative Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_inv_int_main | main | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1215 | -1.4 | -1.4 | regression_coefficient | percentage points |  | [-7.1, 4.3] | 1.0 |  |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -1.4 \| (-7.1 to 4.3) \| 1.00 \| 1215” |  |

*Why est_ind_inv_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ind_man_std — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_man_std_main | main | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 810 | 15.8 | 15.8 | regression_coefficient | percentage points |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 15.8 \| (8.6 to 22.9) \| <0.001 \| 810” |  |

*Why est_ind_man_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ind_man_int — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Management Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_man_int_main | main | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 810 | -14.1 | -14.1 | regression_coefficient | percentage points |  | [-21.4, -6.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -14.1 \| (-21.4 to -6.8) \| <0.001 \| 810” | p. 10 ✓ “performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001)” |

*Why est_ind_man_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ken_diag_std — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_std_main | main | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1200 | 14.8 | 14.8 | regression_coefficient | percentage points |  | [10.0, 19.5] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 14.8 \| (10.0 to 19.5) \| <0.001 \| 1200” |  |

*Why est_ken_diag_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ken_diag_int — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Diagnostic Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_int_main | main | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 1200 | 13.2 | 13.2 | regression_coefficient | percentage points |  | [6.6, 19.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 13.2 \| (6.6 to 19.8) \| <0.001 \| 1200” | p. 10 ✓ “positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001)” |

*Why est_ken_diag_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ken_inv_std — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_inv_std_main | main | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 900 | 16.8 | 16.8 | regression_coefficient | percentage points |  | [10.1, 23.6] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 16.8 \| (10.1 to 23.6) \| <0.001 \| 900” |  |

*Why est_ken_inv_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ken_inv_int — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Investigative Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_inv_int_main | main | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 900 | 0.5 | 0.5 | regression_coefficient | percentage points |  | [-5.4, 6.3] | 1.0 |  |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 0.5 \| (-5.4 to 6.3) \| 1.00 \| 900” |  |

*Why est_ken_inv_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ken_man_std — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_man_std_main | main | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 600 | 27.1 | 27.1 | regression_coefficient | percentage points |  | [19.8, 34.4] |  | <0.001 |  | participant | p. 22 ✓ “Intervention: Using LLM \| 27.1 \| (19.8 to 34.4) \| <0.001 \| 600” |  |

*Why est_ken_man_std_main is the main estimate:* Primary estimate of the intervention effect on standard vignettes from interaction model, reported in Table 3.

### est_ken_man_int — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Management Steps Score, for Cognitively Demanding Case vs Standard Vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_man_int_main | main | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression, interaction with cognitively demanding case, controls for strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 600 | -12.1 | -12.1 | regression_coefficient | percentage points |  | [-19.6, -4.6] | 0.006 |  |  | participant | p. 22 ✓ “Intervention*Cognitively Demanding Case \| -12.1 \| (-19.6 to -4.6) \| 0.006 \| 600” | p. 10 ✓ “a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” |

*Why est_ken_man_int_main is the main estimate:* Primary estimate of the interaction effect between the intervention and cognitively demanding case, reported in Table 3.

### est_ind_qpa — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Quality Per Answer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_qpa_main | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2588 | -0.008 | -0.008 | regression_coefficient | score points |  | [-0.018, 0.003] | 0.16 |  |  | participant | p. 22 ✓ “Quality Per Answer \| -0.008 \| (-0.018 to 0.003) \| 0.16 \| 2588” |  |

*Why est_ind_qpa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_ind_noa — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Number of Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_noa_main | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2916 | 0.491 | 0.491 | regression_coefficient | count |  | [0.256, 0.725] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.491 \| (0.256 to 0.725) \| <0.001 \| 2916” |  |

*Why est_ind_noa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_ind_loa — In Indonesia Clinical Patient Vignettes, Indonesia Intervention versus Indonesia Control on Less Obvious Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ind_loa_main | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2916 | 0.294 | 0.294 | regression_coefficient | count |  | [0.194, 0.394] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.294 \| (0.194 to 0.394) \| <0.001 \| 2916” |  |

*Why est_ind_loa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_ken_qpa — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Quality Per Answer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_qpa_main | main | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2028 | -0.002 | -0.002 | regression_coefficient | score points |  | [-0.012, 0.009] | 0.77 |  |  | participant | p. 22 ✓ “Quality Per Answer \| -0.002 \| (-0.012 to 0.009) \| 0.77 \| 2028” |  |

*Why est_ken_qpa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_ken_noa — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Number of Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_noa_main | main | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2160 | 0.800 | 0.8 | regression_coefficient | count |  | [0.544, 1.055] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.800 \| (0.544 to 1.055) \| <0.001 \| 2160” |  |

*Why est_ken_noa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_ken_loa — In Kenya Clinical Patient Vignettes, Kenya Intervention versus Kenya Control on Less Obvious Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_loa_main | main | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 2160 | 0.259 | 0.259 | regression_coefficient | count |  | [0.184, 0.334] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.259 \| (0.184 to 0.334) \| <0.001 \| 2160” |  |

*Why est_ken_loa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_nl_qpa — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Quality Per Answer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_qpa_main | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 3720 | -0.006 | -0.006 | regression_coefficient | score points |  | [-0.015, 0.002] | 0.11 |  |  | participant | p. 22 ✓ “Quality Per Answer \| -0.006 \| (-0.015 to 0.002) \| 0.11 \| 3720” |  |

*Why est_nl_qpa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_nl_noa — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Number of Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_noa_main | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 3888 | 0.359 | 0.359 | regression_coefficient | count |  | [0.213, 0.506] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.359 \| (0.213 to 0.506) \| <0.001 \| 3888” |  |

*Why est_nl_noa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### est_nl_loa — In Netherlands Clinical Patient Vignettes, Netherlands Intervention versus Netherlands Control on Less Obvious Answers, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nl_loa_main | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression, controls for vignette strata, gender, clinical experience, prior GenAI use. |  |  |  |  |  |  | 3888 | 0.146 | 0.146 | regression_coefficient | count |  | [0.106, 0.185] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.146 \| (0.106 to 0.185) \| <0.001 \| 3888” |  |

*Why est_nl_loa_main is the main estimate:* Primary estimate for this outcome and sample, reported in Table 4.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Indonesia, Diagnostic Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Diagnostic Steps score
- Table 3, Indonesia, Investigative Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Investigative Steps score
- Table 3, Indonesia, Management Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Management Steps score
- Table 3, Kenya, Diagnostic Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Diagnostic Steps score
- Table 3, Kenya, Investigative Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Investigative Steps score
- Table 3, Kenya, Management Steps, row Cognitively Demanding Case: Main effect of the cognitively demanding case vs the standard vignette on the Management Steps score

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Multicountry lab experiment assessing diagnostic, investigative, and management reasoning." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical Patient Vignettes" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Indonesia Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "physicians in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 40 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Indonesia Intervention" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "physicians in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 41 (p. 19 ✓) |
| arm_description | "Provided integrated access to ChatGPT-4o to assist their clinical reasoning." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Clinical Patient Vignettes" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Kenya Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "physicians in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Kenya Intervention" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "physicians in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "Provided integrated access to ChatGPT-4o to assist their clinical reasoning." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Clinical Patient Vignettes" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Netherlands Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "physicians in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 58 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Netherlands Intervention" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "physicians in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 50 (p. 19 ✓) |
| arm_description | "Provided integrated access to ChatGPT-4o to assist their clinical reasoning." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 60 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 196/199.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Diagnostic Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | T1 | C | Diagnostic Steps Score | Full sample |  | main | ✓ |  |  |  | 7.9 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | C |  | Investigative Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | T1 | C | Investigative Steps Score | Full sample |  | main | ✓ |  |  |  | 10.7 |  | 0.004 | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | C |  | Management Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | T1 | C | Management Steps Score | Full sample |  | main | ✓ |  |  |  | 15.7 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | C |  | Diagnostic Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Diagnostic Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 7.7 |  | <0.001 | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Diagnostic Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Diagnostic Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | 5.8 |  | 0.14 | Table 3, panel Indonesia / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Investigative Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Investigative Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 10.7 |  | 0.005 | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Investigative Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Investigative Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | -1.4 |  | 1.0 | Table 3, panel Indonesia / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Management Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Management Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 15.8 |  | <0.001 | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Management Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Management Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | -14.1 |  | <0.001 | Table 3, panel Indonesia / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality Per Answer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | T1 | C | Quality Per Answer | Full sample |  | main | ✓ |  |  |  | -0.008 |  | 0.16 | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | C |  | Number of Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | T1 | C | Number of Answers | Full sample |  | main | ✓ |  |  |  | 0.491 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | C |  | Less Obvious Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T1 | T1 | C | Less Obvious Answers | Full sample |  | main | ✓ |  |  |  | 0.294 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T2 |  | Diagnostic Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T3 | T2 | Diagnostic Steps Score | Full sample |  | main | ✓ |  |  |  | 15.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T2 |  | Investigative Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T3 | T2 | Investigative Steps Score | Full sample |  | main | ✓ |  |  |  | 17.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T2 |  | Management Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T3 | T2 | Management Steps Score | Full sample |  | main | ✓ |  |  |  | 27.3 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T2 |  | Diagnostic Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Diagnostic Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 14.8 |  | <0.001 | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Diagnostic Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Diagnostic Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | 13.2 |  | <0.001 | Table 3, panel Kenya / Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Investigative Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Investigative Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 16.8 |  | <0.001 | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Investigative Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Investigative Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | 0.5 |  | 1.0 | Table 3, panel Kenya / Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Management Steps Score | Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Management Steps Score | Standard Vignettes |  | main | ✓ |  |  |  | 27.1 |  | <0.001 | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Management Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Management Steps Score | Cognitively Demanding Case vs Standard Vignettes |  | main | ✓ |  |  |  | -12.1 |  | 0.006 | Table 3, panel Kenya / Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Quality Per Answer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T3 | T2 | Quality Per Answer | Full sample |  | main | ✓ |  |  |  | -0.002 |  | 0.77 | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T2 |  | Number of Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T3 | T2 | Number of Answers | Full sample |  | main | ✓ |  |  |  | 0.800 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T2 |  | Less Obvious Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T3 | T2 | Less Obvious Answers | Full sample |  | main | ✓ |  |  |  | 0.259 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T4 |  | Diagnostic Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T5 | T4 | Diagnostic Steps Score | Full sample |  | main | ✓ |  |  |  | 1.4 |  | 1.0 | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T4 |  | Investigative Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T5 | T4 | Investigative Steps Score | Full sample |  | main | ✓ |  |  |  | 11.9 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T4 |  | Management Steps Score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T5 | T4 | Management Steps Score | Full sample |  | main | ✓ |  |  |  | 12.3 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T4 |  | Quality Per Answer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T5 | T4 | Quality Per Answer | Full sample |  | main | ✓ |  |  |  | -0.006 |  | 0.11 | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T4 |  | Number of Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T5 | T4 | Number of Answers | Full sample |  | main | ✓ |  |  |  | 0.359 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T4 |  | Less Obvious Answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T5 | T4 | Less Obvious Answers | Full sample |  | main | ✓ |  |  |  | 0.146 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |

### Checks: 21 failing, 30 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 5): "evaluate the quality of clinical reasoning... giving a first differential diagnosis based on limited information; asking"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 5): "evaluate the quality of clinical reasoning... giving a first differential diagnosis based on limited information; asking"
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 5): "evaluate the quality of clinical reasoning... giving a first differential diagnosis based on limited information; asking"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 40 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 41 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 58 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 50 does not appear in its quote
- **fail** `estimates[est_ind_inv_std_main]` source_cell_mismatch: effect 10.7 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ind_inv_int_main]` source_cell_mismatch: effect -1.4 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ind_man_std_main]` source_cell_mismatch: effect 15.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ind_man_int_main]` source_cell_mismatch: effect -14.1 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_inv_std_main]` source_cell_mismatch: effect 16.8 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_inv_int_main]` source_cell_mismatch: effect 0.5 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_man_std_main]` source_cell_mismatch: effect 27.1 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_man_int_main]` source_cell_mismatch: effect -12.1 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ind_diag_std_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_ind_diag_std_main, est_ind_inv_std_main, est_ind_man_std_main
- **fail** `estimates[est_ind_diag_int_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_ind_diag_int_main, est_ind_inv_int_main, est_ind_man_int_main
- **fail** `estimates[est_ken_diag_std_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_ken_diag_std_main, est_ken_inv_std_main, est_ken_man_std_main
- **fail** `estimates[est_ken_diag_int_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_ken_diag_int_main, est_ken_inv_int_main, est_ken_man_int_main
- **warn** `estimates[est_ind_inv_std_main]` number_not_in_source_row: ci_low = 4.2 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ind_inv_std_main]` number_not_in_source_row: ci_high = 17.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ind_inv_std_main]` number_not_in_source_row: p_value = 0.005 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ind_inv_int_main]` number_not_in_source_row: ci_low = -7.1 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ind_inv_int_main]` number_not_in_source_row: ci_high = 4.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ind_inv_int_main]` number_not_in_source_row: p_value = 1.0 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ind_man_std_main]` number_not_in_source_row: ci_low = 8.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ind_man_std_main]` number_not_in_source_row: ci_high = 22.9 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ind_man_int_main]` number_not_in_source_row: ci_low = -21.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ind_man_int_main]` number_not_in_source_row: ci_high = -6.8 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_inv_std_main]` number_not_in_source_row: ci_low = 10.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ken_inv_std_main]` number_not_in_source_row: ci_high = 23.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ken_inv_int_main]` number_not_in_source_row: ci_low = -5.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_inv_int_main]` number_not_in_source_row: ci_high = 6.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_inv_int_main]` number_not_in_source_row: p_value = 1.0 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_man_std_main]` number_not_in_source_row: ci_low = 19.8 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ken_man_std_main]` number_not_in_source_row: ci_high = 34.4 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_ken_man_int_main]` number_not_in_source_row: ci_low = -19.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_man_int_main]` number_not_in_source_row: ci_high = -4.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_ken_man_int_main]` number_not_in_source_row: p_value = 0.006 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 2 Indonesia is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 2 Kenya is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[2].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 2 Netherlands is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].rows[7]` exhibit_row_unreferenced: row “Intervention*Cognitively Demanding Case” of Table 3 Indonesia carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 3 Indonesia is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[1].rows[7]` exhibit_row_unreferenced: row “Intervention*Cognitively Demanding Case” of Table 3 Kenya carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 3 Kenya is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 4 Indonesia is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[1].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 4 Kenya is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[2].header[3]` exhibit_column_unreferenced: column “PBonferroni” of Table 4 Netherlands is never cited although the panel is in use
