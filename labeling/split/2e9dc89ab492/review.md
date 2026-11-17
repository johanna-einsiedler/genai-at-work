# Split extraction, a trial — Human-AI Skill Drift: Do AI Copilots Enhance Expertise Or Create Cognitive Dependency? (2e9dc89ab492)

Four passes run 2026-11-17 23:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 78,783 input and 75,570 output tokens, about $1.06. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Knowledge work tasks | Participants performed core professional tasks in their respective domains (consulting analysis, software development, academic writing) over six months using instrumented environments. Post-tests and unassisted measures included Independent Task Performance (ITP) via no-AI probe tasks, Learning Retention Score (LRS) via diagnostic assessments, and a composite Skill Drift Index (SDI) which are not listed as outcomes here since they were conducted without AI. | 225 knowledge workers from 18 organizations (75 management consultants, 75 software developers, 75 academic researchers) | p. 5 ✓ “Two hundred twenty-five knowledge workers from 18 organizations across three sectors were enrolled: 75 management consultants from four professional services firms; 75 software developers from seven technology companies; and 75 academic researchers” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No AI tools available | Knowledge workers assigned to control | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 7 ✓ “C0 = Control (no AI); C1 = Minimal; C2 = Balanced; C3 = Full; C4 = Adaptive.” |
| C2 | T1 | yes | no_ai_prior | Baseline (All Participants) | Baseline human-only performance before experimental intervention | Full sample of knowledge workers | 225 | p. 6 ✓ “Table 2. Descriptive Statistics and Six-Month Longitudinal Change for All Study Measures (N = 225)” | p. 4 ✓ “The study employs a longitudinal randomized field experiment with five between-subjects conditions (C0–C4) and three measurement waves (Baseline, Month 3, Month 6).” |
| T1 | T1 |  |  | Minimal Support (C1) | Autocomplete suggestions only; no generative output | Knowledge workers assigned to minimal support | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 7 ✓ “C0 = Control (no AI); C1 = Minimal; C2 = Balanced; C3 = Full; C4 = Adaptive.” |
| T2 | T1 |  |  | Balanced Support (C2) | AI drafts; human reviews, edits, and approves | Knowledge workers assigned to balanced support | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 7 ✓ “C0 = Control (no AI); C1 = Minimal; C2 = Balanced; C3 = Full; C4 = Adaptive.” |
| T3 | T1 |  |  | Full Support (C3) | AI generates; human reviews output with minimal editing | Knowledge workers assigned to full support | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04) and output quality (M = 8.14) scores but the lowest independent task performance” |
| T4 | T1 |  |  | Adaptive Support (C4) | AI adjusts assistance based on real-time skill signals | Knowledge workers assigned to adaptive support | 45 | p. 5 ✓ “N per condition per context = 15 (total N per condition = 45; total sample N = 225).” | p. 5 ✓ “Condition C4 employs a dynamic assistance algorithm that adjusts AI support intensity in real time based on performance signals, error patterns, and metacognitive indicators” |
| T5 | T1 |  |  | All participants (Month 6) | Completed 6 months of the study (across all conditions) | Full sample of knowledge workers | 225 | p. 6 ✓ “Table 2. Descriptive Statistics and Six-Month Longitudinal Change for All Study Measures (N = 225)” | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_prod | Productivity Score | tasks/hr | up | performance | throughput | productivity_time | worker | instrumented task environments that logged all work activities | p. 5 ✓ “Productivity was operationalized as task completion rate (number of standardized tasks completed per hour) assessed through instrumented task environments that logged all work activities.” |
| O_qual | Output Quality Rating | 0-10 | up | performance | rating | productivity_quality | output | domain-expert blind raters on standardized rubrics | p. 5 ✓ “Output Quality was assessed by domain-expert blind raters on standardized rubrics (interrater reliability ICC = 0.84).” |
| O_err | Error Detection Rate | % | up | performance | pass_rate | productivity_quality | worker | accuracy on AI-generated outputs deliberately seeded with domain-specific errors | p. 5 ✓ “Error Detection Rate measured accuracy on AI-generated outputs deliberately seeded with domain-specific errors at three severity levels.” |
| O_cog | Cognitive Load Index | 0-10 | down | subjective |  | secondary_outcome | worker | Index from 0 to 10 | p. 6 ✓ “Mediation analyses tested cognitive load and metacognitive accuracy as mechanisms linking AI assistance intensity to skill drift outcomes.” |
| O_aoi | AI Over-reliance Index | index | down | behaviour |  | adoption_usage | worker | proportion of task decisions directly adopted from AI recommendations without modification, assessed through behavioral logging | p. 5 ✓ “AI Over-reliance Index (AOI) measured the proportion of task decisions directly adopted from AI recommendations without modification, assessed through behavioral logging.” |
| O_meta | Metacognitive Accuracy | 0-1 | up | subjective |  | secondary_outcome | worker | Index from 0 to 1 | p. 6 ✓ “Mediation analyses tested cognitive load and metacognitive accuracy as mechanisms linking AI assistance intensity to skill drift outcomes.” |
| O_eff | Self-Efficacy Scale | 1-7 | up | subjective |  | secondary_outcome | worker | Self-reported scale | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_t2_prod | T1 | T5 vs C2 | O_prod | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Productivity Score, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_qual | T1 | T5 vs C2 | O_qual | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Output Quality Rating, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_err | T1 | T5 vs C2 | O_err | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Error Detection Rate, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_cog | T1 | T5 vs C2 | O_cog | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Cognitive Load Index, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_aoi | T1 | T5 vs C2 | O_aoi | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on AI Over-reliance Index, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_meta | T1 | T5 vs C2 | O_meta | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Metacognitive Accuracy, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t2_eff | T1 | T5 vs C2 | O_eff | full sample | Month 6 | pre_vs_post |  | Table 2 | In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Self-Efficacy Scale, for full sample, at Month 6. | p. 6 ✓ “Table 2 presents descriptive statistics and longitudinal change scores for all study measures across the full sample.” |
| E_t3_c1_prod | T1 | T1 vs C | O_prod | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Minimal Support (C1) versus Control on Productivity Score, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c1_qual | T1 | T1 vs C | O_qual | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Minimal Support (C1) versus Control on Output Quality Rating, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c1_err | T1 | T1 vs C | O_err | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Minimal Support (C1) versus Control on Error Detection Rate, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c1_aoi | T1 | T1 vs C | O_aoi | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Minimal Support (C1) versus Control on AI Over-reliance Index, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c2_prod | T1 | T2 vs C | O_prod | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Balanced Support (C2) versus Control on Productivity Score, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c2_qual | T1 | T2 vs C | O_qual | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Balanced Support (C2) versus Control on Output Quality Rating, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c2_err | T1 | T2 vs C | O_err | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Balanced Support (C2) versus Control on Error Detection Rate, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c2_aoi | T1 | T2 vs C | O_aoi | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Balanced Support (C2) versus Control on AI Over-reliance Index, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c3_prod | T1 | T3 vs C | O_prod | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Full Support (C3) versus Control on Productivity Score, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c3_qual | T1 | T3 vs C | O_qual | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Full Support (C3) versus Control on Output Quality Rating, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c3_err | T1 | T3 vs C | O_err | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Full Support (C3) versus Control on Error Detection Rate, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c3_aoi | T1 | T3 vs C | O_aoi | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Full Support (C3) versus Control on AI Over-reliance Index, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c4_prod | T1 | T4 vs C | O_prod | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Adaptive Support (C4) versus Control on Productivity Score, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c4_qual | T1 | T4 vs C | O_qual | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Adaptive Support (C4) versus Control on Output Quality Rating, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c4_err | T1 | T4 vs C | O_err | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Adaptive Support (C4) versus Control on Error Detection Rate, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_t3_c4_aoi | T1 | T4 vs C | O_aoi | full sample | Month 6 | ai_vs_no_ai |  | Table 3 | In Knowledge work tasks, Adaptive Support (C4) versus Control on AI Over-reliance Index, for full sample, at Month 6. | p. 7 ✓ “Table 3 presents ANCOVA results comparing all five conditions on each outcome variable at Month 6, controlling for baseline performance, context, and expertise level.” |
| E_c4_c3_prod | T1 | T4 vs T3 | O_prod | full sample | Month 6 | ai_vs_ai |  |  | In Knowledge work tasks, Adaptive Support (C4) versus Full Support (C3) on Productivity Score, for full sample, at Month 6. | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition” |
| E_c4_c3_qual | T1 | T4 vs T3 | O_qual | full sample | Month 6 | ai_vs_ai |  |  | In Knowledge work tasks, Adaptive Support (C4) versus Full Support (C3) on Output Quality Rating, for full sample, at Month 6. | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition” |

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

