# Split extraction, a trial — How Large Language Models Can Affect Clinical Reasoning: A Randomized Clinical Trial (9b7be4a75ae7)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 77,872 input and 68,950 output tokens, about $0.98. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical reasoning in Indonesia | Physicians in Indonesia completed clinical reasoning tasks on fictional patient vignettes. | 81 physicians in Indonesia | p. 3 ✓ “We performed identical prospective randomized controlled trials to assess the extent to which having access to an LLM increases physicians’ performance on clinical reasoning in three distinct national contexts: Indonesia, Kenya, and the Netherlands.” |
| T2 | Clinical reasoning in Kenya | Physicians in Kenya completed clinical reasoning tasks on fictional patient vignettes. | 60 physicians in Kenya | p. 3 ✓ “Participating doctors were presented with sequential information flows on patients’ conditions that mimic real-life clinical settings.” |
| T3 | Clinical reasoning in the Netherlands | Physicians in the Netherlands completed clinical reasoning tasks on fictional patient vignettes. | 108 physicians in the Netherlands | p. 3 ✓ “Chosen cases simulated primary care scenarios on prevalent medical conditions.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Indonesia) | Conducted the clinical reasoning process without support. | Physicians in Indonesia | 40 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 6 ✓ “Participants in the control group did not have access to the LLM.” |
| T1 | T1 |  |  | ChatGPT-4o (Indonesia) | Access to ChatGPT-4o to assist their clinical reasoning. | Physicians in Indonesia | 41 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 6 ✓ “For the intervention group, the survey provided integrated access to ChatGPT-4o, with the LLM hard-coded to ensure the same model was used throughout the study.” |
| C2 | T2 | yes | no_ai_concurrent | Control (Kenya) | Conducted the clinical reasoning process without support. | Physicians in Kenya | 30 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T2 | T2 |  |  | ChatGPT-4o (Kenya) | Access to ChatGPT-4o to assist their clinical reasoning. | Physicians in Kenya | 30 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 7 ✓ “Prior to randomisation, all participants received an instruction sheet on writing high-quality prompting provided in eTable 2 in Supplement 3; they were encouraged to use the LLM if they could.” |
| C3 | T3 | yes | no_ai_concurrent | Control (Netherlands) | Conducted the clinical reasoning process without support. | Physicians in the Netherlands | 58 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 9 ✓ “We first compared quality scores between participants who were randomly assigned to use the LLM and those who were not.” |
| T3 | T3 |  |  | ChatGPT-4o (Netherlands) | Access to ChatGPT-4o to assist their clinical reasoning. | Physicians in the Netherlands | 50 | p. 19 ✓ “Physicians 81  40  41  60  30  30  108  58  50” | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process (Table 2).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quality of diagnostic reasoning | Score | up | performance | rating | productivity_quality | worker | Combined scores for the four diagnostic steps. | p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” |
| O2 | Quality of information gathering | Score | up | performance | rating | productivity_quality | worker | Combined scores for the three information gathering steps. | p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” |
| O3 | Quality of management reasoning | Score | up | performance | rating | productivity_quality | worker | Combined scores for patient management steps. | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps” |
| O4 | Quality Per Answer | Score | up | performance | rating | productivity_quality | worker | Average rubric weight of present answers. | p. 8 ✓ “First, we measure the Quality Per Answer as the average rubric weight of present answers.” |
| O5 | Number of Answers | Count | up | performance | rating | productivity_quality | worker | Sum of present answers. | p. 8 ✓ “Second, we measure the Number of Answers as the sum of present answers.” |
| O6 | Less Obvious Answers | Count | up | performance | rating | productivity_quality | worker | Sum of less obvious answers. | p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning. | p. 10 ✓ “diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001)” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering. | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning. | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps” |
| E4 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning. | p. 10 ✓ “diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001) and Kenya” |
| E5 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering. | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI:  4.2% to 17.1%, p=.004), Kenya” |
| E6 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning. | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps” |
| E7 | T3 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of diagnostic reasoning. | p. 10 ✓ “but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” |
| E8 | T3 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of information gathering. | p. 10 ✓ “and the Netherlands ( b=11.9%, CI:  7.7% to 16.1%, p<.001).” |
| E9 | T3 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of management reasoning. | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps” |
| E10 | T1 | T1 vs C | O1 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E11 | T1 | T1 vs C | O1 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps” |
| E12 | T1 | T1 vs C | O2 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E13 | T1 | T1 vs C | O2 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps” |
| E14 | T1 | T1 vs C | O3 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E15 | T1 | T1 vs C | O3 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps” |
| E16 | T2 | T2 vs C2 | O1 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E17 | T2 | T2 vs C2 | O1 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes” |
| E18 | T2 | T2 vs C2 | O2 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E19 | T2 | T2 vs C2 | O2 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| E20 | T2 | T2 vs C2 | O3 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya” |
| E21 | T2 | T2 vs C2 | O3 | cognitively demanding vignette vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning, for cognitively demanding vignette vs standard vignettes. | p. 10 ✓ “no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps” |
| E22 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality Per Answer. | p. 11 ✓ “Having access to an LLM did not increase the probability of giving more high-quality answers in Indonesia, Kenya, or the Netherlands.” |
| E23 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Number of Answers. | p. 11 ✓ “In all countries, participants with LLM access had more rubric items assessed as present by reviewers than those that did not.” |
| E24 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Less Obvious Answers. | p. 11 ✓ “LLM access also increased the probability of giving a less obvious answer.” |
| E25 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality Per Answer. | p. 11 ✓ “Having access to an LLM did not increase the probability of giving more high-quality answers in Indonesia, Kenya, or the Netherlands.” |
| E26 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Number of Answers. | p. 11 ✓ “In all countries, participants with LLM access had more rubric items assessed as present by reviewers than those that did not.” |
| E27 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Less Obvious Answers. | p. 11 ✓ “LLM access also increased the probability of giving a less obvious answer.” |
| E28 | T3 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality Per Answer. | p. 11 ✓ “Having access to an LLM did not increase the probability of giving more high-quality answers in Indonesia, Kenya, or the Netherlands.” |
| E29 | T3 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Number of Answers. | p. 11 ✓ “In all countries, participants with LLM access had more rubric items assessed as present by reviewers than those that did not.” |
| E30 | T3 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Less Obvious Answers. | p. 11 ✓ “LLM access also increased the probability of giving a less obvious answer.” |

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

