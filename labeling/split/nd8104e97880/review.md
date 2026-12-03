# Split extraction, a trial — Teaching Algorithms and Data Structures with a Test-Driven Development Framework (nd8104e97880)

Four passes run 2026-12-03 01:03 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 60,051 input and 67,273 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Stanford RCT | A 14-week intervention focused on linked lists and binary trees where undergraduates used a scaffolded TDD framework versus a traditional implement-then-test workflow. | 100 computer science undergraduates | p. 2 ✓ “The 14-week intervention focused on linked lists and binary trees, wherein the experimental group utilized pre-configured test scaffolds” |
| T2 | Longitudinal Cohort Study (Chengdu) | A data structures course across three academic years evaluating a scaffolded TDD framework compared to traditional methodology. | 235 students across three consecutive academic years | p. 2 ✓ “The longitudinal cohort study recruited 235 students across three consecutive academic years, comprising a control cohort (2021, n =115) following traditional methodology” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Traditional workflow | traditional implement-then-test workflows | computer science undergraduates | 50 | p. 2 ✓ “the control group (n =50) following traditional ”implement-then-test” workflows [ 8].” | p. 2 ✓ “the control group (n =50) following traditional ”implement-then-test” workflows [ 8].” |
| T1 | T1 |  |  | Scaffolded TDD | pre-configured test scaffolds with embedded validation patterns | computer science undergraduates | 50 | p. 2 ✓ “experimental group (n=50) using scaffolded TDD” | p. 2 ✓ “wherein the experimental group utilized pre-configured test scaffolds (JUnit 5.8.2 for Java, Pytest 7.1.2 for Python) with embedded validation patterns” |
| C2 | T2 | yes | no_ai_prior | Control cohort (2021) | traditional methodology without the scaffolded TDD | students | 115 | p. 2 ✓ “comprising a control cohort (2021, n =115) following traditional methodology” | p. 2 ✓ “comprising a control cohort (2021, n =115) following traditional methodology” |
| T2 | T2 |  |  | Intervention cohorts (2022-2023) | scaffolded TDD framework | students | 120 | p. 2 ✓ “intervention cohorts (2022–2023, n=120) utilizing scaffolded TDD.” | p. 2 ✓ “intervention cohorts (2022–2023, n=120) utilizing scaffolded TDD.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Defect density | errors/KLOC | down | performance | error_count | productivity_quality | output | via SonarQube 9.7 static analysis | p. 2 ✓ “Metrics encompassed defect density (errors/KLOC via SonarQube 9.7 [ 9]), test coverage (JaCoCo/Coverage.py ≥80% line coverage [ 10])” |
| O2 | Test coverage | percentage | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | JaCoCo/Coverage.py ≥80% line coverage | p. 5 ✓ “+15.6 percentage-point increase in test coverage (83.2% vs. 72.4%; F(1,99) = 18.3, p<0.001) confirms the systematic integration” |
| O3 | First-run success rate | percentage | up | performance | pass_rate | productivity_quality | output | GitHub Actions CI pipelines | p. 5 ✓ “First-run success rate surge to 71.2% (vs. 42.0% baseline; 𝜒2=16.9, p<0.001, OR=3.41) demonstrates how real-time debugging instrumentation transformed trial-and-error approaches” |
| O4 | Conceptual understanding | score | up | performance | rating | productivity_quality | output | normalized exam scores adjusted for difficulty variance | p. 2 ✓ “Conceptual understanding was measured by normalized exam scores adjusted for difficulty variance;” |
| O5 | Debugging time | minutes | down | performance | duration | productivity_time | worker | tracked through a custom VS Code extension | p. 2 ✓ “Debugging time was tracked through a custom VS Code extension;” |
| O6 | Pass Rate | percentage | up | performance | pass_rate | productivity_quality | worker | course pass rates | p. 7 ✓ “89.4% course pass rates through closed-loop verification workflows, and 62.5% debugging reduction” |
| O7 | Excellence Rate (A+) | percentage | up | performance | pass_rate | productivity_quality | worker | course grades | p. 5 ✓ “the 28.6 percentage-point increase in A+ grades far surpasses the 8-12% range observed in prior TDD studies” |
| O8 | Authored own tests | percentage | up | behaviour |  | adoption_usage | worker | proportion of students who authored tests independently | p. 5 ✓ “83.6% of students authored their own tests after the intervention—a dramatic increase from the baseline of 28.7% pre-TDD” |
| O9 | Imposter syndrome | Likert scale ratings | down | subjective |  | secondary_outcome | worker | qualitative feedback surveys | p. 5 ✓ “qualitative feedback revealed a 67.3% reduction in reported ”imposter syndrome” (with Likert scale ratings dropping from 3.2 to 1.05)” |
| O10 | Self-efficacy | multiplier | up | subjective |  | secondary_outcome | worker | self-reported | p. 5 ✓ “alongside a 2.4× increase in self-efficacy when tackling advanced topics such as graph algorithms.” |
| O11 | Cognitive Load (NASA-TLX) | score | down | subjective |  | secondary_outcome | worker | NASA-TLX assessment | p. 7 ✓ “Crucially, NASA-TLX measurements confirm 43% cognitive load reduction, directly resolving the dual-task overload plaguing introductory programming” |
| O12 | Assignment completion time | percentage faster | down | performance | duration | productivity_time | worker | completion time tracking | p. 7 ✓ “collectively fostering 37% faster assignment completion and 89% higher problem-solving confidence.” |
| O13 | Problem-solving confidence | percentage higher | up | subjective |  | secondary_outcome | worker | self-reported | p. 7 ✓ “collectively fostering 37% faster assignment completion and 89% higher problem-solving confidence.” |
| O14 | Motivation | percentage increase | up | subjective |  | secondary_outcome | worker | self-reported | p. 7 ✓ “directly resolving the dual-task overload plaguing introductory programming while stimulating engagement (78% motivation increase).” |
| O15 | Debugging Success Rate | percentage | up | performance | pass_rate | productivity_quality | output | success passing CI tests in the debugging phase | p. 4 ✓ “Key outcomes include 89.4% first-pass rate at ≥85% coverage [20], plus predictive debugging highlighting error-prone LOC via heatmaps” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Stanford RCT, Scaffolded TDD versus Traditional workflow on Defect density. | p. 4 ✓ “52.9% decrease (8.7→4.1 errors/KLOC; t(98)=2.75, p=0.007, Cohen’s d=0.82) reflects the framework’s success in mitigating syntactic-vs-semantic mismatch” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Stanford RCT, Scaffolded TDD versus Traditional workflow on Test coverage. | p. 5 ✓ “+15.6 percentage-point increase in test coverage (83.2% vs. 72.4%; F(1,99) = 18.3, p<0.001) confirms the systematic integration” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Stanford RCT, Scaffolded TDD versus Traditional workflow on First-run success rate. | p. 5 ✓ “First-run success rate surge to 71.2% (vs. 42.0% baseline; 𝜒2=16.9, p<0.001, OR=3.41) demonstrates how real-time debugging instrumentation transformed trial-and-error approaches” |
| E4 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Conceptual understanding. | p. 5 ✓ “score enhancement of +21.5 mean points (SD=8.3, t(233)=16.2, p<0.01, 95% CI [19.1, 23.9]) represents a pedagogical breakthrough” |
| E5 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging time. | p. 5 ✓ “the 62.5% reduction in debugging time (from 18.4 to 6.9 minutes; t(198) =7.32, p<0.01) [17] directly addresses the cognitive overload problem” |
| E6 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Pass Rate. | p. 7 ✓ “89.4% course pass rates through closed-loop verification workflows, and 62.5% debugging reduction” |
| E7 | T2 | T2 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table 4 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Excellence Rate (A+). | p. 5 ✓ “the 28.6 percentage-point increase in A+ grades far surpasses the 8-12% range observed in prior TDD studies” |
| E8 | T2 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Authored own tests. | p. 5 ✓ “83.6% of students authored their own tests after the intervention—a dramatic increase from the baseline of 28.7% pre-TDD” |
| E9 | T2 | T2 vs C2 | O9 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Imposter syndrome. | p. 5 ✓ “qualitative feedback revealed a 67.3% reduction in reported ”imposter syndrome” (with Likert scale ratings dropping from 3.2 to 1.05)” |
| E10 | T2 | T2 vs C2 | O10 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Self-efficacy. | p. 5 ✓ “alongside a 2.4× increase in self-efficacy when tackling advanced topics such as graph algorithms.” |
| E11 | T2 | T2 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Table 3 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Cognitive Load (NASA-TLX). | p. 7 ✓ “Crucially, NASA-TLX measurements confirm 43% cognitive load reduction, directly resolving the dual-task overload plaguing introductory programming” |
| E12 | T2 | T2 vs C2 | O12 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Assignment completion time. | p. 7 ✓ “collectively fostering 37% faster assignment completion and 89% higher problem-solving confidence.” |
| E13 | T2 | T2 vs C2 | O13 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Problem-solving confidence. | p. 7 ✓ “collectively fostering 37% faster assignment completion and 89% higher problem-solving confidence.” |
| E14 | T2 | T2 vs C2 | O14 | full sample |  | ai_vs_no_ai |  |  | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Motivation. | p. 7 ✓ “directly resolving the dual-task overload plaguing introductory programming while stimulating engagement (78% motivation increase).” |
| E15 | T2 | T2 vs C2 | O15 | full sample |  | ai_vs_no_ai |  | Table 3 | In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging Success Rate. | p. 4 ✓ “Key outcomes include 89.4% first-pass rate at ≥85% coverage [20], plus predictive debugging highlighting error-prone LOC via heatmaps” |

