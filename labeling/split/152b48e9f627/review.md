# Split extraction, a trial — Human-first learning: scaffolding reasoning before AI assistance improves diagnostic accuracy (152b48e9f627)

Four passes run 2026-12-03 06:41 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 123,194 input and 87,534 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical reasoning task | Medical students gathered incomplete evidence from virtual standardised patients and formulated diagnoses. Measurements at Phase 1 (baseline) and Phase 4 (support withdrawal) are taken without AI and are not listed as estimands. | Medical students and state-of-the-art LLMs | p. 16 ✓ “Participants completed clinical reasoning tasks on a simulated learning platform that replicated the workflow of real-world clinical practice” |
| T2 | Pooled clinical reasoning task | Pooled over the initial scaffold-only category (SF and SF-ASST groups) and the early direct-answer category (ASST, SF+ASST, and ASST-SF groups) doing the clinical reasoning task. | Medical students | p. 9 ✓ “we compared two categories of intervention groups, defined by their initial mode of AI support.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | CN group | no support | Medical students | 67 | p. 16 ✓ “CN group (n = 67)” | p. 18 ✓ “The CN group worked independently” |
| C2 | T1 | yes | ai_alone | LLMs | autonomous interaction without human involvement | Frontier LLMs | 7 | p. 7 ✓ “LLMs benchmark, which comprised 7 models” | p. 17 ✓ “Each model autonomously interacted with the same three virtual characters following identical procedures as human participants.” |
| T1 | T1 |  |  | ASST group | AI assistant | Medical students | 69 | p. 16 ✓ “ASST group (n = 69)” | p. 18 ✓ “Participants who had access to an AI assistant could ask questions during the clinical reasoning task, and the AI assistant provided immediate answers.” |
| T2 | T1 |  |  | SF group | AI scaffolding | Medical students | 73 | p. 16 ✓ “SF group (n = 73)” | p. 18 ✓ “Participants who had access to SF needed to monitor and evaluate their own reasoning processes” |
| T3 | T1 |  |  | SF+ASST group | simultaneous scaffolding and AI assistant | Medical students | 62 | p. 16 ✓ “SF+ASST group (n = 62)” | p. 18 ✓ “the SF+ASST group received both scaffolding and AI support.” |
| T4 | T1 |  |  | SF-ASST group | scaffolding followed by the AI assistant | Medical students | 55 | p. 16 ✓ “SF-ASST group (n = 55)” | p. 3 ✓ “scaffolding followed by the AI assistant (SF-ASST)” |
| T5 | T1 |  |  | ASST-SF group | AI assistant followed by scaffolding | Medical students | 63 | p. 16 ✓ “ASST-SF group (n = 63)” | p. 3 ✓ “the AI assistant followed by scaffolding (ASST-SF)” |
| C3 | T1 | yes | other_ai | SF-ASST group in Phase 2 | scaffolding only | Medical students | 55 | p. 16 ✓ “SF-ASST group (n = 55)” | p. 18 ✓ “In the initial intervention phase (Phase 2)... the SF and SF-ASST groups received scaffolding” |
| C4 | T2 | yes | other_ai | Early direct-answer category | direct-answer AI assistance from the outset | Medical students |  |  | p. 9 ✓ “The early direct-answer category comprised the ASST, SF+ASST, and ASST-SF groups, in which participants had direct-answer AI assistance from the outset.” |
| T6 | T2 |  |  | Initial scaffold-only category | AI-supported scaffolding without access to direct answers | Medical students |  |  | p. 9 ✓ “The initial scaffold-only category comprised the SF and SF-ASST groups, in which participants received AI-supported scaffolding without access to direct answers” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Diagnostic accuracy | % | up | performance | pass_rate | productivity_quality | worker | Comparing participants' most likely diagnosis to an expert reference diagnosis, coded as correct (1) or incorrect (0) | p. 18 ✓ “Diagnostic accuracy was assessed by comparing participants’ most likely diagnosis against a pre-specified expert-derived reference diagnosis.” |
| O2 | Intrinsic cognitive load | scale | down | subjective |  | secondary_outcome | worker | 7-point Likert scale measuring intrinsic cognitive load | p. 18 ✓ “Cognitive load was measured using the scale developed and validated by Klepsch et al.[48], consisting of 7 items covering intrinsic cognitive load (ICL)” |
| O3 | Metacognitive evaluation | scale | up | subjective |  | secondary_outcome | worker | 5-point Likert-type scale for task-specific metacognitive engagement | p. 13 ✓ “to schema construction, as well as metacognitive engagement along ﬁve dimensions: Knowledge of Cognition, Objectives, Problem Representation, Monitoring, and Evaluation” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Phase 2 | ai_vs_no_ai |  | Figure 2 | In Task1, ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “No intervention group performed significantly differently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” |
| E2 | T1 | T2 vs C | O1 | full sample | Phase 2 | ai_vs_no_ai |  | Figure 2 | In Task1, SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “No intervention group performed significantly differently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” |
| E3 | T1 | T3 vs C | O1 | full sample | Phase 2 | ai_vs_no_ai |  | Figure 2 | In Task1, SF+ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “No intervention group performed significantly differently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” |
| E4 | T1 | T4 vs C | O1 | full sample | Phase 2 | ai_vs_no_ai |  | Figure 2 | In Task1, SF-ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “No intervention group performed significantly differently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” |
| E5 | T1 | T5 vs C | O1 | full sample | Phase 2 | ai_vs_no_ai |  | Figure 2 | In Task1, ASST-SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “No intervention group performed significantly differently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” |
| E6 | T1 | T1 vs C2 | O1 | full sample | Phase 2 | human_ai_vs_ai |  | Figure 2 | In Task1, ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “Likewise, no intervention group differed from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” |
| E7 | T1 | T2 vs C2 | O1 | full sample | Phase 2 | human_ai_vs_ai |  | Figure 2 | In Task1, SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “Likewise, no intervention group differed from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” |
| E8 | T1 | T3 vs C2 | O1 | full sample | Phase 2 | human_ai_vs_ai |  | Figure 2 | In Task1, SF+ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “Likewise, no intervention group differed from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” |
| E9 | T1 | T4 vs C2 | O1 | full sample | Phase 2 | human_ai_vs_ai |  | Figure 2 | In Task1, SF-ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “Likewise, no intervention group differed from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” |
| E10 | T1 | T5 vs C2 | O1 | full sample | Phase 2 | human_ai_vs_ai |  | Figure 2 | In Task1, ASST-SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2. | p. 8 ✓ “Likewise, no intervention group differed from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” |
| E11 | T1 | T1 vs C | O1 | full sample | Phase 3 | ai_vs_no_ai |  | Figure 2 | In Task1, ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “The remaining three groups (ASST, SF+ASST and ASST-SF) did not differ significantly from the CN group after correction (all pBHs > . 09).” |
| E12 | T1 | T2 vs C | O1 | full sample | Phase 3 | ai_vs_no_ai |  | Figure 2 | In Task1, SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 3. | p. 8 ✓ “Relative to the CN group, both the SF and SF-ASST groups performed significantly better: the SF group (OR = 3 . 15, 95% CI [1 . 68, 5. 91], z = 3 . 57, pBH = . 002) and” |
| E13 | T1 | T3 vs C | O1 | full sample | Phase 3 | ai_vs_no_ai |  | Figure 2 | In Task1, SF+ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “The remaining three groups (ASST, SF+ASST and ASST-SF) did not differ significantly from the CN group after correction (all pBHs > . 09).” |
| E14 | T1 | T4 vs C | O1 | full sample | Phase 3 | ai_vs_no_ai |  | Figure 2 | In Task1, SF-ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3. | p. 8 ✓ “Relative to the CN group, both the SF and SF-ASST groups performed significantly better: the SF group (OR = 3 . 15, 95% CI [1 . 68, 5. 91], z = 3 . 57, pBH = . 002) and” |
| E15 | T1 | T5 vs C | O1 | full sample | Phase 3 | ai_vs_no_ai |  | Figure 2 | In Task1, ASST-SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “The remaining three groups (ASST, SF+ASST and ASST-SF) did not differ significantly from the CN group after correction (all pBHs > . 09).” |
| E16 | T1 | T1 vs C2 | O1 | full sample | Phase 3 | human_ai_vs_ai |  | Figure 2 | In Task1, ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “All five human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” |
| E17 | T1 | T2 vs C2 | O1 | full sample | Phase 3 | human_ai_vs_ai |  | Figure 2 | In Task1, SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “All five human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” |
| E18 | T1 | T3 vs C2 | O1 | full sample | Phase 3 | human_ai_vs_ai |  | Figure 2 | In Task1, SF+ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “All five human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” |
| E19 | T1 | T4 vs C2 | O1 | full sample | Phase 3 | human_ai_vs_ai |  | Figure 2 | In Task1, SF-ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “All five human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” |
| E20 | T1 | T5 vs C2 | O1 | full sample | Phase 3 | human_ai_vs_ai |  | Figure 2 | In Task1, ASST-SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “All five human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” |
| E21 | T1 | T4 vs C3 | O2 | full sample | Phase 3 | ai_vs_ai |  | Figure 3 | In Task1, SF-ASST group versus SF-ASST group in Phase 2 on Intrinsic cognitive load, for full sample, at Phase 3. | p. 11 ✓ “Intrinsic cognitive load in the SF-ASST group declined significantly from Phase 2 to Phase 3” |
| E22 | T1 | T4 vs C3 | O3 | full sample | Phase 3 | ai_vs_ai |  | Figure 3 | In Task1, SF-ASST group versus SF-ASST group in Phase 2 on Metacognitive evaluation, for full sample, at Phase 3. | p. 11 ✓ “Concurrently, metacognitive evaluation in the SF-ASST group increased significantly from Phase 2 to Phase 3” |
| E23 | T2 | T6 vs C4 | O1 | full sample | Phase 2 | ai_vs_ai |  |  | In Task2, Initial scaffold-only category versus Early direct-answer category on Diagnostic accuracy, for full sample, at Phase 2. | p. 9 ✓ “The two categories did not differ at the AI-free baseline ... or during the initial intervention phase (Phase 2: OR = 1 . 03, 95% CI [0 . 68, 1. 56], pBH = . 900).” |
| E24 | T2 | T6 vs C4 | O1 | full sample | Phase 3 | ai_vs_ai |  |  | In Task2, Initial scaffold-only category versus Early direct-answer category on Diagnostic accuracy, for full sample, at Phase 3. | p. 9 ✓ “By the subsequent intervention phase (Phase 3), however, the initial scaffold-only groups achieved significantly higher diagnostic accuracy than the early direct-answer groups” |