### Table 2 (p. 20) — Effect of LLM access on physicians performance on aspects of clinical reasoning

Cells found on the page: 36/36 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 7.9 | 4.0 to 11.8 | <0.001 | 1296 |
| Investigative Steps | 10.7 | 4.2 to 17.1 | 0.004 | 972 |
| Management Steps | 15.7 | 8.6 to 22.9 | <0.001 | 648 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 15.1 | 10.2 to 19.9 | <0.001 | 960 |
| Investigative Steps | 17.1 | 10.3 to 23.9 | <0.001 | 720 |
| Management Steps | 27.3 | 19.9 to 34.7 | <0.001 | 480 |

**Panel Netherlands**

**Netherlands**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps | 1.4 | -1.6 to 4.4 | 1.00 | 1728 |
| Investigative Steps | 11.9 | 7.7 to 16.1 | <0.001 | 1296 |
| Management Steps | 12.3 | 7.1 to 17.5 | <0.001 | 864 |

### Table 3 (p. 21) — 

Cells found on the page: 60/60 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps |  |  |  |  |
| Intervention: Using LLM | 7.7 | 3.8 to 11.7 | <0.001 | 1620 |
| Cognitively Demanding Case | -25.0 | -29.2 to -20.8 | <0.001 | 1620 |
| Intervention*Cognitively Demanding Case | 5.8 | 0.0 to 11.5 | 0.14 | 1620 |
| Investigative Steps |  |  |  |  |
| Intervention: Using LLM | 10.7 | 4.2 to 17.1 | 0.005 | 1215 |
| Cognitively Demanding Case | -11.9 | -14.9 to -8.9 | <0.001 | 1215 |
| Intervention*Cognitively Demanding Case | -1.4 | -7.1 to 4.3 | 1.00 | 1215 |
| Management Steps |  |  |  |  |
| Intervention: Using LLM | 15.8 | 8.6 to 22.9 | <0.001 | 810 |
| Cognitively Demanding Case | -22.3 | -27.0 to -17.7 | <0.001 | 810 |
| Intervention*Cognitively Demanding Case | -14.1 | -21.4 to -6.8 | <0.001 | 810 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Diagnostic Steps |  |  |  |  |
| Intervention: Using LLM | 14.8 | 10.0 to 19.5 | <0.001 | 1200 |
| Cognitively Demanding Case | -32.4 | -37.8 to -27.1 | <0.001 | 1200 |
| Intervention*Cognitively Demanding Case | 13.2 | 6.6 to 19.8 | <0.001 | 1200 |
| Investigative Steps |  |  |  |  |
| Intervention: Using LLM | 16.8 | 10.1 to 23.6 | <0.001 | 900 |
| Cognitively Demanding Case | -29.2 | -33.4 to -25.0 | <0.001 | 900 |
| Intervention*Cognitively Demanding Case | 0.5 | -5.4 to 6.3 | 1.00 | 900 |
| Management Steps |  |  |  |  |
| Intervention: Using LLM | 27.1 | 19.8 to 34.4 | <0.001 | 600 |
| Cognitively Demanding Case | -26.2 | -30.7 to -21.8 | <0.001 | 600 |
| Intervention*Cognitively Demanding Case | -12.1 | -19.6 to -4.6 | 0.006 | 600 |