## b. The exhibits as printed

### Table 1 (p. 2) — Cross-cohort consistency control.

Cells found on the page: 2/2 (table_cells).

| Dimension | 2021 vs 2022-2023 Implementation |
|---|---|
| Course content | Identical core syllabus (linked lists/binary trees/graphs) verified through syllabus cross-comparison |
| Instructional team | Same lead instructor; TA training standardized using common rubrics |
| Assessment | Final exams: 70% identical core questions + 30% rotated items |
| Grading | Blind double-marking with inter-rater reliability >0.85 (Cohen’s 𝜅) |

### Table 2 (p. 3) — Pedagogical adaptation of 12 industry-grade test patterns.

Cells found on the page: 2/2 (table_cells).

| Test Type | Cognitive Objective | Data Structure Application Example |
|---|---|---|
| Boundary Test | Critical condition mastery | Null pointer/extreme value handling |
| Functional Test | Core algorithm validation | Linked list merge scenarios (Figures . 1,2) |
| Integration Test | Component interaction | Cross-module operations (list-tree hybrid) |
| Concurrency Test | Thread safety awareness | Queue operations in multithreading |
| Performance Test | Complexity analysis | Sorting algorithm runtime comparison |
| Fault Injection | Exception handling | Illegal pointer detection |
| Regression Test | Version control literacy | Historical function verification |
| Fuzz Testing | System robustness | Randomized input sequences |
| Equivalence Partitioning | Logic abstraction | Positive/negative/zero integer lists |
| State Transition | Behavioral modeling | Stack push/pop state validation |
| Metaprogramming Test | Reflection concepts | Dynamic binary tree property checks |
| Visualization Test | Structural comprehension | Graphical node relationship assertions (Figure 1) |

