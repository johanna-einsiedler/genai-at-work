# Split extraction, a trial — How Large Language Models Can Affect Clinical Reasoning: A Randomized Clinical Trial (9b7be4a75ae7)

Four passes run 2026-11-17 04:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 87,644 input and 78,722 output tokens, about $1.12. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical reasoning patient vignettes in Indonesia | Physicians in Indonesia completed four to five fictional patient vignettes mimicking sequential clinical settings to evaluate diagnostic, investigative, and management reasoning. | 81 physicians in Indonesia | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T2 | Clinical reasoning patient vignettes in Kenya | Physicians in Kenya completed four to five fictional patient vignettes mimicking sequential clinical settings to evaluate diagnostic, investigative, and management reasoning. | 60 physicians in Kenya | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |
| T3 | Clinical reasoning patient vignettes in the Netherlands | Physicians in the Netherlands completed four fictional patient vignettes mimicking sequential clinical settings to evaluate diagnostic, investigative, and management reasoning. | 108 physicians in the Netherlands | p. 4 ✓ “249 physicians (60 in Kenya, 81 in Indonesia and 108 in the Netherlands) completed the study.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Indonesia) | conduct the clinical reasoning process without support | physicians in Indonesia | 40 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups Indonesia Kenya Netherlands” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T1 | T1 |  |  | Intervention (Indonesia) | use ChatGPT-4o to assist their clinical reasoning | physicians in Indonesia | 41 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups... Indonesia Intervention... Physicians 41” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| C2 | T2 | yes | no_ai_concurrent | Control (Kenya) | conduct the clinical reasoning process without support | physicians in Kenya | 30 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups Indonesia Kenya Netherlands” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T2 | T2 |  |  | Intervention (Kenya) | use ChatGPT-4o to assist their clinical reasoning | physicians in Kenya | 30 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups Indonesia Kenya Netherlands Overall Control” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| C3 | T3 | yes | no_ai_concurrent | Control (Netherlands) | conduct the clinical reasoning process without support | physicians in the Netherlands | 58 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups Indonesia Kenya Netherlands Overall Control” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |
| T3 | T3 |  |  | Intervention (Netherlands) | use ChatGPT-4o to assist their clinical reasoning | physicians in the Netherlands | 50 | p. 19 ✓ “Table 1: Comparison of Baseline Characteristics between Control and Intervention groups Indonesia Kenya Netherlands Overall Control Intervention” | p. 6 ✓ “In three field labs, physicians were fully randomized to either use ChatGPT-4o to assist their clinical reasoning (intervention group) or conduct the clinical reasoning process without support (control group).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Diagnostic Steps | % | up | performance | pass_rate | productivity_quality | output | expert reviewers blinded to treatment assignment compared participants' open-ended responses to the items listed in the rubric | p. 7 ✓ “We combined the scores for the four diagnostic steps (vignette steps 1, 3, 5, and 7) to measure the average quality of diagnostic reasoning.” |
| O2 | Investigative Steps | % | up | performance | pass_rate | productivity_quality | output | expert reviewers blinded to treatment assignment compared participants' open-ended responses to the items listed in the rubric | p. 7 ✓ “The combined scores for the three information gathering steps (vignette steps 2, 4, and 6) measure the average quality of information gathering.” |
| O3 | Management Steps | % | up | performance | pass_rate | productivity_quality | output | expert reviewers blinded to treatment assignment compared participants' open-ended responses to the items listed in the rubric | p. 8 ✓ “management steps (vignette steps 8 and 9) measure the quality of management reasoning” |
| O4 | Quality Per Answer | average rubric weight | up | performance | rating | productivity_quality | output | average rubric weight of present answers | p. 8 ✓ “First, we measure the Quality Per Answer as the average rubric weight of present answers.” |
| O5 | Number of Answers | answers | up | performance | other | productivity_quality | output | sum of answers assessed as present by reviewers | p. 8 ✓ “Second, we measure the Number of Answers as the sum of present answers.” |
| O6 | Less Obvious Answers | answers | up | performance | other | productivity_quality | output | sum of answers that are assessed as present for a small proportion (<25%) of the control group only | p. 8 ✓ “Third, we measure the Less Obvious Answers as answers that are assessed as present for a small proportion (<25%) of the control group only.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E4 | T1 | T1 vs C | O1 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E5 | T1 | T1 vs C | O2 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E6 | T1 | T1 vs C | O3 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E7 | T1 | T1 vs C | O1 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E8 | T1 | T1 vs C | O2 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E9 | T1 | T1 vs C | O3 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E10 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E11 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E12 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E13 | T2 | T2 vs C2 | O1 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E14 | T2 | T2 vs C2 | O2 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E15 | T2 | T2 vs C2 | O3 | standard vignettes |  | ai_vs_no_ai |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E16 | T2 | T2 vs C2 | O1 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E17 | T2 | T2 vs C2 | O2 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E18 | T2 | T2 vs C2 | O3 | cognitively demanding case vs standard vignettes |  | interaction |  | Table 3 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for cognitively demanding case vs standard vignettes. | p. 10 ✓ “Table 3 demonstrates that physicians on average achieved lower quality-of-care scores for the more cognitively demanding vignette across all steps of the clinical reasoning process” |
| E19 | T3 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Diagnostic Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E20 | T3 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Investigative Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E21 | T3 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Management Steps, for full sample. | p. 9 ✓ “In all three countries, the participants randomly assigned to use the LLM achieved higher scores in almost all steps of the clinical reasoning process” |
| E22 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E23 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E24 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E25 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E26 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E27 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E28 | T3 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Quality Per Answer, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E29 | T3 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Number of Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |
| E30 | T3 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Less Obvious Answers, for full sample. | p. 11 ✓ “Table 4 demonstrates intervention effects on three alternative outcomes. Having access to an LLM did not increase the probability of giving more high-quality answers” |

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