### Table 4 (p. 22) — 

Cells found on the page: 36/36 (table_cells).

**Panel Indonesia**

**Indonesia**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.008 | -0.018 to 0.003 | 0.16 | 2588 |
| Number of Answers | 0.491 | 0.256 to 0.725 | <0.001 | 2916 |
| Less Obvious Answers | 0.294 | 0.194 to 0.394 | <0.001 | 2916 |

**Panel Kenya**

**Kenya**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.002 | -0.012 to 0.009 | 0.77 | 2028 |
| Number of Answers | 0.800 | 0.544 to 1.055 | <0.001 | 2160 |
| Less Obvious Answers | 0.259 | 0.184 to 0.334 | <0.001 | 2160 |

**Panel Netherlands**

**Netherlands**
| Outcome | Intervention: Using LLM | 95 CI | PBonferroni | n |
|---|---|---|---|---|
| Quality Per Answer | -0.006 | -0.015 to 0.002 | 0.11 | 3720 |
| Number of Answers | 0.359 | 0.213 to 0.506 | <0.001 | 3888 |
| Less Obvious Answers | 0.146 | 0.106 to 0.185 | <0.001 | 3888 |

### Numbers stated in the text

- p. 1 ✓ “In a randomized clinical trial including 249 physicians in Indonesia, Kenya, and the Netherlands, access to an LLM significantly enhanced clinical reasoning performance in information gathering and management reasoning across all countries, and diagnostic reasoning in Kenya and Indonesia.” — Sample size of the RCT
- p. 3 ✓ “We performed identical prospective randomized controlled trials to assess the extent to which having access to an LLM increases physicians’ performance on clinical reasoning in three distinct national contexts: Indonesia, Kenya, and the Netherlands.” — Number of national contexts in the study
- p. 4 ✓ “This was supplemented by physicians not specialising in internal or family medicine in Kenya (33) and attending physicians specialising in family medicine in the Netherlands (16).” — Sample size of specific physician groups
- p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” — Number of physicians completing the study
- p. 4 ✓ “Participants were presented with four to five fictional patient vignettes, each measuring quality of care using Peabody’s 15–17 framework.” — Number of vignettes presented to participants
- p. 5 ✓ “Four vignettes had a comparable difficulty level: representing conditions common in all countries with strong evidence-based guidelines, referred to as standard vignettes.” — Number of standard vignettes
- p. 6 ✓ “We assigned up to 1 point for each item on the rubric.” — Points assigned per rubric item
- p. 6 ✓ “More important items were given a higher weight, i.e., 1, compared to 0.5 and 0.33 for less important items.” — Weights for rubric items
- p. 6 ✓ “The four comparable vignettes were presented in random order.” — Number of standard comparable vignettes randomized
- p. 6 ✓ “The fifth, more demanding, vignette was always presented last, to impose a maximum cognitive burden.” — Placement of the demanding vignette
- p. 7 ✓ “All participants were given a two-hour window for the complete experiment but not forced to complete the task within this time frame.” — Time window for the experiment
- p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” — Vignette steps for diagnostic reasoning
- p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” — Vignette steps for information gathering
- p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” — Definition of Less Obvious Answers proportion
- p. 8 ✓ “We predetermined minimal sample sizes of 50 participants with a power analysis on the primary outcome, using Stata software, version 17 (StataCorp).” — Predetermined minimal sample sizes
- p. 8 ✓ “The power analysis demonstrated that there was greater than 80% power to detect a score difference of 4.1%, assuming a two-sided significance level (α) of 0.05 and 5 completed vignettes.” — Power analysis parameters and score difference
- p. 8 ✓ “The power analysis was clustered at the participant level, incorporating an intraclass correlation coefficient (ICC) of 0.9 and a standard deviation of 5.4%.” — Power analysis clustering parameters
- p. 9 ✓ “Bonferroni corrections were applied to adjust for multiple comparisons and control family-wise type I error ( α=.05) for all outcome variables.” — Type I error rate for Bonferroni corrections
- p. 9 ✓ “The study included 249 practicing physicians specialising in internal medicine and family medicine, and physicians with training in internal and family medicine, but pre-residency and specialising in other fields.” — Total number of participants
- p. 9 ✓ “We had 81 participants in Indonesia, 60 participants in Kenya, and 108 participants in the Netherlands.” — Sample size per country
- p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001) and Kenya ( b= 15.1%, CI: 10.2% to 19.9%, p<.001) but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” — LLM effect on diagnostic steps quality-of-care scores
- p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI: 4.2% to 17.1%, p=.004), Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001), and the Netherlands ( b=11.9%, CI: 7.7% to 16.1%, p<.001).” — LLM effect on investigative steps scores
- p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001; Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001; the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” — LLM effect on management steps scores
- p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process in Indonesia and Kenya, with the strongest difference occurring in diagnostic steps in Indonesia ( b=-25.0%, CI: -29.2% to -20.8%, p<.001) and Kenya ( b=-32.4%, CI: -37.8% to -27.1%, p<.001).” — Effect of cognitively demanding case on diagnostic steps
- p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001) when compared to their performance on the standard vignettes.” — Effect of LLM on management steps for demanding case in Indonesia
- p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001), no effect for the investigative steps and, as in Indonesia, a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” — Effect of LLM for demanding case in Kenya
- p. 11 ✓ “The Cohen κ value for rubric items assessed as present between the two initial reviewers was 0.72 (Indonesia: 0.68; Kenya: 0.68; Netherlands: 0.79) indicating substantial agreement between reviewers20 .” — Cohen kappa value for inter-rater agreement
- p. 11 ✓ “One-way random-effects intraclass correlation coefficient (ICC) for our primary outcome was 0.905 (95% CI: .902 to .909; p<.001), indicating excellent agreement in composite scores between graders21 .” — ICC for inter-rater reliability of primary outcome

