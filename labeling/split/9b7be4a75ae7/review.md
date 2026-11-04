# Split extraction, a trial — How Large Language Models Can Affect Clinical Reasoning: A Randomized Clinical Trial (9b7be4a75ae7)

Four passes run 2026-11-04 01:01 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 91,164 input and 70,716 output tokens, about $1.03. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical Patient Vignettes - Indonesia | Physicians in Indonesia evaluated clinical patient vignettes, mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps. | 81 practicing and resident physicians in Indonesia | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T2 | Clinical Patient Vignettes - Kenya | Physicians in Kenya evaluated clinical patient vignettes, mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps. | 60 practicing and resident physicians in Kenya | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T3 | Clinical Patient Vignettes - Netherlands | Physicians in the Netherlands evaluated clinical patient vignettes, mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps. | 108 practicing and resident physicians in the Netherlands | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Indonesia | conduct the clinical reasoning process without support | Physicians in Indonesia | 40 | p. 19 ✓ “Indonesia Control ... Physicians 40” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T1 | T1 |  |  | Intervention Indonesia | use ChatGPT-4o to assist their clinical reasoning | Physicians in Indonesia | 41 | p. 19 ✓ “Indonesia Intervention ... Physicians 41” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T2 | T2 | yes | no_ai_concurrent | Control Kenya | conduct the clinical reasoning process without support | Physicians in Kenya | 30 | p. 19 ✓ “Kenya Control ... Physicians 30” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T3 | T2 |  |  | Intervention Kenya | use ChatGPT-4o to assist their clinical reasoning | Physicians in Kenya | 30 | p. 19 ✓ “Intervention Physicians 81 40” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T4 | T3 | yes | no_ai_concurrent | Control Netherlands | conduct the clinical reasoning process without support | Physicians in the Netherlands | 58 | p. 19 ✓ “Netherlands Control ... Physicians 58” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T5 | T3 |  |  | Intervention Netherlands | use ChatGPT-4o to assist their clinical reasoning | Physicians in the Netherlands | 50 | p. 19 ✓ “Netherlands Intervention ... Physicians 50” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_diag | Quality of diagnostic reasoning | % | up | performance | rating | productivity_quality | worker | Assessed by expert reviewers blinded to treatment assignment comparing open-ended responses to a rubric | p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” |
| out_invest | Quality of information gathering | % | up | performance | rating | productivity_quality | worker | Assessed by expert reviewers blinded to treatment assignment comparing open-ended responses to a rubric | p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” |
| out_mgmt | Quality of management reasoning | % | up | performance | rating | productivity_quality | worker | Assessed by expert reviewers blinded to treatment assignment comparing open-ended responses to a rubric | p. 8 ✓ “management steps (vignette steps 8 and 9) measure the quality of management reasoning.” |
| out_q_ans | Quality Per Answer | average rubric weight | up | performance | rating | productivity_quality | worker | Measured as the average rubric weight of present answers per vignette step | p. 8 ✓ “First, we measure the Quality Per Answer as the average rubric weight of present answers.” |
| out_n_ans | Number of Answers | count | up | performance | other | productivity_quality | worker | Measured as the sum of present answers per vignette step | p. 8 ✓ “Second, we measure the Number of Answers as the sum of present answers.” |
| out_less_obv | Less Obvious Answers | count | up | performance | other | productivity_quality | worker | Measured as the sum of answers assessed as present for a small proportion (<25%) of the control group only | p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_idn_diag | T1 | T1 vs C | out_diag | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_idn_invest | T1 | T1 vs C | out_invest | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_idn_mgmt | T1 | T1 vs C | out_mgmt | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_ken_diag | T2 | T3 vs T2 | out_diag | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_ken_invest | T2 | T3 vs T2 | out_invest | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_ken_mgmt | T2 | T3 vs T2 | out_mgmt | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_nld_diag | T3 | T5 vs T4 | out_diag | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of diagnostic reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_nld_invest | T3 | T5 vs T4 | out_invest | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of information gathering, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_nld_mgmt | T3 | T5 vs T4 | out_mgmt | full sample |  | ai_vs_no_ai | itt | Table 2 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of management reasoning, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |
| e_idn_diag_std | T1 | T1 vs C | out_diag | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_idn_invest_std | T1 | T1 vs C | out_invest | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_idn_mgmt_std | T1 | T1 vs C | out_mgmt | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_idn_diag_int | T1 | T1 vs C | out_diag | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_idn_invest_int | T1 | T1 vs C | out_invest | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_idn_mgmt_int | T1 | T1 vs C | out_mgmt | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps... when compared to their performance on the standard vignettes.” |
| e_ken_diag_std | T2 | T3 vs T2 | out_diag | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_ken_invest_std | T2 | T3 vs T2 | out_invest | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_ken_mgmt_std | T2 | T3 vs T2 | out_mgmt | Standard cases |  | ai_vs_no_ai | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_ken_diag_int | T2 | T3 vs T2 | out_diag | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_ken_invest_int | T2 | T3 vs T2 | out_invest | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_ken_mgmt_int | T2 | T3 vs T2 | out_mgmt | Cognitively Demanding Case vs Standard cases |  | interaction | itt | Table 3 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for Cognitively Demanding Case vs Standard cases. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes... no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| e_idn_qans | T1 | T1 vs C | out_q_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_idn_nans | T1 | T1 vs C | out_n_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_idn_lessobv | T1 | T1 vs C | out_less_obv | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_ken_qans | T2 | T3 vs T2 | out_q_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_ken_nans | T2 | T3 vs T2 | out_n_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_ken_lessobv | T2 | T3 vs T2 | out_less_obv | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_nld_qans | T3 | T5 vs T4 | out_q_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_nld_nans | T3 | T5 vs T4 | out_n_ans | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |
| e_nld_lessobv | T3 | T5 vs T4 | out_less_obv | full sample |  | ai_vs_no_ai | itt | Table 4 | In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes.” |