Note. SDI = Skill Drift Index. The model proposes bidirectional pathways: high-intensity AI assistance with low adaptiveness is predicted to activate the dependency path; low-to-moderate intensity or adaptive assistance is predicted to activate the upskilling path. Moderating conditions operate at both the individual level (prior expertise, growth mindset) and the organizational level (deliberate practice policy, skill assessment infrastructure).

### Figure 2 (p. 8) — Figure 2. Skill Drift Index Trajectories and Performance Profiles by Experimental Condition

Note. SDI Baseline set to 0.00 for all conditions; negative values indicate skill degradation relative to baseline. ITP = Independent Task Performance (no-AI probe task scores). AOI = AI Over-reliance Index. Color intensity reflects severity of drift outcome: green = low/negligible; amber = moderate; red = severe. C4 (Adaptive) demonstrates the optimal profile: productivity-equivalent to C3 with drift profile equivalent to C1.

| label | value |
|---|---|
| C0 Control, SDI Baseline | 0.00 |
| C0 Control, SDI Month 3 | –0.03 |
| C0 Control, SDI Month 6 | –0.03 |
| C1 Minimal AI, SDI Baseline | 0.00 |
| C1 Minimal AI, SDI Month 3 | –0.08 |
| C1 Minimal AI, SDI Month 6 | –0.11 |
| C2 Balanced AI, SDI Baseline | 0.00 |
| C2 Balanced AI, SDI Month 3 | –0.14 |
| C2 Balanced AI, SDI Month 6 | –0.28 |
| C3 Full AI, SDI Baseline | 0.00 |
| C3 Full AI, SDI Month 3 | –0.34 |
| C3 Full AI, SDI Month 6 | –0.61 |
| C4 Adaptive AI, SDI Baseline | 0.00 |
| C4 Adaptive AI, SDI Month 3 | –0.09 |
| C4 Adaptive AI, SDI Month 6 | –0.14 |