## b. The exhibits as printed

### Figure 1 (p. 7) — Fig. 1 Research design. a. Research context. Challenging tasks served as the research context of this study, referring to tasks in which neither medical students nor AI can independently achieve high performance. b. Intervention design. Two distinct AI-driven interventions were designed: the AI as assistant condition provided direct feedback by answering participants’ questions. The AI as scaﬀolding condition was also AI-mediated but avoided providing direct answers, instead oﬀering reﬂective prompts to support participants’ metacognition. For example, the AI assistant could provide potential diagnoses or clinical reasoning clues when requested by participants; in contrast, scaﬀolding prompted participants to reﬂect on whether they had missed any relevant clinical information and guide their clinical reasoning. c. F our-phase longitudinal RCT design. The RCT consisted of four experimental phases, with participants assigned to one of six groups under diﬀerent experimental conditions.

Displays the research design, including tasks, interventions, and RCT phases.

### Figure 2 (p. 9) — Fig. 2 Intervention group performance relative to control and LLMs benchmarks across four phases. Panel a Odds ratios (ORs) with 95% conﬁdence intervals for each intervention group (ASST, SF, SF+ASST, SF-ASST, ASST-SF) relative to the control group (CN) across four phases (per-protocol sample, n = 389 participants). Panel b ORs with 95% conﬁdence intervals for each intervention group relative to the LLMs group across four phases. Analyses were based on a per-protocol sample of n = 316 participants (ASST: n = 69; SF: n = 73; SF+ASST: n = 62; SF-ASST: n = 55; ASST-SF: n = 63) and the LLMs benchmark, which comprised 7 models with 10 repeated generations per case (70 observations per case). ORs indicate whether an intervention group had higher or lower odds of responding correctly relative to the control group in panel a, or relative to the LLMs group in panel b; OR > 1 indicates better performance, OR < 1 indicates worse performance, and OR = 1 indicates no diﬀerence. 95% CIs are unadjusted Wald intervals; pBH denotes Benjamini–Hochberg corrected p-values, adjusted across the four contrasts within each phase. In both panels, solid diamonds indicate statistically signiﬁcant eﬀects ( pBH < .05) and solid circles indicate non-signiﬁcant eﬀects; horizontal lines represent 95% conﬁdence intervals; the vertical dashed grey line at OR = 1 denotes no diﬀerence between groups. In panel a, scaﬀolding-led groups (SF and SF-ASST) showed signiﬁcantly higher ORs than CN at the Subsequent Intervention phase (OR = 2.77–3.15, pBH ≤ .008) and the Support Withdrawal phase (OR = 3.77–3.87, pBH = .048). In panel b, all intervention groups signiﬁcantly outperformed the LLMs at the Subsequent Intervention phase (pBH ≤ .016); scaﬀolding-led groups (SF and SF-ASST) signiﬁcantly outperformed the LLMs at the Support Withdrawal phase (OR = 3.48–3.50, pBH = .049).