## c. The estimates mapped to the estimands

### E1 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1296 | 7.9 | 7.9 | regression_coefficient | percent |  | [4.0, 11.8] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 7.9 \| 4.0 to 11.8 \| <0.001 \| 1296” | p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001)” |

*Why est_E1 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E2 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 972 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] |  | 0.004 |  | participant | p. 20 ✓ “Investigative Steps \| 10.7 \| 4.2 to 17.1 \| 0.004 \| 972” | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI: 4.2% to 17.1%, p=.004)” |

*Why est_E2 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E3 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 648 | 15.7 | 15.7 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 15.7 \| 8.6 to 22.9 \| <0.001 \| 648” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001” |

*Why est_E3 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E4 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 960 | 15.1 | 15.1 | regression_coefficient | percent |  | [10.2, 19.9] |  | <0.001 |  | participant | p. 20 ✓ “Diagnostic Steps \| 15.1 \| 10.2 to 19.9 \| <0.001 \| 960” | p. 10 ✓ “and Kenya ( b= 15.1%, CI: 10.2% to 19.9%, p<.001)” |

*Why est_E4 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E5 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 720 | 17.1 | 17.1 | regression_coefficient | percent |  | [10.3, 23.9] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 17.1 \| 10.3 to 23.9 \| <0.001 \| 720” | p. 10 ✓ “Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001)” |

