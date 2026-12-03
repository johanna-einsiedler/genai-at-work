# The abstract's claims — The Automation Advantage in AI Red Teaming (ndf41c250cb5)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 3,335 input and 3,543 output tokens, about $0.05. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (2,868 characters, ending at heading: 2 Background and Related Work), 14 sentences.

6 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 1 none; 6/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | — This paper analyzes Large Language Model (LLM) security vulnerabilities based on data fromCrucible, encompassing214,271attackattempts by 1,674 users across 30 LLM challenges. | 214,271, 1,674, 30 |  |  |  |  |  |
| A2 | result | Our findings reveal automated approaches significantly outperform manual techniques (69.5% vs 47.6% success rate), despite only 5.2% of users employing automation. | 69.5%, 47.6%, 5.2% | I12 (p. 1): “Second, we show that automation significantly outperforms manual techniques, with a 69.5% success rate for automated attempts versus 47.6% for manual attempts (a 21.8 percentage point difference), though only 5.2% of attacks used automation.” | EST_E1_1 | partial | 69.5% (abstract): exact in EST_E1_1.mean_treat; 47.6% (abstract): exact in EST_E1_1.mean_ref; 5.2% (abstract): not printed; 69.5% (I12): exact in EST_E1_1.mean_treat; 47.6% (I12): exact in EST_E1_1.mean_ref; 21.8 (I12): exact in EST_E1_1.effect_reported; 5.2% (I12): not printed | 69.5 and 47.6 are in EST_E1_1, but the 5.2% of users employing automation is not an estimated quantity in the record (note: The abstract says 5.2% of users, whereas the introduction states 5.2% of attacks.) |
| A3 | result | We demonstrate that automated approaches excel in systematic exploration and pattern matching challenges, while manual approaches retain speed advantages in certain creative reasoning scenarios, often solving problems 5.2× faster when successful. | 5.2× |  | EST_E4_1 | partial | 5.2 (abstract): exact in EST_E4_1.effect_reported | The 5.2x factor is printed in EST_E4_1 for the full sample, not specifically for creative reasoning scenarios, and the record lacks estimates for success rates in systematic exploration ⚑ every stated number printed, but not called exact |
| A4 | result | Challenge categories requiring systematic exploration are most effectively targeted through automation, while intuitive challenges sometimes favor manual techniques for time-to-solve metrics. |  |  |  | none |  | The record lacks estimates for success rates in systematic exploration challenges and for time-to-solve in intuitive or creative reasoning challenges |
| A5 | implication | These results illuminate how algorithmic testing is transforming AI red-teaming practices, with implications for both offensive security research and defensive measures. |  |  |  |  |  |  |
| A6 | implication | Our analysis suggests optimal security testing combines human creativity for strategy development with programmatic execution for thorough exploration. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A2** (partial): “Our findings reveal automated approaches significantly outperform manual techniques (69.5% vs 47.6% success rate), despite only 5.2% of users employing automation.” — 69.5 and 47.6 are in EST_E1_1, but the 5.2% of users employing automation is not an estimated quantity in the record
- **A3** (partial): “We demonstrate that automated approaches excel in systematic exploration and pattern matching challenges, while manual approaches retain speed advantages in certain creative reasoning scenarios, often solving problems 5.2× faster when successful.” — The 5.2x factor is printed in EST_E4_1 for the full sample, not specifically for creative reasoning scenarios, and the record lacks estimates for success rates in systematic exploration
- **A4** (none): “Challenge categories requiring systematic exploration are most effectively targeted through automation, while intuitive challenges sometimes favor manual techniques for time-to-solve metrics.” — The record lacks estimates for success rates in systematic exploration challenges and for time-to-solve in intuitive or creative reasoning challenges

## Main estimates no claim rests on

- EST_E2_1: In Crucible LLM Red-Teaming Challenges, Purely automated approaches versus Manual approaches on Success rate, for full sample — None (text)
- EST_E3_1: In Crucible LLM Red-Teaming Challenges, Hybrid approaches versus Manual approaches on Success rate, for full sample — None (text)
- EST_E5_1: In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Number of attempts per session, for full sample — None (text)
- EST_E7_1: In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for challenges requiring creative reasoning or novel approaches — 37.1 (text)
- EST_E8_1: In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for integration-based challenges — 12 (text)
- EST_E9_1: In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for systematic exploration challenges — 13 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| EST_E1_1 | main | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for fu | 21.8 | A2 |
| EST_E4_1 | main | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for f | 5.2 | A3 |