## b. The exhibits as printed

### Table 1 (p. 19) — Comparison of Baseline Characteristics between Control and Intervention groups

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

| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Indonesia |  |  |  |  |
| Diagnostic Steps | 7.9 | (4.0 to 11.8) | <0.001 | 1296 |
| Investigative Steps | 10.7 | (4.2 to 17.1) | 0.004 | 972 |
| Management Steps | 15.7 | (8.6 to 22.9) | <0.001 | 648 |
| Kenya |  |  |  |  |
| Diagnostic Steps | 15.1 | (10.2 to 19.9) | <0.001 | 960 |
| Investigative Steps | 17.1 | (10.3 to 23.9) | <0.001 | 720 |
| Management Steps | 27.3 | (19.9 to 34.7) | <0.001 | 480 |
| Netherlands |  |  |  |  |
| Diagnostic Steps | 1.4 | (-1.6 to 4.4) | 1.00 | 1728 |
| Investigative Steps | 11.9 | (7.7 to 16.1) | <0.001 | 1296 |
| Management Steps | 12.3 | (7.1 to 17.5) | <0.001 | 864 |

### Table 3 (p. 21) — Table 3

Cells found on the page: 60/60 (table_cells).

| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Indonesia |  |  |  |  |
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
| Kenya |  |  |  |  |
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

| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Indonesia |  |  |  |  |
| Quality Per Answer | -0.008 | (-0.018 to 0.003) | 0.16 | 2588 |
| Number of Answers | 0.491 | (0.256 to 0.725) | <0.001 | 2916 |
| Less Obvious Answers | 0.294 | (0.194 to 0.394) | <0.001 | 2916 |
| Kenya |  |  |  |  |
| Quality Per Answer | -0.002 | (-0.012 to 0.009) | 0.77 | 2028 |
| Number of Answers | 0.800 | (0.544 to 1.055) | <0.001 | 2160 |
| Less Obvious Answers | 0.259 | (0.184 to 0.334) | <0.001 | 2160 |
| Netherlands |  |  |  |  |
| Quality Per Answer | -0.006 | (-0.015 to 0.002) | 0.11 | 3720 |
| Number of Answers | 0.359 | (0.213 to 0.506) | <0.001 | 3888 |
| Less Obvious Answers | 0.146 | (0.106 to 0.185) | <0.001 | 3888 |

### Numbers stated in the text

