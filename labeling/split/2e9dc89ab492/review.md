# Split extraction, a trial — Human-AI Skill Drift: Do AI Copilots Enhance Expertise Or Create Cognitive Dependency? (2e9dc89ab492)

Four passes run 2026-11-20 03:31 with gemini-3.1-pro-preview, prompt version 2b9af957a9+c10c2460c9; 77,487 input and 57,842 output tokens, about $0.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | AI-assisted knowledge work and independent skill assessments | Participants performed their standard domain tasks (consulting analysis, software development, academic writing) using their assigned AI condition in instrumented environments. Independent capabilities were additionally assessed without AI via unannounced probe tasks (Independent Task Performance), error detection tests on seeded AI outputs, and learning retention tests, which were aggregated into a Skill Drift Index (SDI) post-test. | Knowledge workers (consultants, software developers, academic researchers) | p. 5 ✓ “Participants were required to have a minimum of six months' tenure in their current role and to perform a minimum of 50% of their working time on AI-amenable knowledge tasks.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (C0) | No AI tools available | Knowledge workers | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 4 ✓ “Control None (C0) No AI tools available” |
| T1 | T1 |  |  | Low Support Minimal (C1) | Autocomplete suggestions only; no generative output | Knowledge workers | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 5 ✓ “Low Support Minimal (C1) Autocomplete suggestions only; no generative output” |
| T2 | T1 |  |  | Moderate Support Balanced (C2) | AI drafts; human reviews, edits, and approves | Knowledge workers | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 5 ✓ “Moderate Support Balanced (C2) AI drafts; human reviews, edits, and approves” |
| T3 | T1 |  |  | High Support Full (C3) | AI generates; human reviews output with minimal editing | Knowledge workers | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 5 ✓ “High Support Full (C3) AI generates; human reviews output with minimal editing” |
| T4 | T1 |  |  | Adaptive Support Dynamic (C4) | AI adjusts assistance based on real-time skill signals | Knowledge workers | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 5 ✓ “Adaptive Support Dynamic (C4) AI adjusts assistance based on real-time skill signals” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Productivity Score | tasks/hr | up | performance | throughput | productivity_time | worker | task completion rate assessed through instrumented task environments that logged all work activities | p. 5 ✓ “Productivity was operationalized as task completion rate (number of standardized tasks completed per hour) assessed through instrumented task environments that logged all work activities.” |
| O2 | Output Quality Rating | 0-10 scale | up | performance | rating | productivity_quality | output | assessed by domain-expert blind raters on standardized rubrics | p. 5 ✓ “Output Quality was assessed by domain-expert blind raters on standardized rubrics (interrater reliability ICC = 0.84).” |
| O3 | AI Over-reliance Index | proportion | down | behaviour |  | adoption_usage | worker | proportion of task decisions directly adopted from AI recommendations without modification, assessed through behavioral logging | p. 5 ✓ “AI Over-reliance Index (AOI) measured the proportion of task decisions directly adopted from AI recommendations without modification, assessed through behavioral logging.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Low Support Minimal (C1) versus Control (C0) on Productivity Score, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E2 | T1 | T2 vs C | O1 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Moderate Support Balanced (C2) versus Control (C0) on Productivity Score, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E3 | T1 | T3 vs C | O1 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, High Support Full (C3) versus Control (C0) on Productivity Score, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E4 | T1 | T4 vs C | O1 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus Control (C0) on Productivity Score, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E5 | T1 | T1 vs C | O2 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Low Support Minimal (C1) versus Control (C0) on Output Quality Rating, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E6 | T1 | T2 vs C | O2 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Moderate Support Balanced (C2) versus Control (C0) on Output Quality Rating, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E7 | T1 | T3 vs C | O2 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, High Support Full (C3) versus Control (C0) on Output Quality Rating, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E8 | T1 | T4 vs C | O2 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus Control (C0) on Output Quality Rating, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E9 | T1 | T1 vs C | O3 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Low Support Minimal (C1) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E10 | T1 | T2 vs C | O3 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Moderate Support Balanced (C2) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E11 | T1 | T3 vs C | O3 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, High Support Full (C3) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E12 | T1 | T4 vs C | O3 | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E13 | T1 | T4 vs T3 | O1 | full sample | Month 6 | ai_vs_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on Productivity Score, for full sample, at Month 6 | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition” |
| E14 | T1 | T4 vs T3 | O2 | full sample | Month 6 | ai_vs_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on Output Quality Rating, for full sample, at Month 6 | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition” |
| E15 | T1 | T4 vs T3 | O3 | full sample | Month 6 | ai_vs_ai |  | Table 3 | In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on AI Over-reliance Index, for full sample, at Month 6 | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1. Experimental Design: Conditions, AI Assistance Levels, and Primary Outcomes