### Table 3 (p. 4) — Cognitive load and task performance metric.

Cells found on the page: 9/9 (table_cells).

| Phase | Cognitive Load (NASA-TLX) | Avg. Duration | Success Rate |
|---|---|---|---|
| Implementation | 28.3 ± 4.1 | 9.2 min | 72.1% |
| Debugging | 41.7 ± 5.3 → 25.02 ± 3.9* | 6.9 min | 89.4%* |
| Validation | 19.6 ± 2.8 | 2.1 min | 97.3% |

*Notes:* **p<0.01 vs. control group [19].

### Table 4 (p. 7) — Effectiveness comparison of TDD instructional framework implementation (2021 vs 2023).

Cells found on the page: 9/9 (table_cells).

| Metric | Baseline (2021 pre-TDD) | Post-TDD (2023) | Improvement |
|---|---|---|---|
| Average Score (%) | 68.4 ( ±9.2) | 89.9 ( ±5.7) | +21.5** |
| Pass Rate | 67.2% | 89.4% | +22.2 p.p. * |
| Excellence Rate (A+) | 12.7% | 41.3% | +28.6 p.p. * |

*Notes:* Caption: *p < 0.05, **p < 0.01

### Figure 1 (p. 3) — Predefined linked list merge test scenario.

A predefined test scenario showing linked list merging structure visualization.

### Figure 2 (p. 3) — TDD scaffold code architecture.

Diagram illustrating the architecture of the provided scaffold code.

### Figure 3 (p. 4) — Difficulty progression model.

Visual representation of the progression in problem difficulty.

### Figure 4 (p. 4) — Multi-platform deployment architecture of TDD instructional scaffold.

Architecture diagram for multi-platform deployment of the TDD instructional scaffold.

### Figure 5 (p. 5) — Expected merging result of linked lists in Figure 1.

Visualization of the target result when successfully merging lists.

### Figure 6 (p. 5) — Code for linked list merge.

Implementation code snippet for merging linked lists.

### Figure 7 (p. 6) — Unexpected code execution result of linked lists in Figure 1.

Screenshot or visual output representing a failed test or error in list merging.

### Figure 8 (p. 6) — Expected code execution result of linked lists in Figure 1

Screenshot or visual output representing the passing test logic.

### Figure 9 (p. 6) — Scaffolded TDD workflow.

A flowchart or diagram depicting the entire TDD process workflow.

### Figure 10 (p. 7) — AI-TDD synergy framework: real-time data flow between adaptive test generation and debugging hints.

A flowchart detailing the data exchange and synergy between AI systems and the TDD approach.

### Numbers stated in the text