- p. 1 ✓ “In a randomized clinical trial including 249 physicians in Indonesia, Kenya, and the Netherlands, access to an LLM significantly enhanced clinical reasoning performance in information gathering and management reasoning across all countries, and diagnostic reasoning in Kenya and Indonesia.” — Total sample size
- p. 4 ✓ “This was supplemented by physicians not specialising in internal or family medicine in Kenya (33) and attending physicians specialising in family medicine in the Netherlands (16).” — Sub-sample sizes
- p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” — Sample size by country
- p. 6 ✓ “More important items were given a higher weight, i.e., 1, compared to 0.5 and 0.33 for less important items.” — Rubric weighting
- p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” — Threshold for less obvious answers
- p. 8 ✓ “The power analysis demonstrated that there was greater than 80% power to detect a score difference of 4.1%, assuming a two-sided significance level (α) of 0.05 and 5 completed vignettes.” — Power analysis estimates
- p. 8 ✓ “The power analysis was clustered at the participant level, incorporating an intraclass correlation coefficient (ICC) of 0.9 and a standard deviation of 5.4%.” — ICC and standard deviation used in power analysis
- p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI: 4.2% to 17.1%, p=.004), Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001), and the Netherlands ( b=11.9%, CI: 7.7% to 16.1%, p<.001).” — Treatment effects on investigative steps
- p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001; Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001; the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” — Treatment effects on management steps
- p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya, with the strongest difference occurring in diagnostic steps in Indonesia ( b=-25.0%, CI: -29.2% to -20.8%, p<.001) and Kenya ( b=- 32.4%, CI: -37.8% to -27.1%, p<.001).” — Quality score differences for demanding vignette
- p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001) when compared to their performance on the standard vignettes.” — Interaction effects for demanding vignette in Indonesia
- p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001), no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” — Interaction effects for demanding vignette in Kenya
- p. 11 ✓ “The Cohen κ value for rubric items assessed as present between the two initial reviewers was 0.72 (Indonesia: 0.68; Kenya: 0.68; Netherlands: 0.79) indicating substantial agreement between reviewers 20 .” — Inter-rater reliability (Cohen's Kappa)
- p. 11 ✓ “One-way random-effects intraclass correlation coefficient (ICC) for our primary outcome was 0.905 (95% CI: .902 to .909; p<.001), indicating excellent agreement in composite scores between graders 21 .” — Inter-rater reliability (ICC)

## c. The estimates mapped to the estimands

### e_idn_diag — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_diag_t2 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 1296 | 7.9 | 7.9 | regression_coefficient | percent |  | [4.0, 11.8] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 7.9 \| (4.0 to 11.8) \| <0.001 \| 1296” | p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001)” |

*Why est_idn_diag_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_invest — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_invest_t2 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 972 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] | 0.004 | 0.004 |  | participant | p. 20 ✓ “Investigative Steps \| 10.7 \| (4.2 to 17.1) \| 0.004 \| 972” | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI: 4.2% to 17.1%, p=.004)” |

*Why est_idn_invest_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_mgmt — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_mgmt_t2 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 648 | 15.7 | 15.7 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 15.7 \| (8.6 to 22.9) \| <0.001 \| 648” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001” |

*Why est_idn_mgmt_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_diag — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_t2 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 960 | 15.1 | 15.1 | regression_coefficient | percent |  | [10.2, 19.9] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 15.1 \| (10.2 to 19.9) \| <0.001 \| 960” | p. 10 ✓ “and Kenya ( b= 15.1%, CI: 10.2% to 19.9%, p<.001)” |

*Why est_ken_diag_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_invest — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_invest_t2 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 720 | 17.1 | 17.1 | regression_coefficient | percent |  | [10.3, 23.9] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 17.1 \| (10.3 to 23.9) \| <0.001 \| 720” | p. 10 ✓ “Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001)” |

*Why est_ken_invest_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_mgmt — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_mgmt_t2 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 480 | 27.3 | 27.3 | regression_coefficient | percent |  | [19.9, 34.7] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 27.3 \| (19.9 to 34.7) \| <0.001 \| 480” | p. 10 ✓ “Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001” |