Odds ratios for intervention groups relative to control and LLM benchmarks across phases.

### Figure 3 (p. 12) — Fig. 3 T rajectories of intrinsic cognitive load, objectives and metacognitive evalua- tion across four experimental phases. Points indicate group means; error bars represent 95% conﬁdence intervals of the mean. Group diﬀerences were assessed using a mixed ANOV A with Green- house–Geisser correction and BH-corrected pairwise comparisons. a. intrinsic cognitive load. n = 67 (ASST), 61 (ASST-SF), 55 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST). A signiﬁcant group × phase interaction was observed ( F (14. 21, 1034. 48) = 1 . 97, p = . 017, η 2 p = . 026); within-group phase eﬀects were signiﬁcant for the SF, SF-ASST and SF+ASST groups (all p ≤ .040) but not for the CN, ASST and ASST-SF groups. b. objectives. n = 67 (ASST), 60 (ASST-SF), 54 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST). A signiﬁcant group × phase interaction was observed ( p = .042); within-group phase eﬀects were signiﬁcant for the CN group (all p ≤ .027) but not for the intervention groups. c. metacognitive evaluation. n = 67 (ASST), 60 (ASST-SF), 54 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST). A signiﬁcant group × phase interaction was observed ( p = .017); within-group phase eﬀects were signiﬁcant for the SF-ASST groups (all p = .019) but not for the other groups.

Trajectories of cognitive load and metacognitive evaluation across phases.

### Figure 4 (p. 19) — Fig. 4 Interaction between participants and AI-based roles. The clinical reasoning task is the core component of the experiment, in which all participants must interact with a Virtual Patient, a Virtual Physical Exam Reporter, and a Virtual Diagnostic Tests Reporter to gather information and formulate a diagnosis. Diﬀerent participants engage in conversations with either the Scaﬀolding or the AI assistant, depending on the intervention assigned to them at each experimental phase.

Diagram illustrating the interaction between participants and the three virtual AI roles.

### Numbers stated in the text