- p. 1 ✓ “Nevertheless, these courses persistently exhibit a pedagogical paradox: while students demonstrate strong theoretical comprehension (>80% exam pass rates), multi-institutional studies confirm >60% fail to implement correct solutions when independently configuring test environments [ 2].” — Theoretical comprehension and implementation failure rates of students.
- p. 1 ✓ “Despite industrial success in reducing defects by 40-60% [ 4], the educational adaptation of Test-Driven Development (TDD) reveals critical limitations.” — Reduction of defects through Test-Driven Development in an industrial context.
- p. 1 ✓ “Most critically, the integration of boundary/functional test patterns – essential for professional verification – remains absent in 85% of curricula [7].” — Percentage of curricula lacking boundary and functional test patterns.
- p. 1 ✓ “Validated through RCTs (N=100) and longitudinal studies (N =235), our solution demonstrates 52.9% defect reduction, 43% cognitive load decrease (NASA-TLX), and the first scalable model for cross-institutional TDD pedagogy.” — Sample sizes for RCTs and longitudinal studies, plus effectiveness on defect and cognitive load.
- p. 2 ✓ “Participants were randomly assigned to either the experimental group (n=50) using scaffolded TDD or the control group (n =50) following traditional ”implement-then-test” workflows [ 8].” — Sample sizes for the experimental and control groups.
- p. 2 ✓ “The longitudinal cohort study recruited 235 students across three consecutive academic years, comprising a control cohort (2021, n =115) following traditional methodology and intervention cohorts (2022–2023, n=120) utilizing scaffolded TDD.” — Total students in the longitudinal cohort study and sample size by cohort groups.
- p. 2 ✓ “Such visualization significantly lowers cognitive load by transforming abstract data structures into intuitive diagrams [ 11], resulting in 68% higher student engagement as learners immediately grasp input-output relationships without decoding textual descriptions.” — Increase in student engagement due to data structure visualization.
- p. 2 ✓ “Building upon this visual scaffolding, preconfigured test frameworks eliminate approximately 80% of auxiliary code traditionally written by students [ 12], thereby preventing frustration from syntax errors in test setup.” — Percentage of auxiliary code eliminated by preconfigured test frameworks.
- p. 2 ✓ “This concentrated focus reduces debugging time by 62% while increasing successful first-run attempts by 89%.” — Percentage reduction in debugging time and increase in successful first-run attempts.
- p. 3 ✓ “The deployment process incorporates several key features, including deliberately failing initial tests to adhere to the Test-Driven Development (TDD) ”Red” phase methodology [2] and implementing an embedded coverage threshold requirement of ≥85% to ensure code quality [ 15].” — Minimum threshold requirement for embedded test code coverage.
- p. 3 ✓ “This approach enforces selective attention on algorithms, reducing working memory by 43% [16].” — Reduction in working memory load through selective attention.
- p. 4 ✓ “Educational Impact:Shortens debugging iteration cycles from 18.4 to 6.9 min [17].” — Reduction in iteration cycles duration for debugging.
- p. 4 ✓ “Green Phase: Incremental fixes achieve test passing (avg. 3.2 iterations [18])” — Average number of iterations to pass testing.
- p. 4 ✓ “Key outcomes include 89.4% first-pass rate at ≥85% coverage [20], plus predictive debugging highlighting error-prone LOC via heatmaps [21].” — First-pass rate outcome and its corresponding code coverage requirement.
- p. 4 ✓ “•52.9% decrease (8.7→4.1 errors/KLOC; t(98)=2.75, p=0.007, Cohen’s d=0.82) reflects the framework’s success in mitigating syntactic-vs-semantic mismatch – a persistent challenge in data structures education where students often write syntactically valid but logically flawed code.” — Statistical metrics showcasing decrease in defect density errors.
- p. 5 ✓ “•+15.6 percentage-point increase in test coverage (83.2% vs. 72.4%; F(1,99) = 18.3, p<0.001) confirms the systematic integration of 12 industry-grade verification patterns successfully elevated student work to professional standards.” — Percentage-point increase and statistics in test coverage metrics.
- p. 5 ✓ “The magnitude of improvement exceeds typical educational interventions (meta-analysis mean ≈8% [17]), indicating exceptional pattern internalization.” — Typical magnitude mean for educational intervention improvements from a meta-analysis.
- p. 5 ✓ “•First-run success rate surge to 71.2% (vs. 42.0% baseline; 𝜒2=16.9, p<0.001, OR=3.41) demonstrates how real-time debugging instrumentation transformed trial-and-error approaches into precision problem-solving – a critical shift for foundational CS courses where initial success strongly predicts long-term retention [18].” — Increase and comparison figures describing first-run success rate surges.
- p. 5 ✓ “Across three academic cohorts (N =235), the intervention produced sustained improvements through iterative refinement:” — The overall sample size of the three academic cohorts.
- p. 5 ✓ “First, the score enhancement of +21.5 mean points (SD=8.3, t(233)=16.2, p<0.01, 95% CI [19.1, 23.9]) represents a pedagogical breakthrough, as conventional data structures curricula typically achieve only marginal gains of ≤5 points through incremental methods [ 19], suggesting that scaffolded test-driven development (TDD) fundamentally restructures the learning curve.” — Increase in test scores representing pedagogical improvements compared to typical historical gains.
- p. 5 ✓ “Second, the 62.5% reduction in debugging time (from 18.4 to 6.9 minutes; t(198) =7.32, p<0.01) [17] directly addresses the cognitive overload problem identified in Section 2.3, with these time savings surpassing even those reported for professional integrated development environment (IDE) tools (which typically achieve only 30-40% reductions [20]), thereby highlighting the framework’s optimized educational impact.” — Comparison of debugging time reduction against typical IDE reductions.
- p. 5 ✓ “Most notably, 83.6% of students authored their own tests after the intervention—a dramatic increase from the baseline of 28.7% pre-TDD—indicating a successful transfer of verification skills, which has historically been an elusive outcome in introductory computer science (CS1/CS2) courses where test writing is typically instructor-driven rather than student-initiated [21].” — Increase in the percentage of students successfully authoring their own functional tests post-intervention.
- p. 5 ✓ “Beyond quantitative metrics, qualitative feedback revealed a 67.3% reduction in reported ”imposter syndrome” (with Likert scale ratings dropping from 3.2 to 1.05), alongside a 2.4× increase in self-efficacy when tackling advanced topics such as graph algorithms.” — Feedback improvements in student imposter syndrome scales and specific numerical gains in self-efficacy.
- p. 5 ✓ “Notably, the 28.6 percentage-point increase in A+ grades far surpasses the 8-12% range observed in prior TDD studies [ 22], suggesting the scaffolded approach uniquely benefits high-achievers without compromising baseline pass rates – a critical equity consideration in computing education.” — Increase in top excellence grades generated by this method over older study ranges.
- p. 5 ✓ “Specifically, LLM-based test synthesizers [ 22] accelerate case generation 3.7 × faster than manual design while maintaining equivalent functional coverage (98.2% vs. 97.8% in boundary case detection) but introduce quality control risks that require human validation of 30% AI-generated cases – yielding a net efficiency gain of 2.6 × after auditing overhead – supplemented by pedagogical alignment audits targeting common misconceptions.” — Acceleration multipliers and coverage measurements of LLM-based test generation workflows versus manual test design.
- p. 5 ✓ “In cognitive-aware debugging contexts, systems like DeepDebug [ 23] achieve 92.4% error diagnosis accuracy with pedagogical appropriateness comparable to expert tutors (89.3% vs. 91.7% on rubric assessments) while potentially fostering diagnostic dependency—a risk mitigated through phased intervention protocols:” — Diagnosis accuracy rates and pedagogical equivalence percentages of DeepDebug testing environments.
- p. 7 ✓ “Empirical validations across controlled trials and longitudinal studies demonstrate transformative outcomes: 52.9% defect density reduction (8.7±1.2 to 4.1 ±0.8 errors/KLOC, t(98) =2.75, p=0.007), 89.4% course pass rates through closed-loop verification workflows, and 62.5% debugging reduction (18.4 →6.9 min, t (235) =7.32, p<0.01)—collectively fostering 37% faster assignment completion and 89% higher problem-solving confidence.” — Comprehensive summary of defect density, pass rates, debugging time, completion speed and confidence outcomes.
- p. 7 ✓ “Crucially, NASA-TLX measurements confirm 43% cognitive load reduction, directly resolving the dual-task overload plaguing introductory programming while stimulating engagement (78% motivation increase).” — Cognitive load reduction and subsequent motivation increase percentage outcomes.
- p. 7 ✓ “While demonstrating robust cross-institutional scalability through its platform-agnostic architecture—as evidenced by consistent performance metrics across diverse institutional deployments—current limitations include domain specificity toward data structures with limited OOP/functional coverage and scalability tradeoffs exhibiting >200ms latency at 500+ concurrent users.” — Platform constraints represented by latency speeds under high concurrent user load.
- p. 7 ✓ “Future development should therefore prioritize minimalist AI augmentation preserving TDD’s red-green-refactor cycle integrity, with critical trajectories encompassing: (1) cross-language generalization of test patterns for emerging languages like Rust/Go, (2) longitudinal tracking of TDD competency retention in industrial environments, and (3) MOOC-scalable architectures supporting >10,000 learners with asynchronous feedback pipelines.” — Target learner support scale designated for future MOOC-scalable architecture goals.