Cells found on the page: 10/10 (table_cells).

| Condition | Copilot Level | AI Assistance Scope | n per Context | Key Manipulation | Primary Outcome |
|---|---|---|---|---|---|
| Control | None (C0) | No AI tools available | 45 | Baseline human-only performance | Unaided skill benchmark |
| Low Support | Minimal (C1) | Autocomplete suggestions only; no generative output | 45 | Passive AI hints; human decides fully | Skill retention with light AI |
| Moderate Support | Balanced (C2) | AI drafts; human reviews, edits, and approves | 45 | Human-in-the-loop with editorial control | Collaborative augmentation |
| High Support | Full (C3) | AI generates; human reviews output with minimal editing | 45 | AI as primary producer; human as validator | Dependency formation risk |
| Adaptive Support | Dynamic (C4) | AI adjusts assistance based on real-time skill signals | 45 | Responsive scaffolding; withdraws as skill grows | Optimal upskilling trajectory |

*Notes:* Note. N per condition per context = 15 (total N per condition = 45; total sample N = 225). Conditions C0–C3 maintain static assistance levels throughout the six-month study period. Condition C4 employs a dynamic assistance algorithm that adjusts AI support intensity in real time based on performance signals, error patterns, and metacognitive indicators collected continuously via instrumented task environments.

### Table 2 (p. 6) — Table 2. Descriptive Statistics and Six-Month Longitudinal Change for All Study Measures (N = 225)

Cells found on the page: 60/60 (table_cells).

| Measure | N | Baseline M | Month 3 M | Month 6 M | Δ (0→6) | SD | ICC |
|---|---|---|---|---|---|---|---|
| Productivity Score (tasks/hr) | 225 | 6.41 | 7.83 | 8.21 | +1.80* | 1.34 | 0.71 |
| Output Quality Rating (0–10) | 225 | 6.88 | 7.61 | 7.94 | +1.06* | 1.12 | 0.68 |
| Independent Task Performance (ITP) | 225 | 7.02 | 6.74 | 6.19 | –0.83** | 1.41 | 0.74 |
| Error Detection Rate (%) | 218 | 71.4 | 67.3 | 63.8 | –7.6%** | 11.2 | 0.66 |
| Learning Retention Score (LRS) | 225 | 0.81 | 0.74 | 0.68 | –0.13*** | 0.14 | 0.79 |
| Cognitive Load Index (0–10) | 221 | 5.21 | 4.18 | 3.94 | –1.27** | 1.63 | 0.62 |
| AI Over-reliance Index (AOI) | 225 | 1.44 | 2.87 | 3.61 | +2.17*** | 1.08 | 0.77 |
| Metacognitive Accuracy (0–1) | 219 | 0.74 | 0.69 | 0.63 | –0.11*** | 0.12 | 0.73 |
| Self-Efficacy Scale (1–7) | 225 | 5.12 | 5.04 | 4.71 | –0.41* | 1.19 | 0.69 |
| Skill Drift Index (SDI, composite) | 225 | 0.00 | –0.14 | –0.31 | –0.31*** | 0.22 | 0.82 |