- p. 5 ✓ “A total of 496 medical students were ran-domised to six conditions comprising no intervention (CN), AI assistant only (ASST), AI scaﬀolding only (SF), scaﬀolding followed by the AI assistant (SF-ASST), the AI assistant followed by scaﬀolding (ASST-SF), or simultaneous scaﬀolding and AI assistant (SF+ASST).” — sample size and arms assignment
- p. 6 ✓ “Following data-quality screening, 389 participants were included in the analysis.” — final analytic sample size
- p. 8 ✓ “Across all selected cases (combined from Phases 1–4), the average diagnostic accuracy was 39.71% for the LLMs and 31.43% for the unaided human group (i.e., CN group).” — average diagnostic accuracy for LLMs and control group
- p. 9 ✓ “Analyses were based on a per-protocol sample of n = 316 participants (ASST: n = 69; SF: n = 73; SF+ASST: n = 62; SF-ASST: n = 55; ASST-SF: n = 63) and the LLMs benchmark, which comprised 7 models with 10 repeated generations per case (70 observations per case).” — sample sizes for analyses
- p. 9 ✓ “In panel a, scaﬀolding-led groups (SF and SF-ASST) showed signiﬁcantly higher ORs than CN at the Subsequent Intervention phase (OR = 2.77–3.15, pBH ≤ .008) and the Support Withdrawal phase (OR = 3.77–3.87, pBH = .048).” — Odds ratios and p-values for scaffolding-led groups compared to control
- p. 9 ✓ “In panel b, all intervention groups signiﬁcantly outperformed the LLMs at the Subsequent Intervention phase (pBH ≤ .016); scaﬀolding-led groups (SF and SF-ASST) signiﬁcantly outperformed the LLMs at the Support Withdrawal phase (OR = 3.48–3.50, pBH = .049).” — effect size comparing intervention to LLMs
- p. 10 ✓ “Diagnostic accuracy did not diﬀer signiﬁcantly among any of the six human groups (intervention versus control: all pBHs ≥ . 262, ORs 1 . 10–1 . 93; full pairwise: all pBHs ≥ . 680, ORs 0 . 52–1 . 75; all 95% CIs spanned the null value of 1), see Fig. 2a, P1.” — baseline diagnostic accuracy comparisons
- p. 10 ✓ “As shown in Fig. 2b, P1, we found that all ﬁve intervention groups performed signiﬁcantly lower than the LLMs (all pBHs ≤ . 001, ORs 0. 24–0 . 39, all 95% CIs excluded the null value of 1), indicating that the LLMs achieved higher task performance than human groups in the AI-free baseline phase (Supplementary Tables 10-12 report full model comparisons, random-eﬀects estimates, and omnibus ﬁxed-eﬀects tests; Supplementary Tables 13-15 report descriptive statistics and full post-hoc comparisons of task performance).” — baseline comparison between intervention groups and LLMs
- p. 10 ✓ “No intervention group performed signiﬁcantly diﬀerently from the CN group (full pairwise: all pBHs = . 726, ORs 0 . 84–1 . 47; all 95% CIs spanned the null value of 1), see Fig. 2a, P2.” — phase 2 comparisons between interventions and control
- p. 10 ✓ “Likewise, no intervention group diﬀered from the LLMs group (full pairwise: all pBHs ≥ . 805, ORs 0 . 79–1 . 26; all 95% CIs spanned the null value of 1), see Fig. 2b, P2.” — phase 2 comparisons between interventions and LLMs
- p. 10 ✓ “A Type III Wald χ 2 test revealed a marginally signiﬁcant Group × Phase interaction (χ 2(15) = 23 . 38, p = . 076; Supplementary Table 12), suggesting an emerg-ing trend toward diﬀering performance trajectories across groups over time.” — interaction effect of group and phase on performance
- p. 10 ✓ “Relative to the CN group, both the SF and SF-ASST groups performed signiﬁcantly better: the SF group (OR = 3 . 15, 95% CI [1 . 68, 5. 91], z = 3 . 57, pBH = . 002) and” — comparison of SF and SF-ASST to control in phase 3
- p. 11 ✓ “All ﬁve human groups exceeded the LLMs, see Fig. 2b, P3 (all pBHs ≤ . 016, ORs 1 . 91–3 . 54; all 95% CIs excluded the null value of 1).” — phase 3 comparison between human groups and LLMs
- p. 11 ✓ “The odds of a correct response were higher for the SF group (OR = 3 . 77, 95% CI [1 . 29, 11. 08], z = 2 . 42, pBH = . 048) and the SF-ASST group (OR = 3 . 87, 95% CI [1 . 24, 12. 00], z = 2 . 34, pBH = . 048), see Fig. 2a, P4.” — odds of correct response for SF and SF-ASST groups in phase 4
- p. 11 ✓ “These two groups performed higher than LLMs (OR = 3 . 50 and 3 . 48, all 95% CIs excluded the null value of 1, pBH = . 049), see Fig. 2b, P4.” — odds ratios for SF and SF-ASST compared to LLMs in phase 4
- p. 11 ✓ “The two categories did not diﬀer at the AI-free baseline (Phase 1: OR = 0 . 97, 95% CI [0 . 62, 1. 52], pBH = . 900) or during the initial intervention phase (Phase 2: OR = 1 . 03, 95% CI [0 . 68, 1. 56], pBH = . 900).” — comparing initial scaffold-only to early direct-answer at baseline and phase 2
- p. 11 ✓ “By the subsequent intervention phase (Phase 3), however, the initial scaﬀold-only groups achieved signiﬁcantly higher diagnostic accuracy than the early direct-answer groups (75.2% vs. 66.0%, OR = 1. 73, 95% CI [1 . 12, 2. 68], pBH = . 033).” — accuracy comparison between scaffold-only and early direct-answer groups in phase 3
- p. 11 ✓ “This advantage persisted after all support was withdrawn in Phase 4 (24.6% vs. 14.4%, OR = 2 . 19, 95% CI [1 . 15, 4. 14], pBH = . 033).” — accuracy comparison between scaffold-only and early direct-answer in phase 4
- p. 12 ✓ “a. intrinsic cognitive load. n = 67 (ASST), 61 (ASST-SF), 55 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST).” — sample sizes for intrinsic cognitive load analysis
- p. 12 ✓ “A signiﬁcant group × phase interaction was observed ( F (14. 21, 1034. 48) = 1 . 97, p = . 017, η 2 p = . 026); within-group phase eﬀects were signiﬁcant for the SF, SF-ASST and SF+ASST groups (all p ≤ .040) but not for the CN, ASST and ASST-SF groups.” — ANOVA results for intrinsic cognitive load
- p. 12 ✓ “b. objectives. n = 67 (ASST), 60 (ASST-SF), 54 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST).” — sample sizes for objectives analysis
- p. 12 ✓ “A signiﬁcant group × phase interaction was observed ( p = .042); within-group phase eﬀects were signiﬁcant for the CN group (all p ≤ .027) but not for the intervention groups.” — ANOVA result for Objectives in CN group
- p. 12 ✓ “c. metacognitive evaluation. n = 67 (ASST), 60 (ASST-SF), 54 (SF+ASST), 66 (CN), 70 (SF), 51 (SF-ASST).” — sample sizes for metacognitive evaluation
- p. 12 ✓ “A signiﬁcant group × phase interaction was observed ( p = .017); within-group phase eﬀects were signiﬁcant for the SF-ASST groups (all p = .019) but not for the other groups.” — interaction and effect significance for metacognitive evaluation
- p. 13 ✓ “Among all groups, the CN group was the only one to exhibit a signiﬁcant phase eﬀect on the Objectives dimension of metacognitive engagement ( F (2. 30, 149. 34) = 7 . 596, pBH < . 001, η 2 p = . 105), with no signiﬁcant phase eﬀects observed in the remaining ﬁve groups (all pBH > . 05) (See Figure 3.b).” — ANOVA result for Objectives in CN group
- p. 13 ✓ “Intrinsic cognitive load in the SF-ASST group declined signiﬁcantly from Phase 2 to Phase 3 (Phase 2 – Phase 3 mean diﬀerence = 0.75, Cohen’s dz = 0. 46, 95% CI [0.17, 0.75], t(50) = 3 . 25, pBH = . 006).” — decrease in cognitive load from Phase 2 to 3 for SF-ASST
- p. 13 ✓ “Concurrently, metacognitive evaluation in the SF-ASST group increased signiﬁcantly from Phase 2 to Phase 3 (Phase 3 – Phase 2 mean diﬀerence = 1.55, Cohen’s dz = 0 . 44, 95% CI [0.15, 0.73], t(50) = − 3. 11, pBH = . 019).” — increase in metacognitive evaluation from Phase 2 to 3 for SF-ASST
- p. 14 ✓ “In the SF-ASST group, intrinsic cognitive load in Phase 4 was signiﬁcantly lower than in Phase 2 (Phase 2 – Phase 4 mean diﬀerence = 0.98, Cohen’s dz = 0 . 61, 95% CI [0.30, 0.91], t(50) = 4 . 29, pBH = . 001).” — decrease in intrinsic cognitive load for SF-ASST in Phase 4 compared to Phase 2
- p. 14 ✓ “Although the SF+ASST group showed a signiﬁcant reduction in intrinsic cognitive load from Phase 1 to Phase 4 (Phase 1 – Phase 4 mean diﬀerence = 0.78, Cohen’s dz = 0 . 43, 95% CI [0.15, 0.70], t(54) = 3 . 15, pBH = . 016), no signiﬁcant changes in metacognitive evaluation were observed in this group, and it did not demonstrate retained diagnostic performance.” — reduction in intrinsic cognitive load for SF+ASST from Phase 1 to 4
- p. 17 ✗ “A total of 496 clinical medicine students took part in the experiment (202 female, 294 male).” — participant demographics
- p. 18 ✓ “The ﬁnal analytic sample comprised 389 valid participants, distributed across groups as follows: CN group ( n = 67), ASST group ( n = 69), SF group ( n = 73), SF+ASST group ( n = 62), SF-ASST group ( n = 55), and ASST-SF group ( n = 63).” — final sample sizes for each experimental group
- p. 19 ✓ “Case diﬃculty was further veriﬁed through a preliminary pilot evaluation conducted independently of the main experiment, in which 9 LLMs and 14 medical students each made a diagnosis on the candidate cases; only cases in which both groups showed consistently low diagnostic accuracy were retained for the main study (see Supplementary Information Section 1.1 for details of the pilot evaluation).” — sample sizes for pilot evaluation
- p. 19 ✓ “Each model completed this process 10 times per case to ensure stability of the performance estimate (see Supplementary Information Section 1.1.3 for the full LLM baseline testing protocol).” — number of repeated generations per case for LLMs
- p. 21 ✓ “For the cognitive load scale, reliability analysis showed satisfactory internal consistency across the three dimensions (Cronbach’s α= 0.75–0.83).” — Cronbach's alpha for the cognitive load scale
- p. 21 ✓ “Conﬁrmatory factor analysis supported an acceptable three-factor structure (CFI = 0.893, RMSEA = 0.171, SRMR = 0.089), with standardised factor loadings ranging from 0.62 to 0.86 (p < .001).” — confirmatory factor analysis results for cognitive load scale
- p. 21 ✓ “This is further supported by a large-scale meta-analysis showing a signiﬁcant positive correlation between the ICL and ECL dimensions ( r = 0.403), suggesting a discriminant validity limitation that may contribute to poorer model ﬁt [ 50].” — correlation between ICL and ECL dimensions
- p. 21 ✓ “For the metacognitive engagement scale, Cronbach’s αvalues ranged from 0.65 to 0.83 across dimensions, indicating good internal consistency.” — Cronbach's alpha for metacognitive engagement scale
- p. 21 ✓ “The ﬁve-factor model demonstrated good ﬁt (CFI = 0.927, TLI = 0.915, RMSEA = 0.054, SRMR = 0.042), and standardised factor loadings ranged from 0.54 to 0.80 (p < .001), supporting construct validity.” — fit indices and factor loadings for the five-factor model