## c. The estimates mapped to the estimands

### E1 — In Stanford RCT, Scaffolded TDD versus Traditional workflow on Defect density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | Difference in means, reported as percent reduction |  | 8.7 | 1.2 |  | 4.1 | 0.8 | 100 | 52.9% decrease | -52.9 | percent_change | percent |  |  | 0.007 | p=0.007 | t(98) =2.75 |  | p. 7 ✓ “52.9% defect density reduction (8.7±1.2 to 4.1 ±0.8 errors/KLOC, t(98) =2.75, p=0.007)” |  |
| E1_est2 | supporting | text | Standardized effect size |  | 8.7 |  |  | 4.1 |  | 100 | 0.82 | 0.82 | standardized_difference | sd_units |  |  | 0.007 | p=0.007 | t(98)=2.75 |  | p. 4 ✓ “52.9% decrease (8.7→4.1 errors/KLOC; t(98)=2.75, p=0.007, Cohen’s d=0.82)” |  |

*Why E1_est1 is the main estimate:* Main estimate reported in the text.

### E2 — In Stanford RCT, Scaffolded TDD versus Traditional workflow on Test coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | text | Difference in means, reported in percentage points |  | 72.4 |  |  | 83.2 |  | 100 | +15.6 | 15.6 | mean_difference | percentage_points |  |  |  | <0.001 | F(1,99) = 18.3 |  | p. 5 ✓ “+15.6 percentage-point increase in test coverage (83.2% vs. 72.4%; F(1,99) = 18.3, p<0.001)” |  |