### E1 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1296 | 7.9 | 7.9 | regression_coefficient | percent |  | [4.0, 11.8] |  | <0.001 |  | participant | p. 20 ✓ “\| Diagnostic Steps \| 7.9 \| 4.0 to 11.8 \| <0.001 \| 1296 \|” | p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001)” |

*Why est_1 is the main estimate:* Primary results discussed in the main text.

### E2 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 972 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] | 0.004 | 0.004 |  | participant | p. 20 ✓ “\| Investigative Steps \| 10.7 \| 4.2 to 17.1 \| 0.004 \| 972 \|” | p. 10 ✓ “Physicians with LLM access also perform better in investigative steps, in Indonesia ( b=10.7%, CI: 4.2% to 17.1%, p=.004)” |

*Why est_2 is the main estimate:* Primary results discussed in the main text.

### E3 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 648 | 15.7 | 15.7 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 20 ✓ “\| Management Steps \| 15.7 \| 8.6 to 22.9 \| <0.001 \| 648 \|” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001” |

*Why est_3 is the main estimate:* Primary results discussed in the main text.

### E4 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 1620 | 7.7 | 7.7 | regression_coefficient | percent |  | [3.8, 11.7] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 7.7 \| 3.8 to 11.7 \| <0.001 \| 1620 \|” |  |

*Why est_4 is the main estimate:* Main results of the interaction model for vignette types.

### E5 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 1215 | 10.7 | 10.7 | regression_coefficient | percent |  | [4.2, 17.1] | 0.005 | 0.005 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 10.7 \| 4.2 to 17.1 \| 0.005 \| 1215 \|” |  |

*Why est_5 is the main estimate:* Main results of the interaction model for vignette types.

### E6 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 810 | 15.8 | 15.8 | regression_coefficient | percent |  | [8.6, 22.9] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 15.8 \| 8.6 to 22.9 \| <0.001 \| 810 \|” |  |

*Why est_6 is the main estimate:* Main results of the interaction model for vignette types.