## c. The estimates mapped to the estimands

### E1 — In Task1, ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E2 — In Task1, SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E3 — In Task1, SF+ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E4 — In Task1, SF-ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E5 — In Task1, ASST-SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E6 — In Task1, ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E7 — In Task1, SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E8 — In Task1, SF+ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E9 — In Task1, SF-ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E10 — In Task1, ASST-SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 2.

*No estimate mapped.*

### E11 — In Task1, ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E12 — In Task1, SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | GLMM comparison of SF group vs CN group |  |  |  |  |  |  |  | 3.15 | 3.15 | ratio | Odds ratio |  | [1.68, 5.91] | 0.002 | .002 | z = 3 . 57 |  | p. 10 ✓ “Relative to the CN group, both the SF and SF-ASST groups performed signiﬁcantly better: the SF group (OR = 3 . 15, 95% CI [1 . 68, 5. 91], z = 3 . 57, pBH = . 002) and” |  |

*Why E12_1 is the main estimate:* Main text explicitly reports this estimate for Phase 3 comparisons.

### E13 — In Task1, SF+ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E14 — In Task1, SF-ASST group versus CN group on Diagnostic accuracy, for full sample, at Phase 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | GLMM comparison of SF-ASST group vs CN group |  |  |  |  |  |  |  | 2.77 | 2.77 | ratio | Odds ratio |  | [1.41, 5.44] | 0.007 | .007 | z = 2 . 97 |  | p. 11 ✓ “the SF-ASST group (OR = 2 . 77, 95% CI [1 . 41, 5. 44], z = 2 . 97, pBH = . 007), see Fig. 2a, P3.” |  |