*Why E2_est1 is the main estimate:* Main estimate reported in the text.

### E3 — In Stanford RCT, Scaffolded TDD versus Traditional workflow on First-run success rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | text | Odds ratio |  | 42.0 |  |  | 71.2 |  | 100 | 3.41 | 3.41 | ratio | ratio |  |  |  | <0.001 | 𝜒2=16.9 |  | p. 5 ✓ “First-run success rate surge to 71.2% (vs. 42.0% baseline; 𝜒2=16.9, p<0.001, OR=3.41)” |  |

*Why E3_est1 is the main estimate:* Main estimate reported in the text.

### E4 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Conceptual understanding.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 4, col Improvement, row Average Score (%) | Difference in means |  | 68.4 | 9.2 |  | 89.9 | 5.7 | 235 | +21.5** | 21.5 | mean_difference | points | 8.3 | [19.1, 23.9] |  | <0.01 | t(233)=16.2 |  | p. 7 ✓ “+21.5**” | p. 5 ✓ “score enhancement of +21.5 mean points (SD=8.3, t(233)=16.2, p<0.01, 95% CI [19.1, 23.9])” |

*Why E4_est1 is the main estimate:* Reported in the main results table.

### E5 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 3, col Avg. Duration, row Debugging | Percent reduction |  | 18.4 |  |  | 6.9 |  | 235 | 62.5% reduction | -62.5 | percent_change | percent |  |  |  | <0.01 | t(198) =7.32 |  | p. 4 ✓ “6.9 min” | p. 5 ✓ “the 62.5% reduction in debugging time (from 18.4 to 6.9 minutes; t(198) =7.32, p<0.01)” |

*Why E5_est1 is the main estimate:* Main estimate reported in table and supplemented by text.

### E6 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Pass Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 4, col Improvement, row Pass Rate | Difference in percentage points |  | 67.2 |  |  | 89.4 |  |  | +22.2 p.p. * | 22.2 | mean_difference | percentage_points |  |  |  | < 0.05 |  |  | p. 7 ✓ “+22.2 p.p. *” |  |

*Why E6_est1 is the main estimate:* Reported in the main results table.

### E7 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Excellence Rate (A+).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 4, col Improvement, row Excellence Rate (A+) | Difference in percentage points |  | 12.7 |  |  | 41.3 |  |  | +28.6 p.p. * | 28.6 | mean_difference | percentage_points |  |  |  | < 0.05 |  |  | p. 7 ✓ “+28.6 p.p. *” | p. 5 ✓ “the 28.6 percentage-point increase in A+ grades” |

*Why E7_est1 is the main estimate:* Reported in the main results table.

### E8 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Authored own tests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | text | Comparison of means |  | 28.7 |  |  | 83.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “83.6% of students authored their own tests after the intervention—a dramatic increase from the baseline of 28.7% pre-TDD” |  |

*Why E8_est1 is the main estimate:* Main estimate reported in the text.

### E9 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Imposter syndrome.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | text | Percent reduction |  | 3.2 |  |  | 1.05 |  |  | 67.3% reduction | -67.3 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “67.3% reduction in reported ”imposter syndrome” (with Likert scale ratings dropping from 3.2 to 1.05)” |  |

*Why E9_est1 is the main estimate:* Main estimate reported in the text.

### E10 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Self-efficacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | text | Multiplier |  |  |  |  |  |  |  | 2.4× | 2.4 | ratio | ratio |  |  |  |  |  |  | p. 5 ✓ “2.4× increase in self-efficacy” |  |