*Why est_E5 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E6 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 480 | 27.3 | 27.3 | regression_coefficient | percent |  | [19.9, 34.7] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 27.3 \| 19.9 to 34.7 \| <0.001 \| 480” | p. 10 ✓ “Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001” |

*Why est_E6 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E7 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of diagnostic reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1728 | 1.4 | 1.4 | regression_coefficient | percent |  | [-1.6, 4.4] |  | 1.00 |  | participant | p. 20 ✓ “Diagnostic Steps \| 1.4 \| -1.6 to 4.4 \| 1.00 \| 1728” | p. 10 ✓ “but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” |

*Why est_E7 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E8 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of information gathering.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1296 | 11.9 | 11.9 | regression_coefficient | percent |  | [7.7, 16.1] |  | <0.001 |  | participant | p. 20 ✓ “Investigative Steps \| 11.9 \| 7.7 to 16.1 \| <0.001 \| 1296” | p. 10 ✓ “and the Netherlands ( b=11.9%, CI: 7.7% to 16.1%, p<.001).” |

*Why est_E8 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E9 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality of management reasoning.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 864 | 12.3 | 12.3 | regression_coefficient | percent |  | [7.1, 17.5] |  | <0.001 |  | participant | p. 20 ✓ “Management Steps \| 12.3 \| 7.1 to 17.5 \| <0.001 \| 864” | p. 10 ✓ “the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” |

*Why est_E9 is the main estimate:* This is the main table reporting the overall intervention effects on the primary outcomes.

### E10 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1620 | 7.7 | 7.7 | regression_coefficient | percent |  | [3.8, 11.7] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 7.7 \| 3.8 to 11.7 \| <0.001 \| 1620” |  |

*Why est_E10 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E11 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of diagnostic reasoning, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1620 | 5.8 | 5.8 | interaction | percent |  | [0.0, 11.5] |  | 0.14 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 5.8 \| 0.0 to 11.5 \| 0.14 \| 1620” |  |

*Why est_E11 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E12 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1215 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] |  | 0.005 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 10.7 \| 4.2 to 17.1 \| 0.005 \| 1215” |  |

*Why est_E12 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E13 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of information gathering, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1215 | -1.4 | -1.4 | interaction | percent |  | [-7.1, 4.3] |  | 1.00 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -1.4 \| -7.1 to 4.3 \| 1.00 \| 1215” |  |

*Why est_E13 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E14 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 810 | 15.8 | 15.8 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 15.8 \| 8.6 to 22.9 \| <0.001 \| 810” |  |

*Why est_E14 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E15 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality of management reasoning, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 810 | -14.1 | -14.1 | interaction | percent |  | [-21.4, -6.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| -14.1 \| -21.4 to -6.8 \| <0.001 \| 810” | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001) when compared to their performance on the standard vignettes.” |

*Why est_E15 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E16 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1200 | 14.8 | 14.8 | regression_coefficient | percent |  | [10.0, 19.5] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 14.8 \| 10.0 to 19.5 \| <0.001 \| 1200” |  |