### E7 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Diagnostic Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1620 | 5.8 | 5.8 | interaction | percent |  | [0.0, 11.5] | 0.14 | 0.14 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| 5.8 \| 0.0 to 11.5 \| 0.14 \| 1620 \|” |  |

*Why est_7 is the main estimate:* Main interaction effects reported in Table 3.

### E8 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Investigative Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1215 | -1.4 | -1.4 | interaction | percent |  | [-7.1, 4.3] | 1.0 | 1.00 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| -1.4 \| -7.1 to 4.3 \| 1.00 \| 1215 \|” |  |

*Why est_8 is the main estimate:* Main interaction effects reported in Table 3.

### E9 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Management Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 810 | -14.1 | -14.1 | interaction | percent |  | [-21.4, -6.8] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| -14.1 \| -21.4 to -6.8 \| <0.001 \| 810 \|” | p. 10 ✓ “In Indonesia, physicians with access to the LLM did not perform significantly better or worse in diagnostic steps and investigative steps and performed worse in management steps (b=-14.1%, CI: -21.4% to -6.8%, p<.001) when compared to their performance on the standard vignettes.” |

*Why est_9 is the main estimate:* Main interaction effects reported in Table 3.

### E10 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 960 | 15.1 | 15.1 | regression_coefficient | percent |  | [10.2, 19.9] |  | <0.001 |  | participant | p. 20 ✓ “\| Diagnostic Steps \| 15.1 \| 10.2 to 19.9 \| <0.001 \| 960 \|” | p. 10 ✓ “Physicians who were assigned the LLM achieved significantly better quality-of-care scores in diagnostic steps in Indonesia ( b=7.9%, CI: 4.0% to 11.8%, p<.001) and Kenya ( b= 15.1%, CI: 10.2% to 19.9%, p<.001)” |

*Why est_10 is the main estimate:* Primary results discussed in the main text.

### E11 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 720 | 17.1 | 17.1 | regression_coefficient | percent |  | [10.3, 23.9] |  | <0.001 |  | participant | p. 20 ✓ “\| Investigative Steps \| 17.1 \| 10.3 to 23.9 \| <0.001 \| 720 \|” | p. 10 ✓ “Kenya, ( b=17.1%, CI: 10.3% to 23.9%, p<.001)” |

*Why est_11 is the main estimate:* Primary results discussed in the main text.

### E12 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 480 | 27.3 | 27.3 | regression_coefficient | percent |  | [19.9, 34.7] |  | <0.001 |  | participant | p. 20 ✓ “\| Management Steps \| 27.3 \| 19.9 to 34.7 \| <0.001 \| 480 \|” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001; Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001; the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” |

*Why est_12 is the main estimate:* Primary results discussed in the main text.

### E13 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 1200 | 14.8 | 14.8 | regression_coefficient | percent |  | [10.0, 19.5] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 14.8 \| 10.0 to 19.5 \| <0.001 \| 1200 \|” |  |

*Why est_13 is the main estimate:* Main results of the interaction model for vignette types.

### E14 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 900 | 16.8 | 16.8 | regression_coefficient | percent |  | [10.1, 23.6] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 16.8 \| 10.1 to 23.6 \| <0.001 \| 900 \|” |  |

*Why est_14 is the main estimate:* Main results of the interaction model for vignette types.

### E15 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure (model includes interaction with demanding case). |  |  |  |  |  |  | 600 | 27.1 | 27.1 | regression_coefficient | percent |  | [19.8, 34.4] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention: Using LLM \| 27.1 \| 19.8 to 34.4 \| <0.001 \| 600 \|” |  |

*Why est_15 is the main estimate:* Main results of the interaction model for vignette types.

### E16 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Diagnostic Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1200 | 13.2 | 13.2 | interaction | percent |  | [6.6, 19.8] |  | <0.001 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| 13.2 \| 6.6 to 19.8 \| <0.001 \| 1200 \|” | p. 10 ✓ “In Kenya we found a positive effect of LLM access for the diagnostic steps when compared to the effect of LLM access on the standard vignettes ( b=13.2%, CI: 6.6% to 19.8%, p<.001)” |