*Notes:* Note. M = mean; Δ (0→6) = change from baseline to Month 6. ICC = intraclass correlation coefficient for expert rater assessments. SDI = Skill Drift Index (composite of ITP, Error Detection Rate, and Learning Retention Score; negative values indicate skill degradation). Significance of change scores tested via paired t-tests: † p < .10; * p < .05; ** p < .01; *** p < .001.

### Table 3 (p. 7) — Table 3. ANCOVA Results: Condition Effects on All Study Outcomes at Month 6 (N = 225)

Cells found on the page: 58/58 (table_cells).

| Outcome Variable | C0 (Control) | C1 (Minimal) | C2 (Balanced) | C3 (Full) | C4 (Adaptive) | F-stat | η²p | Post-hoc Pattern |
|---|---|---|---|---|---|---|---|---|
| Productivity (M6) | 6.44 | 7.12 | 8.31** | 9.04*** | 8.89*** | 47.3*** | 0.46 | C3,C4 > C2 > C1 > C0 |
| Output Quality (M6) | 6.91 | 7.38 | 7.89** | 8.14*** | 8.44*** | 38.7*** | 0.41 | C4 > C3 > C2 > C1,C0 |
| Indep. Task Performance | 7.08 | 6.98 | 6.71* | 5.84*** | 6.94 | 29.4*** | 0.35 | C0,C1,C4 > C2 > C3 |
| Error Detection Rate (%) | 72.1 | 70.4 | 66.8* | 58.3*** | 69.7 | 31.2*** | 0.37 | C0,C1,C4 > C2 > C3 |
| Learning Retention Score | 0.82 | 0.79 | 0.72* | 0.58*** | 0.77† | 42.1*** | 0.43 | C0 > C1 > C4 > C2 > C3 |
| AI Over-reliance Index | 1.48 | 1.91 | 3.14** | 4.87*** | 2.31* | 58.6*** | 0.51 | C3 >> C2 > C4 > C1 > C0 |
| Skill Drift Index (SDI) | –0.03 | –0.11 | –0.28** | –0.61*** | –0.14 | 53.9*** | 0.49 | C3 >> C2 > C4 ≈ C1 > C0 |

*Notes:* Note. Adjusted means reported (covarying baseline performance, context, and expertise level). F-statistics and η²p (partial eta-squared) reflect between-condition omnibus tests. Post-hoc comparisons use Tukey HSD adjustment. C0 = Control (no AI); C1 = Minimal; C2 = Balanced; C3 = Full; C4 = Adaptive. † p < .10; * p < .05; ** p < .01; *** p < .001.

### Table 4 (p. 8) — Table 4. Qualitative Themes: Participant Experiences of Human-AI Skill Drift (n = 36 Interviews)

Cells found on the page: 6/6 (table_cells).

| Theme | Illustrative Quotation | Sub-Themes | Freq. (n=36) |
|---|---|---|---|
| Invisible Skill Erosion | "I didn't realize I'd lost the ability to structure a memo until I had to write one without Copilot and completely froze. It happened gradually." — Senior Consultant | Gradual capability attrition, awareness deficit, skill invisibility | 33 (92%) |
| Calibration Failure | "The dangerous part isn't using AI for things you're bad at — it's using it for things you used to be good at, and not noticing the difference." — Software Engineer, L5 | Overconfidence inflation, metacognitive blindness, expertise miscalibration | 31 (86%) |
| Scaffolding Appreciation | "When the AI backs off gradually, it's like training wheels being removed at the right time. When it doesn't, you never learn to balance." — Academic Researcher | Adaptive scaffolding, withdrawal timing, learning zone optimization | 28 (78%) |
| Productivity-Mastery Trade-off Awareness | "My output numbers went up. My confidence went down. I'm faster but I'm not sure if I'm better — or just more dependent." — Financial Analyst | Output vs. capability tension, performance metric inadequacy, long-term concern | 26 (72%) |
| Accountability Diffusion | "When something is wrong in an AI-assisted deliverable, who owns the error? I feel less responsible for outputs I didn't fully generate." — Legal Analyst | Moral agency erosion, error ownership, professional identity shift | 22 (61%) |

