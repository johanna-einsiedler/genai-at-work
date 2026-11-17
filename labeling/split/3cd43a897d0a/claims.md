# The abstract's claims — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Two calls run 2026-11-17 06:56 with gemini-3.1-pro-preview, prompt version de773e57b5; 3,955 input and 3,029 output tokens, about $0.04. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–3 (3,773 characters, ending at heading: 1.1. Related Literature), 23 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 8/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We are providing a preview of a project that analyzes two field experiments with 1,974 software developers at Microsoft and Accenture to evaluate the productivity impact of Generative AI. | two, 1,974 |  |  |  |  |  |
| A2 | method | As part of our study, a random subset of developers was given access to GitHub Copilot, an AI-based coding assistant that intelligently suggests ‘completions’ for code. |  |  |  |  |  |  |
| A3 | result | Our preliminary results provide suggestive evidence that these developers became more productive, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification). | 12.92%, 21.83%, 7.51%, 8.69% | I15 (p. 3): “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” | E2_1, E2_2, E6_1, E6_3 | exact | 12.92% (abstract): exact in E2_1.quote; 21.83% (abstract): exact in E2_1.effect_reported; 7.51% (abstract): exact in E2_1.quote; 8.69% (abstract): exact in E2_1.quote; 12.92% (I15): exact in E2_1.quote; 21.83% (I15): exact in E2_1.effect_reported; 7.51% (I15): exact in E2_1.quote; 8.69% (I15): exact in E2_1.quote | 12.92% and 21.83% match estimates E2_2 and E2_1 for pull requests at Microsoft, and 7.51% and 8.69% match estimates E6_3 and E6_1 for pull requests at Accenture. |
| A4 | result | Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment. |  | I16 (p. 3): “However, both experiments were poorly powered.” I17 (p. 3): “At Microsoft, there was low initial uptake of Copilot, and shortly after a larger fraction of developers in the treatment group started using it, the control group was also allowed access.” I18 (p. 3): “At Accenture, internal organizational changes required us to analyze only a (random) subset of the available experimental data.” |  | none |  | The record only contains point estimates and lacks data on the precision of the estimates, statistical significance under different specifications, compliance rates, or organizational changes. (note: The introduction mentions the poor precision (power) and its causes, but does not explicitly restate the finding about needing to weight periods differently to reach statistical significance.) |

## Claims the record does not back in full

- **A4** (none): “Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment.” — The record only contains point estimates and lacks data on the precision of the estimates, statistical significance under different specifications, compliance rates, or organizational changes.

## Main estimates no claim rests on

- E1_1: In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample. — None (text)
- E4_1: In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample. — 11% (text)
- E5_1: In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample. — None (text)
- E7_1: In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of commits, for full sample. — 51% (text)
- E8_1: In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of successful builds, for full sample. — 107% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E2_1 | main | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requ | 21.83% | A3 |
| E2_2 | supporting | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requ | 12.92% | A3 |
| E6_1 | main | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requ | 8.69% | A3 |
| E6_3 | supporting | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requ | 7.51% | A3 |