*Why est_16 is the main estimate:* Main interaction effects reported in Table 3.

### E17 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Investigative Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 900 | 0.5 | 0.5 | interaction | percent |  | [-5.4, 6.3] | 1.0 | 1.00 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| 0.5 \| -5.4 to 6.3 \| 1.00 \| 900 \|” |  |

*Why est_17 is the main estimate:* Main interaction effects reported in Table 3.

### E18 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Management Steps, for cognitively demanding case vs standard vignettes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 600 | -12.1 | -12.1 | interaction | percent |  | [-19.6, -4.6] | 0.006 | 0.006 |  | participant | p. 21 ✓ “\| Intervention*Cognitively Demanding Case \| -12.1 \| -19.6 to -4.6 \| 0.006 \| 600 \|” | p. 10 ✓ “and, as in Indonesia, a negative effect for the management steps ( b=-12.1%, CI: -19.6% to -4.6%, p=.006).” |

*Why est_18 is the main estimate:* Main interaction effects reported in Table 3.

### E19 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Diagnostic Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1728 | 1.4 | 1.4 | regression_coefficient | percent |  | [-1.6, 4.4] | 1.0 | 1.00 |  | participant | p. 20 ✓ “\| Diagnostic Steps \| 1.4 \| -1.6 to 4.4 \| 1.00 \| 1728 \|” | p. 10 ✓ “but not the Netherlands ( b=1.4%, CI : -1.6% to 4.4%, p=1.00).” |

*Why est_19 is the main estimate:* Primary results discussed in the main text.

### E20 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Investigative Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 1296 | 11.9 | 11.9 | regression_coefficient | percent |  | [7.7, 16.1] |  | <0.001 |  | participant | p. 20 ✓ “\| Investigative Steps \| 11.9 \| 7.7 to 16.1 \| <0.001 \| 1296 \|” | p. 10 ✓ “and the Netherlands ( b=11.9%, CI: 7.7% to 16.1%, p<.001).” |

*Why est_20 is the main estimate:* Primary results discussed in the main text.

### E21 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Management Steps, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 864 | 12.3 | 12.3 | regression_coefficient | percent |  | [7.1, 17.5] |  | <0.001 |  | participant | p. 20 ✓ “\| Management Steps \| 12.3 \| 7.1 to 17.5 \| <0.001 \| 864 \|” | p. 10 ✓ “We also find LLM access affected physicians’ scores in management steps (Indonesia: b=15.7%, CI: 8.6% to 22.9%, p<.001; Kenya: b=27.3%, CI: 19.9% to 34.7% p<.001; the Netherlands: b=12.3%, CI: 7.1%-17.5%, p<.001).” |

*Why est_21 is the main estimate:* Primary results discussed in the main text.

### E22 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2588 | -0.008 | -0.008 | regression_coefficient |  |  | [-0.018, 0.003] | 0.16 | 0.16 |  | participant | p. 22 ✓ “\| Quality Per Answer \| -0.008 \| -0.018 to 0.003 \| 0.16 \| 2588 \|” |  |

*Why est_22 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E23 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2916 | 0.491 | 0.491 | regression_coefficient | answers |  | [0.256, 0.725] |  | <0.001 |  | participant | p. 22 ✓ “\| Number of Answers \| 0.491 \| 0.256 to 0.725 \| <0.001 \| 2916 \|” |  |

*Why est_23 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E24 — In Clinical reasoning patient vignettes in Indonesia, Intervention (Indonesia) versus Control (Indonesia) on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2916 | 0.294 | 0.294 | regression_coefficient | answers |  | [0.194, 0.394] |  | <0.001 |  | participant | p. 22 ✓ “\| Less Obvious Answers \| 0.294 \| 0.194 to 0.394 \| <0.001 \| 2916 \|” |  |