Numbers found on the page: 15/15.

### Numbers stated in the text

- p. 2 ✓ “This study introduces the concept of human-AI skill drift — the gradual, often imperceptible change in worker cognitive capability resulting from sustained reliance on AI-assisted task execution — and investigates its magnitude, mechanisms, and moderating conditions through a six-month longitudinal field experiment.” — Study timeframe and design.
- p. 4 ✓ “The study employs a longitudinal randomized field experiment with five between-subjects conditions (C0–C4) and three measurement waves (Baseline, Month 3, Month 6).” — Experimental design arms and measurement waves.
- p. 5 ✓ “Two hundred twenty-five knowledge workers from 18 organizations across three sectors were enrolled: 75 management consultants (junior analysts and senior consultants) from four professional services firms; 75 software developers (junior and mid-level) from seven technology companies; and 75 academic researchers (doctoral students and early-career postdoctoral researchers) from seven universities.” — Study sample size and demographic breakdown.
- p. 5 ✓ “Participants were required to have a minimum of six months' tenure in their current role and to perform a minimum of 50% of their working time on AI-amenable knowledge tasks.” — Participant eligibility criteria.
- p. 5 ✓ “Participants received research honoraria of $150 USD for six-month study completion.” — Participant compensation amount and study duration.
- p. 5 ✓ “Output Quality was assessed by domain-expert blind raters on standardized rubrics (interrater reliability ICC = 0.84).” — Interrater reliability for output quality assessment.
- p. 6 ✓ “The qualitative phase comprised 36 semi-structured interviews (approximately eight per condition, excluding control) conducted at Month 6; thematic analysis followed Braun and Clarke (2006) with interrater reliability κ = 0.83.” — Sample size for interviews and qualitative interrater reliability.
- p. 6 ✓ “The Skill Drift Index demonstrates a significant negative trajectory across the six-month study period (M at baseline = 0.00; M at Month 6 = –0.31, p < .001), confirming the broad presence of skill drift in the sample as a whole.” — Overall change in Skill Drift Index over the study period.
- p. 6 ✓ “The AI Over-reliance Index increased substantially across the full study period (M = 1.44 to M = 3.61, Δ = +2.17, p < .001), suggesting that reliance deepening is a pervasive dynamic that occurs even at lower assistance levels — though its magnitude varies dramatically by condition.” — Overall increase in AI Over-reliance Index.
- p. 6 ✓ “Notably, the significant negative trajectories observed in Error Detection Rate (–7.6%, p < .01) and Metacognitive Accuracy (Δ = –0.11, p < .001) are particularly consequential for organizational risk, as these capabilities govern workers' ability to identify and correct AI output errors.” — Overall decline in error detection and metacognitive accuracy.
- p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04) and output quality (M = 8.14) scores but the lowest independent task performance (M = 5.84), error detection rate (58.3%), learning retention (0.58), and most severe skill drift (SDI = –0.61).” — Performance and skill outcomes for the Full AI condition.
- p. 7 ✓ “The large effect sizes for skill-related outcomes (η²p = 0.35 to 0.51) indicate that AI assistance intensity is a powerful determinant of independent skill trajectories.” — Effect sizes regarding skill-related outcomes.
- p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition while producing skill drift (SDI = –0.14) statistically indistinguishable from the Minimal assistance condition (SDI = –0.11).” — Performance and skill outcomes for the Adaptive AI condition.
- p. 9 ✓ “The Invisible Skill Erosion theme (92% of participants) reveals that skill drift was largely imperceptible during AI-assisted work: workers performed well, received positive feedback, and had no experiential signals indicating capability degradation.” — Prevalence of the invisible skill erosion theme.
- p. 9 ✓ “The Calibration Failure theme (86%) documents a systematic overestimation of independent capability among high-assistance condition participants: workers who had routinely produced high-quality AI-assisted outputs developed calibrated confidence in their performance that did not accurately track their declining independent capabilities.” — Prevalence of the calibration failure theme.
- p. 9 ✓ “This metacognitive miscalibration was most severe in C3 participants and was strongly correlated with AI Over-reliance Index scores (r = 0.71, p < .001), consistent with the theoretical mechanism proposed in the Skill Drift Model.” — Correlation between metacognitive miscalibration and AI over-reliance.
- p. 9 ✓ “The Scaffolding Appreciation theme (78%) provides qualitative support for the Adaptive condition's superior profile: participants who experienced dynamic AI assistance that gradually withdrew support as skills developed described a qualitatively distinct learning experience characterized by productive challenge and growing confidence, in contrast to the passive consumption experience reported by full-assistance participants.” — Prevalence of the scaffolding appreciation theme.