*Why E14_1 is the main estimate:* Main text explicitly reports this estimate for Phase 3 comparisons.

### E15 — In Task1, ASST-SF group versus CN group on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E16 — In Task1, ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E17 — In Task1, SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E18 — In Task1, SF+ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E19 — In Task1, SF-ASST group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E20 — In Task1, ASST-SF group versus LLMs on Diagnostic accuracy, for full sample, at Phase 3.

*No estimate mapped.*

### E21 — In Task1, SF-ASST group versus SF-ASST group in Phase 2 on Intrinsic cognitive load, for full sample, at Phase 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | text | Within-group difference over time (Phase 2 vs Phase 3) |  |  |  |  |  |  |  | 0.75 | 0.75 | mean_difference | points |  |  | 0.006 | .006 | t(50) = 3 . 25 |  | p. 13 ✓ “Intrinsic cognitive load in the SF-ASST group declined signiﬁcantly from Phase 2 to Phase 3 (Phase 2 – Phase 3 mean diﬀerence = 0.75, Cohen’s dz = 0. 46, 95% CI [0.17, 0.75], t(50) = 3 . 25, pBH = . 006).” |  |
| E21_2 | robustness | text | Within-group difference over time (Phase 2 vs Phase 3) in standardized units |  |  |  |  |  |  |  | 0.46 | 0.46 | standardized_difference | SDs |  | [0.17, 0.75] |  |  |  |  | p. 13 ✓ “Intrinsic cognitive load in the SF-ASST group declined signiﬁcantly from Phase 2 to Phase 3 (Phase 2 – Phase 3 mean diﬀerence = 0.75, Cohen’s dz = 0. 46, 95% CI [0.17, 0.75], t(50) = 3 . 25, pBH = . 006).” |  |

*Why E21_1 is the main estimate:* Main text reports this unstandardized mean difference as the primary description of the change across phases.

### E22 — In Task1, SF-ASST group versus SF-ASST group in Phase 2 on Metacognitive evaluation, for full sample, at Phase 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | text | Within-group difference over time (Phase 2 vs Phase 3) |  |  |  |  |  |  |  | 1.55 | 1.55 | mean_difference | points |  |  | 0.019 | .019 | t(50) = − 3. 11 |  | p. 13 ✓ “Concurrently, metacognitive evaluation in the SF-ASST group increased signiﬁcantly from Phase 2 to Phase 3 (Phase 3 – Phase 2 mean diﬀerence = 1.55, Cohen’s dz = 0 . 44, 95% CI [0.15, 0.73], t(50) = − 3. 11, pBH = . 019).” |  |
| E22_2 | robustness | text | Within-group difference over time (Phase 2 vs Phase 3) in standardized units |  |  |  |  |  |  |  | 0.44 | 0.44 | standardized_difference | SDs |  | [0.15, 0.73] |  |  |  |  | p. 13 ✓ “Concurrently, metacognitive evaluation in the SF-ASST group increased signiﬁcantly from Phase 2 to Phase 3 (Phase 3 – Phase 2 mean diﬀerence = 1.55, Cohen’s dz = 0 . 44, 95% CI [0.15, 0.73], t(50) = − 3. 11, pBH = . 019).” |  |