*Why est_24 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E25 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2028 | -0.002 | -0.002 | regression_coefficient |  |  | [-0.012, 0.009] | 0.77 | 0.77 |  | participant | p. 22 ✓ “\| Quality Per Answer \| -0.002 \| -0.012 to 0.009 \| 0.77 \| 2028 \|” |  |

*Why est_25 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E26 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2160 | 0.800 | 0.8 | regression_coefficient | answers |  | [0.544, 1.055] |  | <0.001 |  | participant | p. 22 ✓ “\| Number of Answers \| 0.800 \| 0.544 to 1.055 \| <0.001 \| 2160 \|” |  |

*Why est_26 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E27 — In Clinical reasoning patient vignettes in Kenya, Intervention (Kenya) versus Control (Kenya) on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 2160 | 0.259 | 0.259 | regression_coefficient | answers |  | [0.184, 0.334] |  | <0.001 |  | participant | p. 22 ✓ “\| Less Obvious Answers \| 0.259 \| 0.184 to 0.334 \| <0.001 \| 2160 \|” |  |

*Why est_27 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E28 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Quality Per Answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 3720 | -0.006 | -0.006 | regression_coefficient |  |  | [-0.015, 0.002] | 0.11 | 0.11 |  | participant | p. 22 ✓ “\| Quality Per Answer \| -0.006 \| -0.015 to 0.002 \| 0.11 \| 3720 \|” |  |

*Why est_28 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E29 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Number of Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 3888 | 0.359 | 0.359 | regression_coefficient | answers |  | [0.213, 0.506] |  | <0.001 |  | participant | p. 22 ✓ “\| Number of Answers \| 0.359 \| 0.213 to 0.506 \| <0.001 \| 3888 \|” |  |

*Why est_29 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### E30 — In Clinical reasoning patient vignettes in the Netherlands, Intervention (Netherlands) versus Control (Netherlands) on Less Obvious Answers, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers | Linear regression conditioning on vignette strata with controls for gender, clinical experience, and prior AI exposure. |  |  |  |  |  |  | 3888 | 0.146 | 0.146 | regression_coefficient | answers |  | [0.106, 0.185] |  | <0.001 |  | participant | p. 22 ✓ “\| Less Obvious Answers \| 0.146 \| 0.106 to 0.185 \| <0.001 \| 3888 \|” |  |