*Notes:* Note. Frequency reflects the number of interview participants who articulated each theme as a primary experience or observation. Quotations are lightly edited for clarity while preserving semantic content. All participants were from conditions C1–C4; control participants were not interviewed. Thematic analysis followed Braun & Clarke (2006); inter-rater reliability κ = 0.83.

### Figure 1 (p. 4) — Figure 1. Human-AI Skill Drift Theoretical Model: Mechanisms and Moderating Conditions

Theoretical model diagram illustrating human-AI skill drift mechanisms and moderating conditions; no quantitative values are reported.

### Figure 2 (p. 8) — Figure 2. Skill Drift Index Trajectories and Performance Profiles by Experimental Condition

Skill drift index trajectories and qualitative performance profiles for each of the five experimental conditions presented in a tabular format.

| label | value |
|---|---|
| C0 Control SDI Baseline | 0.00 |
| C0 Control SDI Month 3 | –0.03 |
| C0 Control SDI Month 6 | –0.03 |
| C1 Minimal AI SDI Baseline | 0.00 |
| C1 Minimal AI SDI Month 3 | –0.08 |
| C1 Minimal AI SDI Month 6 | –0.11 |
| C2 Balanced AI SDI Baseline | 0.00 |
| C2 Balanced AI SDI Month 3 | –0.14 |
| C2 Balanced AI SDI Month 6 | –0.28 |
| C3 Full AI SDI Baseline | 0.00 |
| C3 Full AI SDI Month 3 | –0.34 |
| C3 Full AI SDI Month 6 | –0.61 |
| C4 Adaptive AI SDI Baseline | 0.00 |
| C4 Adaptive AI SDI Month 3 | –0.09 |
| C4 Adaptive AI SDI Month 6 | –0.14 |

Numbers found on the page: 15/15.

### Numbers stated in the text