*Why E22_1 is the main estimate:* Main text reports this unstandardized mean difference as the primary description of the change across phases.

### E23 — In Task2, Initial scaffold-only category versus Early direct-answer category on Diagnostic accuracy, for full sample, at Phase 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | text | Comparison of pooled scaffold-only vs early direct-answer categories |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | Odds ratio |  | [0.68, 1.56] | 0.9 | .900 |  |  | p. 11 ✓ “The two categories did not diﬀer at the AI-free baseline (Phase 1: OR = 0 . 97, 95% CI [0 . 62, 1. 52], pBH = . 900) or during the initial intervention phase (Phase 2: OR = 1 . 03, 95% CI [0 . 68, 1. 56], pBH = . 900).” |  |

*Why E23_1 is the main estimate:* Main text reports this estimate comparing pooled categories.

### E24 — In Task2, Initial scaffold-only category versus Early direct-answer category on Diagnostic accuracy, for full sample, at Phase 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | text | Comparison of pooled scaffold-only vs early direct-answer categories |  | 66.0 |  |  | 75.2 |  |  | 1.73 | 1.73 | ratio | Odds ratio |  | [1.12, 2.68] | 0.033 | .033 |  |  | p. 11 ✓ “By the subsequent intervention phase (Phase 3), however, the initial scaﬀold-only groups achieved signiﬁcantly higher diagnostic accuracy than the early direct-answer groups (75.2% vs. 66.0%, OR = 1. 73, 95% CI [1 . 12, 2. 68], pBH = . 033).” |  |

*Why E24_1 is the main estimate:* Main text reports this estimate comparing pooled categories.

### Estimands without a number