*Why est_E16 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E17 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of diagnostic reasoning, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 1200 | 13.2 | 13.2 | interaction | percent |  | [6.6, 19.8] |  | <0.001 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 13.2 \| 6.6 to 19.8 \| <0.001 \| 1200” | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001)” |

*Why est_E17 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E18 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 900 | 16.8 | 16.8 | regression_coefficient | percent |  | [10.1, 23.6] |  | <0.001 |  | participant | p. 21 ✓ “Intervention: Using LLM \| 16.8 \| 10.1 to 23.6 \| <0.001 \| 900” |  |

*Why est_E18 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E19 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of information gathering, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 900 | 0.5 | 0.5 | interaction | percent |  | [-5.4, 6.3] |  | 1.00 |  | participant | p. 21 ✓ “Intervention*Cognitively Demanding Case \| 0.5 \| -5.4 to 6.3 \| 1.00 \| 900” |  |

*Why est_E19 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E20 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 600 | 27.1 | 27.1 | regression_coefficient | percent |  | [19.8, 34.4] |  | <0.001 |  | participant | p. 22 ✓ “Intervention: Using LLM \| 27.1 \| 19.8 to 34.4 \| <0.001 \| 600” |  |

*Why est_E20 is the main estimate:* Main table reporting interaction with cognitively demanding cases. This is the main effect corresponding to standard vignettes.

### E21 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality of management reasoning, for cognitively demanding vignette vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 600 | -12.1 | -12.1 | interaction | percent |  | [-19.6, -4.6] |  | 0.006 |  | participant | p. 22 ✓ “Intervention*Cognitively Demanding Case \| -12.1 \| -19.6 to -4.6 \| 0.006 \| 600” | p. 10 ✓ “and, as in Indonesia, a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” |

*Why est_E21 is the main estimate:* Main table reporting interaction with cognitively demanding cases.

### E22 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Quality Per Answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2588 | -0.008 | -0.008 | regression_coefficient | points |  | [-0.018, 0.003] |  | 0.16 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.008 \| -0.018 to 0.003 \| 0.16 \| 2588” |  |

*Why est_E22 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E23 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Number of Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2916 | 0.491 | 0.491 | regression_coefficient | answers |  | [0.256, 0.725] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.491 \| 0.256 to 0.725 \| <0.001 \| 2916” |  |

*Why est_E23 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E24 — In Clinical reasoning in Indonesia, ChatGPT-4o (Indonesia) versus Control (Indonesia) on Less Obvious Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2916 | 0.294 | 0.294 | regression_coefficient | answers |  | [0.194, 0.394] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.294 \| 0.194 to 0.394 \| <0.001 \| 2916” |  |

*Why est_E24 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E25 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Quality Per Answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2028 | -0.002 | -0.002 | regression_coefficient | points |  | [-0.012, 0.009] |  | 0.77 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.002 \| -0.012 to 0.009 \| 0.77 \| 2028” |  |

*Why est_E25 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E26 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Number of Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2160 | 0.800 | 0.8 | regression_coefficient | answers |  | [0.544, 1.055] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.800 \| 0.544 to 1.055 \| <0.001 \| 2160” |  |

*Why est_E26 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E27 — In Clinical reasoning in Kenya, ChatGPT-4o (Kenya) versus Control (Kenya) on Less Obvious Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 2160 | 0.259 | 0.259 | regression_coefficient | answers |  | [0.184, 0.334] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.259 \| 0.184 to 0.334 \| <0.001 \| 2160” |  |

*Why est_E27 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E28 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Quality Per Answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 3720 | -0.006 | -0.006 | regression_coefficient | points |  | [-0.015, 0.002] |  | 0.11 |  | participant | p. 22 ✓ “Quality Per Answer \| -0.006 \| -0.015 to 0.002 \| 0.11 \| 3720” |  |

*Why est_E28 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E29 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Number of Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 3888 | 0.359 | 0.359 | regression_coefficient | answers |  | [0.213, 0.506] |  | <0.001 |  | participant | p. 22 ✓ “Number of Answers \| 0.359 \| 0.213 to 0.506 \| <0.001 \| 3888” |  |

