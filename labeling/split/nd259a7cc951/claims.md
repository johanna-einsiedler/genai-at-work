# The abstract's claims — The Maintainability Footprint of AI-Assisted Development: An Analysis of Student Software Projects (nd259a7cc951)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,702 input and 9,571 output tokens, about $0.13. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (8,510 characters, ending at heading: III. S TUDY DESIGN), 41 sentences.

7 sentences, 4 results: 2 with a number, 2 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 2 exact, 1 consistent, 1 partial, 0 none; 15/19 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | result | —Across three consecutive yearly cohorts of undergraduate teams working under the same assignment brief, the same technology stack, and the same automated quality gates, the share of student repositories whose aggregate per-file cyclomatic complexity sits above McCabe’s risk threshold rises from 17% in 2024 to 67% in 2026, and the share with a Maintainability Index in the recognised “at-risk” band climbs from 57% to 87% — direction opposite to recent reports of AI-assisted refactoring reducing complexity [1], [2]. | 17%, 67%, 57%, 87% | I17 (p. 1): “The share of repositories whose code crosses the cyclomaticcomplexity threshold the course explicitly enforces in CI climbs from 17% in 2024 to 67% in 2026; the share with maintainability index in the recognised “at-risk” band grows from 57% to 87%.” I19 (p. 2): “If AI assistants were primarily being used to refactor and tighten the code, maintainability should hold or rise — existing studies of AI-assisted refactoring report exactly that trajectory [1], [2].” | est_20, est_23 | exact | 17% (abstract): exact in est_20.mean_ref; 67% (abstract): exact in est_20.mean_treat; 57% (abstract): exact in est_23.mean_ref; 87% (abstract): exact in est_23.mean_treat; 17% (I17): exact in est_20.mean_ref; 67% (I17): exact in est_20.mean_treat; 57% (I17): exact in est_23.mean_ref; 87% (I17): exact in est_23.mean_treat; 1 (I19): not printed; 2 (I19): not printed | 17% and 67% in est_20, 57% and 87% in est_23 (note: I17 restates the percentages, and I19 restates the direction being opposite to recent refactoring studies.) |
| A2 | result | Under the same assignment, the 2026 cohort writes more than twice as much code as 2024 (Cliff’sδ = −0.69), estimated implementation effort grows nearly seven-fold (δ = −0.79), and structural complexity nearly triples (δ = −0.75); all six metrics differ across cohorts under Kruskal– Wallis with Holm-corrected pairwise tests. | twice, −0.69, seven-fold, −0.79, triples, −0.75 | I16 (p. 1): “Working under identical requirements, more recent cohorts ship repositories that are substantially larger, substantially more complex, and substantially less maintainable than their predecessors.” | est_2, est_8, est_11, est_14 | exact | twice (abstract): rounded in est_2.text_quote; −0.69 (abstract): exact in est_2.effect_reported; seven (abstract): exact in est_11.text_quote; −0.79 (abstract): exact in est_11.effect_reported; −0.75 (abstract): exact in est_14.effect_reported | -0.69 in est_2 and est_8, -0.79 in est_11, and -0.75 in est_14, where the treated means are respectively more than twice, nearly seven-fold, and nearly triple the reference means (note: I16 restates the finding qualitatively without the specific numerical multipliers or effect sizes.) |
| A3 | result | Normalised by size, most of the complexity growth is volume, while Halstead-effort density and Maintainability Index still worsen. |  |  | est_17, est_28, est_29 | consistent |  |  |
| A4 | result | The per-function complexity gate the course actively enforces is largely respected — yet the file- and repository-level aggregate climbs anyway. |  | I17 (p. 1): “The share of repositories whose code crosses the cyclomaticcomplexity threshold the course explicitly enforces in CI climbs from 17% in 2024 to 67% in 2026; the share with maintainability index in the recognised “at-risk” band grows from 57% to 87%.” | est_14, est_20 | partial | 17% (I17): exact in est_20.mean_ref; 67% (I17): exact in est_20.mean_treat; 57% (I17): not printed; 87% (I17): not printed | the record lacks an estimate for compliance with the per-function complexity gate, although it confirms that file- and repository-level aggregate complexity climbs (note: I17 restates the aggregate climbing, though it does not explicitly contrast it with the respected per-function gate.) |
| A5 | method | A voluntary 2026 survey records 82.6% AI-tool use; comparable per-team measurement is not available for 2024–2025, so cohort year acts as a natural-experiment proxy for the rapid rise of AI-assisted development rather than a per-repository treatment indicator. | 2026, 82.6%, 2024–2025 |  |  |  |  |  |
| A6 | implication | The direction is consistent with AI lowering the cost of producing code without lowering the cost of keeping it clean — a gap now visible at the repository scale, not only in practitioner anecdote, and one that software-maintenance research needs to track. |  |  |  |  |  |  |
| A7 | implication | The immediate practical implication is direct: the perfunction quality gate, though respected here, does not by itself constrain this repository-level drift; extending the gate panel to size-normalised repository signals such as Halstead-effort and Maintainability Index would make it visible. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “The per-function complexity gate the course actively enforces is largely respected — yet the file- and repository-level aggregate climbs anyway.” — the record lacks an estimate for compliance with the per-function complexity gate, although it confirms that file- and repository-level aggregate complexity climbs