## c. The estimates mapped to the estimands

### E_t2_prod — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_prod | main | Table 2, col Δ (0→6), row Productivity Score (tasks/hr) | Paired t-test |  | 6.41 |  |  | 8.21 |  | 225 | +1.80* | 1.8 | mean_difference | tasks/hr |  |  |  | * |  |  | p. 6 ✓ “Productivity Score (tasks/hr) \| 225 \| 6.41 \| 7.83 \| 8.21 \| +1.80* \| 1.34 \| 0.71” |  |

*Why est_t2_prod is the main estimate:* Primary descriptive finding for the full sample on productivity

### E_t2_qual — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_qual | main | Table 2, col Δ (0→6), row Output Quality Rating (0–10) | Paired t-test |  | 6.88 |  |  | 7.94 |  | 225 | +1.06* | 1.06 | mean_difference | points |  |  |  | * |  |  | p. 6 ✓ “Output Quality Rating (0–10) \| 225 \| 6.88 \| 7.61 \| 7.94 \| +1.06* \| 1.12 \| 0.68” |  |

*Why est_t2_qual is the main estimate:* Primary descriptive finding for the full sample on output quality

### E_t2_err — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Error Detection Rate, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_err | main | Table 2, col Δ (0→6), row Error Detection Rate (%) | Paired t-test |  | 71.4 |  |  | 63.8 |  | 218 | –7.6%** | -7.6 | mean_difference | percent |  |  |  | ** |  |  | p. 6 ✓ “Error Detection Rate (%) \| 218 \| 71.4 \| 67.3 \| 63.8 \| –7.6%** \| 11.2 \| 0.66” | p. 6 ✓ “Notably, the significant negative trajectories observed in Error Detection Rate (–7.6%, p < .01) and Metacognitive Accuracy (Δ = –0.11, p < .001)” |

*Why est_t2_err is the main estimate:* Primary descriptive finding for the full sample on error detection

### E_t2_cog — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Cognitive Load Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cog | main | Table 2, col Δ (0→6), row Cognitive Load Index (0–10) | Paired t-test |  | 5.21 |  |  | 3.94 |  | 221 | –1.27** | -1.27 | mean_difference | points |  |  |  | ** |  |  | p. 6 ✓ “Cognitive Load Index (0–10) \| 221 \| 5.21 \| 4.18 \| 3.94 \| –1.27** \| 1.63 \| 0.62” |  |

*Why est_t2_cog is the main estimate:* Primary descriptive finding for the full sample on cognitive load

### E_t2_aoi — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on AI Over-reliance Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_aoi | main | Table 2, col Δ (0→6), row AI Over-reliance Index (AOI) | Paired t-test |  | 1.44 |  |  | 3.61 |  | 225 | +2.17*** | 2.17 | mean_difference | points |  |  |  | *** |  |  | p. 6 ✓ “AI Over-reliance Index (AOI) \| 225 \| 1.44 \| 2.87 \| 3.61 \| +2.17*** \| 1.08 \| 0.77” | p. 6 ✓ “The AI Over-reliance Index increased substantially across the full study period (M = 1.44 to M = 3.61, Δ = +2.17, p < .001)” |

*Why est_t2_aoi is the main estimate:* Primary descriptive finding for the full sample on AI over-reliance

### E_t2_meta — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Metacognitive Accuracy, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_meta | main | Table 2, col Δ (0→6), row Metacognitive Accuracy (0–1) | Paired t-test |  | 0.74 |  |  | 0.63 |  | 219 | –0.11*** | -0.11 | mean_difference | points |  |  |  | *** |  |  | p. 6 ✓ “Metacognitive Accuracy (0–1) \| 219 \| 0.74 \| 0.69 \| 0.63 \| –0.11*** \| 0.12 \| 0.73” | p. 6 ✓ “Notably, the significant negative trajectories observed in Error Detection Rate (–7.6%, p < .01) and Metacognitive Accuracy (Δ = –0.11, p < .001)” |