*Why est_E29 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### E30 — In Clinical reasoning in the Netherlands, ChatGPT-4o (Netherlands) versus Control (Netherlands) on Less Obvious Answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers | Multivariate linear regression conditioning on vignette strata with covariates |  |  |  |  |  |  | 3888 | 0.146 | 0.146 | regression_coefficient | answers |  | [0.106, 0.185] |  | <0.001 |  | participant | p. 22 ✓ “Less Obvious Answers \| 0.146 \| 0.106 to 0.185 \| <0.001 \| 3888” |  |

*Why est_E30 is the main estimate:* Main table reporting intervention effects on secondary outcomes.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Indonesia, Diagnostic Steps, Cognitively Demanding Case: Effect of cognitively demanding case on diagnostic steps in Indonesia
- Table 3, Indonesia, Investigative Steps, Cognitively Demanding Case: Effect of cognitively demanding case on investigative steps in Indonesia
- Table 3, Indonesia, Management Steps, Cognitively Demanding Case: Effect of cognitively demanding case on management steps in Indonesia
- Table 3, Kenya, Diagnostic Steps, Cognitively Demanding Case: Effect of cognitively demanding case on diagnostic steps in Kenya
- Table 3, Kenya, Investigative Steps, Cognitively Demanding Case: Effect of cognitively demanding case on investigative steps in Kenya
- Table 3, Kenya, Management Steps, Cognitively Demanding Case: Effect of cognitively demanding case on management steps in Kenya

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "lab_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| preregistration_id | "AEARCTR-0013399" (p. 4 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The experiment is conducted across three countries using identical procedures." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical reasoning on patient vignettes" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "The same vignettes were evaluated in three different settings, making this task 1 out of 3." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Indonesia)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 40 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT-4o (Indonesia)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants in Indonesia" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 41 (p. 19 ✓) |
| arm_description | "Access to ChatGPT-4o to assist their clinical reasoning." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Clinical reasoning on patient vignettes" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Kenya)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT-4o (Kenya)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants in Kenya" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "Access to ChatGPT-4o to assist their clinical reasoning." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Clinical reasoning on patient vignettes" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control (Netherlands)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "participants in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 58 (p. 19 ✓) |
| arm_description | "Conducted the clinical reasoning process without support." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT-4o (Netherlands)" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "participants in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 50 (p. 19 ✓) |
| arm_description | "Access to ChatGPT-4o to assist their clinical reasoning." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4o" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 60 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 194/194.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | T1 | C | Quality of diagnostic reasoning | full sample |  | main | ✓ |  |  |  | 7.9 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | C |  | Quality of information gathering | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | T1 | C | Quality of information gathering | full sample |  | main | ✓ |  |  |  | 10.7 |  | 0.004 | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | C |  | Quality of management reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | T1 | C | Quality of management reasoning | full sample |  | main | ✓ |  |  |  | 15.7 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | C |  | Quality of diagnostic reasoning | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of diagnostic reasoning | standard vignettes |  | main | ✓ |  |  |  | 7.7 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of diagnostic reasoning | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of diagnostic reasoning | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | 5.8 |  | 0.14 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality of information gathering | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of information gathering | standard vignettes |  | main | ✓ |  |  |  | 10.7 |  | 0.005 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of information gathering | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of information gathering | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | -1.4 |  | 1.00 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality of management reasoning | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Quality of management reasoning | standard vignettes |  | main | ✓ |  |  |  | 15.8 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Quality of management reasoning | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Quality of management reasoning | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | -14.1 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | T1 | C | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.008 |  | 0.16 | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | C |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | T1 | C | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.491 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | C |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T1 | T1 | C | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.294 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | C2 |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T2 | C2 | Quality of diagnostic reasoning | full sample |  | main | ✓ |  |  |  | 15.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | C2 |  | Quality of information gathering | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T2 | C2 | Quality of information gathering | full sample |  | main | ✓ |  |  |  | 17.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | C2 |  | Quality of management reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T2 | C2 | Quality of management reasoning | full sample |  | main | ✓ |  |  |  | 27.3 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | C2 |  | Quality of diagnostic reasoning | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Quality of diagnostic reasoning | standard vignettes |  | main | ✓ |  |  |  | 14.8 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Quality of diagnostic reasoning | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Quality of diagnostic reasoning | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | 13.2 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Quality of information gathering | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Quality of information gathering | standard vignettes |  | main | ✓ |  |  |  | 16.8 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Quality of information gathering | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Quality of information gathering | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | 0.5 |  | 1.00 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Quality of management reasoning | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Quality of management reasoning | standard vignettes |  | main | ✓ |  |  |  | 27.1 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Quality of management reasoning | cognitively demanding vignette vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Quality of management reasoning | cognitively demanding vignette vs standard vignettes |  | main | ✓ |  |  |  | -12.1 |  | 0.006 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T2 | C2 | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.002 |  | 0.77 | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | C2 |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T2 | C2 | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.800 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | C2 |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T2 | C2 | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.259 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | C3 |  | Quality of diagnostic reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T3 | C3 | Quality of diagnostic reasoning | full sample |  | main | ✓ |  |  |  | 1.4 |  | 1.00 | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | C3 |  | Quality of information gathering | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T3 | C3 | Quality of information gathering | full sample |  | main | ✓ |  |  |  | 11.9 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | C3 |  | Quality of management reasoning | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T3 | C3 | Quality of management reasoning | full sample |  | main | ✓ |  |  |  | 12.3 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | C3 |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T3 | C3 | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.006 |  | 0.11 | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | C3 |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T3 | C3 | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.359 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | C3 |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T3 | C3 | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.146 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |

