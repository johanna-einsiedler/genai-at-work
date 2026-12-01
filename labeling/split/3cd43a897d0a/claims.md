# The abstract's claims — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,493 input and 2,759 output tokens, about $0.04. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–3 (3,773 characters, ending at heading: 1.1. Related Literature), 23 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 8/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We are providing a preview of a project that analyzes two field experiments with 1,974 software developers at Microsoft and Accenture to evaluate the productivity impact of Generative AI. | two, 1,974 |  |  |  |  |  |
| A2 | method | As part of our study, a random subset of developers was given access to GitHub Copilot, an AI-based coding assistant that intelligently suggests ‘completions’ for code. |  |  |  |  |  |  |
| A3 | result | Our preliminary results provide suggestive evidence that these developers became more productive, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification). | 12.92%, 21.83%, 7.51%, 8.69% | I15 (p. 3): “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” | est_ms_pr_dur_1, est_ms_pr_dur_2, est_acc_pr_dur_2, est_acc_pr_dur_3 | exact | 12.92% (abstract): exact in est_ms_pr_dur_1.effect_reported; 21.83% (abstract): exact in est_ms_pr_dur_1.quote; 7.51% (abstract): exact in est_ms_pr_dur_1.quote; 8.69% (abstract): exact in est_ms_pr_dur_1.quote; 12.92% (I15): exact in est_ms_pr_dur_1.effect_reported; 21.83% (I15): exact in est_ms_pr_dur_1.quote; 7.51% (I15): exact in est_ms_pr_dur_1.quote; 8.69% (I15): exact in est_ms_pr_dur_1.quote | The numbers 12.92%, 21.83%, 7.51%, and 8.69% exactly match the effects on pull requests at Microsoft and Accenture across different specifications. |
| A4 | result | Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment. |  | I16 (p. 3): “However, both experiments were poorly powered.” I17 (p. 3): “At Microsoft, there was low initial uptake of Copilot, and shortly after a larger fraction of developers in the treatment group started using it, the control group was also allowed access.” I18 (p. 3): “At Accenture, internal organizational changes required us to analyze only a (random) subset of the available experimental data.” |  | none |  | The claim discusses qualitative details about experimental compliance, organizational changes, sample size power, and statistical significance depending on weighting (like the SLATE specification), which are not captured in the outcome estimates themselves. (note: The introduction mentions the poor precision (power) and its causes, but does not explicitly restate the finding about needing to weight periods differently to reach statistical significance.) |

## Claims the record does not back in full

- **A4** (none): “Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment.” — The claim discusses qualitative details about experimental compliance, organizational changes, sample size power, and statistical significance depending on weighting (like the SLATE specification), which are not captured in the outcome estimates themselves.

## Main estimates no claim rests on

- est_ms_loc_dur_1: In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Lines of code changed, at over the course of the experiment. — 11% (text)
- est_acc_commits_dur_1: In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of commits, at over the course of the experiment. — 51% (text)
- est_acc_builds_dur_2: In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of successful builds, at over the course of the experiment. — 107% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_ms_pr_dur_1 | supporting | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at  | 12.92% | A3 |
| est_ms_pr_dur_2 | main | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at  | 21.83% | A3 |
| est_acc_pr_dur_2 | supporting | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at  | 7.51% | A3 |
| est_acc_pr_dur_3 | main | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at  | 8.69% | A3 |