*Why est_t2_meta is the main estimate:* Primary descriptive finding for the full sample on metacognitive accuracy

### E_t2_eff — In Knowledge work tasks, All participants (Month 6) versus Baseline (All Participants) on Self-Efficacy Scale, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_eff | main | Table 2, col Δ (0→6), row Self-Efficacy Scale (1–7) | Paired t-test |  | 5.12 |  |  | 4.71 |  | 225 | –0.41* | -0.41 | mean_difference | points |  |  |  | * |  |  | p. 6 ✓ “Self-Efficacy Scale (1–7) \| 225 \| 5.12 \| 5.04 \| 4.71 \| –0.41* \| 1.19 \| 0.69” |  |

*Why est_t2_eff is the main estimate:* Primary descriptive finding for the full sample on self-efficacy

### E_t3_c1_prod — In Knowledge work tasks, Minimal Support (C1) versus Control on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c1_prod | main | Table 3, col C1 (Minimal), row Productivity (M6) | ANCOVA |  | 6.44 |  |  | 7.12 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Productivity (M6) \| 6.44 \| 7.12 \| 8.31** \| 9.04*** \| 8.89***” |  |

*Why est_t3_c1_prod is the main estimate:* Primary comparison of C1 to control

### E_t3_c1_qual — In Knowledge work tasks, Minimal Support (C1) versus Control on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c1_qual | main | Table 3, col C1 (Minimal), row Output Quality (M6) | ANCOVA |  | 6.91 |  |  | 7.38 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Output Quality (M6) \| 6.91 \| 7.38 \| 7.89** \| 8.14*** \| 8.44***” |  |

*Why est_t3_c1_qual is the main estimate:* Primary comparison of C1 to control

### E_t3_c1_err — In Knowledge work tasks, Minimal Support (C1) versus Control on Error Detection Rate, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c1_err | main | Table 3, col C1 (Minimal), row Error Detection Rate (%) | ANCOVA |  | 72.1 |  |  | 70.4 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Error Detection Rate (%) \| 72.1 \| 70.4 \| 66.8* \| 58.3*** \| 69.7” |  |

*Why est_t3_c1_err is the main estimate:* Primary comparison of C1 to control

### E_t3_c1_aoi — In Knowledge work tasks, Minimal Support (C1) versus Control on AI Over-reliance Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c1_aoi | main | Table 3, col C1 (Minimal), row AI Over-reliance Index | ANCOVA |  | 1.48 |  |  | 1.91 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “AI Over-reliance Index \| 1.48 \| 1.91 \| 3.14** \| 4.87*** \| 2.31*” |  |

*Why est_t3_c1_aoi is the main estimate:* Primary comparison of C1 to control

### E_t3_c2_prod — In Knowledge work tasks, Balanced Support (C2) versus Control on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c2_prod | main | Table 3, col C2 (Balanced), row Productivity (M6) | ANCOVA |  | 6.44 |  |  | 8.31 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “Productivity (M6) \| 6.44 \| 7.12 \| 8.31** \| 9.04*** \| 8.89***” |  |

*Why est_t3_c2_prod is the main estimate:* Primary comparison of C2 to control

### E_t3_c2_qual — In Knowledge work tasks, Balanced Support (C2) versus Control on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c2_qual | main | Table 3, col C2 (Balanced), row Output Quality (M6) | ANCOVA |  | 6.91 |  |  | 7.89 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “Output Quality (M6) \| 6.91 \| 7.38 \| 7.89** \| 8.14*** \| 8.44***” |  |

*Why est_t3_c2_qual is the main estimate:* Primary comparison of C2 to control

### E_t3_c2_err — In Knowledge work tasks, Balanced Support (C2) versus Control on Error Detection Rate, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c2_err | main | Table 3, col C2 (Balanced), row Error Detection Rate (%) | ANCOVA |  | 72.1 |  |  | 66.8 |  | 225 |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “Error Detection Rate (%) \| 72.1 \| 70.4 \| 66.8* \| 58.3*** \| 69.7” |  |

*Why est_t3_c2_err is the main estimate:* Primary comparison of C2 to control

### E_t3_c2_aoi — In Knowledge work tasks, Balanced Support (C2) versus Control on AI Over-reliance Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c2_aoi | main | Table 3, col C2 (Balanced), row AI Over-reliance Index | ANCOVA |  | 1.48 |  |  | 3.14 |  | 225 |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “AI Over-reliance Index \| 1.48 \| 1.91 \| 3.14** \| 4.87*** \| 2.31*” |  |

*Why est_t3_c2_aoi is the main estimate:* Primary comparison of C2 to control

