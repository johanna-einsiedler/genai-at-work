# The abstract's claims — Teaching Algorithms and Data Structures with a Test-Driven Development Framework (nd8104e97880)

Two calls run 2026-12-03 16:02 with gemini-3.1-pro-preview, prompt version de773e57b5; 5,395 input and 6,159 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–1 (2,732 characters, ending at heading: 2 Methodology), 15 sentences.

8 sentences, 4 results: 4 with a number, 0 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 2 exact, 0 consistent, 0 partial, 2 none; 10/18 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Data Structures education faces a fundamental challenge in bridging theoretical knowledge with practical implementation, where students’ cognitive overload in testing environments often hinders successful coding outcomes. |  |  |  |  |  |  |
| A2 | method | This study introduces an AI-enhanced, scaffolded Test-Driven Development (AI-TDD) framework that integrates: (1) 12 industry-grade test patterns for cognitive decoupling, (2) a Red-Green-Refactor learning cycle with real-time feedback, and (3) LLM (Large Language Model)-powered dynamic test generation and debugging assistance (DeepDebug integration). | 1, 12, 2, 3 |  |  |  |  |  |
| A3 | result | In a Stanford RCT (N=100), the framework reduced defect density by 52.9% (p<0.01) and increased test coverage by 15.6%, while longitudinal deployment in Chengdu (N=235 across 3 cohorts) achieved an 89.4% pass rate (22.2% improvement) with 62.5% faster debugging. | 52.9%, 15.6%, 89.4%, 22.2%, 62.5% | I14 (p. 1): “Validated through RCTs (N=100) and longitudinal studies (N =235), our solution demonstrates 52.9% defect reduction, 43% cognitive load decrease (NASA-TLX), and the first scalable model for crossinstitutional TDD pedagogy.” | E1_est1, E2_est1, E5_est1, E6_est1 | exact | 52.9% (abstract): exact in E1_est1.effect_reported; 15.6% (abstract): exact in E2_est1.effect_reported; 89.4% (abstract): exact in E6_est1.mean_treat; 22.2% (abstract): exact in E6_est1.effect_reported; 62.5% (abstract): exact in E5_est1.effect_reported; 100 (I14): exact in E1_est1.n_obs; 235 (I14): exact in E5_est1.n_obs; 52.9% (I14): exact in E1_est1.effect_reported; 43% (I14): not printed |  |
| A4 | result | NASA-TLX measurements confirmed 43% cognitive load reduction. | 43% | I14 (p. 1): “Validated through RCTs (N=100) and longitudinal studies (N =235), our solution demonstrates 52.9% defect reduction, 43% cognitive load decrease (NASA-TLX), and the first scalable model for crossinstitutional TDD pedagogy.” | E11_est1 | exact | 43% (abstract): exact in E11_est1.effect_reported; 100 (I14): not printed; 235 (I14): not printed; 52.9% (I14): not printed; 43% (I14): exact in E11_est1.effect_reported |  |
| A5 | result | AI augmentation further enhanced performance: LLM-generated tests demonstrated a 3.7 × improvement in creation efficiency, and DeepDebug achieved 92.4% error diagnosis accuracy, cutting average debugging time to 5.2 minutes. | 3.7 ×, 92.4%, 5.2 |  |  | none | 3.7 (abstract): not printed; 92.4% (abstract): not printed; 5.2 (abstract): not printed | The record lacks outcomes and estimates for AI augmentation, test creation efficiency, error diagnosis accuracy, and debugging time of 5.2 minutes (the recorded debugging time mean is 6.9 minutes). |
| A6 | result | The framework not only addresses the industry-academia gap through structured testing scaffolds but also demonstrates the transformative potential of AI in programming education: its adaptive test generation (boundary case coverage +37%) and personalized debugging hints establish a new intelligent pedagogy standard. | +37% |  |  | none | 37% (abstract): not printed | The record lacks outcomes for boundary case coverage or AI adaptive test generation; the number 37% appears in the record for assignment completion time, not boundary case coverage. (note: Mixes a finding with its interpretation.) |
| A7 | implication | Implemented via GitHub Classroom with YAML configuration, this solution offers educators a scalable approach to cultivate both algorithmic thinking and professional verification skills, with open-source adoption already impacting 1,200+ students globally. | 1,200+ |  |  |  |  |  |
| A8 | other | Future work will explore RLbased difficulty adaptation for MOOC-scale deployment. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (none): “AI augmentation further enhanced performance: LLM-generated tests demonstrated a 3.7 × improvement in creation efficiency, and DeepDebug achieved 92.4% error diagnosis accuracy, cutting average debugging time to 5.2 minutes.” — The record lacks outcomes and estimates for AI augmentation, test creation efficiency, error diagnosis accuracy, and debugging time of 5.2 minutes (the recorded debugging time mean is 6.9 minutes).
- **A6** (none): “The framework not only addresses the industry-academia gap through structured testing scaffolds but also demonstrates the transformative potential of AI in programming education: its adaptive test generation (boundary case coverage +37%) and personalized debugging hints establish a new intelligent pedagogy standard.” — The record lacks outcomes for boundary case coverage or AI adaptive test generation; the number 37% appears in the record for assignment completion time, not boundary case coverage.

## Main estimates no claim rests on

- E3_est1: In Stanford RCT, Scaffolded TDD versus Traditional workflow on First-run success rate. — 3.41 (text)
- E4_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Conceptual understanding. — +21.5** (Table 4, col Improvement, row Average Score (%))
- E7_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Excellence Rate (A+). — +28.6 p.p. * (Table 4, col Improvement, row Excellence Rate (A+))
- E8_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Authored own tests. — None (text)
- E9_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Imposter syndrome. — 67.3% reduction (text)
- E10_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Self-efficacy. — 2.4× (text)
- E12_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Assignment completion time. — 37% faster (text)
- E13_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Problem-solving confidence. — 89% higher (text)
- E14_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Motivation. — 78% motivation increase (text)
- E15_est1: In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging Success Rate. — None (Table 3, col Success Rate, row Debugging)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_est1 | main | In Stanford RCT, Scaffolded TDD versus Traditional workflow on Defect density. | 52.9% decrease | A3 |
| E2_est1 | main | In Stanford RCT, Scaffolded TDD versus Traditional workflow on Test coverage. | +15.6 | A3 |
| E5_est1 | main | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging time. | 62.5% reduction | A3 |
| E6_est1 | main | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Pass Rate. | +22.2 p.p. * | A3 |
| E11_est1 | main | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Cognitive Load  | 43% cognitive load reduction | A4 |