- p. 4 ✓ “The study employs a longitudinal randomized field experiment with five between-subjects conditions (C0–C4) and three measurement waves (Baseline, Month 3, Month 6).” — Experimental design arms and measurement waves
- p. 5 ✓ “Two hundred twenty-five knowledge workers from 18 organizations across three sectors were enrolled: 75 management consultants (junior analysts and senior consultants) from four professional services firms; 75 software developers (junior and mid-level) from seven technology companies; and 75 academic researchers (doctoral students and early-career postdoctoral researchers) from seven universities.” — Sample size and composition
- p. 5 ✓ “Participants were required to have a minimum of six months' tenure in their current role and to perform a minimum of 50% of their working time on AI-amenable knowledge tasks.” — Sample inclusion criteria
- p. 5 ✓ “Participants received research honoraria of $150 USD for six-month study completion.” — Participant compensation
- p. 5 ✓ “Output Quality was assessed by domain-expert blind raters on standardized rubrics (interrater reliability ICC = 0.84).” — Interrater reliability for output quality
- p. 6 ✓ “The qualitative phase comprised 36 semi-structured interviews (approximately eight per condition, excluding control) conducted at Month 6; thematic analysis followed Braun and Clarke (2006) with interrater reliability κ = 0.83.” — Qualitative sample size and interrater reliability
- p. 6 ✓ “The Skill Drift Index demonstrates a significant negative trajectory across the six-month study period (M at baseline = 0.00; M at Month 6 = –0.31, p < .001), confirming the broad presence of skill drift in the sample as a whole.” — Overall skill drift trajectory effect
- p. 6 ✓ “The AI Over-reliance Index increased substantially across the full study period (M = 1.44 to M = 3.61, Δ = +2.17, p < .001), suggesting that reliance deepening is a pervasive dynamic that occurs even at lower assistance levels — though its magnitude varies dramatically by condition.” — Increase in AI over-reliance over time
- p. 6 ✓ “Notably, the significant negative trajectories observed in Error Detection Rate (–7.6%, p < .01) and Metacognitive Accuracy (Δ = –0.11, p < .001) are particularly consequential for organizational risk, as these capabilities govern workers' ability to identify and correct AI output errors.” — Decline in error detection and metacognitive accuracy
- p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04) and output quality (M = 8.14) scores but the lowest independent task performance (M = 5.84), error detection rate (58.3%), learning retention (0.58), and most severe skill drift (SDI = –0.61).” — Performance and skill outcomes for the Full AI condition
- p. 7 ✓ “The large effect sizes for skill-related outcomes (η²p = 0.35 to 0.51) indicate that AI assistance intensity is a powerful determinant of independent skill trajectories.” — Effect sizes for AI assistance on skill outcomes
- p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition while producing skill drift (SDI = –0.14) statistically indistinguishable from the Minimal assistance condition (SDI = –0.11).” — Outcomes for the Adaptive AI condition compared to Full and Minimal
- p. 9 ✓ “The Invisible Skill Erosion theme (92% of participants) reveals that skill drift was largely imperceptible during AI-assisted work: workers performed well, received positive feedback, and had no experiential signals indicating capability degradation.” — Prevalence of the invisible skill erosion qualitative theme
- p. 9 ✓ “The Calibration Failure theme (86%) documents a systematic overestimation of independent capability among high-assistance condition participants: workers who had routinely produced high-quality AI-assisted outputs developed calibrated confidence in their performance that did not accurately track their declining independent capabilities.” — Prevalence of the calibration failure qualitative theme
- p. 9 ✓ “This metacognitive miscalibration was most severe in C3 participants and was strongly correlated with AI Over-reliance Index scores (r = 0.71, p < .001), consistent with the theoretical mechanism proposed in the Skill Drift Model.” — Correlation between metacognitive miscalibration and AI over-reliance
- p. 9 ✓ “The Scaffolding Appreciation theme (78%) provides qualitative support for the Adaptive condition's superior profile: participants who experienced dynamic AI assistance that gradually withdrew support as skills developed described a qualitatively distinct learning experience characterized by productive challenge and growing confidence, in contrast to the passive consumption experience reported by full-assistance participants.” — Prevalence of the scaffolding appreciation qualitative theme
- p. 10 ✓ “The sample, while spanning three knowledge work contexts, is limited to relatively junior workers (< 5 years mean experience); the skill drift implications of AI copilot use for mid-career and senior experts — whose expertise is both more deeply consolidated and potentially more resilient to atrophy — require dedicated investigation.” — Sample limitation regarding worker experience

## c. The estimates mapped to the estimands

### E1 — In T1, Low Support Minimal (C1) versus Control (C0) on Productivity Score, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 3, col C1 (Minimal), row Productivity (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.44 |  |  | 7.12 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Productivity (M6) 6.44 7.12 8.31** 9.04*** 8.89*** 47.3*** 0.46 C3,C4 > C2 > C1 > C0” |  |