*Why E10_est1 is the main estimate:* Main estimate reported in the text.

### E11 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Cognitive Load (NASA-TLX).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 3, col Cognitive Load (NASA-TLX), row Debugging | Percent reduction reported in text |  | 41.7 | 5.3 |  | 25.02 | 3.9 |  | 43% cognitive load reduction | -43.0 | percent_change | percent |  |  |  | <0.01 |  |  | p. 4 ✓ “41.7 ± 5.3 → 25.02 ± 3.9*” | p. 7 ✓ “43% cognitive load reduction” |

*Why E11_est1 is the main estimate:* Main estimate reported in table and text.

### E12 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Assignment completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | text | Percent faster |  |  |  |  |  |  |  | 37% faster | -37.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “37% faster assignment completion” |  |

*Why E12_est1 is the main estimate:* Main estimate reported in the text.

### E13 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Problem-solving confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | text | Percent increase |  |  |  |  |  |  |  | 89% higher | 89.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “89% higher problem-solving confidence” |  |

*Why E13_est1 is the main estimate:* Main estimate reported in the text.

### E14 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | text | Percent increase |  |  |  |  |  |  |  | 78% motivation increase | 78.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “78% motivation increase” |  |

*Why E14_est1 is the main estimate:* Main estimate reported in the text.

### E15 — In Longitudinal Cohort Study (Chengdu), Intervention cohorts (2022-2023) versus Control cohort (2021) on Debugging Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 3, col Success Rate, row Debugging | Reported mean for treatment group |  |  |  |  | 89.4 |  |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 4 ✓ “89.4%*” |  |