*Why est_30 is the main estimate:* Primary outcomes reported in the main results table for secondary outcomes.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Row 'Cognitively Demanding Case' across all panels: Main effect of the cognitively demanding vignette on clinical reasoning compared to standard vignettes in the control group

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical reasoning patient vignettes in Indonesia" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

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
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 9 ✓) |
| n_arm | 40 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Intervention (Indonesia)" |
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
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Clinical reasoning patient vignettes in Kenya" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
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
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 9 ✓) |
| n_arm | 30 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Intervention (Kenya)" |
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
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Clinical reasoning patient vignettes in the Netherlands" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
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
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants in the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 9 ✓) |
| n_arm | 58 (p. 19 ✓) |
| arm_description | "conduct the clinical reasoning process without support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Intervention (Netherlands)" |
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
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 60 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 191/191.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Diagnostic Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | T1 | C | Diagnostic Steps | full sample |  | main | ✓ |  |  |  | 7.9 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Diagnostic Steps |
| T1 | C |  | Investigative Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | T1 | C | Investigative Steps | full sample |  | main | ✓ |  |  |  | 10.7 |  | 0.004 | Table 2, panel Indonesia, col Intervention: Using LLM, row Investigative Steps |
| T1 | C |  | Management Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | T1 | C | Management Steps | full sample |  | main | ✓ |  |  |  | 15.7 |  | <0.001 | Table 2, panel Indonesia, col Intervention: Using LLM, row Management Steps |
| T1 | C |  | Diagnostic Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Diagnostic Steps | standard vignettes |  | main | ✓ |  |  |  | 7.7 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Investigative Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Investigative Steps | standard vignettes |  | main | ✓ |  |  |  | 10.7 |  | 0.005 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Management Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | T1 | C | Management Steps | standard vignettes |  | main | ✓ |  |  |  | 15.8 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention: Using LLM |
| T1 | C |  | Diagnostic Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Diagnostic Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | 5.8 |  | 0.14 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Investigative Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Investigative Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | -1.4 |  | 1.0 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Management Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | T1 | C | Management Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | -14.1 |  | <0.001 | Table 3, panel Indonesia, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T1 | C |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | T1 | C | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.008 |  | 0.16 | Table 4, panel Indonesia, col Intervention: Using LLM, row Quality Per Answer |
| T1 | C |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | T1 | C | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.491 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Number of Answers |
| T1 | C |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T1 | T1 | C | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.294 |  | <0.001 | Table 4, panel Indonesia, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | C2 |  | Diagnostic Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | T2 | C2 | Diagnostic Steps | full sample |  | main | ✓ |  |  |  | 15.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Diagnostic Steps |
| T2 | C2 |  | Investigative Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | T2 | C2 | Investigative Steps | full sample |  | main | ✓ |  |  |  | 17.1 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Investigative Steps |
| T2 | C2 |  | Management Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | T2 | C2 | Management Steps | full sample |  | main | ✓ |  |  |  | 27.3 |  | <0.001 | Table 2, panel Kenya, col Intervention: Using LLM, row Management Steps |
| T2 | C2 |  | Diagnostic Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Diagnostic Steps | standard vignettes |  | main | ✓ |  |  |  | 14.8 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Investigative Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Investigative Steps | standard vignettes |  | main | ✓ |  |  |  | 16.8 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Management Steps | standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | T2 | C2 | Management Steps | standard vignettes |  | main | ✓ |  |  |  | 27.1 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention: Using LLM |
| T2 | C2 |  | Diagnostic Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Diagnostic Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | 13.2 |  | <0.001 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Investigative Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Investigative Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | 0.5 |  | 1.0 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Management Steps | cognitively demanding case vs standard vignettes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | T2 | C2 | Management Steps | cognitively demanding case vs standard vignettes |  | main | ✓ |  |  |  | -12.1 |  | 0.006 | Table 3, panel Kenya, col Intervention: Using LLM, row Intervention*Cognitively Demanding Case |
| T2 | C2 |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | T2 | C2 | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.002 |  | 0.77 | Table 4, panel Kenya, col Intervention: Using LLM, row Quality Per Answer |
| T2 | C2 |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | T2 | C2 | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.800 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Number of Answers |
| T2 | C2 |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T2 | T2 | C2 | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.259 |  | <0.001 | Table 4, panel Kenya, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | C3 |  | Diagnostic Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | T3 | C3 | Diagnostic Steps | full sample |  | main | ✓ |  |  |  | 1.4 |  | 1.0 | Table 2, panel Netherlands, col Intervention: Using LLM, row Diagnostic Steps |
| T3 | C3 |  | Investigative Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | T3 | C3 | Investigative Steps | full sample |  | main | ✓ |  |  |  | 11.9 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Investigative Steps |
| T3 | C3 |  | Management Steps | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | T3 | C3 | Management Steps | full sample |  | main | ✓ |  |  |  | 12.3 |  | <0.001 | Table 2, panel Netherlands, col Intervention: Using LLM, row Management Steps |
| T3 | C3 |  | Quality Per Answer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | T3 | C3 | Quality Per Answer | full sample |  | main | ✓ |  |  |  | -0.006 |  | 0.11 | Table 4, panel Netherlands, col Intervention: Using LLM, row Quality Per Answer |
| T3 | C3 |  | Number of Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | T3 | C3 | Number of Answers | full sample |  | main | ✓ |  |  |  | 0.359 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Number of Answers |
| T3 | C3 |  | Less Obvious Answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |
| T3 | T3 | C3 | Less Obvious Answers | full sample |  | main | ✓ |  |  |  | 0.146 |  | <0.001 | Table 4, panel Netherlands, col Intervention: Using LLM, row Less Obvious Answers |