- E1: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text (only aggregated ranges are provided).
- E2: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E3: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E4: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E5: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E6: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E7: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E8: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E9: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E10: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E11: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E13: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E15: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E16: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E17: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E18: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E19: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.
- E20: The point estimate is plotted in Figure 2, but exact numerical values are neither printed in the figure nor individually stated in the text.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 11: Task1, SF group vs CN group, Diagnostic accuracy, Phase 4

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "lab_rct" (p. 17 ✓) |
| identification_strategy | "random_assignment" (p. 18 ✓) |
| experimental_design | "across_person" (p. 18 ✓) |
| unit_of_analysis | "individual" (p. 21 ✓) |
| data_source | ["experimental_data"] (p. 18 ✓) |
| period_start_year | 2025 (p. 17 ✓) |
| period_start_month | 10 |
| period_end_year | 2025 (p. 17 ✓) |
| period_end_month | 12 |
| sample_size | 389 (p. 18 ✓) |
| preregistered | "yes" (p. 17 ✓) |
| preregistration_id | "Open Science Framework (OSF)" (p. 17 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 17 ✓) |
| focus_topic | "substitute_complement" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical reasoning task" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "29" (p. 8 ✓) |
| task_structure | "closed" (p. 20 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "CN group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 18 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 67 (p. 16 ✓) |
| arm_description | "no support" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "LLMs" |
| is_baseline | true |
| control_type | "ai_alone" (p. 17 ✓) |
| sample_population | "frontier LLMs" (p. 19 ✓) |
| sample_population_type | "ai_alone" (p. 19 ✓) |
| sample_expertise | "not_applicable" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["online, unspecified"] (p. 19 ✓) |
| n_arm | 7 (p. 7 ✓) |
| arm_description | "autonomous interaction without human involvement" (p. 17 ✓) |
| arm_notes | null |
| ai_model | "GPT-5, GPT-o3, Claude Opus 4.1, Gemini 2.5 Pro, Grok-4, DeepSeek-R1, and Qwen-3-Max" (p. 19 ✓) |
| ai_role | "ai_only" (p. 19 ✓) |
| ai_use_required | "required" (p. 19 ✓) |
| is_agentic | true (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ASST group" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 69 (p. 16 ✓) |
| arm_description | "AI assistant" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "AI assistant" (p. 20 ✓) |
| ai_role | "open_ended_assistance" (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "SF group" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 73 (p. 16 ✓) |
| arm_description | "AI scaffolding" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "AI Tutor" (p. 20 ✓) |
| ai_role | "ai_review" (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "SF+ASST group" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 62 (p. 16 ✓) |
| arm_description | "simultaneous scaffolding and AI assistant" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "AI assistant and AI Tutor" (p. 20 ✓) |
| ai_role | "other" [proposed: open_ended_assistance and ai_review] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "SF-ASST group" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 55 (p. 16 ✓) |
| arm_description | "scaffolding followed by the AI assistant" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI assistant and AI Tutor" (p. 20 ✓) |
| ai_role | "other" [proposed: ai_review then both ai_review and open_ended_assistance] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ASST-SF group" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 63 (p. 16 ✓) |
| arm_description | "AI assistant followed by scaffolding" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI assistant and AI Tutor" (p. 20 ✓) |
| ai_role | "other" [proposed: open_ended_assistance then both open_ended_assistance and ai_review] (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "SF-ASST group in Phase 2" |
| is_baseline | true |
| control_type | "other_ai" (p. 18 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 55 (p. 16 ✓) |
| arm_description | "scaffolding only" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "AI Tutor" (p. 20 ✓) |
| ai_role | "ai_review" (p. 20 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 20 ✓) |
| ai_measure | "experimental_access" (p. 20 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Pooled clinical reasoning task" |
| task_label | "analytical_problem_solving" (p. 18 ✓) |
| soc_major_group | "29" (p. 8 ✓) |
| task_structure | "closed" (p. 20 ✓) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Early direct-answer category" |
| is_baseline | true |
| control_type | "other_ai" (p. 9 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "direct-answer AI assistance from the outset" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI assistant" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Initial scaffold-only category" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "fourth-year medical students who had completed their basic science curriculum and were in the early phase of clinical training" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "AI-supported scaffolding without access to direct answers" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI Tutor" (p. 11 ✓) |
| ai_role | "ai_review" (p. 11 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

2 task(s), 10 arm(s), 13 result row(s) (5 reference-arm rows, 11 marked main). Quotes found: 177/177.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Diagnostic accuracy | full sample | Phase 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Diagnostic accuracy | full sample | Phase 3 | main | ✓ |  |  |  | 3.15 |  | 0.002 | text |
| T1 | T4 | C | Diagnostic accuracy | full sample | Phase 3 | main | ✓ |  |  |  | 2.77 |  | 0.007 | text |
| T1 | C3 |  | Intrinsic cognitive load | full sample | Phase 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C3 | Intrinsic cognitive load | full sample | Phase 3 | main | ✓ |  |  |  | 0.75 |  | 0.006 | text |
| T1 | T4 | C3 | Intrinsic cognitive load | full sample | Phase 3 | robustness |  |  |  |  | 0.46 |  |  | text |
| T1 | C3 |  | Metacognitive evaluation | full sample | Phase 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C3 | Metacognitive evaluation | full sample | Phase 3 | main | ✓ |  |  |  | 1.55 |  | 0.019 | text |
| T1 | T4 | C3 | Metacognitive evaluation | full sample | Phase 3 | robustness |  |  |  |  | 0.44 |  |  | text |
| T2 | C4 |  | Diagnostic accuracy | full sample | Phase 2 | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T6 | C4 | Diagnostic accuracy | full sample | Phase 2 | main | ✓ |  |  |  | 1.03 |  | 0.9 | text |
| T2 | C4 |  | Diagnostic accuracy | full sample | Phase 3 | reference | ✓ |  | 66.0 |  |  |  |  | text |
| T2 | T6 | C4 | Diagnostic accuracy | full sample | Phase 3 | main | ✓ |  | 75.2 |  | 1.73 |  | 0.033 | text |

### Checks: 17 failing, 44 warnings

- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 3.15 does not appear in its quote
- **fail** `tasks[0].results[1].effect:ci_low` number_not_in_quote: ci_low = 1.68 does not appear in its quote
- **fail** `tasks[0].results[1].effect:ci_high` number_not_in_quote: ci_high = 5.91 does not appear in its quote
- **fail** `tasks[0].results[1].effect:p_value` number_not_in_quote: p_value = 0.002 does not appear in its quote
- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = 2.77 does not appear in its quote
- **fail** `tasks[0].results[2].effect:ci_low` number_not_in_quote: ci_low = 1.41 does not appear in its quote
- **fail** `tasks[0].results[2].effect:ci_high` number_not_in_quote: ci_high = 5.44 does not appear in its quote
- **fail** `tasks[0].results[2].effect:p_value` number_not_in_quote: p_value = 0.007 does not appear in its quote
- **fail** `tasks[0].results[4].effect:p_value` number_not_in_quote: p_value = 0.006 does not appear in its quote
- **fail** `tasks[1].results[1].effect:effect_value` number_not_in_quote: effect_value = 1.03 does not appear in its quote
- **fail** `tasks[1].results[1].effect:ci_high` number_not_in_quote: ci_high = 1.56 does not appear in its quote
- **fail** `tasks[1].results[1].effect:p_value` number_not_in_quote: p_value = 0.9 does not appear in its quote
- **fail** `tasks[1].results[3].effect:effect_value` number_not_in_quote: effect_value = 1.73 does not appear in its quote
- **fail** `tasks[1].results[3].effect:ci_low` number_not_in_quote: ci_low = 1.12 does not appear in its quote
- **fail** `tasks[1].results[3].effect:ci_high` number_not_in_quote: ci_high = 2.68 does not appear in its quote
- **fail** `tasks[1].results[3].effect:p_value` number_not_in_quote: p_value = 0.033 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 451 exceeds sample_size 389
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.019 is on the cited page but not in the quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C3 on O1
- **info** `estimates[E12_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E21_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E21_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E21_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E22_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E22_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E22_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E23_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E24_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 10 of 10; outcomes 3 of 3
- estimands: 24 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 78/80
- design cells over 0 runs and the primary: 88 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'lab_rct' by 2 of 3 readings; also field_rct (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also other (1)
- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also None (1)
- `tasks[1].soc_major_group`: '29' by 2 of 3 readings; also None (1)
- `tasks[1].task_structure`: 'closed' by 2 of 3 readings; also None (1)
- `tasks[1].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