## Main estimates no claim rests on

- est_1: In Student software projects, 2025 cohort versus 2024 cohort on LOC. — − 0.58∗ (TABLE II, col 24 vs. 25, row LOC)
- est_3: In Student software projects, 2026 cohort versus 2025 cohort (reference) on LOC. — −0.05 (TABLE II, col 25 vs. 26, row LOC)
- est_4: In Student software projects, 2025 cohort versus 2024 cohort on LLOC. — − 0.57∗ (TABLE II, col 24 vs. 25, row LLOC)
- est_5: In Student software projects, 2026 cohort versus 2024 cohort on LLOC. — −0.68∗ (TABLE II, col 24 vs. 26, row LLOC)
- est_6: In Student software projects, 2026 cohort versus 2025 cohort (reference) on LLOC. — −0.06 (TABLE II, col 25 vs. 26, row LLOC)
- est_7: In Student software projects, 2025 cohort versus 2024 cohort on SLOC. — − 0.56∗ (TABLE II, col 24 vs. 25, row SLOC)
- est_9: In Student software projects, 2026 cohort versus 2025 cohort (reference) on SLOC. — −0.08 (TABLE II, col 25 vs. 26, row SLOC)
- est_10: In Student software projects, 2025 cohort versus 2024 cohort on Halstead Effort. — − 0.67∗ (TABLE II, col 24 vs. 25, row HE)
- est_12: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Halstead Effort. — −0.15 (TABLE II, col 25 vs. 26, row HE)
- est_13: In Student software projects, 2025 cohort versus 2024 cohort on Cyclomatic Complexity. — − 0.59∗ (TABLE II, col 24 vs. 25, row CC)
- est_15: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Cyclomatic Complexity. — −0.16 (TABLE II, col 25 vs. 26, row CC)
- est_16: In Student software projects, 2025 cohort versus 2024 cohort on Maintainability Index. — +0 .31 (TABLE II, col 24 vs. 25, row MI)
- est_18: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Maintainability Index. — +0.15 (TABLE II, col 25 vs. 26, row MI)
- est_19: In Student software projects, 2025 cohort versus 2024 cohort on Share with mean per-file CC > 10. — None (TABLE III, row Mean per-file CC> 10)
- est_21: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with mean per-file CC > 10. — None (TABLE III, row Mean per-file CC> 10)
- est_22: In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 65. — None (TABLE III, row MI< 65 (SIG “at-risk”))
- est_24: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 65. — None (TABLE III, row MI< 65 (SIG “at-risk”))
- est_25: In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 10. — None (TABLE III, row MI< 10 (Radon rank C))
- est_26: In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 10. — None (TABLE III, row MI< 10 (Radon rank C))
- est_27: In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 10. — None (TABLE III, row MI< 10 (Radon rank C))
- est_30: In Post-project survey, 2026 cohort survey respondents versus No comparison on Personal AI-tool use. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_20 | main | In Student software projects, 2026 cohort versus 2024 cohort on Share with mean per-file CC > 10. |  | A1, A4 |
| est_23 | main | In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 65. |  | A1 |
| est_2 | main | In Student software projects, 2026 cohort versus 2024 cohort on LOC. | −0.69∗ | A2 |
| est_8 | main | In Student software projects, 2026 cohort versus 2024 cohort on SLOC. | −0.69∗ | A2 |
| est_11 | main | In Student software projects, 2026 cohort versus 2024 cohort on Halstead Effort. | −0.79∗ | A2 |
| est_14 | main | In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic Complexity. | −0.75∗ | A2, A4 |
| est_17 | main | In Student software projects, 2026 cohort versus 2024 cohort on Maintainability Index. | +0 .52∗ | A3 |
| est_28 | main | In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic-complexity density. | −0.37 | A3 |
| est_29 | main | In Student software projects, 2026 cohort versus 2024 cohort on Halstead-effort density. | −0.70 | A3 |
