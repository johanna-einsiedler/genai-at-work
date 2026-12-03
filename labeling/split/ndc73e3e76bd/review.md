# Split extraction, a trial — Human-AI Collaborative Game Testing with Vision Language Models (ndc73e3e76bd)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 89,321 input and 92,374 output tokens, about $1.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Game defect identification | Participants evaluate 40 game screenshots across four experimental conditions to identify up to two defects per screenshot among graphical, UI, consistency, and physics categories. | 276 human participants | p. 4 ✓ “Each test case involved the identification of defects from game images, with participants required to identify up to two defects per case.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Manual (No Knowledge, No AI) | Participants relied solely on observation without any detailed defect information or AI assistance. | 276 human participants | 276 | p. 4 ✓ “A total of 276 human participants were recruited via an online platform” | p. 4 ✓ “No Knowledge, No AI Assistance (Manual): Participants relied solely on observation without any detailed defect information or AI assistance.” |
| C2 | T1 | yes | placebo_tool | KA (Knowledge, No AI) | Participants were provided with detailed explanations of potential defects identified by the AI, along with game design documentation, but without direct AI assistance during execution. | 276 human participants | 276 | p. 4 ✓ “A total of 276 human participants were recruited via an online platform” | p. 4 ✓ “Knowledge, No AI Assistance (KA): Participants were provided with detailed explanations of potential defects identified by the AI, along with game design documentation related to the test cases.” |
| T1 | T1 |  |  | AIA (No Knowledge, With AI) | Participants used the AI system for defect identification but did not have access to detailed defect information or game design documentation. | 276 human participants | 276 | p. 4 ✓ “A total of 276 human participants were recruited via an online platform” | p. 4 ✓ “No Knowledge, With AI Assistance (AIA): Participants used the AI system for defect identification but did not have access to detailed defect information or game design documentation.” |
| T2 | T1 |  |  | KA+AIA (Knowledge, With AI) | Participants had both the AI system’s assistance and access to detailed explanations of potential defects, as well as game design documentation. | 276 human participants | 276 | p. 4 ✓ “A total of 276 human participants were recruited via an online platform” | p. 4 ✓ “Knowledge, With AI Assistance (KA+AIA): Participants had both the AI system’s assistance and access to detailed explanations of potential defects, as well as game design documentation for the test cases.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Defect detection accuracy | Percentage | up | performance | pass_rate | productivity_quality | worker | Participants were scored up to 10 points per test case, 5 per correctly identified defect, which was converted to an average percentage accuracy rate. | p. 4 ✓ “Participants were scored based on their ability to correctly identify defects within each test case. The scoring system was designed to allocate a maximum of 10 points” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for full sample | p. 6 ✓ “To evaluate the impact of AI assistance and knowledge provision on defect detection accuracy, we compared participants’ performance across the four experimental conditions” |
| E2 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for full sample | p. 6 ✓ “To evaluate the impact of AI assistance and knowledge provision on defect detection accuracy, we compared participants’ performance across the four experimental conditions” |
| E3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Fig. 3 | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for full sample | p. 6 ✓ “To evaluate the impact of AI assistance and knowledge provision on defect detection accuracy, we compared participants’ performance across the four experimental conditions” |
| E4 | T1 | T2 vs T1 | O1 | full sample |  | ai_variant |  | Fig. 3 | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for full sample | p. 6 ✓ “To evaluate the impact of AI assistance and knowledge provision on defect detection accuracy, we compared participants’ performance across the four experimental conditions” |
| E5 | T1 | T1 vs C | O1 | Gaming Experience: No |  | ai_vs_no_ai |  |  | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: No | p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI” |
| E6 | T1 | T2 vs C2 | O1 | Gaming Experience: No |  | ai_vs_no_ai |  |  | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: No | p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI” |
| E7 | T1 | T1 vs C | O1 | Gaming Experience: Yes |  | ai_vs_no_ai |  |  | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: Yes | p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI” |
| E8 | T1 | T2 vs C2 | O1 | Gaming Experience: Yes |  | ai_vs_no_ai |  |  | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: Yes | p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI” |
| E9 | T1 | T1 vs C | O1 | Low Visibility (LV) |  | ai_vs_no_ai |  | Table III | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E10 | T1 | T2 vs C2 | O1 | Low Visibility (LV) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E11 | T1 | T2 vs C | O1 | Low Visibility (LV) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E12 | T1 | T2 vs T1 | O1 | Low Visibility (LV) |  | ai_variant |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Low Visibility (LV) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E13 | T1 | T1 vs C | O1 | Multiple Defects (MD) |  | ai_vs_no_ai |  | Table III | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E14 | T1 | T2 vs C2 | O1 | Multiple Defects (MD) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E15 | T1 | T2 vs C | O1 | Multiple Defects (MD) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E16 | T1 | T2 vs T1 | O1 | Multiple Defects (MD) |  | ai_variant |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Multiple Defects (MD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E17 | T1 | T1 vs C | O1 | Subtle Defects (SD) |  | ai_vs_no_ai |  | Table III | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E18 | T1 | T2 vs C2 | O1 | Subtle Defects (SD) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E19 | T1 | T2 vs C | O1 | Subtle Defects (SD) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E20 | T1 | T2 vs T1 | O1 | Subtle Defects (SD) |  | ai_variant |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Subtle Defects (SD) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E21 | T1 | T1 vs C | O1 | Ambiguous Boundaries (AB) |  | ai_vs_no_ai |  | Table III | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E22 | T1 | T2 vs C2 | O1 | Ambiguous Boundaries (AB) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E23 | T1 | T2 vs C | O1 | Ambiguous Boundaries (AB) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E24 | T1 | T2 vs T1 | O1 | Ambiguous Boundaries (AB) |  | ai_variant |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Ambiguous Boundaries (AB) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E25 | T1 | T1 vs C | O1 | Other Challenging Conditions (Others) |  | ai_vs_no_ai |  | Table III | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E26 | T1 | T2 vs C2 | O1 | Other Challenging Conditions (Others) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E27 | T1 | T2 vs C | O1 | Other Challenging Conditions (Others) |  | ai_vs_no_ai |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E28 | T1 | T2 vs T1 | O1 | Other Challenging Conditions (Others) |  | ai_variant |  | Table III | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Other Challenging Conditions (Others) | p. 7 ✓ “To further assess the value of AI assistance, we analyzed participants’ accuracy in identifying defects under challenging conditions” |
| E29 | T1 | T1 vs C | O1 | Descriptive Errors (DE) |  | ai_vs_no_ai |  | Table IV | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E30 | T1 | T2 vs C2 | O1 | Descriptive Errors (DE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E31 | T1 | T2 vs C | O1 | Descriptive Errors (DE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E32 | T1 | T2 vs T1 | O1 | Descriptive Errors (DE) |  | ai_variant |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Descriptive Errors (DE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E33 | T1 | T1 vs C | O1 | Judgment Errors (JE) |  | ai_vs_no_ai |  | Table IV | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E34 | T1 | T2 vs C2 | O1 | Judgment Errors (JE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E35 | T1 | T2 vs C | O1 | Judgment Errors (JE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E36 | T1 | T2 vs T1 | O1 | Judgment Errors (JE) |  | ai_variant |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Judgment Errors (JE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E37 | T1 | T1 vs C | O1 | Correct Description, Judgment Error (CDJE) |  | ai_vs_no_ai |  | Table IV | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E38 | T1 | T2 vs C2 | O1 | Correct Description, Judgment Error (CDJE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E39 | T1 | T2 vs C | O1 | Correct Description, Judgment Error (CDJE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E40 | T1 | T2 vs T1 | O1 | Correct Description, Judgment Error (CDJE) |  | ai_variant |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E41 | T1 | T1 vs C | O1 | Both Description and Judgment Errors (DEJE) |  | ai_vs_no_ai |  | Table IV | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E42 | T1 | T2 vs C2 | O1 | Both Description and Judgment Errors (DEJE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E43 | T1 | T2 vs C | O1 | Both Description and Judgment Errors (DEJE) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E44 | T1 | T2 vs T1 | O1 | Both Description and Judgment Errors (DEJE) |  | ai_variant |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E45 | T1 | T1 vs C | O1 | Other AI Errors (Others) |  | ai_vs_no_ai |  | Table IV | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E46 | T1 | T2 vs C2 | O1 | Other AI Errors (Others) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E47 | T1 | T2 vs C | O1 | Other AI Errors (Others) |  | ai_vs_no_ai |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E48 | T1 | T2 vs T1 | O1 | Other AI Errors (Others) |  | ai_variant |  | Table IV | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Other AI Errors (Others) | p. 8 ✓ “We analyzed the impact of AI descriptive errors (DE), judgment errors (JE), cases with correct description but judgment errors (CDJE), and cases with both description and judgment errors” |
| E49 | T1 | T1 vs C | O1 | False Negative Detections (FND) |  | ai_vs_no_ai |  | Table V | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E50 | T1 | T2 vs C2 | O1 | False Negative Detections (FND) |  | ai_vs_no_ai |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E51 | T1 | T2 vs C | O1 | False Negative Detections (FND) |  | ai_vs_no_ai |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E52 | T1 | T2 vs T1 | O1 | False Negative Detections (FND) |  | ai_variant |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for False Negative Detections (FND) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E53 | T1 | T1 vs C | O1 | False Positive Detections (FPD) |  | ai_vs_no_ai |  | Table V | In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E54 | T1 | T2 vs C2 | O1 | False Positive Detections (FPD) |  | ai_vs_no_ai |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E55 | T1 | T2 vs C | O1 | False Positive Detections (FPD) |  | ai_vs_no_ai |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |
| E56 | T1 | T2 vs T1 | O1 | False Positive Detections (FPD) |  | ai_variant |  | Table V | In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for False Positive Detections (FPD) | p. 8 ✓ “We examined how AI hallucinations affected participant accuracy, focusing on false negative detections (FND) and false positive detections (FPD). Table V summarizes the results.” |

## b. The exhibits as printed

### Table I (p. 4) — DEMOGRAPHICS OF HUMAN PARTICIPANTS

Cells found on the page: 14/14 (table_cells).

|  | M(SD) or n(%) |
|---|---|
| Age |  |
| Under 18 | 1(0.4%) |
| 18–24 years | 153 (55.4%) |
| 25–30 years | 104 (37.7%) |
| Over 30 years | 18 (6.5%) |
| Gaming Experience |  |
| Yes | 269 (97.5%) |
| No | 7 (2.5%) |
| Education Level |  |
| High School or below | 17 (6.2%) |
| Associate Degree | 84(30.4%) |
| Bachelor’s Degree | 160 (58%) |
| Master’s Degree or above | 15 (5.4%) |

### Table II (p. 5) — CLASSIFICATION AND DEFINITIONS OF GAME BUGS

Cells found on the page: 4/4 (table_cells).

| Category | Bug Type | Definition | References |
|---|---|---|---|
| Graphical Rendering Errors | Missing Textures | Failure of texture assets to load properly, leading to objects being rendered with placeholder colors or default textures. | [28], [45], [33], [49], [34], [53] |
|  | Lighting/Shadow Artifacts | Anomalies in lighting or shadow calculations, such as inaccurate shadow placement or improper light distribution, affecting scene realism. |  |
|  | Clipping Issues | Objects that intersect or pass through other objects or environmental boundaries, violating expected spatial constraints (e.g., objects passing through walls). |  |
|  | Resolution or Scaling Anomalies | Visual distortion due to incorrect game resolution or object scaling, leading to blurry textures or disproportionate object sizes. |  |
|  | Texture Tiling Artifacts | Visual seams or repetition artifacts when the same texture is tiled across large surfaces, disrupting visual continuity. |  |
| User Interface (UI) Errors | UI Element Overlap | Overlapping or improperly aligned UI elements (e.g., buttons, text), resulting in reduced clarity and hindered user interaction. | [34], [49] |
|  | Display Artifacts | Rendering issues within the UI, such as misaligned elements or text, negatively affecting interface usability and information accessibility. |  |
| Scene and Object Consistency Errors | Missing or Deformed Objects | Incomplete or improperly rendered in-game objects, leading to visual deformities or missing elements within the game environment. | [6], [46], [10] |
|  | Scene Loading Errors | Incomplete or misaligned loading of the game environment, such as unrendered terrain or structures, resulting in visual dissonance. |  |
| Object and Physics Behavior Errors | Abnormal Object Movement | Unnatural object or character movement, such as erratic position shifts or paths that contradict expected physical behavior. | [49], [15] |
|  | Physics Engine Errors | Errors in the physics simulation, where objects behave contrary to physical laws, such as passing through solid objects or bouncing incorrectly. |  |
| No Bug | N/A | The game environment functions as expected with no detectable graphical, UI, consistency, or physics-related issues. | N/A |

### Table III (p. 7) — ACCURACY OF AI-ASSISTED SYSTEMS UNDER CHALLENGING CONDITIONS

Cells found on the page: 20/20 (table_cells).

|  | Manual (%) | AIA (%) | KA (%) | KA+AIA (%) |
|---|---|---|---|---|
| LV | 42.4 | 71.6 | 47.0 | 65.3 |
| MD | 44.0 | 67.9 | 48.3 | 65.6 |
| SD | 36.6 | 54.7 | 46.5 | 62.3 |
| AB | 36.2 | 65.4 | 46.6 | 72.9 |
| Others | 41.3 | 62.9 | 43.0 | 64.5 |

### Table IV (p. 8) — IMPACT OF AI ERROR INFORMATION ON HUMAN PARTICIPANTS

Cells found on the page: 20/20 (table_cells).

|  | Manual (%) | AIA (%) | KA (%) | KA+AIA (%) |
|---|---|---|---|---|
| DE | 41.5 | 35.2 | 38.2 | 44.5 |
| JE | 32.2 | 20.3 | 27.0 | 27.4 |
| CDJE | 37.0 | 51.7 | 25.5 | 54.6 |
| DEJE | 30.6 | 9.8 | 27.5 | 18.4 |
| Others | 41.3 | 68.0 | 45.5 | 68.5 |

### Table V (p. 8) — ACCURACY WHEN AI HALLUCINATES BUGS

Cells found on the page: 8/8 (table_cells).

|  | Manual (%) | AIA (%) | KA (%) | KA+AIA (%) |
|---|---|---|---|---|
| FND | 34.8 | 24.6 | 27.4 | 35.7 |
| FPD | 27.3 | 26.3 | 21.5 | 21.8 |

### Fig. 1 (p. 3) — Traditional Game Testing Workflow (Simplified)

Flowchart of a traditional game testing workflow.

### Fig. 2 (p. 3) — AI-Assisted Game Testing Workflow (Simplified)

Flowchart of an AI-assisted game testing workflow.

### Fig. 3 (p. 7) — Test accuracy distribution. This image illustrates the maximum, average, upper quartile, median, lower quartile, and minimum accuracies of participants under different testing conditions.

Box plots showing the distribution of test accuracy percentages across different testing conditions, grouped by AI and Knowledge presence.

| label | value |
|---|---|
| Accuracy (%) | 0 |
| Accuracy (%) | 20 |
| Accuracy (%) | 40 |
| Accuracy (%) | 60 |
| Accuracy (%) | 80 |
| Accuracy (%) | 100 |
| Accuracy (%) | 120 |

Numbers found on the page: 7/7.

### Numbers stated in the text

- p. 3 ✓ “The system’s performance metrics include the accuracy of visual descriptions and defect identifications, with an 87.5% accuracy rate for scene descriptions and a 97.1% accuracy rate for defect detection under controlled conditions.” — AI baseline performance metrics.
- p. 3 ✓ “The experiment involved a total of 800 test cases, divided equally across four experimental conditions: No Knowledge, No AI Assistance (Manual); Knowledge, No AI Assistance (KA); No Knowledge, With AI Assistance (AIA); and Knowledge, With AI Assistance (KA+AIA).” — Total number of test cases and experimental conditions.
- p. 3 ✓ “Each condition consisted of 200 test cases, and each participant took a total of 40 random cases—10 from each condition.” — Distribution of test cases among conditions and participants.
- p. 4 ✓ “While most test cases contains at least one defect to be identifies, around 10% of all cases are bug-free.” — Proportion of bug-free test cases.
- p. 4 ✓ “The scoring system was designed to allocate a maximum of 10 points per test case, with 5 points awarded for each correctly identified defect.” — Scoring system criteria for identified defects.
- p. 4 ✓ “Therefore, each participant could score a maximum of 400 points, with the average score recorded as 211 points and the highest as 395.” — Maximum, average, and highest total scores per participant.
- p. 4 ✓ “A total of 276 human participants were recruited via an online platform, with the average test duration being 6 minutes and 5 seconds.” — Total number of human participants and average test duration.
- p. 4 ✓ “Among the participants, 55.4% were between 18 and 24 years old, and 97.5% reported prior gaming experience.” — Age demographic and prior gaming experience of participants.
- p. 4 ✓ “Participants evaluated 10 randomly assigned game screenshots in each of the four conditions (Manual, KA, AIA, KA+AIA), following a predefined sequence.” — Number of screenshots evaluated per condition.
- p. 5 ✓ “Therefore, any response time under 300 seconds was considered indicative of insufficient engagement.” — Exclusion criterion based on minimum response time.
- p. 5 ✓ “A minimum threshold of 300 seconds was established, and all records falling below this threshold were excluded.” — Exclusion of records falling below the minimum time threshold.
- p. 5 ✓ “Records with absolute Z-scores greater than 3 were classified as outliers and removed.” — Outlier definition and exclusion based on Z-score.
- p. 6 ✓ “Specifically, participants in the AIA condition achieved an average accuracy of 62.7%, compared to 41.3% in the Manual condition—a statistically significant increase (p <0.001).” — Improvement in accuracy when using AI assistance.
- p. 6 ✓ “When AI assistance was combined with knowledge provision (KA+AIA), the average accuracy further increased to 64.4%.” — Accuracy in the condition combining AI assistance and knowledge provision.
- p. 6 ✓ “Interestingly, while knowledge provision alone (KA) improved average accuracy to 43.8% compared to the Manual condition, this difference was not statistically significant (p= 0.127).” — Effectiveness of knowledge provision without AI assistance.
- p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI when no extra knowledge was provided (AIA vs. Manual).” — Accuracy boost for participants without gaming experience.
- p. 7 ✓ “However, with the addition of knowledge, accuracy decreased to 59.3% with AI and 35.0% without AI (KA+AIA vs. KA).” — Effect of knowledge provision on participants without gaming experience.
- p. 7 ✓ “Due to the small sample size of 7 participants in this group, these findings are not statistically significant.” — Sample size for non-gamer participants.
- p. 7 ✓ “In low-visibility conditions, manual testers achieved an accuracy of 42.4%, indicating the difficulty of detecting defects when visibility is compromised.” — Accuracy of manual testers under low-visibility conditions.
- p. 7 ✓ “AI assistance substantially improved accuracy to 71.6% in the AIA condition (p <0.001 compared to Manual), demonstrating AI’s effectiveness in processing visual information that may be challenging for humans.” — AI assistance accuracy in low-visibility conditions.
- p. 7 ✓ “However, the KA+AIA condition saw a slightly lower accuracy of 65.3%, suggesting that additional knowledge may not significantly enhance performance in conjunction with AI assistance under low-visibility conditions, possibly due to information overload or cognitive interference.” — Accuracy of combined AI assistance and knowledge in low visibility.
- p. 7 ✓ “When test cases contained multiple defects, manual testers achieved 44.0% accuracy.” — Manual tester accuracy in detecting multiple defects.
- p. 7 ✓ “AI assistance again led to a significant improvement, with 67.9% accuracy in the AIA condition (p <0.001).” — AI assistance accuracy in detecting multiple defects.
- p. 7 ✓ “The KA+AIA condition achieved 65.6% accuracy, comparable to the AIA condition.” — Accuracy of combined AI and knowledge for multiple defects.
- p. 7 ✓ “Detecting subtle defects proved challenging for manual testers, with an accuracy of 36.6%.” — Manual tester accuracy in detecting subtle defects.
- p. 7 ✓ “AI assistance improved accuracy to 54.7% in the AIA condition (p <0.001), and further to 62.3% in the KA+AIA condition.” — Accuracy improvements from AI assistance and knowledge on subtle defects.
- p. 7 ✓ “In cases with ambiguous defect boundaries, manual testers had the lowest accuracy (36.2%).” — Manual tester accuracy for ambiguous defect boundaries.
- p. 8 ✓ “In cases where the AI provided incorrect scene descriptions, participant accuracy decreased in the AIA condition (35.2%) compared to the Manual condition (41.5%).” — Impact of AI descriptive errors on participant accuracy.
- p. 8 ✓ “However, in the KA+AIA condition, accuracy improved to 44.5%, indicating that access to detailed knowledge helps participants identify and correct AI descriptive errors.” — Mitigation of AI descriptive errors using knowledge provision.
- p. 8 ✓ “When the AI misclassified defects, participant accuracy was significantly lower in the AIA condition (20.3%) compared to the Manual condition (32.2%), highlighting the potential for AI judgment errors to mislead testers.” — Negative impact of AI judgment errors on tester accuracy.
- p. 8 ✓ “The KA+AIA condition showed a slight improvement (27.4%), suggesting that knowledge provision partially mitigates the impact of AI judgment errors by enabling testers to critically assess AI outputs.” — Effect of knowledge provision on mitigating AI judgment errors.
- p. 8 ✓ “In scenarios where the AI provided accurate descriptions but incorrect defect judgments, participants in the AIA condition achieved higher accuracy (51.7%) than in the Manual condition (37.0%).” — Accuracy when AI correctly describes but misjudges defects.
- p. 8 ✓ “The highest accuracy was observed in the KA+AIA condition (54.6%), reinforcing the benefit of combining AI assistance with knowledge provision.” — Optimal accuracy achieved in instances of correct description but judgment error.
- p. 8 ✓ “When the AI made both descriptive and judgment errors, participant accuracy was notably low in the AIA condition (9.8%), significantly lower than in the Manual condition (30.6%).” — Impact of compounded AI errors (description and judgment) on accuracy.
- p. 8 ✓ “The KA+AIA condition showed some improvement (18.4%), indicating that knowledge provision can help testers identify and correct AI errors to some extent.” — Mitigation of combined AI errors using knowledge provision.
- p. 8 ✓ “In cases where the AI failed to detect actual defects, participants in the AIA condition had lower accuracy (24.6%) compared to the Manual condition (34.8%).” — Negative impact of false negative AI detections.
- p. 8 ✓ “However, the KA+AIA condition showed an accuracy of 35.7%, similar to the Manual condition, suggesting that knowledge provision helps participants compensate for AI’s false negatives by relying on their own judgment informed by detailed information.” — Compensation for false negatives using knowledge provision.
- p. 8 ✓ “The Manual condition achieved slightly higher accuracy (27.3%) compared to the AIA (26.3%) and KA+AIA (21.8%) conditions.” — Comparison of accuracy across conditions given false positive detections.

## c. The estimates mapped to the estimands

### E1 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Difference in means |  | 41.3 |  |  | 62.7 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 6 ✓ “Specifically, participants in the AIA condition achieved an average accuracy of 62.7%, compared to 41.3% in the Manual condition—a statistically significant increase (p <0.001).” |  |

*Why est_E1 is the main estimate:* Main full-sample estimate reported in text (Fig 3 prints no numbers).

### E2 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Difference in means |  | 43.8 |  |  | 64.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “When AI assistance was combined with knowledge provision (KA+AIA), the average accuracy further increased to 64.4%.” |  |

*Why est_E2 is the main estimate:* Main full-sample estimate reported in text.

### E3 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Difference in means |  | 41.3 |  |  | 64.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “When AI assistance was combined with knowledge provision (KA+AIA), the average accuracy further increased to 64.4%.” |  |

*Why est_E3 is the main estimate:* Main full-sample estimate reported in text.

### E4 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Difference in means |  | 62.7 |  |  | 64.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “When AI assistance was combined with knowledge provision (KA+AIA), the average accuracy further increased to 64.4%.” |  |

*Why est_E4 is the main estimate:* Main full-sample estimate reported in text.

### E5 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: No

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Difference in means |  | 45.7 |  |  | 61.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Participants without prior gaming experience showed a similar boost in accuracy from AI assistance, achieving 61.4% with AI and 45.7% without AI when no extra knowledge was provided (AIA vs. Manual).” |  |

*Why est_E5 is the main estimate:* Subgroup check reported in text.

### E6 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: No

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Difference in means |  | 35.0 |  |  | 59.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “However, with the addition of knowledge, accuracy decreased to 59.3% with AI and 35.0% without AI (KA+AIA vs. KA).” |  |

*Why est_E6 is the main estimate:* Subgroup check reported in text.

### E7 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: Yes

*No estimate mapped.*

### E8 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Gaming Experience: Yes

*No estimate mapped.*

### E9 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table III, col AIA (%), row LV | Difference in means |  | 42.4 |  |  | 71.6 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 7 ✓ “LV \| 42.4 \| 71.6 \| 47.0 \| 65.3” | p. 7 ✓ “AI assistance substantially improved accuracy to 71.6% in the AIA condition (p <0.001 compared to Manual)” |

*Why est_E9 is the main estimate:* Subgroup check reported in table.

### E10 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table III, col KA+AIA (%), row LV | Difference in means |  | 47.0 |  |  | 65.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “LV \| 42.4 \| 71.6 \| 47.0 \| 65.3” | p. 7 ✓ “However, the KA+AIA condition saw a slightly lower accuracy of 65.3%” |

*Why est_E10 is the main estimate:* Subgroup check reported in table.

### E11 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Low Visibility (LV)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table III, col KA+AIA (%), row LV | Difference in means |  | 42.4 |  |  | 65.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “LV \| 42.4 \| 71.6 \| 47.0 \| 65.3” |  |

*Why est_E11 is the main estimate:* Subgroup check reported in table.

### E12 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Low Visibility (LV)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table III, col KA+AIA (%), row LV | Difference in means |  | 71.6 |  |  | 65.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “LV \| 42.4 \| 71.6 \| 47.0 \| 65.3” |  |

*Why est_E12 is the main estimate:* Subgroup check reported in table.

### E13 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table III, col AIA (%), row MD | Difference in means |  | 44.0 |  |  | 67.9 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 7 ✓ “MD \| 44.0 \| 67.9 \| 48.3 \| 65.6” | p. 7 ✓ “AI assistance again led to a significant improvement, with 67.9% accuracy in the AIA condition (p <0.001).” |

*Why est_E13 is the main estimate:* Subgroup check reported in table.

### E14 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table III, col KA+AIA (%), row MD | Difference in means |  | 48.3 |  |  | 65.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “MD \| 44.0 \| 67.9 \| 48.3 \| 65.6” | p. 7 ✓ “The KA+AIA condition achieved 65.6% accuracy, comparable to the AIA condition.” |

*Why est_E14 is the main estimate:* Subgroup check reported in table.

### E15 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Multiple Defects (MD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table III, col KA+AIA (%), row MD | Difference in means |  | 44.0 |  |  | 65.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “MD \| 44.0 \| 67.9 \| 48.3 \| 65.6” |  |

*Why est_E15 is the main estimate:* Subgroup check reported in table.

### E16 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Multiple Defects (MD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table III, col KA+AIA (%), row MD | Difference in means |  | 67.9 |  |  | 65.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “MD \| 44.0 \| 67.9 \| 48.3 \| 65.6” |  |

*Why est_E16 is the main estimate:* Subgroup check reported in table.

### E17 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table III, col AIA (%), row SD | Difference in means |  | 36.6 |  |  | 54.7 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 7 ✓ “SD \| 36.6 \| 54.7 \| 46.5 \| 62.3” | p. 7 ✓ “AI assistance improved accuracy to 54.7% in the AIA condition (p <0.001), and further to 62.3% in the KA+AIA condition.” |

*Why est_E17 is the main estimate:* Subgroup check reported in table.

### E18 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table III, col KA+AIA (%), row SD | Difference in means |  | 46.5 |  |  | 62.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “SD \| 36.6 \| 54.7 \| 46.5 \| 62.3” | p. 7 ✓ “AI assistance improved accuracy to 54.7% in the AIA condition (p <0.001), and further to 62.3% in the KA+AIA condition.” |

*Why est_E18 is the main estimate:* Subgroup check reported in table.

### E19 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Subtle Defects (SD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table III, col KA+AIA (%), row SD | Difference in means |  | 36.6 |  |  | 62.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “SD \| 36.6 \| 54.7 \| 46.5 \| 62.3” |  |

*Why est_E19 is the main estimate:* Subgroup check reported in table.

### E20 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Subtle Defects (SD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table III, col KA+AIA (%), row SD | Difference in means |  | 54.7 |  |  | 62.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “SD \| 36.6 \| 54.7 \| 46.5 \| 62.3” |  |

*Why est_E20 is the main estimate:* Subgroup check reported in table.

### E21 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table III, col AIA (%), row AB | Difference in means |  | 36.2 |  |  | 65.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AB \| 36.2 \| 65.4 \| 46.6 \| 72.9” |  |

*Why est_E21 is the main estimate:* Subgroup check reported in table.

### E22 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table III, col KA+AIA (%), row AB | Difference in means |  | 46.6 |  |  | 72.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AB \| 36.2 \| 65.4 \| 46.6 \| 72.9” |  |

*Why est_E22 is the main estimate:* Subgroup check reported in table.

### E23 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Ambiguous Boundaries (AB)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table III, col KA+AIA (%), row AB | Difference in means |  | 36.2 |  |  | 72.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AB \| 36.2 \| 65.4 \| 46.6 \| 72.9” |  |

*Why est_E23 is the main estimate:* Subgroup check reported in table.

### E24 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Ambiguous Boundaries (AB)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table III, col KA+AIA (%), row AB | Difference in means |  | 65.4 |  |  | 72.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AB \| 36.2 \| 65.4 \| 46.6 \| 72.9” |  |

*Why est_E24 is the main estimate:* Subgroup check reported in table.

### E25 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table III, col AIA (%), row Others | Difference in means |  | 41.3 |  |  | 62.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Others \| 41.3 \| 62.9 \| 43.0 \| 64.5” |  |

*Why est_E25 is the main estimate:* Subgroup check reported in table.

### E26 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table III, col KA+AIA (%), row Others | Difference in means |  | 43.0 |  |  | 64.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Others \| 41.3 \| 62.9 \| 43.0 \| 64.5” |  |

*Why est_E26 is the main estimate:* Subgroup check reported in table.

### E27 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other Challenging Conditions (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table III, col KA+AIA (%), row Others | Difference in means |  | 41.3 |  |  | 64.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Others \| 41.3 \| 62.9 \| 43.0 \| 64.5” |  |

*Why est_E27 is the main estimate:* Subgroup check reported in table.

### E28 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Other Challenging Conditions (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table III, col KA+AIA (%), row Others | Difference in means |  | 62.9 |  |  | 64.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Others \| 41.3 \| 62.9 \| 43.0 \| 64.5” |  |

*Why est_E28 is the main estimate:* Subgroup check reported in table.

### E29 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table IV, col AIA (%), row DE | Difference in means |  | 41.5 |  |  | 35.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DE \| 41.5 \| 35.2 \| 38.2 \| 44.5” | p. 8 ✓ “In cases where the AI provided incorrect scene descriptions, participant accuracy decreased in the AIA condition (35.2%) compared to the Manual condition (41.5%).” |

*Why est_E29 is the main estimate:* Subgroup check reported in table.

### E30 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table IV, col KA+AIA (%), row DE | Difference in means |  | 38.2 |  |  | 44.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DE \| 41.5 \| 35.2 \| 38.2 \| 44.5” | p. 8 ✓ “However, in the KA+AIA condition, accuracy improved to 44.5%” |

*Why est_E30 is the main estimate:* Subgroup check reported in table.

### E31 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Descriptive Errors (DE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | Table IV, col KA+AIA (%), row DE | Difference in means |  | 41.5 |  |  | 44.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DE \| 41.5 \| 35.2 \| 38.2 \| 44.5” |  |

*Why est_E31 is the main estimate:* Subgroup check reported in table.

### E32 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Descriptive Errors (DE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32 | main | Table IV, col KA+AIA (%), row DE | Difference in means |  | 35.2 |  |  | 44.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DE \| 41.5 \| 35.2 \| 38.2 \| 44.5” |  |

*Why est_E32 is the main estimate:* Subgroup check reported in table.

### E33 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | Table IV, col AIA (%), row JE | Difference in means |  | 32.2 |  |  | 20.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “JE \| 32.2 \| 20.3 \| 27.0 \| 27.4” | p. 8 ✓ “When the AI misclassified defects, participant accuracy was significantly lower in the AIA condition (20.3%) compared to the Manual condition (32.2%)” |

*Why est_E33 is the main estimate:* Subgroup check reported in table.

### E34 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | Table IV, col KA+AIA (%), row JE | Difference in means |  | 27.0 |  |  | 27.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “JE \| 32.2 \| 20.3 \| 27.0 \| 27.4” | p. 8 ✓ “The KA+AIA condition showed a slight improvement (27.4%)” |

*Why est_E34 is the main estimate:* Subgroup check reported in table.

### E35 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Judgment Errors (JE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35 | main | Table IV, col KA+AIA (%), row JE | Difference in means |  | 32.2 |  |  | 27.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “JE \| 32.2 \| 20.3 \| 27.0 \| 27.4” |  |

*Why est_E35 is the main estimate:* Subgroup check reported in table.

### E36 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Judgment Errors (JE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36 | main | Table IV, col KA+AIA (%), row JE | Difference in means |  | 20.3 |  |  | 27.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “JE \| 32.2 \| 20.3 \| 27.0 \| 27.4” |  |

*Why est_E36 is the main estimate:* Subgroup check reported in table.

### E37 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37 | main | Table IV, col AIA (%), row CDJE | Difference in means |  | 37.0 |  |  | 51.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “CDJE \| 37.0 \| 51.7 \| 25.5 \| 54.6” | p. 8 ✓ “In scenarios where the AI provided accurate descriptions but incorrect defect judgments, participants in the AIA condition achieved higher accuracy (51.7%) than in the Manual condition (37.0%).” |

*Why est_E37 is the main estimate:* Subgroup check reported in table.

### E38 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38 | main | Table IV, col KA+AIA (%), row CDJE | Difference in means |  | 25.5 |  |  | 54.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “CDJE \| 37.0 \| 51.7 \| 25.5 \| 54.6” | p. 8 ✓ “The highest accuracy was observed in the KA+AIA condition (54.6%)” |

*Why est_E38 is the main estimate:* Subgroup check reported in table.

### E39 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39 | main | Table IV, col KA+AIA (%), row CDJE | Difference in means |  | 37.0 |  |  | 54.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “CDJE \| 37.0 \| 51.7 \| 25.5 \| 54.6” |  |

*Why est_E39 is the main estimate:* Subgroup check reported in table.

### E40 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Correct Description, Judgment Error (CDJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40 | main | Table IV, col KA+AIA (%), row CDJE | Difference in means |  | 51.7 |  |  | 54.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “CDJE \| 37.0 \| 51.7 \| 25.5 \| 54.6” |  |

*Why est_E40 is the main estimate:* Subgroup check reported in table.

### E41 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | Table IV, col AIA (%), row DEJE | Difference in means |  | 30.6 |  |  | 9.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DEJE \| 30.6 \| 9.8 \| 27.5 \| 18.4” | p. 8 ✓ “When the AI made both descriptive and judgment errors, participant accuracy was notably low in the AIA condition (9.8%), significantly lower than in the Manual condition (30.6%).” |

*Why est_E41 is the main estimate:* Subgroup check reported in table.

### E42 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42 | main | Table IV, col KA+AIA (%), row DEJE | Difference in means |  | 27.5 |  |  | 18.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DEJE \| 30.6 \| 9.8 \| 27.5 \| 18.4” | p. 8 ✓ “The KA+AIA condition showed some improvement (18.4%)” |

*Why est_E42 is the main estimate:* Subgroup check reported in table.

### E43 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43 | main | Table IV, col KA+AIA (%), row DEJE | Difference in means |  | 30.6 |  |  | 18.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DEJE \| 30.6 \| 9.8 \| 27.5 \| 18.4” |  |

*Why est_E43 is the main estimate:* Subgroup check reported in table.

### E44 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Both Description and Judgment Errors (DEJE)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44 | main | Table IV, col KA+AIA (%), row DEJE | Difference in means |  | 9.8 |  |  | 18.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “DEJE \| 30.6 \| 9.8 \| 27.5 \| 18.4” |  |

*Why est_E44 is the main estimate:* Subgroup check reported in table.

### E45 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45 | main | Table IV, col AIA (%), row Others | Difference in means |  | 41.3 |  |  | 68.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Others \| 41.3 \| 68.0 \| 45.5 \| 68.5” |  |

*Why est_E45 is the main estimate:* Subgroup check reported in table.

### E46 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46 | main | Table IV, col KA+AIA (%), row Others | Difference in means |  | 45.5 |  |  | 68.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Others \| 41.3 \| 68.0 \| 45.5 \| 68.5” |  |

*Why est_E46 is the main estimate:* Subgroup check reported in table.

### E47 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for Other AI Errors (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47 | main | Table IV, col KA+AIA (%), row Others | Difference in means |  | 41.3 |  |  | 68.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Others \| 41.3 \| 68.0 \| 45.5 \| 68.5” |  |

*Why est_E47 is the main estimate:* Subgroup check reported in table.

### E48 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for Other AI Errors (Others)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48 | main | Table IV, col KA+AIA (%), row Others | Difference in means |  | 68.0 |  |  | 68.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Others \| 41.3 \| 68.0 \| 45.5 \| 68.5” |  |

*Why est_E48 is the main estimate:* Subgroup check reported in table.

### E49 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49 | main | Table V, col AIA (%), row FND | Difference in means |  | 34.8 |  |  | 24.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FND \| 34.8 \| 24.6 \| 27.4 \| 35.7” | p. 8 ✓ “In cases where the AI failed to detect actual defects, participants in the AIA condition had lower accuracy (24.6%) compared to the Manual condition (34.8%).” |

*Why est_E49 is the main estimate:* Subgroup check reported in table.

### E50 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | Table V, col KA+AIA (%), row FND | Difference in means |  | 27.4 |  |  | 35.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FND \| 34.8 \| 24.6 \| 27.4 \| 35.7” | p. 8 ✓ “However, the KA+AIA condition showed an accuracy of 35.7%, similar to the Manual condition, suggesting that knowledge provision helps participants compensate for AI’s false negatives” |

*Why est_E50 is the main estimate:* Subgroup check reported in table.

### E51 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Negative Detections (FND)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51 | main | Table V, col KA+AIA (%), row FND | Difference in means |  | 34.8 |  |  | 35.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FND \| 34.8 \| 24.6 \| 27.4 \| 35.7” |  |

*Why est_E51 is the main estimate:* Subgroup check reported in table.

### E52 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for False Negative Detections (FND)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52 | main | Table V, col KA+AIA (%), row FND | Difference in means |  | 24.6 |  |  | 35.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FND \| 34.8 \| 24.6 \| 27.4 \| 35.7” |  |

*Why est_E52 is the main estimate:* Subgroup check reported in table.

### E53 — In T1, AIA (No Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53 | main | Table V, col AIA (%), row FPD | Difference in means |  | 27.3 |  |  | 26.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FPD \| 27.3 \| 26.3 \| 21.5 \| 21.8” | p. 8 ✓ “The Manual condition achieved slightly higher accuracy (27.3%) compared to the AIA (26.3%) and KA+AIA (21.8%) conditions.” |

*Why est_E53 is the main estimate:* Subgroup check reported in table.

### E54 — In T1, KA+AIA (Knowledge, With AI) versus KA (Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54 | main | Table V, col KA+AIA (%), row FPD | Difference in means |  | 21.5 |  |  | 21.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FPD \| 27.3 \| 26.3 \| 21.5 \| 21.8” |  |

*Why est_E54 is the main estimate:* Subgroup check reported in table.

### E55 — In T1, KA+AIA (Knowledge, With AI) versus Manual (No Knowledge, No AI) on Defect detection accuracy, for False Positive Detections (FPD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55 | main | Table V, col KA+AIA (%), row FPD | Difference in means |  | 27.3 |  |  | 21.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FPD \| 27.3 \| 26.3 \| 21.5 \| 21.8” |  |

*Why est_E55 is the main estimate:* Subgroup check reported in table.

### E56 — In T1, KA+AIA (Knowledge, With AI) versus AIA (No Knowledge, With AI) on Defect detection accuracy, for False Positive Detections (FPD)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56 | main | Table V, col KA+AIA (%), row FPD | Difference in means |  | 26.3 |  |  | 21.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “FPD \| 27.3 \| 26.3 \| 21.5 \| 21.8” |  |

*Why est_E56 is the main estimate:* Subgroup check reported in table.

### Estimands without a number

- E7: Gaming Experience: Yes subgroup is not explicitly estimated or reported in the text or exhibits.
- E8: Gaming Experience: Yes subgroup is not explicitly estimated or reported in the text or exhibits.

### Effect estimates in the exhibits that belong to no estimand

- text, page 6: KA vs Manual on Defect detection accuracy, full sample
- Table III, Column KA (%) vs Column Manual (%): KA vs Manual on Defect detection accuracy under challenging conditions

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 276 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Game defect identification" |
| task_label | "evaluating_classifying" (p. 4 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Manual (No Knowledge, No AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "human participants" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 276 (p. 4 ✓) |
| arm_description | "Participants relied solely on observation without any detailed defect information or AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "KA (Knowledge, No AI)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "human participants" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 276 (p. 4 ✓) |
| arm_description | "Participants were provided with detailed explanations of potential defects identified by the AI, along with game design documentation, but without direct AI assistance during execution." (p. 4 ✓) |
| arm_notes | "The knowledge consisted of AI-generated defect explanations provided beforehand, acting as static documentation rather than dynamic AI interaction." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AIA (No Knowledge, With AI)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "human participants" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 276 (p. 4 ✓) |
| arm_description | "Participants used the AI system for defect identification but did not have access to detailed defect information or game design documentation." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "KA+AIA (Knowledge, With AI)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "human participants" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 276 (p. 4 ✓) |
| arm_description | "Participants had both the AI system’s assistance and access to detailed explanations of potential defects, as well as game design documentation." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 95 result row(s) (41 reference-arm rows, 95 marked main). Quotes found: 209/209.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Defect detection accuracy | full sample |  | reference | ✓ |  | 41.3 |  |  |  |  | text |
| T1 | T1 | C | Defect detection accuracy | full sample |  | main | ✓ |  | 62.7 |  |  |  | <0.001 | text |
| T1 | C2 |  | Defect detection accuracy | full sample |  | reference | ✓ |  | 43.8 |  |  |  |  | text |
| T1 | T2 | C2 | Defect detection accuracy | full sample |  | main | ✓ |  | 64.4 |  |  |  |  | text |
| T1 | T2 | C | Defect detection accuracy | full sample |  | main | ✓ |  | 64.4 |  |  |  |  | text |
| T1 | T1 |  | Defect detection accuracy | full sample |  | reference | ✓ |  | 62.7 |  |  |  |  | text |
| T1 | T2 | T1 | Defect detection accuracy | full sample |  | main | ✓ |  | 64.4 |  |  |  |  | text |
| T1 | C |  | Defect detection accuracy | Gaming Experience: No |  | reference | ✓ |  | 45.7 |  |  |  |  | text |
| T1 | T1 | C | Defect detection accuracy | Gaming Experience: No |  | main | ✓ |  | 61.4 |  |  |  |  | text |
| T1 | C2 |  | Defect detection accuracy | Gaming Experience: No |  | reference | ✓ |  | 35.0 |  |  |  |  | text |
| T1 | T2 | C2 | Defect detection accuracy | Gaming Experience: No |  | main | ✓ |  | 59.3 |  |  |  |  | text |
| T1 | C |  | Defect detection accuracy | Low Visibility (LV) |  | reference | ✓ |  | 42.4 |  |  |  |  | Table III, col AIA (%), row LV |
| T1 | T1 | C | Defect detection accuracy | Low Visibility (LV) |  | main | ✓ |  | 71.6 |  |  |  | <0.001 | Table III, col AIA (%), row LV |
| T1 | C2 |  | Defect detection accuracy | Low Visibility (LV) |  | reference | ✓ |  | 47.0 |  |  |  |  | Table III, col KA+AIA (%), row LV |
| T1 | T2 | C2 | Defect detection accuracy | Low Visibility (LV) |  | main | ✓ |  | 65.3 |  |  |  |  | Table III, col KA+AIA (%), row LV |
| T1 | T2 | C | Defect detection accuracy | Low Visibility (LV) |  | main | ✓ |  | 65.3 |  |  |  |  | Table III, col KA+AIA (%), row LV |
| T1 | T1 |  | Defect detection accuracy | Low Visibility (LV) |  | reference | ✓ |  | 71.6 |  |  |  |  | Table III, col KA+AIA (%), row LV |
| T1 | T2 | T1 | Defect detection accuracy | Low Visibility (LV) |  | main | ✓ |  | 65.3 |  |  |  |  | Table III, col KA+AIA (%), row LV |
| T1 | C |  | Defect detection accuracy | Multiple Defects (MD) |  | reference | ✓ |  | 44.0 |  |  |  |  | Table III, col AIA (%), row MD |
| T1 | T1 | C | Defect detection accuracy | Multiple Defects (MD) |  | main | ✓ |  | 67.9 |  |  |  | <0.001 | Table III, col AIA (%), row MD |
| T1 | C2 |  | Defect detection accuracy | Multiple Defects (MD) |  | reference | ✓ |  | 48.3 |  |  |  |  | Table III, col KA+AIA (%), row MD |
| T1 | T2 | C2 | Defect detection accuracy | Multiple Defects (MD) |  | main | ✓ |  | 65.6 |  |  |  |  | Table III, col KA+AIA (%), row MD |
| T1 | T2 | C | Defect detection accuracy | Multiple Defects (MD) |  | main | ✓ |  | 65.6 |  |  |  |  | Table III, col KA+AIA (%), row MD |
| T1 | T1 |  | Defect detection accuracy | Multiple Defects (MD) |  | reference | ✓ |  | 67.9 |  |  |  |  | Table III, col KA+AIA (%), row MD |
| T1 | T2 | T1 | Defect detection accuracy | Multiple Defects (MD) |  | main | ✓ |  | 65.6 |  |  |  |  | Table III, col KA+AIA (%), row MD |
| T1 | C |  | Defect detection accuracy | Subtle Defects (SD) |  | reference | ✓ |  | 36.6 |  |  |  |  | Table III, col AIA (%), row SD |
| T1 | T1 | C | Defect detection accuracy | Subtle Defects (SD) |  | main | ✓ |  | 54.7 |  |  |  | <0.001 | Table III, col AIA (%), row SD |
| T1 | C2 |  | Defect detection accuracy | Subtle Defects (SD) |  | reference | ✓ |  | 46.5 |  |  |  |  | Table III, col KA+AIA (%), row SD |
| T1 | T2 | C2 | Defect detection accuracy | Subtle Defects (SD) |  | main | ✓ |  | 62.3 |  |  |  |  | Table III, col KA+AIA (%), row SD |
| T1 | T2 | C | Defect detection accuracy | Subtle Defects (SD) |  | main | ✓ |  | 62.3 |  |  |  |  | Table III, col KA+AIA (%), row SD |
| T1 | T1 |  | Defect detection accuracy | Subtle Defects (SD) |  | reference | ✓ |  | 54.7 |  |  |  |  | Table III, col KA+AIA (%), row SD |
| T1 | T2 | T1 | Defect detection accuracy | Subtle Defects (SD) |  | main | ✓ |  | 62.3 |  |  |  |  | Table III, col KA+AIA (%), row SD |
| T1 | C |  | Defect detection accuracy | Ambiguous Boundaries (AB) |  | reference | ✓ |  | 36.2 |  |  |  |  | Table III, col AIA (%), row AB |
| T1 | T1 | C | Defect detection accuracy | Ambiguous Boundaries (AB) |  | main | ✓ |  | 65.4 |  |  |  |  | Table III, col AIA (%), row AB |
| T1 | C2 |  | Defect detection accuracy | Ambiguous Boundaries (AB) |  | reference | ✓ |  | 46.6 |  |  |  |  | Table III, col KA+AIA (%), row AB |
| T1 | T2 | C2 | Defect detection accuracy | Ambiguous Boundaries (AB) |  | main | ✓ |  | 72.9 |  |  |  |  | Table III, col KA+AIA (%), row AB |
| T1 | T2 | C | Defect detection accuracy | Ambiguous Boundaries (AB) |  | main | ✓ |  | 72.9 |  |  |  |  | Table III, col KA+AIA (%), row AB |
| T1 | T1 |  | Defect detection accuracy | Ambiguous Boundaries (AB) |  | reference | ✓ |  | 65.4 |  |  |  |  | Table III, col KA+AIA (%), row AB |
| T1 | T2 | T1 | Defect detection accuracy | Ambiguous Boundaries (AB) |  | main | ✓ |  | 72.9 |  |  |  |  | Table III, col KA+AIA (%), row AB |
| T1 | C |  | Defect detection accuracy | Other Challenging Conditions (Others) |  | reference | ✓ |  | 41.3 |  |  |  |  | Table III, col AIA (%), row Others |
| T1 | T1 | C | Defect detection accuracy | Other Challenging Conditions (Others) |  | main | ✓ |  | 62.9 |  |  |  |  | Table III, col AIA (%), row Others |
| T1 | C2 |  | Defect detection accuracy | Other Challenging Conditions (Others) |  | reference | ✓ |  | 43.0 |  |  |  |  | Table III, col KA+AIA (%), row Others |
| T1 | T2 | C2 | Defect detection accuracy | Other Challenging Conditions (Others) |  | main | ✓ |  | 64.5 |  |  |  |  | Table III, col KA+AIA (%), row Others |
| T1 | T2 | C | Defect detection accuracy | Other Challenging Conditions (Others) |  | main | ✓ |  | 64.5 |  |  |  |  | Table III, col KA+AIA (%), row Others |
| T1 | T1 |  | Defect detection accuracy | Other Challenging Conditions (Others) |  | reference | ✓ |  | 62.9 |  |  |  |  | Table III, col KA+AIA (%), row Others |
| T1 | T2 | T1 | Defect detection accuracy | Other Challenging Conditions (Others) |  | main | ✓ |  | 64.5 |  |  |  |  | Table III, col KA+AIA (%), row Others |
| T1 | C |  | Defect detection accuracy | Descriptive Errors (DE) |  | reference | ✓ |  | 41.5 |  |  |  |  | Table IV, col AIA (%), row DE |
| T1 | T1 | C | Defect detection accuracy | Descriptive Errors (DE) |  | main | ✓ |  | 35.2 |  |  |  |  | Table IV, col AIA (%), row DE |
| T1 | C2 |  | Defect detection accuracy | Descriptive Errors (DE) |  | reference | ✓ |  | 38.2 |  |  |  |  | Table IV, col KA+AIA (%), row DE |
| T1 | T2 | C2 | Defect detection accuracy | Descriptive Errors (DE) |  | main | ✓ |  | 44.5 |  |  |  |  | Table IV, col KA+AIA (%), row DE |
| T1 | T2 | C | Defect detection accuracy | Descriptive Errors (DE) |  | main | ✓ |  | 44.5 |  |  |  |  | Table IV, col KA+AIA (%), row DE |
| T1 | T1 |  | Defect detection accuracy | Descriptive Errors (DE) |  | reference | ✓ |  | 35.2 |  |  |  |  | Table IV, col KA+AIA (%), row DE |
| T1 | T2 | T1 | Defect detection accuracy | Descriptive Errors (DE) |  | main | ✓ |  | 44.5 |  |  |  |  | Table IV, col KA+AIA (%), row DE |
| T1 | C |  | Defect detection accuracy | Judgment Errors (JE) |  | reference | ✓ |  | 32.2 |  |  |  |  | Table IV, col AIA (%), row JE |
| T1 | T1 | C | Defect detection accuracy | Judgment Errors (JE) |  | main | ✓ |  | 20.3 |  |  |  |  | Table IV, col AIA (%), row JE |
| T1 | C2 |  | Defect detection accuracy | Judgment Errors (JE) |  | reference | ✓ |  | 27.0 |  |  |  |  | Table IV, col KA+AIA (%), row JE |
| T1 | T2 | C2 | Defect detection accuracy | Judgment Errors (JE) |  | main | ✓ |  | 27.4 |  |  |  |  | Table IV, col KA+AIA (%), row JE |
| T1 | T2 | C | Defect detection accuracy | Judgment Errors (JE) |  | main | ✓ |  | 27.4 |  |  |  |  | Table IV, col KA+AIA (%), row JE |
| T1 | T1 |  | Defect detection accuracy | Judgment Errors (JE) |  | reference | ✓ |  | 20.3 |  |  |  |  | Table IV, col KA+AIA (%), row JE |
| T1 | T2 | T1 | Defect detection accuracy | Judgment Errors (JE) |  | main | ✓ |  | 27.4 |  |  |  |  | Table IV, col KA+AIA (%), row JE |
| T1 | C |  | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | reference | ✓ |  | 37.0 |  |  |  |  | Table IV, col AIA (%), row CDJE |
| T1 | T1 | C | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | main | ✓ |  | 51.7 |  |  |  |  | Table IV, col AIA (%), row CDJE |
| T1 | C2 |  | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | reference | ✓ |  | 25.5 |  |  |  |  | Table IV, col KA+AIA (%), row CDJE |
| T1 | T2 | C2 | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | main | ✓ |  | 54.6 |  |  |  |  | Table IV, col KA+AIA (%), row CDJE |
| T1 | T2 | C | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | main | ✓ |  | 54.6 |  |  |  |  | Table IV, col KA+AIA (%), row CDJE |
| T1 | T1 |  | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | reference | ✓ |  | 51.7 |  |  |  |  | Table IV, col KA+AIA (%), row CDJE |
| T1 | T2 | T1 | Defect detection accuracy | Correct Description, Judgment Error (CDJE) |  | main | ✓ |  | 54.6 |  |  |  |  | Table IV, col KA+AIA (%), row CDJE |
| T1 | C |  | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | reference | ✓ |  | 30.6 |  |  |  |  | Table IV, col AIA (%), row DEJE |
| T1 | T1 | C | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | main | ✓ |  | 9.8 |  |  |  |  | Table IV, col AIA (%), row DEJE |
| T1 | C2 |  | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | reference | ✓ |  | 27.5 |  |  |  |  | Table IV, col KA+AIA (%), row DEJE |
| T1 | T2 | C2 | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | main | ✓ |  | 18.4 |  |  |  |  | Table IV, col KA+AIA (%), row DEJE |
| T1 | T2 | C | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | main | ✓ |  | 18.4 |  |  |  |  | Table IV, col KA+AIA (%), row DEJE |
| T1 | T1 |  | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | reference | ✓ |  | 9.8 |  |  |  |  | Table IV, col KA+AIA (%), row DEJE |
| T1 | T2 | T1 | Defect detection accuracy | Both Description and Judgment Errors (DEJE) |  | main | ✓ |  | 18.4 |  |  |  |  | Table IV, col KA+AIA (%), row DEJE |
| T1 | C |  | Defect detection accuracy | Other AI Errors (Others) |  | reference | ✓ |  | 41.3 |  |  |  |  | Table IV, col AIA (%), row Others |
| T1 | T1 | C | Defect detection accuracy | Other AI Errors (Others) |  | main | ✓ |  | 68.0 |  |  |  |  | Table IV, col AIA (%), row Others |
| T1 | C2 |  | Defect detection accuracy | Other AI Errors (Others) |  | reference | ✓ |  | 45.5 |  |  |  |  | Table IV, col KA+AIA (%), row Others |
| T1 | T2 | C2 | Defect detection accuracy | Other AI Errors (Others) |  | main | ✓ |  | 68.5 |  |  |  |  | Table IV, col KA+AIA (%), row Others |
| T1 | T2 | C | Defect detection accuracy | Other AI Errors (Others) |  | main | ✓ |  | 68.5 |  |  |  |  | Table IV, col KA+AIA (%), row Others |
| T1 | T1 |  | Defect detection accuracy | Other AI Errors (Others) |  | reference | ✓ |  | 68.0 |  |  |  |  | Table IV, col KA+AIA (%), row Others |
| T1 | T2 | T1 | Defect detection accuracy | Other AI Errors (Others) |  | main | ✓ |  | 68.5 |  |  |  |  | Table IV, col KA+AIA (%), row Others |
| T1 | C |  | Defect detection accuracy | False Negative Detections (FND) |  | reference | ✓ |  | 34.8 |  |  |  |  | Table V, col AIA (%), row FND |
| T1 | T1 | C | Defect detection accuracy | False Negative Detections (FND) |  | main | ✓ |  | 24.6 |  |  |  |  | Table V, col AIA (%), row FND |
| T1 | C2 |  | Defect detection accuracy | False Negative Detections (FND) |  | reference | ✓ |  | 27.4 |  |  |  |  | Table V, col KA+AIA (%), row FND |
| T1 | T2 | C2 | Defect detection accuracy | False Negative Detections (FND) |  | main | ✓ |  | 35.7 |  |  |  |  | Table V, col KA+AIA (%), row FND |
| T1 | T2 | C | Defect detection accuracy | False Negative Detections (FND) |  | main | ✓ |  | 35.7 |  |  |  |  | Table V, col KA+AIA (%), row FND |
| T1 | T1 |  | Defect detection accuracy | False Negative Detections (FND) |  | reference | ✓ |  | 24.6 |  |  |  |  | Table V, col KA+AIA (%), row FND |
| T1 | T2 | T1 | Defect detection accuracy | False Negative Detections (FND) |  | main | ✓ |  | 35.7 |  |  |  |  | Table V, col KA+AIA (%), row FND |
| T1 | C |  | Defect detection accuracy | False Positive Detections (FPD) |  | reference | ✓ |  | 27.3 |  |  |  |  | Table V, col AIA (%), row FPD |
| T1 | T1 | C | Defect detection accuracy | False Positive Detections (FPD) |  | main | ✓ |  | 26.3 |  |  |  |  | Table V, col AIA (%), row FPD |
| T1 | C2 |  | Defect detection accuracy | False Positive Detections (FPD) |  | reference | ✓ |  | 21.5 |  |  |  |  | Table V, col KA+AIA (%), row FPD |
| T1 | T2 | C2 | Defect detection accuracy | False Positive Detections (FPD) |  | main | ✓ |  | 21.8 |  |  |  |  | Table V, col KA+AIA (%), row FPD |
| T1 | T2 | C | Defect detection accuracy | False Positive Detections (FPD) |  | main | ✓ |  | 21.8 |  |  |  |  | Table V, col KA+AIA (%), row FPD |
| T1 | T1 |  | Defect detection accuracy | False Positive Detections (FPD) |  | reference | ✓ |  | 26.3 |  |  |  |  | Table V, col KA+AIA (%), row FPD |
| T1 | T2 | T1 | Defect detection accuracy | False Positive Detections (FPD) |  | main | ✓ |  | 21.8 |  |  |  |  | Table V, col KA+AIA (%), row FPD |

### Checks: 12 failing, 58 warnings

- **fail** `estimates[est_E10]` duplicate_source_cell: 3 estimates cite the same cell (Table III, row 0, column 4): est_E10, est_E11, est_E12
- **fail** `estimates[est_E14]` duplicate_source_cell: 3 estimates cite the same cell (Table III, row 1, column 4): est_E14, est_E15, est_E16
- **fail** `estimates[est_E18]` duplicate_source_cell: 3 estimates cite the same cell (Table III, row 2, column 4): est_E18, est_E19, est_E20
- **fail** `estimates[est_E22]` duplicate_source_cell: 3 estimates cite the same cell (Table III, row 3, column 4): est_E22, est_E23, est_E24
- **fail** `estimates[est_E26]` duplicate_source_cell: 3 estimates cite the same cell (Table III, row 4, column 4): est_E26, est_E27, est_E28
- **fail** `estimates[est_E30]` duplicate_source_cell: 3 estimates cite the same cell (Table IV, row 0, column 4): est_E30, est_E31, est_E32
- **fail** `estimates[est_E34]` duplicate_source_cell: 3 estimates cite the same cell (Table IV, row 1, column 4): est_E34, est_E35, est_E36
- **fail** `estimates[est_E38]` duplicate_source_cell: 3 estimates cite the same cell (Table IV, row 2, column 4): est_E38, est_E39, est_E40
- **fail** `estimates[est_E42]` duplicate_source_cell: 3 estimates cite the same cell (Table IV, row 3, column 4): est_E42, est_E43, est_E44
- **fail** `estimates[est_E46]` duplicate_source_cell: 3 estimates cite the same cell (Table IV, row 4, column 4): est_E46, est_E47, est_E48
- **fail** `estimates[est_E50]` duplicate_source_cell: 3 estimates cite the same cell (Table V, row 0, column 4): est_E50, est_E51, est_E52
- **fail** `estimates[est_E54]` duplicate_source_cell: 3 estimates cite the same cell (Table V, row 1, column 4): est_E54, est_E55, est_E56
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T1']
- **warn** `exhibits[Table III].panels[0].header[1]` exhibit_column_unreferenced: column “Manual (%)” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[0].header[3]` exhibit_column_unreferenced: column “KA (%)” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[1]` exhibit_column_unreferenced: column “Manual (%)” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[3]` exhibit_column_unreferenced: column “KA (%)” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[1]` exhibit_column_unreferenced: column “Manual (%)” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[3]` exhibit_column_unreferenced: column “KA (%)” of Table V is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimates[est_E5]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E11]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E13]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E14]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E15]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E16]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E17]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E19]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E21]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E22]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E23]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E24]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E25]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E26]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E27]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E28]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E29]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E30]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E31]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E32]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E33]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E34]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E35]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E36]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E37]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E38]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E39]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E40]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E41]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E42]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E43]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E44]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E45]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E46]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E47]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E48]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E49]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E50]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E51]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E52]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E53]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E54]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E55]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E56]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 1 of 1
- estimands: 56 in both runs, 0 only here, 0 only in r2
- estimates: 54 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 50 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