*Why est_ken_mgmt_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_diag — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of diagnostic reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_diag_t2 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 1728 | 1.4 | 1.4 | regression_coefficient | percent |  | [-1.6, 4.4] | 1.0 | 1.00 |  | participant | p. 20 ✓ “Diagnostic Steps \| 1.4 \| (-1.6 to 4.4) \| 1.00 \| 1728” | p. 10 ✓ “but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” |

*Why est_nld_diag_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_invest — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of information gathering, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_invest_t2 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 1296 | 11.9 | 11.9 | regression_coefficient | percent |  | [7.7, 16.1] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 11.9 \| (7.7 to 16.1) \| <0.001 \| 1296” | p. 10 ✓ “and the Netherlands ( b=11.9%, CI: 7.7% to 16.1%, p<.001).” |

*Why est_nld_invest_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_mgmt — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality of management reasoning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_mgmt_t2 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 864 | 12.3 | 12.3 | regression_coefficient | percent |  | [7.1, 17.5] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 12.3 \| (7.1 to 17.5) \| <0.001 \| 864” | p. 10 ✓ “the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001” |

*Why est_nld_mgmt_t2 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_diag_std — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_diag_std_t3 | main | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 1620 | 7.7 | 7.7 | regression_coefficient | percent |  | [3.8, 11.7] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 7.7 \| (3.8 to 11.7) \| <0.001 \| 1620” |  |

*Why est_idn_diag_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_invest_std — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_invest_std_t3 | main | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 1215 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] | 0.005 | 0.005 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 10.7 \| (4.2 to 17.1) \| 0.005 \| 1215” |  |

*Why est_idn_invest_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_mgmt_std — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_mgmt_std_t3 | main | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 810 | 15.8 | 15.8 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 15.8 \| (8.6 to 22.9) \| <0.001 \| 810” |  |

*Why est_idn_mgmt_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_diag_int — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of diagnostic reasoning, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_diag_int_t3 | main | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 1620 | 5.8 | 5.8 | interaction | percent |  | [0.0, 11.5] | 0.14 | 0.14 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 5.8 \| (0.0 to 11.5) \| 0.14 \| 1620” |  |

*Why est_idn_diag_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_invest_int — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of information gathering, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_invest_int_t3 | main | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 1215 | -1.4 | -1.4 | interaction | percent |  | [-7.1, 4.3] | 1.0 | 1.00 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -1.4 \| (-7.1 to 4.3) \| 1.00 \| 1215” |  |

*Why est_idn_invest_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_mgmt_int — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality of management reasoning, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_mgmt_int_t3 | main | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 40 |  |  | 41 |  |  | 810 | -14.1 | -14.1 | interaction | percent |  | [-21.4, -6.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -14.1 \| (-21.4 to -6.8) \| <0.001 \| 810” | p. 10 ✓ “performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001)” |

*Why est_idn_mgmt_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_diag_std — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_std_t3 | main | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 1200 | 14.8 | 14.8 | regression_coefficient | percent |  | [10.0, 19.5] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 14.8 \| (10.0 to 19.5) \| <0.001 \| 1200” |  |

*Why est_ken_diag_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_invest_std — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_invest_std_t3 | main | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 900 | 16.8 | 16.8 | regression_coefficient | percent |  | [10.1, 23.6] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 16.8 \| (10.1 to 23.6) \| <0.001 \| 900” |  |

*Why est_ken_invest_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_mgmt_std — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_mgmt_std_t3 | main | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 600 | 27.1 | 27.1 | regression_coefficient | percent |  | [19.8, 34.4] |  | <0.001 |  | participant | p. 22 ✓ “Intervention: Using LLM \| 27.1 \| (19.8 to 34.4) \| <0.001 \| 600” |  |

*Why est_ken_mgmt_std_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_diag_int — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of diagnostic reasoning, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_diag_int_t3 | main | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 1200 | 13.2 | 13.2 | interaction | percent |  | [6.6, 19.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 13.2 \| (6.6 to 19.8) \| <0.001 \| 1200” | p. 10 ✓ “positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001)” |

*Why est_ken_diag_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_invest_int — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of information gathering, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_invest_int_t3 | main | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 900 | 0.5 | 0.5 | interaction | percent |  | [-5.4, 6.3] | 1.0 | 1.00 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 0.5 \| (-5.4 to 6.3) \| 1.00 \| 900” |  |