*Why E15_est1 is the main estimate:* Main estimate reported in the table.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row Implementation, column Cognitive Load (NASA-TLX): cognitive load during the implementation phase for the treatment group
- Table 3, row Validation, column Cognitive Load (NASA-TLX): cognitive load during the validation phase for the treatment group
- Table 3, row Implementation, column Avg. Duration: duration of the implementation phase for the treatment group
- Table 3, row Validation, column Avg. Duration: duration of the validation phase for the treatment group
- Table 3, row Implementation, column Success Rate: success rate of the implementation phase for the treatment group
- Table 3, row Validation, column Success Rate: success rate of the validation phase for the treatment group

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | 2021 (p. 2 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | null |
| sample_size | 235 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper does not test generative AI; it tests a scaffolded Test-Driven Development (TDD) software framework. AI is only mentioned in the discussion as a future integration." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "implementing linked lists and binary trees" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "closed" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional workflow" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "computer science undergraduates" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 50 (p. 2 ✓) |
| arm_description | "traditional implement-then-test workflows" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Scaffolded TDD" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "computer science undergraduates" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 50 (p. 2 ✓) |
| arm_description | "pre-configured test scaffolds with embedded validation patterns" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Data Structures course assignments" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control cohort (2021)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 115 (p. 2 ✓) |
| arm_description | "traditional methodology without the scaffolded TDD" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Intervention cohorts (2022-2023)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "scaffolded TDD framework" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 4 arm(s), 31 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 106/106.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Defect density | full sample |  | reference | ✓ |  | 8.7 | 1.2 |  |  |  | text |
| T1 | T1 | C | Defect density | full sample |  | main | ✓ |  | 4.1 | 0.8 | 52.9% decrease |  | 0.007 | text |
| T1 | T1 | C | Defect density | full sample |  | supporting |  |  | 4.1 |  | 0.82 |  | 0.007 | text |
| T1 | C |  | Test coverage | full sample |  | reference | ✓ |  | 72.4 |  |  |  |  | text |
| T1 | T1 | C | Test coverage | full sample |  | main | ✓ |  | 83.2 |  | +15.6 |  | <0.001 | text |
| T1 | C |  | First-run success rate | full sample |  | reference | ✓ |  | 42.0 |  |  |  |  | text |
| T1 | T1 | C | First-run success rate | full sample |  | main | ✓ |  | 71.2 |  | 3.41 |  | <0.001 | text |
| T2 | C2 |  | Conceptual understanding | full sample |  | reference | ✓ |  | 68.4 | 9.2 |  |  |  | Table 4, col Improvement, row Average Score (%) |
| T2 | T2 | C2 | Conceptual understanding | full sample |  | main | ✓ |  | 89.9 | 5.7 | +21.5** | 8.3 | <0.01 | Table 4, col Improvement, row Average Score (%) |
| T2 | C2 |  | Debugging time | full sample |  | reference | ✓ |  | 18.4 |  |  |  |  | Table 3, col Avg. Duration, row Debugging |
| T2 | T2 | C2 | Debugging time | full sample |  | main | ✓ |  | 6.9 |  | 62.5% reduction |  | <0.01 | Table 3, col Avg. Duration, row Debugging |
| T2 | C2 |  | Pass Rate | full sample |  | reference | ✓ |  | 67.2 |  |  |  |  | Table 4, col Improvement, row Pass Rate |
| T2 | T2 | C2 | Pass Rate | full sample |  | main | ✓ |  | 89.4 |  | +22.2 p.p. * |  | < 0.05 | Table 4, col Improvement, row Pass Rate |
| T2 | C2 |  | Excellence Rate (A+) | full sample |  | reference | ✓ |  | 12.7 |  |  |  |  | Table 4, col Improvement, row Excellence Rate (A+) |
| T2 | T2 | C2 | Excellence Rate (A+) | full sample |  | main | ✓ |  | 41.3 |  | +28.6 p.p. * |  | < 0.05 | Table 4, col Improvement, row Excellence Rate (A+) |
| T2 | C2 |  | Authored own tests | full sample |  | reference | ✓ |  | 28.7 |  |  |  |  | text |
| T2 | T2 | C2 | Authored own tests | full sample |  | main | ✓ |  | 83.6 |  |  |  |  | text |
| T2 | C2 |  | Imposter syndrome | full sample |  | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T2 | T2 | C2 | Imposter syndrome | full sample |  | main | ✓ |  | 1.05 |  | 67.3% reduction |  |  | text |
| T2 | C2 |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Self-efficacy | full sample |  | main | ✓ |  |  |  | 2.4× |  |  | text |
| T2 | C2 |  | Cognitive Load (NASA-TLX) | full sample |  | reference | ✓ |  | 41.7 | 5.3 |  |  |  | Table 3, col Cognitive Load (NASA-TLX), row Debugging |
| T2 | T2 | C2 | Cognitive Load (NASA-TLX) | full sample |  | main | ✓ |  | 25.02 | 3.9 | 43% cognitive load reduction |  | <0.01 | Table 3, col Cognitive Load (NASA-TLX), row Debugging |
| T2 | C2 |  | Assignment completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Assignment completion time | full sample |  | main | ✓ |  |  |  | 37% faster |  |  | text |
| T2 | C2 |  | Problem-solving confidence | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Problem-solving confidence | full sample |  | main | ✓ |  |  |  | 89% higher |  |  | text |
| T2 | C2 |  | Motivation | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Motivation | full sample |  | main | ✓ |  |  |  | 78% motivation increase |  |  | text |
| T2 | C2 |  | Debugging Success Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Success Rate, row Debugging |
| T2 | T2 | C2 | Debugging Success Rate | full sample |  | main | ✓ |  | 89.4 |  |  |  | <0.01 | Table 3, col Success Rate, row Debugging |

### Checks: 10 failing, 19 warnings

- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 68.4 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 9.2 does not appear in its quote
- **fail** `tasks[1].results[1].stats:mean` number_not_in_quote: mean = 89.9 does not appear in its quote
- **fail** `tasks[1].results[1].stats:sd` number_not_in_quote: sd = 5.7 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 67.2 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = 89.4 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 12.7 does not appear in its quote
- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 41.3 does not appear in its quote
- **fail** `estimates[E5_est1]` source_cell_mismatch: effect -62.5 is not printed in the cited cell “6.9 min” (Table 3, row “Debugging”, column “Avg. Duration”)
- **fail** `estimates[E11_est1]` source_cell_mismatch: effect -43.0 is not printed in the cited cell “41.7 ± 5.3 → 25.02 ± 3.9*” (Table 3, row “Debugging”, column “Cognitive Load (NASA-TLX)”)
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 235 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 235 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect_value` effect_vs_means: a raw difference of 15.6 but the means 83.2 vs 72.4 differ by 10.8
- **warn** `estimates[E4_est1]` number_not_in_source_row: se = 8.3 is not in the cited row “Average Score (%)” nor its SE row
- **warn** `estimates[E4_est1]` number_not_in_source_row: ci_low = 19.1 is not in the cited row “Average Score (%)” nor its SE row
- **warn** `estimates[E4_est1]` number_not_in_source_row: ci_high = 23.9 is not in the cited row “Average Score (%)” nor its SE row
- **warn** `estimates[E5_est1]` number_not_in_source_row: mean_ref = 18.4 is not in the cited row “Debugging” nor its SE row
- **info** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Implementation” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Validation” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Baseline (2021 pre-TDD)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Post-TDD (2023)” of Table 4 is never cited although the panel is in use
- **warn** `estimates[E1_est1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E4_est1]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 0.29
- **warn** `estimates[E4_est1]` t_se_inconsistent: statistic 't(233)=16.2' but effect/se = 2.59
- **warn** `estimates[E11_est1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 16 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 51 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'lab_rct' by 2 of 3 readings; also field_rct (1)
- `study.incentivized`: 'yes' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
