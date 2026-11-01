# The abstract's claims — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Two calls run 2026-11-01 08:09 with gemini-3.1-pro-preview, prompt version de773e57b5; 5,962 input and 5,037 output tokens, about $0.07. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–3 (3,773 characters, ending at heading: 1.1. Related Literature), 23 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 0 none; 8/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We are providing a preview of a project that analyzes two field experiments with 1,974 software developers at Microsoft and Accenture to evaluate the productivity impact of Generative AI. | two, 1,974 |  |  |  |  |  |
| A2 | method | As part of our study, a random subset of developers was given access to GitHub Copilot, an AI-based coding assistant that intelligently suggests ‘completions’ for code. |  |  |  |  |  |  |
| A3 | result | Our preliminary results provide suggestive evidence that these developers became more productive, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification). | 12.92%, 21.83%, 7.51%, 8.69% | I15 (p. 3): “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” | est_ms_pr_iv2, est_ms_pr_slate, est_acc_pr_iv2, est_acc_pr_slate | exact | 12.92% (abstract): exact in est_ms_pr_iv2.effect_reported; 21.83% (abstract): exact in est_ms_pr_iv2.quote; 7.51% (abstract): exact in est_ms_pr_iv2.text_quote; 8.69% (abstract): exact in est_ms_pr_iv2.text_quote; 12.92% (I15): exact in est_ms_pr_iv2.effect_reported; 21.83% (I15): exact in est_ms_pr_iv2.quote; 7.51% (I15): exact in est_ms_pr_iv2.text_quote; 8.69% (I15): exact in est_ms_pr_iv2.text_quote | 12.92% and 21.83% match the IV2 and SLATE estimates for pull requests at Microsoft, while 7.51% and 8.69% match the IV2 and SLATE estimates for pull requests at Accenture. |
| A4 | result | Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment. |  | I16 (p. 3): “However, both experiments were poorly powered.” I17 (p. 3): “At Microsoft, there was low initial uptake of Copilot, and shortly after a larger fraction of developers in the treatment group started using it, the control group was also allowed access.” I18 (p. 3): “At Accenture, internal organizational changes required us to analyze only a (random) subset of the available experimental data.” | est_ms_pr_iv1, est_ms_pr_iv2, est_ms_pr_slate, est_acc_pr_iv1, est_acc_pr_iv2, est_acc_pr_slate | partial |  | The record shows that standard errors are generally large and, for Accenture pull requests, only the weighted SLATE specification reaches statistical significance, but it lacks direct measures of compliance rates or data on internal organizational changes. (note: The introduction mentions the poor precision (power) and its causes, but does not explicitly restate the finding about needing to weight periods differently to reach statistical significance.) |

## Claims the record does not back in full

- **A4** (partial): “Due to low compliance in the Microsoft experiment and internal organizational changes at Accenture, our estimates are not very precise and only reach statistical significance if we weight more heavily periods in which Copilot uptake differs across control and treatment.” — The record shows that standard errors are generally large and, for Accenture pull requests, only the weighted SLATE specification reaches statistical significance, but it lacks direct measures of compliance rates or data on internal organizational changes.

## Main estimates no claim rests on

- est_ms_builds_slate: In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample — 20.30 (Table 3, col SLATE, row Number of successful builds)
- est_ms_loc_slate: In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample — 11.21 (Table 3, col SLATE, row Number of lines of code changed)
- est_ms_pr_pre: In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests)
- est_ms_builds_pre: In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds)
- est_ms_loc_pre: In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Number of lines of code changed)
- est_acc_commits_slate: In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample — 10.36 (Table 4, col SLATE, row Number of commits)
- est_acc_builds_slate: In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample — 88.08*** (Table 4, col SLATE, row Number of successful builds)
- est_acc_pr_pre: In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests)
- est_acc_commits_pre: In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Number of commits)
- est_acc_builds_pre: In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample, at pre-experiment phase — None (Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_ms_pr_iv2 | supporting | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, fo | 12.92** | A3, A4 |
| est_ms_pr_slate | main | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, fo | 21.83** | A3, A4 |
| est_acc_pr_iv2 | supporting | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, fo | 7.51 | A3, A4 |
| est_acc_pr_slate | main | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, fo | 8.69** | A3, A4 |
| est_ms_pr_iv1 | robustness | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, fo | 18.00* | A4 |
| est_acc_pr_iv1 | supporting | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, fo | 7.75 | A4 |