### E_t3_c3_prod — In Knowledge work tasks, Full Support (C3) versus Control on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c3_prod | main | Table 3, col C3 (Full), row Productivity (M6) | ANCOVA |  | 6.44 |  |  | 9.04 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Productivity (M6) \| 6.44 \| 7.12 \| 8.31** \| 9.04*** \| 8.89***” | p. 7 ✓ “Condition C3 (Full AI) achieves the highest productivity (M = 9.04)” |

*Why est_t3_c3_prod is the main estimate:* Primary comparison of C3 to control

### E_t3_c3_qual — In Knowledge work tasks, Full Support (C3) versus Control on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c3_qual | main | Table 3, col C3 (Full), row Output Quality (M6) | ANCOVA |  | 6.91 |  |  | 8.14 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Output Quality (M6) \| 6.91 \| 7.38 \| 7.89** \| 8.14*** \| 8.44***” | p. 7 ✓ “and output quality (M = 8.14) scores” |

*Why est_t3_c3_qual is the main estimate:* Primary comparison of C3 to control

### E_t3_c3_err — In Knowledge work tasks, Full Support (C3) versus Control on Error Detection Rate, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c3_err | main | Table 3, col C3 (Full), row Error Detection Rate (%) | ANCOVA |  | 72.1 |  |  | 58.3 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Error Detection Rate (%) \| 72.1 \| 70.4 \| 66.8* \| 58.3*** \| 69.7” | p. 7 ✓ “error detection rate (58.3%)” |

*Why est_t3_c3_err is the main estimate:* Primary comparison of C3 to control

### E_t3_c3_aoi — In Knowledge work tasks, Full Support (C3) versus Control on AI Over-reliance Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c3_aoi | main | Table 3, col C3 (Full), row AI Over-reliance Index | ANCOVA |  | 1.48 |  |  | 4.87 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “AI Over-reliance Index \| 1.48 \| 1.91 \| 3.14** \| 4.87*** \| 2.31*” |  |

*Why est_t3_c3_aoi is the main estimate:* Primary comparison of C3 to control

### E_t3_c4_prod — In Knowledge work tasks, Adaptive Support (C4) versus Control on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c4_prod | main | Table 3, col C4 (Adaptive), row Productivity (M6) | ANCOVA |  | 6.44 |  |  | 8.89 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Productivity (M6) \| 6.44 \| 7.12 \| 8.31** \| 9.04*** \| 8.89***” | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89)” |

*Why est_t3_c4_prod is the main estimate:* Primary comparison of C4 to control

### E_t3_c4_qual — In Knowledge work tasks, Adaptive Support (C4) versus Control on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c4_qual | main | Table 3, col C4 (Adaptive), row Output Quality (M6) | ANCOVA |  | 6.91 |  |  | 8.44 |  | 225 |  |  |  |  |  |  |  | *** |  |  | p. 7 ✓ “Output Quality (M6) \| 6.91 \| 7.38 \| 7.89** \| 8.14*** \| 8.44***” | p. 7 ✓ “and quality (M = 8.44) outcomes” |

*Why est_t3_c4_qual is the main estimate:* Primary comparison of C4 to control

### E_t3_c4_err — In Knowledge work tasks, Adaptive Support (C4) versus Control on Error Detection Rate, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c4_err | main | Table 3, col C4 (Adaptive), row Error Detection Rate (%) | ANCOVA |  | 72.1 |  |  | 69.7 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Error Detection Rate (%) \| 72.1 \| 70.4 \| 66.8* \| 58.3*** \| 69.7” |  |

*Why est_t3_c4_err is the main estimate:* Primary comparison of C4 to control

### E_t3_c4_aoi — In Knowledge work tasks, Adaptive Support (C4) versus Control on AI Over-reliance Index, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_c4_aoi | main | Table 3, col C4 (Adaptive), row AI Over-reliance Index | ANCOVA |  | 1.48 |  |  | 2.31 |  | 225 |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “AI Over-reliance Index \| 1.48 \| 1.91 \| 3.14** \| 4.87*** \| 2.31*” |  |

*Why est_t3_c4_aoi is the main estimate:* Primary comparison of C4 to control

### E_c4_c3_prod — In Knowledge work tasks, Adaptive Support (C4) versus Full Support (C3) on Productivity Score, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_c4_c3_prod | main | Table 3, col C4 (Adaptive), row Productivity (M6) | ANCOVA |  | 9.04 |  |  | 8.89 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Productivity (M6) \| 6.44 \| 7.12 \| 8.31** \| 9.04*** \| 8.89***” | p. 7 ✓ “The Adaptive condition (C4) emerges as the most strategically significant finding: it achieves near-equivalent productivity (M = 8.89) and quality (M = 8.44) outcomes to the Full AI condition” |

*Why est_c4_c3_prod is the main estimate:* Direct comparison between C4 and C3 based on adjusted means