*Why est_ken_invest_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_mgmt_int — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality of management reasoning, for Cognitively Demanding Case vs Standard cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_mgmt_int_t3 | main | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI, estimating effects on standard cases and interaction with demanding case | 30 |  |  | 30 |  |  | 600 | -12.1 | -12.1 | interaction | percent |  | [-19.6, -4.6] | 0.006 | 0.006 |  | participant | p. 22 ✓ “Intervention*Cognitively Demanding Case \| -12.1 \| (-19.6 to -4.6) \| 0.006 \| 600” | p. 10 ✓ “a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006)” |

*Why est_ken_mgmt_int_t3 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_qans — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_qans_t4 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 2588 | -0.008 | -0.008 | regression_coefficient | score |  | [-0.018, 0.003] | 0.16 | 0.16 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.008 \| (-0.018 to 0.003) \| 0.16 \| 2588” |  |

*Why est_idn_qans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_nans — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_nans_t4 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 2916 | 0.491 | 0.491 | regression_coefficient | count |  | [0.256, 0.725] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.491 \| (0.256 to 0.725) \| <0.001 \| 2916” |  |

*Why est_idn_nans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_idn_lessobv — In Clinical Patient Vignettes - Indonesia, Intervention Indonesia versus Control Indonesia on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idn_lessobv_t4 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 40 |  |  | 41 |  |  | 2916 | 0.294 | 0.294 | regression_coefficient | count |  | [0.194, 0.394] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.294 \| (0.194 to 0.394) \| <0.001 \| 2916” |  |

*Why est_idn_lessobv_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_qans — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_qans_t4 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 2028 | -0.002 | -0.002 | regression_coefficient | score |  | [-0.012, 0.009] | 0.77 | 0.77 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.002 \| (-0.012 to 0.009) \| 0.77 \| 2028” |  |

*Why est_ken_qans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_nans — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_nans_t4 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 2160 | 0.800 | 0.8 | regression_coefficient | count |  | [0.544, 1.055] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.800 \| (0.544 to 1.055) \| <0.001 \| 2160” |  |

*Why est_ken_nans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_ken_lessobv — In Clinical Patient Vignettes - Kenya, Intervention Kenya versus Control Kenya on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ken_lessobv_t4 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 30 |  |  | 30 |  |  | 2160 | 0.259 | 0.259 | regression_coefficient | count |  | [0.184, 0.334] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.259 \| (0.184 to 0.334) \| <0.001 \| 2160” |  |

*Why est_ken_lessobv_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_qans — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_qans_t4 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 3720 | -0.006 | -0.006 | regression_coefficient | score |  | [-0.015, 0.002] | 0.11 | 0.11 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.006 \| (-0.015 to 0.002) \| 0.11 \| 3720” |  |

*Why est_nld_qans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_nans — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_nans_t4 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 3888 | 0.359 | 0.359 | regression_coefficient | count |  | [0.213, 0.506] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.359 \| (0.213 to 0.506) \| <0.001 \| 3888” |  |

*Why est_nld_nans_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### e_nld_lessobv — In Clinical Patient Vignettes - Netherlands, Intervention Netherlands versus Control Netherlands on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nld_lessobv_t4 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression model conditioning on vignette and vignette-step strata, with covariates for participant gender, clinical experience, and prior exposure to generative AI | 58 |  |  | 50 |  |  | 3888 | 0.146 | 0.146 | regression_coefficient | count |  | [0.106, 0.185] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.146 \| (0.106 to 0.185) \| <0.001 \| 3888” |  |