### Checks: 17 failing, 38 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 40 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 58 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 50 does not appear in its quote
- **fail** `estimates[est_5]` source_cell_mismatch: effect 10.7 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_6]` source_cell_mismatch: effect 15.8 is not printed in the cited cell “7.7” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_8]` source_cell_mismatch: effect -1.4 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_9]` source_cell_mismatch: effect -14.1 is not printed in the cited cell “5.8” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_14]` source_cell_mismatch: effect 16.8 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_15]` source_cell_mismatch: effect 27.1 is not printed in the cited cell “14.8” (Table 3, row “Intervention: Using LLM”, column “Intervention: Using LLM”)
- **fail** `estimates[est_17]` source_cell_mismatch: effect 0.5 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_18]` source_cell_mismatch: effect -12.1 is not printed in the cited cell “13.2” (Table 3, row “Intervention*Cognitively Demanding Case”, column “Intervention: Using LLM”)
- **fail** `estimates[est_4]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_4, est_5, est_6
- **fail** `estimates[est_7]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_7, est_8, est_9
- **fail** `estimates[est_13]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 1, column 1): est_13, est_14, est_15
- **fail** `estimates[est_16]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): est_16, est_17, est_18
- **warn** `estimates[est_5]` number_not_in_source_row: ci_low = 4.2 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: ci_high = 17.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: p_value = 0.005 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: ci_low = 8.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: ci_high = 22.9 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: ci_low = -7.1 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: ci_high = 4.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: p_value = 1.0 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: ci_low = -21.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: ci_high = -6.8 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: ci_low = 10.1 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: ci_high = 23.6 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: ci_low = 19.8 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: ci_high = 34.4 is not in the cited row “Intervention: Using LLM” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: ci_low = -5.4 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: ci_high = 6.3 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: p_value = 1.0 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: ci_low = -19.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: ci_high = -4.6 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: p_value = 0.006 is not in the cited row “Intervention*Cognitively Demanding Case” nor its SE row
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
- **warn** `estimates[4]` cell_text_mismatch: cell_as_printed '10.7' differs from the transcribed cell '7.7'
- **warn** `estimates[5]` cell_text_mismatch: cell_as_printed '15.8' differs from the transcribed cell '7.7'
- **warn** `estimates[7]` cell_text_mismatch: cell_as_printed '-1.4' differs from the transcribed cell '5.8'
- **warn** `estimates[8]` cell_text_mismatch: cell_as_printed '-14.1' differs from the transcribed cell '5.8'
- **warn** `estimates[13]` cell_text_mismatch: cell_as_printed '16.8' differs from the transcribed cell '14.8'
- **warn** `estimates[14]` cell_text_mismatch: cell_as_printed '27.1' differs from the transcribed cell '14.8'
- **warn** `estimates[16]` cell_text_mismatch: cell_as_printed '0.5' differs from the transcribed cell '13.2'
- **warn** `estimates[17]` cell_text_mismatch: cell_as_printed '-12.1' differs from the transcribed cell '13.2'

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 6 of 6
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 10 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 12/12, arms 48/48
- design cells over 0 runs and the primary: 71 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[3]`: estimate est_2: run r2 gives p_value=None
- `tasks[0].results[9]`: estimate est_5: run r2 gives p_value=None
- `tasks[0].results[13]`: estimate est_7: run r2 gives p_value=None
- `tasks[0].results[15]`: estimate est_8: run r2 gives p_value=None
- `tasks[0].results[19]`: estimate est_22: run r2 gives p_value=None
- `tasks[1].results[15]`: estimate est_17: run r2 gives p_value=None
- `tasks[1].results[17]`: estimate est_18: run r2 gives p_value=None
- `tasks[1].results[19]`: estimate est_25: run r2 gives p_value=None
- `tasks[2].results[1]`: estimate est_19: run r2 gives p_value=None
- `tasks[2].results[7]`: estimate est_28: run r2 gives p_value=None
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