*Why est_E1_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E2 — In T1, Moderate Support Balanced (C2) versus Control (C0) on Productivity Score, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 3, col C2 (Balanced), row Productivity (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.44 |  |  | 8.31 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “Productivity (M6) 6.44 7.12 8.31** 9.04*** 8.89*** 47.3*** 0.46 C3,C4 > C2 > C1 > C0” |  |

*Why est_E2_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E3 — In T1, High Support Full (C3) versus Control (C0) on Productivity Score, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 3, col C3 (Full), row Productivity (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.44 |  |  | 9.04 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Productivity (M6) 6.44 7.12 8.31** 9.04*** 8.89*** 47.3*** 0.46 C3,C4 > C2 > C1 > C0” | p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04) and output quality (M = 8.14) scores but the lowest independent task performance (M = 5.84), error detection rate (58.3%), learning retention (0.58), and most severe skill drift (SDI = –0.61).” |

*Why est_E3_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E4 — In T1, Adaptive Support Dynamic (C4) versus Control (C0) on Productivity Score, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 3, col C4 (Adaptive), row Productivity (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.44 |  |  | 8.89 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Productivity (M6) 6.44 7.12 8.31** 9.04*** 8.89*** 47.3*** 0.46 C3,C4 > C2 > C1 > C0” | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition while producing skill drift (SDI = –0.14) statistically indistinguishable from the Minimal assistance condition (SDI = –0.11).” |

*Why est_E4_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E5 — In T1, Low Support Minimal (C1) versus Control (C0) on Output Quality Rating, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col C1 (Minimal), row Output Quality (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.91 |  |  | 7.38 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Output Quality (M6) 6.91 7.38 7.89** 8.14*** 8.44*** 38.7*** 0.41 C4 > C3 > C2 > C1,C0” |  |

*Why est_E5_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E6 — In T1, Moderate Support Balanced (C2) versus Control (C0) on Output Quality Rating, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, col C2 (Balanced), row Output Quality (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.91 |  |  | 7.89 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “Output Quality (M6) 6.91 7.38 7.89** 8.14*** 8.44*** 38.7*** 0.41 C4 > C3 > C2 > C1,C0” |  |

*Why est_E6_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E7 — In T1, High Support Full (C3) versus Control (C0) on Output Quality Rating, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, col C3 (Full), row Output Quality (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.91 |  |  | 8.14 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Output Quality (M6) 6.91 7.38 7.89** 8.14*** 8.44*** 38.7*** 0.41 C4 > C3 > C2 > C1,C0” | p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04) and output quality (M = 8.14) scores but the lowest independent task performance (M = 5.84)...” |

*Why est_E7_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E8 — In T1, Adaptive Support Dynamic (C4) versus Control (C0) on Output Quality Rating, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col C4 (Adaptive), row Output Quality (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 6.91 |  |  | 8.44 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Output Quality (M6) 6.91 7.38 7.89** 8.14*** 8.44*** 38.7*** 0.41 C4 > C3 > C2 > C1,C0” | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition while producing skill drift (SDI = –0.14)...” |

*Why est_E8_1 is the main estimate:* Main results table presenting the primary performance outcomes by condition.

### E9 — In T1, Low Support Minimal (C1) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 3, col C1 (Minimal), row AI Over-reliance Index | Adjusted means covarying baseline performance, context, and expertise level |  | 1.48 |  |  | 1.91 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AI Over-reliance Index 1.48 1.91 3.14** 4.87*** 2.31* 58.6*** 0.51 C3 >> C2 > C4 > C1 > C0” |  |

*Why est_E9_1 is the main estimate:* Main results table presenting the primary outcomes by condition.

### E10 — In T1, Moderate Support Balanced (C2) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 3, col C2 (Balanced), row AI Over-reliance Index | Adjusted means covarying baseline performance, context, and expertise level |  | 1.48 |  |  | 3.14 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “AI Over-reliance Index 1.48 1.91 3.14** 4.87*** 2.31* 58.6*** 0.51 C3 >> C2 > C4 > C1 > C0” |  |

*Why est_E10_1 is the main estimate:* Main results table presenting the primary outcomes by condition.

### E11 — In T1, High Support Full (C3) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 3, col C3 (Full), row AI Over-reliance Index | Adjusted means covarying baseline performance, context, and expertise level |  | 1.48 |  |  | 4.87 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “AI Over-reliance Index 1.48 1.91 3.14** 4.87*** 2.31* 58.6*** 0.51 C3 >> C2 > C4 > C1 > C0” |  |

*Why est_E11_1 is the main estimate:* Main results table presenting the primary outcomes by condition.

### E12 — In T1, Adaptive Support Dynamic (C4) versus Control (C0) on AI Over-reliance Index, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 3, col C4 (Adaptive), row AI Over-reliance Index | Adjusted means covarying baseline performance, context, and expertise level |  | 1.48 |  |  | 2.31 |  | 225 |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “AI Over-reliance Index 1.48 1.91 3.14** 4.87*** 2.31* 58.6*** 0.51 C3 >> C2 > C4 > C1 > C0” |  |

*Why est_E12_1 is the main estimate:* Main results table presenting the primary outcomes by condition.

### E13 — In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on Productivity Score, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 3, col C4 (Adaptive), row Productivity (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 9.04 |  |  | 8.89 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Productivity (M6) 6.44 7.12 8.31** 9.04*** 8.89*** 47.3*** 0.46 C3,C4 > C2 > C1 > C0” | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition...” |

*Why est_E13_1 is the main estimate:* Main results table providing outcomes by condition which allow comparing Adaptive to Full support.

### E14 — In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on Output Quality Rating, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 3, col C4 (Adaptive), row Output Quality (M6) | Adjusted means covarying baseline performance, context, and expertise level |  | 8.14 |  |  | 8.44 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Output Quality (M6) 6.91 7.38 7.89** 8.14*** 8.44*** 38.7*** 0.41 C4 > C3 > C2 > C1,C0” |  |

*Why est_E14_1 is the main estimate:* Main results table providing outcomes by condition which allow comparing Adaptive to Full support.

### E15 — In T1, Adaptive Support Dynamic (C4) versus High Support Full (C3) on AI Over-reliance Index, for full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 3, col C4 (Adaptive), row AI Over-reliance Index | Adjusted means covarying baseline performance, context, and expertise level |  | 4.87 |  |  | 2.31 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AI Over-reliance Index 1.48 1.91 3.14** 4.87*** 2.31* 58.6*** 0.51 C3 >> C2 > C4 > C1 > C0” |  |

*Why est_E15_1 is the main estimate:* Main results table providing outcomes by condition which allow comparing Adaptive to Full support.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Row 'Indep. Task Performance', columns C1 to C4: Treatment effect of AI assistance levels vs Control on Independent Task Performance
- Table 3, Row 'Error Detection Rate (%)', columns C1 to C4: Treatment effect of AI assistance levels vs Control on Error Detection Rate
- Table 3, Row 'Learning Retention Score', columns C1 to C4: Treatment effect of AI assistance levels vs Control on Learning Retention Score
- Table 3, Row 'Skill Drift Index (SDI)', columns C1 to C4: Treatment effect of AI assistance levels vs Control on Skill Drift Index
- Figure 2, SDI trajectories by condition: Treatment effect of AI assistance levels vs Control on Skill Drift Index over time

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 225 (p. 5 ✓) |
| preregistered | "not_stated" |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "other" [proposed: human-AI skill drift] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper does not state the exact year or month when the study was conducted. No exact AI models were specified for each condition in the method section." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "AI-assisted knowledge work and independent skill assessments" |
| task_label | "other" [proposed: mixed knowledge work (consulting, software development, academic writing)] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task represents a broad mix of domain-specific professional assignments completed by different sub-populations, categorized generally as 'knowledge work'." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (C0)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "management consultants... software developers... academic researchers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "No AI tools available" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Low Support Minimal (C1)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "management consultants... software developers... academic researchers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "Autocomplete suggestions only; no generative output" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: autocomplete] (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Moderate Support Balanced (C2)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "management consultants... software developers... academic researchers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI drafts; human reviews, edits, and approves" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "High Support Full (C3)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "management consultants... software developers... academic researchers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI generates; human reviews output with minimal editing" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Adaptive Support Dynamic (C4)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "management consultants... software developers... academic researchers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI adjusts assistance based on real-time skill signals" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive assistance] (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 21 result row(s) (6 reference-arm rows, 21 marked main). Quotes found: 103/103.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity Score | full sample | Month 6 | reference | ✓ |  | 6.44 |  |  |  |  | Table 3, col C1 (Minimal), row Productivity (M6) |
| T1 | T1 | C | Productivity Score | full sample | Month 6 | main | ✓ |  | 7.12 |  |  |  |  | Table 3, col C1 (Minimal), row Productivity (M6) |
| T1 | T2 | C | Productivity Score | full sample | Month 6 | main | ✓ |  | 8.31 |  |  |  | ** | Table 3, col C2 (Balanced), row Productivity (M6) |
| T1 | T3 | C | Productivity Score | full sample | Month 6 | main | ✓ |  | 9.04 |  |  |  | *** | Table 3, col C3 (Full), row Productivity (M6) |
| T1 | T4 | C | Productivity Score | full sample | Month 6 | main | ✓ |  | 8.89 |  |  |  | *** | Table 3, col C4 (Adaptive), row Productivity (M6) |
| T1 | C |  | Output Quality Rating | full sample | Month 6 | reference | ✓ |  | 6.91 |  |  |  |  | Table 3, col C1 (Minimal), row Output Quality (M6) |
| T1 | T1 | C | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 7.38 |  |  |  |  | Table 3, col C1 (Minimal), row Output Quality (M6) |
| T1 | T2 | C | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 7.89 |  |  |  | ** | Table 3, col C2 (Balanced), row Output Quality (M6) |
| T1 | T3 | C | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 8.14 |  |  |  | *** | Table 3, col C3 (Full), row Output Quality (M6) |
| T1 | T4 | C | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 8.44 |  |  |  | *** | Table 3, col C4 (Adaptive), row Output Quality (M6) |
| T1 | C |  | AI Over-reliance Index | full sample | Month 6 | reference | ✓ |  | 1.48 |  |  |  |  | Table 3, col C1 (Minimal), row AI Over-reliance Index |
| T1 | T1 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 1.91 |  |  |  |  | Table 3, col C1 (Minimal), row AI Over-reliance Index |
| T1 | T2 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 3.14 |  |  |  | ** | Table 3, col C2 (Balanced), row AI Over-reliance Index |
| T1 | T3 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 4.87 |  |  |  | *** | Table 3, col C3 (Full), row AI Over-reliance Index |
| T1 | T4 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 2.31 |  |  |  | * | Table 3, col C4 (Adaptive), row AI Over-reliance Index |
| T1 | T3 |  | Productivity Score | full sample | Month 6 | reference | ✓ |  | 9.04 |  |  |  |  | Table 3, col C4 (Adaptive), row Productivity (M6) |
| T1 | T4 | T3 | Productivity Score | full sample | Month 6 | main | ✓ |  | 8.89 |  |  |  |  | Table 3, col C4 (Adaptive), row Productivity (M6) |
| T1 | T3 |  | Output Quality Rating | full sample | Month 6 | reference | ✓ |  | 8.14 |  |  |  |  | Table 3, col C4 (Adaptive), row Output Quality (M6) |
| T1 | T4 | T3 | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 8.44 |  |  |  |  | Table 3, col C4 (Adaptive), row Output Quality (M6) |
| T1 | T3 |  | AI Over-reliance Index | full sample | Month 6 | reference | ✓ |  | 4.87 |  |  |  |  | Table 3, col C4 (Adaptive), row AI Over-reliance Index |
| T1 | T4 | T3 | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 2.31 |  |  |  |  | Table 3, col C4 (Adaptive), row AI Over-reliance Index |

### Checks: 4 failing, 23 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 225 does not appear in its quote
- **fail** `estimates[est_E4_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 5): est_E4_1, est_E13_1
- **fail** `estimates[est_E8_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 1, column 5): est_E8_1, est_E14_1
- **fail** `estimates[est_E12_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 5, column 5): est_E12_1, est_E15_1
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **info** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Indep. Task Performance” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Error Detection Rate (%)” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Learning Retention Score” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Skill Drift Index (SDI)” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “C0 (Control)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “F-stat” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “η²p” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[8]` exhibit_column_unreferenced: column “Post-hoc Pattern” of Table 3 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 3 of 3
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 15 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 40/40
- design cells over 0 runs and the primary: 51 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[3].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[4].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