### E_c4_c3_qual — In Knowledge work tasks, Adaptive Support (C4) versus Full Support (C3) on Output Quality Rating, for full sample, at Month 6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_c4_c3_qual | main | Table 3, col C4 (Adaptive), row Output Quality (M6) | ANCOVA |  | 8.14 |  |  | 8.44 |  | 225 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Output Quality (M6) \| 6.91 \| 7.38 \| 7.89** \| 8.14*** \| 8.44***” | p. 7 ✓ “and quality (M = 8.44) outcomes” |

*Why est_c4_c3_qual is the main estimate:* Direct comparison between C4 and C3 based on adjusted means

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row 'Independent Task Performance (ITP)': Pre-post change in Independent Task Performance
- Table 2, Row 'Learning Retention Score (LRS)': Pre-post change in Learning Retention Score
- Table 2, Row 'Skill Drift Index (SDI, composite)': Pre-post change in Skill Drift Index
- Table 3, Row 'Indep. Task Performance': Condition effects on Independent Task Performance
- Table 3, Row 'Learning Retention Score': Condition effects on Learning Retention Score
- Table 3, Row 'Skill Drift Index (SDI)': Condition effects on Skill Drift Index
- Table 3, Columns 'F-stat' and 'η²p' for all outcomes: Omnibus treatment effects across all conditions
- Figure 2, SDI Trajectories: Condition effects on Skill Drift Index over time

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 225 (p. 5 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "other" [proposed: skill drift] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Knowledge work tasks" |
| task_label | "other" [proposed: mixed knowledge work] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✗) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants performed core professional tasks in their respective domains." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "No AI tools available" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline (All Participants)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 225 (p. 6 ✓) |
| arm_description | "Baseline human-only performance before experimental intervention" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Minimal Support (C1)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "Autocomplete suggestions only; no generative output" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: autocomplete assistance] (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Balanced Support (C2)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI drafts; human reviews, edits, and approves" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Full Support (C3)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI generates; human reviews output with minimal editing" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Adaptive Support (C4)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 45 (p. 5 ✓) |
| arm_description | "AI adjusts assistance based on real-time skill signals" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive assistance] (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "All participants (Month 6)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "knowledge workers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 225 (p. 6 ✓) |
| arm_description | "Completed 6 months of the study (across all conditions)" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: mixed conditions] (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 7 arm(s), 38 result row(s) (13 reference-arm rows, 38 marked main). Quotes found: 148/156.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Productivity Score | full sample | Month 6 | reference | ✓ |  | 6.41 |  |  |  |  | Table 2, col Δ (0→6), row Productivity Score (tasks/hr) |
| T1 | T5 | C2 | Productivity Score | full sample | Month 6 | main | ✓ |  | 8.21 |  | +1.80* |  | * | Table 2, col Δ (0→6), row Productivity Score (tasks/hr) |
| T1 | C2 |  | Output Quality Rating | full sample | Month 6 | reference | ✓ |  | 6.88 |  |  |  |  | Table 2, col Δ (0→6), row Output Quality Rating (0–10) |
| T1 | T5 | C2 | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 7.94 |  | +1.06* |  | * | Table 2, col Δ (0→6), row Output Quality Rating (0–10) |
| T1 | C2 |  | Error Detection Rate | full sample | Month 6 | reference | ✓ |  | 71.4 |  |  |  |  | Table 2, col Δ (0→6), row Error Detection Rate (%) |
| T1 | T5 | C2 | Error Detection Rate | full sample | Month 6 | main | ✓ |  | 63.8 |  | –7.6%** |  | ** | Table 2, col Δ (0→6), row Error Detection Rate (%) |
| T1 | C2 |  | Cognitive Load Index | full sample | Month 6 | reference | ✓ |  | 5.21 |  |  |  |  | Table 2, col Δ (0→6), row Cognitive Load Index (0–10) |
| T1 | T5 | C2 | Cognitive Load Index | full sample | Month 6 | main | ✓ |  | 3.94 |  | –1.27** |  | ** | Table 2, col Δ (0→6), row Cognitive Load Index (0–10) |
| T1 | C2 |  | AI Over-reliance Index | full sample | Month 6 | reference | ✓ |  | 1.44 |  |  |  |  | Table 2, col Δ (0→6), row AI Over-reliance Index (AOI) |
| T1 | T5 | C2 | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 3.61 |  | +2.17*** |  | *** | Table 2, col Δ (0→6), row AI Over-reliance Index (AOI) |
| T1 | C2 |  | Metacognitive Accuracy | full sample | Month 6 | reference | ✓ |  | 0.74 |  |  |  |  | Table 2, col Δ (0→6), row Metacognitive Accuracy (0–1) |
| T1 | T5 | C2 | Metacognitive Accuracy | full sample | Month 6 | main | ✓ |  | 0.63 |  | –0.11*** |  | *** | Table 2, col Δ (0→6), row Metacognitive Accuracy (0–1) |
| T1 | C2 |  | Self-Efficacy Scale | full sample | Month 6 | reference | ✓ |  | 5.12 |  |  |  |  | Table 2, col Δ (0→6), row Self-Efficacy Scale (1–7) |
| T1 | T5 | C2 | Self-Efficacy Scale | full sample | Month 6 | main | ✓ |  | 4.71 |  | –0.41* |  | * | Table 2, col Δ (0→6), row Self-Efficacy Scale (1–7) |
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
| T1 | C |  | Error Detection Rate | full sample | Month 6 | reference | ✓ |  | 72.1 |  |  |  |  | Table 3, col C1 (Minimal), row Error Detection Rate (%) |
| T1 | T1 | C | Error Detection Rate | full sample | Month 6 | main | ✓ |  | 70.4 |  |  |  |  | Table 3, col C1 (Minimal), row Error Detection Rate (%) |
| T1 | T2 | C | Error Detection Rate | full sample | Month 6 | main | ✓ |  | 66.8 |  |  |  | * | Table 3, col C2 (Balanced), row Error Detection Rate (%) |
| T1 | T3 | C | Error Detection Rate | full sample | Month 6 | main | ✓ |  | 58.3 |  |  |  | *** | Table 3, col C3 (Full), row Error Detection Rate (%) |
| T1 | T4 | C | Error Detection Rate | full sample | Month 6 | main | ✓ |  | 69.7 |  |  |  |  | Table 3, col C4 (Adaptive), row Error Detection Rate (%) |
| T1 | C |  | AI Over-reliance Index | full sample | Month 6 | reference | ✓ |  | 1.48 |  |  |  |  | Table 3, col C1 (Minimal), row AI Over-reliance Index |
| T1 | T1 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 1.91 |  |  |  |  | Table 3, col C1 (Minimal), row AI Over-reliance Index |
| T1 | T2 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 3.14 |  |  |  | ** | Table 3, col C2 (Balanced), row AI Over-reliance Index |
| T1 | T3 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 4.87 |  |  |  | *** | Table 3, col C3 (Full), row AI Over-reliance Index |
| T1 | T4 | C | AI Over-reliance Index | full sample | Month 6 | main | ✓ |  | 2.31 |  |  |  | * | Table 3, col C4 (Adaptive), row AI Over-reliance Index |
| T1 | T3 |  | Productivity Score | full sample | Month 6 | reference | ✓ |  | 9.04 |  |  |  |  | Table 3, col C4 (Adaptive), row Productivity (M6) |
| T1 | T4 | T3 | Productivity Score | full sample | Month 6 | main | ✓ |  | 8.89 |  |  |  |  | Table 3, col C4 (Adaptive), row Productivity (M6) |
| T1 | T3 |  | Output Quality Rating | full sample | Month 6 | reference | ✓ |  | 8.14 |  |  |  |  | Table 3, col C4 (Adaptive), row Output Quality (M6) |
| T1 | T4 | T3 | Output Quality Rating | full sample | Month 6 | main | ✓ |  | 8.44 |  |  |  |  | Table 3, col C4 (Adaptive), row Output Quality (M6) |

### Checks: 12 failing, 81 warnings

- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[4].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[5].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `tasks[0].arms[6].sample_expertise` quote_not_found: quote not found in the PDF text (p. 5): "management consultants... software developers... and academic researchers"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 225 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 675 exceeds sample_size 225
- **fail** `estimates[est_t3_c4_prod]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 5): est_t3_c4_prod, est_c4_c3_prod
- **fail** `estimates[est_t3_c4_qual]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 1, column 5): est_t3_c4_qual, est_c4_c3_qual
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 225 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T3']
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Independent Task Performance (ITP)” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “Learning Retention Score (LRS)” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[9]` exhibit_row_unreferenced: row “Skill Drift Index (SDI, composite)” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Baseline M” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Month 3 M” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Month 6 M” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “SD” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[7]` exhibit_column_unreferenced: column “ICC” of Table 2 is never cited although the panel is in use
- **info** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Indep. Task Performance” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Learning Retention Score” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Skill Drift Index (SDI)” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “C0 (Control)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “F-stat” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “η²p” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[8]` exhibit_column_unreferenced: column “Post-hoc Pattern” of Table 3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_meta
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_cog
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_err
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_aoi
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_meta
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_prod
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_cog
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_meta
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_cog
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_err
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_aoi
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_meta
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_prod
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_cog
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O_qual
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_meta
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_cog
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_err
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_aoi
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O_meta
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 7 of 7; outcomes 7 of 7
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 25 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 56/56
- design cells over 0 runs and the primary: 73 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