### Checks: 12 failing, 71 warnings

- **fail** `estimates[est_E12]` source_cell_mismatch: effect 10.7 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E13]` source_cell_mismatch: effect -1.4 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E14]` source_cell_mismatch: effect 15.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E15]` source_cell_mismatch: effect -14.1 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E18]` source_cell_mismatch: effect 16.8 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E19]` source_cell_mismatch: effect 0.5 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E20]` source_cell_mismatch: effect 27.1 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E21]` source_cell_mismatch: effect -12.1 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_E10]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_E10, est_E12, est_E14
- **fail** `estimates[est_E11]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_E11, est_E13, est_E15
- **fail** `estimates[est_E16]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_E16, est_E18, est_E20
- **fail** `estimates[est_E17]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_E17, est_E19, est_E21
- **warn** `estimates[est_E12]` number_not_in_source_row: ci_low = 4.2 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E12]` number_not_in_source_row: ci_high = 17.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E13]` number_not_in_source_row: ci_low = -7.1 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E13]` number_not_in_source_row: ci_high = 4.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: ci_low = 8.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: ci_high = 22.9 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E15]` number_not_in_source_row: ci_low = -21.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E15]` number_not_in_source_row: ci_high = -6.8 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E18]` number_not_in_source_row: ci_low = 10.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E18]` number_not_in_source_row: ci_high = 23.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E19]` number_not_in_source_row: ci_low = -5.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E19]` number_not_in_source_row: ci_high = 6.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: ci_low = 19.8 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: ci_high = 34.4 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_E21]` number_not_in_source_row: ci_low = -19.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_E21]` number_not_in_source_row: ci_high = -4.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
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
- **warn** `estimates[est_E2]` duplicate_numbers_across_estimands: the same numbers (effect_value = 10.7, ci_low = 4.2, ci_high = 17.1) under estimands E12, E2: est_E2, est_E12
- **info** `estimates[est_E1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E4]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E5]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E6]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E7]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E8]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E9]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E10]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E11]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E12]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E13]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E14]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E14]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E15]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E16]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E16]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E17]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E18]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E19]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E20]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E21]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E22]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E23]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E24]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E25]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E26]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E27]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 6 of 6
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 12/12, arms 48/48
- design cells over 0 runs and the primary: 74 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