*Why est_nld_lessobv_t4 is the main estimate:* Sole estimate of this estimand, reported in the main tables.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Panel Indonesia, row Cognitively Demanding Case, under Diagnostic Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention
- Table 3, Panel Indonesia, row Cognitively Demanding Case, under Investigative Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention
- Table 3, Panel Indonesia, row Cognitively Demanding Case, under Management Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention
- Table 3, Panel Kenya, row Cognitively Demanding Case, under Diagnostic Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention
- Table 3, Panel Kenya, row Cognitively Demanding Case, under Investigative Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention
- Table 3, Panel Kenya, row Cognitively Demanding Case, under Management Steps: The baseline main effect of the cognitively demanding case compared to standard cases, not an effect of the LLM intervention

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 9 ✓) |
| research_design | "lab_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper reports identical RCTs conducted in three different countries (Indonesia, Kenya, and the Netherlands)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical Patient Vignettes - Indonesia" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Indonesia task assessing physician performance against a structured rubric." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Indonesia" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 40 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Intervention Indonesia" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 41 (p. 19 ✓) |
| arm_description | "use ChatGPT-4o to assist their clinical reasoning" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Clinical Patient Vignettes - Kenya" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Control Kenya" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Intervention Kenya" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "use ChatGPT-4o to assist their clinical reasoning" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Clinical Patient Vignettes - Netherlands" |
| task_label | "problem_solving_reasoning" (p. 5 ✗) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Control Netherlands" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 58 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Intervention Netherlands" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 50 (p. 19 ✓) |
| arm_description | "use ChatGPT-4o to assist their clinical reasoning" (p. 6 ✓) |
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
| T1 | C |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | T1 | C | Quality of diagnostic reasoning | full sample |  | main | ✓ | 41 |  |  | 7.9 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | C |  | Quality of information gathering | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | T1 | C | Quality of information gathering | full sample |  | main | ✓ | 41 |  |  | 10.7 |  | 0.004 | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | C |  | Quality of management reasoning | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | T1 | C | Quality of management reasoning | full sample |  | main | ✓ | 41 |  |  | 15.7 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | C |  | Quality of diagnostic reasoning | Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of diagnostic reasoning | Standard cases |  | main | ✓ | 41 |  |  | 7.7 |  | <0.001 | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of information gathering | Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of information gathering | Standard cases |  | main | ✓ | 41 |  |  | 10.7 |  | 0.005 | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of management reasoning | Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of management reasoning | Standard cases |  | main | ✓ | 41 |  |  | 15.8 |  | <0.001 | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of diagnostic reasoning | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of diagnostic reasoning | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 41 |  |  | 5.8 |  | 0.14 | Table 3, panel Indonesia - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality of information gathering | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of information gathering | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 41 |  |  | -1.4 |  | 1.0 | Table 3, panel Indonesia - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality of management reasoning | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 40 |  |  |  |  |  | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of management reasoning | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 41 |  |  | -14.1 |  | <0.001 | Table 3, panel Indonesia - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality Per Answer | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | T1 | C | Quality Per Answer | full sample |  | main | ✓ | 41 |  |  | -0.008 |  | 0.16 | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | C |  | Number of Answers | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | T1 | C | Number of Answers | full sample |  | main | ✓ | 41 |  |  | 0.491 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | C |  | Less Obvious Answers | full sample |  | reference | ✓ | 40 |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T1 | T1 | C | Less Obvious Answers | full sample |  | main | ✓ | 41 |  |  | 0.294 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T2 |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T3 | T2 | Quality of diagnostic reasoning | full sample |  | main | ✓ | 30 |  |  | 15.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T2 |  | Quality of information gathering | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T3 | T2 | Quality of information gathering | full sample |  | main | ✓ | 30 |  |  | 17.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T2 |  | Quality of management reasoning | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T3 | T2 | Quality of management reasoning | full sample |  | main | ✓ | 30 |  |  | 27.3 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T2 |  | Quality of diagnostic reasoning | Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Quality of diagnostic reasoning | Standard cases |  | main | ✓ | 30 |  |  | 14.8 |  | <0.001 | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Quality of information gathering | Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Quality of information gathering | Standard cases |  | main | ✓ | 30 |  |  | 16.8 |  | <0.001 | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Quality of management reasoning | Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T3 | T2 | Quality of management reasoning | Standard cases |  | main | ✓ | 30 |  |  | 27.1 |  | <0.001 | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 |  | Quality of diagnostic reasoning | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Quality of diagnostic reasoning | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 30 |  |  | 13.2 |  | <0.001 | Table 3, panel Kenya - Diagnostic Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Quality of information gathering | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Quality of information gathering | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 30 |  |  | 0.5 |  | 1.0 | Table 3, panel Kenya - Investigative Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Quality of management reasoning | Cognitively Demanding Case vs Standard cases |  | reference | ✓ | 30 |  |  |  |  |  | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T3 | T2 | Quality of management reasoning | Cognitively Demanding Case vs Standard cases |  | main | ✓ | 30 |  |  | -12.1 |  | 0.006 | Table 3, panel Kenya - Management Steps, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 |  | Quality Per Answer | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T3 | T2 | Quality Per Answer | full sample |  | main | ✓ | 30 |  |  | -0.002 |  | 0.77 | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T2 |  | Number of Answers | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T3 | T2 | Number of Answers | full sample |  | main | ✓ | 30 |  |  | 0.800 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T2 |  | Less Obvious Answers | full sample |  | reference | ✓ | 30 |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T3 | T2 | Less Obvious Answers | full sample |  | main | ✓ | 30 |  |  | 0.259 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T4 |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T5 | T4 | Quality of diagnostic reasoning | full sample |  | main | ✓ | 50 |  |  | 1.4 |  | 1.0 | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T4 |  | Quality of information gathering | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T5 | T4 | Quality of information gathering | full sample |  | main | ✓ | 50 |  |  | 11.9 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T4 |  | Quality of management reasoning | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T5 | T4 | Quality of management reasoning | full sample |  | main | ✓ | 50 |  |  | 12.3 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T4 |  | Quality Per Answer | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T5 | T4 | Quality Per Answer | full sample |  | main | ✓ | 50 |  |  | -0.006 |  | 0.11 | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T4 |  | Number of Answers | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T5 | T4 | Number of Answers | full sample |  | main | ✓ | 50 |  |  | 0.359 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T4 |  | Less Obvious Answers | full sample |  | reference | ✓ | 58 |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T5 | T4 | Less Obvious Answers | full sample |  | main | ✓ | 50 |  |  | 0.146 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |

### Checks: 34 failing, 133 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 5): "mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps."
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 5): "mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps."
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 5): "mimicking sequential and conditional clinical reasoning, across diagnostic, investigative, and management steps."
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `estimates[est_ken_diag_t2]` source_cell_mismatch: effect 15.1 is not printed in the cited cell “7.9” (Table 2, row “Diagnostic Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_invest_t2]` source_cell_mismatch: effect 17.1 is not printed in the cited cell “10.7” (Table 2, row “Investigative Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_mgmt_t2]` source_cell_mismatch: effect 27.3 is not printed in the cited cell “15.7” (Table 2, row “Management Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_diag_t2]` source_cell_mismatch: effect 1.4 is not printed in the cited cell “7.9” (Table 2, row “Diagnostic Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_invest_t2]` source_cell_mismatch: effect 11.9 is not printed in the cited cell “10.7” (Table 2, row “Investigative Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_mgmt_t2]` source_cell_mismatch: effect 12.3 is not printed in the cited cell “15.7” (Table 2, row “Management Steps”, column “Intervention: Using LLM”)
- **fail** `estimates[est_idn_invest_std_t3]` source_cell_mismatch: effect 10.7 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_idn_mgmt_std_t3]` source_cell_mismatch: effect 15.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_idn_invest_int_t3]` source_cell_mismatch: effect -1.4 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_idn_mgmt_int_t3]` source_cell_mismatch: effect -14.1 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_diag_std_t3]` source_cell_mismatch: effect 14.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_invest_std_t3]` source_cell_mismatch: effect 16.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_mgmt_std_t3]` source_cell_mismatch: effect 27.1 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_diag_int_t3]` source_cell_mismatch: effect 13.2 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_invest_int_t3]` source_cell_mismatch: effect 0.5 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_mgmt_int_t3]` source_cell_mismatch: effect -12.1 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_qans_t4]` source_cell_mismatch: effect -0.002 is not printed in the cited cell “-0.008” (Table 4, row “Quality Per Answer”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_nans_t4]` source_cell_mismatch: effect 0.8 is not printed in the cited cell “0.491” (Table 4, row “Number of Answers”, column “Intervention: Using LLM”)
- **fail** `estimates[est_ken_lessobv_t4]` source_cell_mismatch: effect 0.259 is not printed in the cited cell “0.294” (Table 4, row “Less Obvious Answers”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_qans_t4]` source_cell_mismatch: effect -0.006 is not printed in the cited cell “-0.008” (Table 4, row “Quality Per Answer”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_nans_t4]` source_cell_mismatch: effect 0.359 is not printed in the cited cell “0.491” (Table 4, row “Number of Answers”, column “Intervention: Using LLM”)
- **fail** `estimates[est_nld_lessobv_t4]` source_cell_mismatch: effect 0.146 is not printed in the cited cell “0.294” (Table 4, row “Less Obvious Answers”, column “Intervention: Using LLM”)
- **fail** `estimates[est_idn_diag_t2]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 1, column 1): est_idn_diag_t2, est_ken_diag_t2, est_nld_diag_t2
- **fail** `estimates[est_idn_invest_t2]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 1): est_idn_invest_t2, est_ken_invest_t2, est_nld_invest_t2
- **fail** `estimates[est_idn_mgmt_t2]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 3, column 1): est_idn_mgmt_t2, est_ken_mgmt_t2, est_nld_mgmt_t2
- **fail** `estimates[est_idn_diag_std_t3]` duplicate_source_cell: 6 estimates cite the same cell (Table 3, row 2, column 1): est_idn_diag_std_t3, est_idn_invest_std_t3, est_idn_mgmt_std_t3, est_ken_diag_std_t3, est_ken_invest_std_t3, est_ken_mgmt_std_t3
- **fail** `estimates[est_idn_diag_int_t3]` duplicate_source_cell: 6 estimates cite the same cell (Table 3, row 4, column 1): est_idn_diag_int_t3, est_idn_invest_int_t3, est_idn_mgmt_int_t3, est_ken_diag_int_t3, est_ken_invest_int_t3, est_ken_mgmt_int_t3
- **fail** `estimates[est_idn_qans_t4]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 1, column 1): est_idn_qans_t4, est_ken_qans_t4, est_nld_qans_t4
- **fail** `estimates[est_idn_nans_t4]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 2, column 1): est_idn_nans_t4, est_ken_nans_t4, est_nld_nans_t4
- **fail** `estimates[est_idn_lessobv_t4]` duplicate_source_cell: 3 estimates cite the same cell (Table 4, row 3, column 1): est_idn_lessobv_t4, est_ken_lessobv_t4, est_nld_lessobv_t4
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[2].results[0].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[2].results[10].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 6 of 6
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 0 stable, 30 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/13, tasks 9/12, arms 48/48

Disagreements:

- `tasks[0].task_label`: the runs give 'problem_solving_reasoning' and 'advising_recommending'
- `tasks[0].results[1]`: estimate est_idn_diag_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[3]`: estimate est_idn_invest_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[5]`: estimate est_idn_mgmt_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[7]`: estimate est_idn_diag_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[9]`: estimate est_idn_invest_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[11]`: estimate est_idn_mgmt_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[13]`: estimate est_idn_diag_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[15]`: estimate est_idn_invest_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[17]`: estimate est_idn_mgmt_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[19]`: estimate est_idn_qans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[21]`: estimate est_idn_nans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[23]`: estimate est_idn_lessobv_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[1].task_label`: the runs give 'problem_solving_reasoning' and 'advising_recommending'
- `tasks[1].results[1]`: estimate est_ken_diag_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[3]`: estimate est_ken_invest_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[5]`: estimate est_ken_mgmt_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[7]`: estimate est_ken_diag_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[9]`: estimate est_ken_invest_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[11]`: estimate est_ken_mgmt_std_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[13]`: estimate est_ken_diag_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[15]`: estimate est_ken_invest_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[17]`: estimate est_ken_mgmt_int_t3: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[19]`: estimate est_ken_qans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[21]`: estimate est_ken_nans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[1].results[23]`: estimate est_ken_lessobv_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[2].task_label`: the runs give 'problem_solving_reasoning' and 'advising_recommending'
- `tasks[2].results[1]`: estimate est_nld_diag_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[2].results[3]`: estimate est_nld_invest_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[2].results[5]`: estimate est_nld_mgmt_t2: run r2 gives n_ref=None, n_treat=None
- `tasks[2].results[7]`: estimate est_nld_qans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[2].results[9]`: estimate est_nld_nans_t4: run r2 gives n_ref=None, n_treat=None
- `tasks[2].results[11]`: estimate est_nld_lessobv_t4: run r2 gives n_ref=None, n_treat=None
