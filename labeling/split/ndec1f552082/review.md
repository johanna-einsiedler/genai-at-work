# Split extraction, a trial — Human familiarity meets machine intelligence: Evidence from experimental studies of generative AI and Financial Performance in U.K. retail (ndec1f552082)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 185,122 input and 98,983 output tokens, about $1.56. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1: Consumer shopping task | Participants completed a simulated mobile shopping flow viewing a product detail page (PDP) and answered survey measures. | Adult online shoppers in the United Kingdom | p. 8 ✓ “All participants viewed one experimental PDP in a simulated mobile flow (neutral filler screens between steps) and then completed the measures.” |
| T2 | Study 2: Managerial decision tasks | Participants performed a set of retail tasks including promotional pricing, assortment curation, and customer-service triage in a browser-based lab. | Retail managers and practitioners in the United Kingdom | p. 11 ✓ “each participant performed a set of tasks drawn from three domains: (a) promotional pricing... (b) assortment curation... and (c) customer-service triage” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control (Standard PDP) | Standard product detail page with static bullets and generic recommendations | Adult online shoppers in the United Kingdom | 209 | p. 10 ✓ “With N = 418 (balanced cells = 209)” | p. 10 ✓ “Control featured a standard PDP with static bullets and generic recommendations.” |
| T1 | T1 |  |  | GenAI (Enhanced PDP) | AI-generated attribute copy, personalised recommendations, and a conversational shopping assistant | Adult online shoppers in the United Kingdom | 209 | p. 10 ✓ “With N = 418 (balanced cells = 209)” | p. 10 ✓ “GenAI featured AI-generated attribute copy, personalised recommendations, and a conversational shopping assistant.” |
| C2 | T2 | yes | no_ai_concurrent | Control (Standard dashboards) | Standard dashboards without GenAI decision aids | Retail managers and practitioners in the United Kingdom | 152 | p. 11 ✓ “yielded a final N = 304 ( = 152 control, 152 GenAI” | p. 11 ✓ “We implemented a between-subjects design with one factor (GenAI decision aid: absent vs. present).” |
| T2 | T2 |  |  | GenAI decision aids | GenAI decision aids for pricing, assortment, and customer-service tasks | Retail managers and practitioners in the United Kingdom | 152 | p. 11 ✓ “yielded a final N = 304 ( = 152 control, 152 GenAI” | p. 3 ✓ “GenAI decision aids support managers in high-variety tasks (pricing, assortment, service triage) by accelerating information processing” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1_sat | Customer satisfaction | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a 3-4 item 7-point scale | p. 10 ✓ “Mediators: Customer satisfaction (3 – 4 items; α = .88)” |
| o1_trust | Customer trust | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on an 8-9 item 7-point scale | p. 10 ✓ “customer trust (benevolence, integrity, competence; 8 – 9 items; α = .90).” |
| o1_margin | Expected gross margin per visitor | £/visitor | up | performance | other | other | worker | Calculated as probability of buying (from self-reported purchase likelihood) multiplied by average order value and margin percentage | p. 10 ✓ “session-level financial performance operationalized as expected gross margin per visitor, E [Margin] = Pr (buy) × AOV × margin%.” |
| o1_brand | Brand awareness | points | up | performance | pass_rate | productivity_quality (from the kind; the model said other) | worker | Aided recall and logo recognition tasks scored against an answer key | p. 10 ✓ “Brand awareness showed equivalence across conditions in Two One-Sided Tests ( ± 0.25 points).” |
| o2_sat | Customer satisfaction with decision outputs | 7-point scale | up | subjective |  | secondary_outcome | worker | Managers' self-reported expected customer satisfaction on a 3-4 item 7-point scale | p. 11 ✓ “Participants reported how satisfied they expected customers to be with the decision outcomes” |
| o2_trust | Customer trust in decision outputs | 7-point scale | up | subjective |  | secondary_outcome | worker | Managers' self-reported expected firm trust inspired by outcomes on an 8-9 item 7-point scale | p. 11 ✓ “how much trust the firm would inspire through those outcomes.” |
| o2_fpi | Financial Performance Index (FPI) | z-score | up | performance | other | other | output | Average of standardized gross margin, revenue lift, and negative cost-to-serve minutes | p. 11 ✓ “Financial Performance Index (FPI) equal to the average of standardized gross margin per task, standardized revenue lift versus baseline policy, and standardized ( - ) cost-to-serve minutes” |
| o2_margin | Gross margin per task | £ | up | performance | other | other | output | Calculated objectively from decision task outputs | p. 11 ✓ “Gross margin per task increased from £ 3.10 (SD = 0.74) in the control condition to £ 3.42 (SD = 0.72) with GenAI assistance” |
| o2_rev | Revenue lift | % | up | performance | other | other | output | Percentage relative to a baseline policy calculated from decision task outputs | p. 11 ✓ “Revenue lift, expressed as a percentage relative to a baseline policy, improved from + 1.2 percent (SD = 2.9) in the control group to + 3.4 percent” |
| o2_cost | Cost-to-serve minutes | minutes | down | performance | duration | productivity_time | worker | Time spent on decision tasks logged automatically | p. 11 ✓ “cost-to-serve minutes a measure of time efficiency fell from 1.11 min (SD = 0.28) to 0.91 min” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1_sat | full sample |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction. | p. 10 ✓ “Satisfaction Control M = 4.25 (SD = 0.92) vs. GenAI M = 4.73 (0.90), d = 0.52” |
| e2 | T1 | T1 vs C | o1_trust | full sample |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust. | p. 10 ✓ “Trust Control M = 4.30 (0.95) vs. GenAI M = 4.68 (0.93), d = 0.40.” |
| e3 | T1 | T1 vs C | o1_margin | full sample |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor. | p. 10 ✓ “The financial DV increased under GenAI: E [Gross margin] Control £ 3.20 (SD = 1.08) vs. GenAI £ 3.58 (1.10), d = 0.35.” |
| e4 | T1 | T1 vs C | o1_sat | High vs Low AI Familiarity |  | interaction |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for High vs Low AI Familiarity. | p. 10 ✓ “a-moderation (AI × Familiarity → Satisfaction) = 0.08” |
| e5 | T1 | T1 vs C | o1_trust | High vs Low AI Familiarity |  | interaction |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for High vs Low AI Familiarity. | p. 10 ✓ “a-moderation (AI × Familiarity → Trust) = 0.06” |
| e6 | T1 | T1 vs C | o1_sat | Low AI Familiarity |  | ai_vs_no_ai |  | Fig. 2 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for Low AI Familiarity. | p. 13 ✓ “As shown in Fig. 2 and Table 1, Panels E to E2, the effect of GenAI on satisfaction and trust increases with GenAI familiarity.” |
| e7 | T1 | T1 vs C | o1_sat | High AI Familiarity |  | ai_vs_no_ai |  | Fig. 2 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for High AI Familiarity. | p. 13 ✓ “Fig. 2. Conditional effects of GenAI on mediators at low ( - 1 SD) vs. high ( + 1 SD) AI familiarity.” |
| e8 | T1 | T1 vs C | o1_trust | Low AI Familiarity |  | ai_vs_no_ai |  | Fig. 2 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for Low AI Familiarity. | p. 13 ✗ “Bar charts showing the conditional effects of GenAI on satisfaction and trust by low and high AI familiarity.” |
| e9 | T1 | T1 vs C | o1_trust | High AI Familiarity |  | ai_vs_no_ai |  | Fig. 2 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for High AI Familiarity. | p. 10 ✓ “Indices of moderated mediation were positive and significant for both moderators: GenAI familiarity on the a-paths” |
| e10 | T1 | T1 vs C | o1_margin | Low AI Familiarity and Low Category Risk |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for Low AI Familiarity and Low Category Risk. | p. 10 ✓ “At low familiarity ( - 1 SD) and low risk ( - 1 SD), the corresponding indirects were 0.041 (95 % CI [0.017, 0.072]) and 0.034 (95 % CI [0.012, 0.062]).” |
| e11 | T1 | T1 vs C | o1_margin | Low AI Familiarity and High Category Risk |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for Low AI Familiarity and High Category Risk. | p. 10 ✓ “Conditional indirect effects increased with both moderators.” |
| e12 | T1 | T1 vs C | o1_margin | High AI Familiarity and Low Category Risk |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for High AI Familiarity and Low Category Risk. | p. 10 ✓ “and via trust was 0.108 (95 % CI [0.060, 0.160]).” |
| e13 | T1 | T1 vs C | o1_margin | High AI Familiarity and High Category Risk |  | ai_vs_no_ai |  | Table 1 | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for High AI Familiarity and High Category Risk. | p. 10 ✓ “For example, at high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.151” |
| e14 | T1 | T1 vs C | o1_brand | full sample |  | ai_vs_no_ai |  |  | In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Brand awareness. | p. 10 ✓ “Brand awareness showed equivalence across conditions in Two One-Sided Tests ( ± 0.25 points).” |
| e15 | T2 | T2 vs C2 | o2_sat | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer satisfaction with decision outputs. | p. 11 ✓ “Customer Satisfaction with GenAI-assisted decision outputs was significantly higher when managers used GenAI decision aids (M = 4.58, SD = 0.87) compared with the control condition (M = 4.22, SD = 0.89)” |
| e16 | T2 | T2 vs C2 | o2_trust | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer trust in decision outputs. | p. 11 ✓ “participants in the GenAI condition expressed greater confidence in the firm's competence and benevolence (M = 4.56, SD = 0.90) relative to control (M = 4.10, SD = 0.92)” |
| e17 | T2 | T2 vs C2 | o2_fpi | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI). | p. 11 ✓ “the FPI an aggregate of standardized gross margin, revenue lift, and ( - ) cost-to-serve minutes was markedly higher under GenAI (M = 0.17, SD = 0.68) than under control (M = - 0.17, SD = 0.71)” |
| e18 | T2 | T2 vs C2 | o2_margin | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Gross margin per task. | p. 11 ✓ “Gross margin per task increased from £ 3.10 (SD = 0.74) in the control condition to £ 3.42 (SD = 0.72) with GenAI assistance” |
| e19 | T2 | T2 vs C2 | o2_rev | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Revenue lift. | p. 11 ✓ “Revenue lift, expressed as a percentage relative to a baseline policy, improved from + 1.2 percent (SD = 2.9) in the control group to + 3.4 percent (SD = 3.1) with GenAI” |
| e20 | T2 | T2 vs C2 | o2_cost | full sample |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Cost-to-serve minutes. | p. 11 ✓ “cost-to-serve minutes a measure of time efficiency fell from 1.11 min (SD = 0.28) to 0.91 min (SD = 0.26)” |
| e21 | T2 | T2 vs C2 | o2_sat | High vs Low AI Familiarity |  | interaction |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer satisfaction with decision outputs, for High vs Low AI Familiarity. | p. 12 ✓ “AI × Familiarity → Satisfaction (a-path moderation) 0.09” |
| e22 | T2 | T2 vs C2 | o2_trust | High vs Low AI Familiarity |  | interaction |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer trust in decision outputs, for High vs Low AI Familiarity. | p. 12 ✓ “AI × Familiarity → Trust (a-path moderation) 0.10” |
| e23 | T2 | T2 vs C2 | o2_fpi | Low AI Familiarity and Low Category Risk |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for Low AI Familiarity and Low Category Risk. | p. 13 ✓ “At low familiarity ( - 1 SD) and low risk ( - 1 SD), the corresponding indirects were 0.055 (95 % CI [0.026, 0.089]) and 0.055 (95 % CI [0.024, 0.092]).” |
| e24 | T2 | T2 vs C2 | o2_fpi | Low AI Familiarity and High Category Risk |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for Low AI Familiarity and High Category Risk. | p. 13 ✓ “Indices of moderated mediation were positive and significant for both moderators: GenAI familiarity on the a-paths” |
| e25 | T2 | T2 vs C2 | o2_fpi | High AI Familiarity and Low Category Risk |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for High AI Familiarity and Low Category Risk. | p. 13 ✓ “Category risk on the b-paths (Satisfaction = 0.037, 95 % CI [0.014, 0.067]; Trust = 0.032, 95 % CI [0.012, 0.060]).” |
| e26 | T2 | T2 vs C2 | o2_fpi | High AI Familiarity and High Category Risk |  | ai_vs_no_ai |  | Table 2 | In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for High AI Familiarity and High Category Risk. | p. 13 ✓ “At high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.189 (95 % CI [0.130, 0.254]) and via trust was 0.179” |

## b. The exhibits as printed

### Table 1 (p. 9) — Study 1 (U.K. Consumers) Generative AI → financial performance via satisfaction & trust.

Cells found on the page: 60/60 (table_cells).

**Panel Table 1. Panel A. Sample characteristics**

**Table 1. Panel A. Sample characteristics**
| Measure | Value |
|---|---|
| Final N (participants) | 418 |
| Female (%) | 49 % |
| Age (M, SD) | 31.0, 7.1 |
| Online purchase ≥ monthly | 75 % |
| Recruitment | U.K. consumer panel (retail shoppers) |
| Randomization balance | No differences in age, gender, involvement, prior AI use (ps > 0.20) |

**Panel Table 1. Panel B. Manipulation and moderator checks**

**Table 1. Panel B. Manipulation and moderator checks**
| Measure | Value |
|---|---|
| Perceived AI presence (GenAI > Control) | Pretest t (78) = 10.4, p < .001 |
| AI familiarity (scale, 3 – 5 items; 7-pt) | M = 3.9, SD = 1.3; α = .84 |
| Category risk/involvement (3 – 5 items; 7-pt) | M = 4.2, SD = 1.1; α = .83 |

**Panel Table 1. Panel C. Reliability and CFA fit**

**Table 1. Panel C. Reliability and CFA fit**
| Measure | Value |
|---|---|
| Satisfaction (3 – 4 items; 7-pt) | α = .88 |
| Trust (8 – 9 items; 7-pt) | α = .90 |
| AI familiarity (moderator) | α = .84 |
| Category risk/involvement (moderator) | α = .83 |
| CFA fit (attitudinal block) | χ 2 (224) = 468.7; CFI = 0.960; TLI = 0.952; RMSEA = 0.045; SRMR = 0.045 |
| Invariance across AI cells | Configural/metric; Δ CFI ≤ 0.004 |

**Panel Table 1. Panel D. Descriptives and between-group differences**

**Table 1. Panel D. Descriptives and between-group differences**
| Measure | Control (M, SD) | GenAI (M, SD) | Effect size (d) |
|---|---|---|---|
| Satisfaction (7-pt) | 4.25 (0.92) | 4.73 (0.90) | 0.52 |
| Trust (7-pt) | 4.30 (0.95) | 4.68 (0.93) | 0.40 |
| Financial performance: E [Gross margin] ( £ /visitor) | £ 3.20 (1.08) | £ 3.58 (1.10) | 0.35 |

**Panel Table 1. Panel E. Moderated parallel mediation (standardized coefficients)**

**Table 1. Panel E. Moderated parallel mediation (standardized coefficients)**
| Path/Statistic | Estimate |
|---|---|
| a-path (AI → Satisfaction) | 0.35 |
| a-path (AI → Trust) | 0.30 |
| AI × Familiarity → Satisfaction (a-path moderation) | 0.08 |
| AI × Familiarity → Trust (a-path moderation) | 0.06 |
| b-path (Satisfaction → Financial performance) | 0.25 |
| b-path (Trust → Financial performance) | 0.22 |
| Satisfaction × Category risk → Financial performance (b-path moderation) | 0.10 |
| Trust × Category risk → Financial performance (b-path moderation) | 0.08 |
| Direct effect c ′ (AI → Financial performance) | 0.05 |
| Total effect c (AI → Financial performance) | 0.28 |

**Panel Table 1. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk**

**Table 1. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk**
| Mediator | AI Familiarity | Category Risk | Indirect (a × b) | 95 % CI |
|---|---|---|---|---|
| Satisfaction | Low (   1 SD) | Low (   1 SD) | 0.041 | [0.017, 0.072] |
| Satisfaction | Low (   1 SD) | High ( + 1 SD) | 0.095 | [0.054, 0.142] |
| Satisfaction | High ( + 1 SD) | Low (   1 SD) | 0.065 | [0.031, 0.099] |
| Satisfaction | High ( + 1 SD) | High ( + 1 SD) | 0.151 | [0.094, 0.214] |
| Trust | Low (   1 SD) | Low (   1 SD) | 0.034 | [0.012, 0.062] |
| Trust | Low (   1 SD) | High ( + 1 SD) | 0.072 | [0.035, 0.116] |
| Trust | High ( + 1 SD) | Low (   1 SD) | 0.050 | [0.021, 0.082] |
| Trust | High ( + 1 SD) | High ( + 1 SD) | 0.108 | [0.060, 0.160] |

**Panel Table 1. Panel E2. Indices of moderated mediation**

**Table 1. Panel E2. Indices of moderated mediation**
| Moderator | Mediator | Index | 95 % CI |
|---|---|---|---|
| AI Familiarity (a-path) | Satisfaction | 0.020 | [0.006, 0.039] |
| AI Familiarity (a-path) | Trust | 0.013 | [0.003, 0.030] |
| Category Risk (b-path) | Satisfaction | 0.035 | [0.012, 0.068] |
| Category Risk (b-path) | Trust | 0.024 | [0.008, 0.049] |

*Notes:* Note. E [Gross margin] = Pr (buy) × AOV × margin%. Mapping of purchase likelihood to Pr (buy), AOV prompts, and margin% anchors detailed in appendix. Note. Models use OLS with HC3 SEs; 5000 bias-corrected bootstraps. Controls include category involvement and prior AI use; engagement entered as a covariate in robustness analyses. Note. Conditional indirect effects computed at ± 1 SD of moderators with 5000 bootstrap resamples. Note. Indices follow Hayes' definition for moderation on the a- or b-path, respectively (PROCESS analogues).

### Table 2 (p. 12) — Study 2 (U.K. Managers) Generative AI → financial performance via satisfaction & trust.

Cells found on the page: 60/60 (table_cells).

**Panel Table 2. Panel A. Sample and task structure**

**Table 2. Panel A. Sample and task structure**
| Measure | Value |
|---|---|
| Final N (participants) | 304 |
| Cells (GenAI presence) | 152 Control/152 GenAI |
| Tasks per participant (median) | 10 |
| Total task-level observations | 3040 |
| Recruitment | U.K. retail managers/practitioners ( + trained postgrads) via professional panel |
| Randomization balance | No differences in age, gender, domain knowledge, prior AI use (ps > 0.20) |

**Panel Table 2. Panel B. Moderator descriptives and manipulation check**

**Table 2. Panel B. Moderator descriptives and manipulation check**
| Measure | Value |
|---|---|
| Perceived AI presence (GenAI > Control) | t (302) = 9.11, p < .001 |
| AI familiarity (7-pt; α = .84) | M = 4.1, SD = 1.2 |
| Category risk/involvement (7-pt; α = .83) | M = 4.3, SD = 1.1 |

**Panel Table 2. Panel C. Reliability and CFA fit**

**Table 2. Panel C. Reliability and CFA fit**
| Measure | Value |
|---|---|
| Satisfaction (3 – 4 items; 7-pt) | α = .88 |
| Trust (8 – 9 items; 7-pt) | α = .90 |
| AI familiarity (moderator) | α = .84 |
| Category risk/involvement (moderator) | α = .83 |
| CFA fit (attitudinal block) | χ 2 (240) = 476.2; CFI = 0.957; TLI = 0.949; RMSEA = 0.046; SRMR = 0.047 |
| Invariance across AI cells | Configural/metric; Δ CFI ≤ 0.004 |

**Panel Table 2. Panel D. Descriptives and between-group differences**

**Table 2. Panel D. Descriptives and between-group differences**
| Measure | Control (M, SD) | GenAI (M, SD) | Effect size (d) |
|---|---|---|---|
| Satisfaction (7-pt) | 4.22 (0.89) | 4.58 (0.87) | 0.41 |
| Trust (7-pt) | 4.10 (0.92) | 4.56 (0.90) | 0.51 |
| Financial Performance Index (FPI; z) | 0.17 (0.71) | 0.17 (0.68) | 0.49 |
| Components (for appendix): Margin £ /task | £ 3.10 (0.74) | £ 3.42 (0.72) | 0.44 |
| Components: Revenue lift (%) | + 1.2 % (2.9) | + 3.4 % (3.1) | 0.73 |
| Components: Cost-to-serve minutes | 1.11 (0.28) | 0.91 (0.26) | 0.73 |

**Panel Table 2. Panel E. Moderated parallel mediation (standardized coefficients)**

**Table 2. Panel E. Moderated parallel mediation (standardized coefficients)**
| Path/Statistic | Estimate |
|---|---|
| a-path (AI → Satisfaction) | 0.34 |
| a-path (AI → Trust) | 0.36 |
| AI × Familiarity → Satisfaction (a-path moderation) | 0.09 |
| AI × Familiarity → Trust (a-path moderation) | 0.10 |
| b-path (Satisfaction → FPI) | 0.33 |
| b-path (Trust → FPI) | 0.30 |
| Satisfaction × Category risk → FPI (b-path moderation) | 0.11 |
| Trust × Category risk → FPI (b-path moderation) | 0.09 |
| Direct effect c ′ (AI → FPI) | 0.03 |
| Total effect c (AI → FPI) | 0.40 |

**Panel Table 2. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk**

**Table 2. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk**
| Mediator | AI Familiarity | Category Risk | Indirect (a × b) | 95 % CI |
|---|---|---|---|---|
| Satisfaction | Low (   1 SD) | Low (   1 SD) | 0.055 | [0.026, 0.089] |
| Satisfaction | Low (   1 SD) | High ( + 1 SD) | 0.110 | [0.066, 0.160] |
| Satisfaction | High ( + 1 SD) | Low (   1 SD) | 0.095 | [0.058, 0.140] |
| Satisfaction | High ( + 1 SD) | High ( + 1 SD) | 0.189 | [0.130, 0.254] |
| Trust | Low (   1 SD) | Low (   1 SD) | 0.055 | [0.024, 0.092] |
| Trust | Low (   1 SD) | High ( + 1 SD) | 0.101 | [0.061, 0.151] |
| Trust | High ( + 1 SD) | Low (   1 SD) | 0.097 | [0.062, 0.139] |
| Trust | High ( + 1 SD) | High ( + 1 SD) | 0.179 | [0.123, 0.239] |

**Panel Table 2. Panel E2. Indices of moderated mediation**

**Table 2. Panel E2. Indices of moderated mediation**
| Moderator | Mediator | Index | 95 % CI |
|---|---|---|---|
| AI Familiarity (a-path) | Satisfaction | 0.029 | [0.010, 0.053] |
| AI Familiarity (a-path) | Trust | 0.030 | [0.011, 0.056] |
| Category Risk (b-path) | Satisfaction | 0.037 | [0.014, 0.067] |
| Category Risk (b-path) | Trust | 0.032 | [0.012, 0.060] |

*Notes:* Note. FPI averages z (margin), z (revenue lift), and z (   cost minutes); α = .80. Component metrics shown for transparency; FPI is the primary DV. Note. Mixed-effects models with random intercepts for participant and task; HC3-robust SEs; 5000 clustered bootstraps by participant. Controls include domain knowledge, years of experience, numeracy; DEQ included as covariate in robustness. Note. Conditional indirect effects computed at ± 1 SD of moderators with 5000 clustered bootstrap resamples. Note. Indices computed per Hayes; positive values indicate stronger indirect effects at higher moderator levels. All coefficients are standardized unless units are specified. Study 1's financial DV is expected gross margin per visitor (E [Margin]); Study 2's DV is the Financial Performance Index (FPI). Bootstrap resamples = 5000 (clustered by participant in Study 2).

### Fig. 1 (p. 5) — Fig. 1. Research conceptual framework.

Visual representation of the research conceptual framework linking GenAI to financial performance via satisfaction and trust.

### Fig. 2 (p. 13) — Fig. 2. Conditional effects of GenAI on mediators at low (   1 SD) vs. high ( + 1 SD) AI familiarity.

Bar charts showing the conditional effects of GenAI on satisfaction and trust by low and high AI familiarity.

### Fig. 3 (p. 14) — Fig. 3. Conditional effects of mediators on financial performance at low (   1 SD) vs. high ( + 1 SD) category risk.

Bar charts showing conditional effects of satisfaction and trust on financial performance depending on category risk.

### Numbers stated in the text

- p. 1 ✓ “According to the British Retail Consortium (2025) , in the twelve months to September 2025, U.K. retail sales reached approximately £ 483bn (current prices, excluding automotive fuel), with wholesale and retail generating an estimated £ 212.9bn in gross value added around 6.7 % of the economy.” — U.K. retail sales and gross value added.
- p. 1 ✓ “Employment in retail stands at about 2.78 million jobs (close to 10 % of the workforce), and online channels account for roughly 28 % of all retail spending ( British Retail Consortium, 2025 ).” — Employment in retail and online channel proportion.
- p. 1 ✓ “Across the economy, government evidence suggests that roughly one in five businesses report using AI, with rapid diffusion expected to continue as tools become easier to deploy and integrate ( Abdelmoety et al., 2022 ; Jiao et al., 2025 ).” — Proportion of businesses reporting AI usage.
- p. 2 ✓ “Study 1 (N = 418 consumers) manipulated GenAI presence on a mobile product detail page, GenAI-generated product copy, personalised recommendations, and a conversational assistant and estimated effects on session-level expected gross margin per visitor.” — Sample size and experimental manipulation for Study 1.
- p. 2 ✓ “Study 2 (N = 304 managers/practitioners) compared standard dashboards with GenAI decision aids across pricing, assortment, and customer-service tasks, modelling a FPI that aggregates gross margin, revenue lift, and (   ) cost-to-serve minutes.” — Sample size and experimental manipulation for Study 2.
- p. 5 ✓ “For example, Brynjolfsson et al. (2025) report that customer-support agents using GenAI tools resolved 14 % more issues per hour and achieved higher customer-satisfaction ratings, directly translating into cost reductions and revenue gains.” — Effect size of GenAI tools on agent productivity from prior literature.
- p. 7 ✓ “We recruited 39 participants (coded P1-P39) comprising retail executives, marketing and operations managers, AI system developers, frontline employees, and digitally active consumers.” — Sample size and composition of the qualitative phase.
- p. 7 ✓ “Semi-structured interviews (45 – 70 min) were conducted via Microsoft Teams, recorded with consent, transcribed verbatim, anonymized, and imported into NVivo 14 for coding.” — Duration of the semi-structured interviews.
- p. 7 ✓ “Data saturation occurred by interview 30, with nine confirmatory interviews ensuring thematic stability ( Gioia et al., 2013 ).” — Interview saturation point and number of confirmatory interviews.
- p. 7 ✓ “Two researchers independently coded the first five transcripts, achieving high inter-coder reliability (Cohen's κ = 0.87).” — Inter-coder reliability for the qualitative coding.
- p. 10 ✓ “Preregistered exclusions (failed attention checks, straight-lining, implausible duration < one-third median, incomplete data) yielded a final N = 418 (49 % female; M_age = 31.0, SD = 7.1; 75 % reported shopping online at least monthly).” — Demographic and behavioral characteristics of the Study 1 sample.
- p. 10 ✓ “The GenAI manipulation was successful in the pretest (t (78) = 10.4, p < .001).” — Pretest manipulation check result for perceived AI presence.
- p. 10 ✓ “Descriptive contrasts (illustrative, balanced n = 209/cell) showed higher satisfaction and trust under GenAI: Satisfaction Control M = 4.25 (SD = 0.92) vs. GenAI M = 4.73 (0.90), d = 0.52; Trust Control M = 4.30 (0.95) vs. GenAI M = 4.68 (0.93), d = 0.40.” — Descriptive statistics for mediators across GenAI and control conditions in Study 1.
- p. 10 ✓ “The financial DV increased under GenAI: E [Gross margin] Control £ 3.20 (SD = 1.08) vs. GenAI £ 3.58 (1.10), d = 0.35.” — Descriptive statistics for the primary financial outcome in Study 1.
- p. 10 ✓ “Path estimates (standardized) were: a (AI → Satisfaction) = 0.35; a (AI → Trust) = 0.30; a-moderation (AI × Familiarity → Satisfaction) = 0.08; a-moderation (AI × Familiarity → Trust) = 0.06; b (Satisfaction → Financial performance) = 0.25; b (Trust → Financial performance) = 0.22; b-moderation (Satisfaction × Risk) = 0.10; b-moderation (Trust × Risk) = 0.08.” — Standardized path estimates of the moderated parallel mediation model for Study 1.
- p. 10 ✓ “The direct effect c ′ (AI → Financial performance) was 0.05, and the total effect c was 0.28.” — Direct and total effects of GenAI on financial performance in Study 1.
- p. 10 ✓ “For example, at high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.151 (95 % CI [0.094, 0.214]) and via trust was 0.108 (95 % CI [0.060, 0.160]).” — Conditional indirect effects of GenAI under high familiarity and high risk in Study 1.
- p. 10 ✓ “At low familiarity (   1 SD) and low risk (   1 SD), the corresponding indirects were 0.041 (95 % CI [0.017, 0.072]) and 0.034 (95 % CI [0.012, 0.062]).” — Conditional indirect effects of GenAI under low familiarity and low risk in Study 1.
- p. 10 ✓ “Indices of moderated mediation were positive and significant for both moderators: GenAI familiarity on the a-paths (Satisfaction = 0.020, 95 % CI [0.006, 0.039]; Trust = 0.013, 95 % CI [0.003, 0.030]) and Category risk on the b-paths (Satisfaction = 0.035, 95 % CI [0.012, 0.068]; Trust = 0.024, 95 % CI [0.008, 0.049]).” — Indices of moderated mediation for familiarity and risk in Study 1.
- p. 10 ✓ “A confirmatory factor analysis (CFA) on the attitudinal block (satisfaction, trust, GenAI familiarity, and category risk) indicated good fit: χ 2 (224) = 468.7, CFI = 0.960, TLI = 0.952, RMSEA = 0.045, SRMR = 0.045.” — Fit indices for the confirmatory factor analysis model in Study 1.
- p. 11 ✓ “Preregistered exclusions (failed attention checks, straight-lining, implausible duration < one-third median, incomplete data) yielded a final N = 304 ( = 152 control, 152 GenAI; 48 % female; M_age = 32.4, SD = 6.9).” — Demographic characteristics and cell distribution for the Study 2 sample.
- p. 11 ✓ “Each participant completed a median of 10 tasks, resulting in 3040 task-level observations.” — Total task-level observations completed in Study 2.
- p. 11 ✓ “Customer Satisfaction with GenAI-assisted decision outputs was significantly higher when managers used GenAI decision aids (M = 4.58, SD = 0.87) compared with the control condition (M = 4.22, SD = 0.89), representing a medium effect size (d = 0.41).” — Descriptive statistics for customer satisfaction between conditions in Study 2.
- p. 11 ✓ “Customer trust perceptions showed a similar pattern: participants in the GenAI condition expressed greater confidence in the firm's competence and benevolence (M = 4.56, SD = 0.90) relative to control (M = 4.10, SD = 0.92), d = 0.51.” — Descriptive statistics for customer trust between conditions in Study 2.
- p. 11 ✓ “At the outcome level, the FPI an aggregate of standardized gross margin, revenue lift, and (   ) cost-to-serve minutes was markedly higher under GenAI (M = 0.17, SD = 0.68) than under control (M =   0.17, SD = 0.71), d = 0.49.” — Descriptive statistics for the Financial Performance Index between conditions in Study 2.
- p. 11 ✓ “Gross margin per task increased from £ 3.10 (SD = 0.74) in the control condition to £ 3.42 (SD = 0.72) with GenAI assistance (d = 0.44), reflecting more profitable pricing and assortment decisions.” — Descriptive statistics for gross margin per task between conditions in Study 2.
- p. 11 ✓ “Revenue lift, expressed as a percentage relative to a baseline policy, improved from + 1.2 percent (SD = 2.9) in the control group to + 3.4 percent (SD = 3.1) with GenAI (d = 0.73).” — Descriptive statistics for revenue lift between conditions in Study 2.
- p. 11 ✓ “Finally, cost-to-serve minutes a measure of time efficiency fell from 1.11 min (SD = 0.28) to 0.91 min (SD = 0.26), d = 0.73, confirming that GenAI significantly reduced decision time and labor input without compromising quality.” — Descriptive statistics for cost-to-serve minutes between conditions in Study 2.
- p. 11 ✓ “A confirmatory factor analysis on attitudinal constructs (satisfaction, trust, GenAI familiarity, and category risk) indicated good fit: χ 2 (240) = 476.2, CFI = 0.957, TLI = 0.949, RMSEA = 0.046, SRMR = 0.047.” — Fit indices for the confirmatory factor analysis model in Study 2.
- p. 11 ✓ “With N = 304 participants each completing a median of 10 tasks (intraclass correlation ρ = 0.15), the effective sample size for task-level mixed models was = 1,277, yielding > 0.90 power to detect standardized main effects of β = 0.15-0.20 on log-time/accuracy and 0.80 power for interactions of β = 0.18-0.22 ( α = .05).” — Statistical power analysis and effective sample size for task-level mixed models in Study 2.
- p. 13 ✗ “Standardized path estimates were: a (AI → Satisfaction) = 0.34; a (AI → Trust) = 0.36; AI × Familiarity moderating the a-paths = 0.09 (Satisfaction) and 0.10 (Trust); b (Satisfaction → FPI) = 0.33; b (Trust → FPI) = 0.30; Risk moderating the b-paths = 0.11 (Satisfaction × Risk) and 0.09 (Trust × Risk).” — Standardized path estimates of the moderated parallel mediation model for Study 2.
- p. 13 ✓ “The direct effect c ′ (AI → FPI) was 0.03, and the total effect c was 0.40.” — Direct and total effects of GenAI on the FPI in Study 2.
- p. 13 ✓ “At high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.189 (95 % CI [0.130, 0.254]) and via trust was 0.179 (95 % CI [0.123, 0.239]).” — Conditional indirect effects of GenAI under high familiarity and high risk in Study 2.
- p. 13 ✓ “At low familiarity (   1 SD) and low risk (   1 SD), the corresponding indirects were 0.055 (95 % CI [0.026, 0.089]) and 0.055 (95 % CI [0.024, 0.092]).” — Conditional indirect effects of GenAI under low familiarity and low risk in Study 2.
- p. 13 ✓ “Indices of moderated mediation were positive and significant for both moderators: GenAI familiarity on the a-paths (Satisfaction = 0.029, 95 % CI [0.010, 0.053]; Trust = 0.030, 95 % CI [0.011, 0.056]) and Category risk on the b-paths (Satisfaction = 0.037, 95 % CI [0.014, 0.067]; Trust = 0.032, 95 % CI [0.012, 0.060]).” — Indices of moderated mediation for familiarity and risk in Study 2.
- p. 13 ✓ “At high GenAI familiarity, one standard deviation above the mean, the indirect effect of GenAI on financial performance via satisfaction is 0.151 with a ninety five percent confidence interval from 0.094 to 0.214, and via trust is 0.108 with a confidence interval from 0.060 to 0.160.” — Written-out description of indirect effects at high GenAI familiarity for Study 1.
- p. 13 ✓ “In contrast, at low familiarity and low category risk, the corresponding indirect effects are 0.041 via satisfaction with a confidence interval from 0.017 to 0.072 and 0.034 via trust with a confidence interval from 0.012 to 0.062.” — Written-out description of indirect effects at low familiarity and low category risk.
- p. 13 ✓ “Specifically, the index of moderated mediation for GenAI familiarity on the satisfaction path is 0.020 with a confidence interval from 0.006 to 0.039, and for trust it is 0.013 with a confidence interval from 0.003 to 0.030.” — Written-out index of moderated mediation for GenAI familiarity.
- p. 13 ✓ “For category risk, the corresponding indices are 0.035 for satisfaction and 0.024 for trust with confidence intervals that exclude zero.” — Written-out index of moderated mediation for category risk.
- p. 13 ✓ “As expected, trust is positively associated with satisfaction with an estimated standardised coefficient of approximately 0.42 and a ninety five percent confidence interval from 0.31 to 0.53.” — Path estimate for sequential mediation model testing trust predicting satisfaction.
- p. 13 ✓ “The interaction term is positive but statistically non-significant with an estimated coefficient of approximately 0.03 and a confidence interval spanning zero from   0.02 to 0.08.” — Interaction term estimate for satisfaction and trust predicting financial performance.
- p. 14 ✓ “AI-generated product copy shows the strongest association with satisfaction with a standardised coefficient of 0.14 and a ninety five percent confidence interval from 0.08 to 0.21, while its association with trust is smaller but still positive at 0.07 with a confidence interval from 0.01 to 0.13.” — Association of AI-generated product copy with satisfaction and trust from unbundling analysis.
- p. 14 ✓ “In contrast, conversational assistance exhibits the strongest association with trust, with an estimated effect of 0.12 and a confidence interval from 0.06 to 0.18, while also contributing positively to satisfaction.” — Association of conversational assistance with trust from unbundling analysis.
- p. 14 ✓ “For example, the predicted increase in satisfaction reaches 0.33 and the predicted increase in trust reaches 0.30 when all three capabilities are present, compared to increases of 0.14 and 0.07, respectively, when only AI-generated product copy is available.” — Predicted cumulative increase in satisfaction and trust when GenAI capabilities are combined.
- p. 14 ✓ “The overall models explain a substantial share of variance in the mediators with R-squared values of 0.22 for satisfaction and 0.19 for trust.” — R-squared values for the overall models explaining satisfaction and trust.
- p. 14 ✓ “In a large-scale field study, Brynjolfsson et al. (2025) report a 15 % average increase in issues resolved per hour for customer-support agents using a GenAI assistant, alongside better customer tone consistent with our finding that GenAI elevates perceived competence and reduces cost-to-serve.” — Effect of GenAI on agent productivity from Brynjolfsson et al. (2025).
- p. 15 ✓ “When decision-makers reported trust ≥ 5, gross margin per promotion improved and rework tickets fell 18 %.” — Reduction in rework tickets when reported trust exceeded a threshold in a retail application.

## c. The estimates mapped to the estimands

### e1 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_est1 | supporting | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) | Raw mean comparison |  | 4.25 | 0.92 |  | 4.73 | 0.9 |  | 0.52 | 0.52 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✓ “Satisfaction (7-pt) \| 4.25 (0.92) \| 4.73 (0.90) \| 0.52” | p. 10 ✓ “Satisfaction Control M = 4.25 (SD = 0.92) vs. GenAI M = 4.73 (0.90), d = 0.52” |
| e1_est2 | main | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Satisfaction) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.35 | 0.35 | regression_coefficient | SDs |  |  |  |  |  |  | p. 9 ✓ “a-path (AI → Satisfaction) \| 0.35” | p. 10 ✓ “Path estimates (standardized) were: a (AI → Satisfaction) = 0.35” |

*Why e1_est2 is the main estimate:* Core path coefficient from the primary structural mediation model.

### e2 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_est1 | supporting | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) | Raw mean comparison |  | 4.3 | 0.95 |  | 4.68 | 0.93 |  | 0.40 | 0.4 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✓ “Trust (7-pt) \| 4.30 (0.95) \| 4.68 (0.93) \| 0.40” | p. 10 ✓ “Trust Control M = 4.30 (0.95) vs. GenAI M = 4.68 (0.93), d = 0.40” |
| e2_est2 | main | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Trust) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.30 | 0.3 | regression_coefficient | SDs |  |  |  |  |  |  | p. 9 ✓ “a-path (AI → Trust) \| 0.30” | p. 10 ✓ “a (AI → Trust) = 0.30” |

*Why e2_est2 is the main estimate:* Core path coefficient from the primary structural mediation model.

### e3 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_est1 | supporting | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial performance: E [Gross margin] ( £ /visitor) | Raw mean comparison |  | 3.2 | 1.08 |  | 3.58 | 1.1 |  | 0.35 | 0.35 | standardized_difference | SDs |  |  |  |  |  |  | p. 9 ✓ “Financial performance: E [Gross margin] ( £ /visitor) \| £ 3.20 (1.08) \| £ 3.58 (1.10) \| 0.35” | p. 10 ✓ “The financial DV increased under GenAI: E [Gross margin] Control £ 3.20 (SD = 1.08) vs. GenAI £ 3.58 (1.10), d = 0.35.” |
| e3_est2 | supporting | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Direct effect c ′ (AI → Financial performance) | Direct effect in moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.05 | 0.05 | regression_coefficient | SDs |  |  |  |  |  |  | p. 9 ✓ “Direct effect c ′ (AI → Financial performance) \| 0.05” | p. 10 ✓ “The direct effect c ′ (AI → Financial performance) was 0.05” |
| e3_est3 | main | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Total effect c (AI → Financial performance) | Total effect in moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.28 | 0.28 | regression_coefficient | SDs |  |  |  |  |  |  | p. 9 ✓ “Total effect c (AI → Financial performance) \| 0.28” | p. 10 ✓ “and the total effect c was 0.28.” |

*Why e3_est3 is the main estimate:* The total effect captures the overall causal impact of AI on financial performance in the primary model.

### e4 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for High vs Low AI Familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_est1 | main | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.08 | 0.08 | interaction | SDs |  |  |  |  |  |  | p. 9 ✓ “AI × Familiarity → Satisfaction (a-path moderation) \| 0.08” | p. 10 ✓ “a-moderation (AI × Familiarity → Satisfaction) = 0.08” |

*Why e4_est1 is the main estimate:* Only estimate of the interaction term.

### e5 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for High vs Low AI Familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e5_est1 | main | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  |  | 0.06 | 0.06 | interaction | SDs |  |  |  |  |  |  | p. 9 ✓ “AI × Familiarity → Trust (a-path moderation) \| 0.06” | p. 10 ✓ “a-moderation (AI × Familiarity → Trust) = 0.06” |

*Why e5_est1 is the main estimate:* Only estimate of the interaction term.

### e6 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for Low AI Familiarity.

*No estimate mapped.*

### e7 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer satisfaction, for High AI Familiarity.

*No estimate mapped.*

### e8 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for Low AI Familiarity.

*No estimate mapped.*

### e9 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Customer trust, for High AI Familiarity.

*No estimate mapped.*

### e10 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for Low AI Familiarity and Low Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_est1 | main | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  |  | 0.041 | 0.041 | regression_coefficient | SDs |  | [0.017, 0.072] |  |  |  |  | p. 9 ✓ “Satisfaction \| Low (   1 SD) \| Low (   1 SD) \| 0.041 \| [0.017, 0.072]” | p. 10 ✓ “At low familiarity (   1 SD) and low risk (   1 SD), the corresponding indirects were 0.041 (95 % CI [0.017, 0.072])” |
| e10_est2 | supporting | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| Low (   1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  |  | 0.034 | 0.034 | regression_coefficient | SDs |  | [0.012, 0.062] |  |  |  |  | p. 9 ✓ “Trust \| Low (   1 SD) \| Low (   1 SD) \| 0.034 \| [0.012, 0.062]” | p. 10 ✓ “and 0.034 (95 % CI [0.012, 0.062]).” |

*Why e10_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e11 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for Low AI Familiarity and High Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_est1 | main | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  |  | 0.095 | 0.095 | regression_coefficient | SDs |  | [0.054, 0.142] |  |  |  |  | p. 9 ✓ “Satisfaction \| Low (   1 SD) \| High ( + 1 SD) \| 0.095 \| [0.054, 0.142]” |  |
| e11_est2 | supporting | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| High ( + 1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  |  | 0.072 | 0.072 | regression_coefficient | SDs |  | [0.035, 0.116] |  |  |  |  | p. 9 ✓ “Trust \| Low (   1 SD) \| High ( + 1 SD) \| 0.072 \| [0.035, 0.116]” |  |

*Why e11_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e12 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for High AI Familiarity and Low Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_est1 | main | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  |  | 0.065 | 0.065 | regression_coefficient | SDs |  | [0.031, 0.099] |  |  |  |  | p. 9 ✓ “Satisfaction \| High ( + 1 SD) \| Low (   1 SD) \| 0.065 \| [0.031, 0.099]” |  |
| e12_est2 | supporting | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| Low (   1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  |  | 0.050 | 0.05 | regression_coefficient | SDs |  | [0.021, 0.082] |  |  |  |  | p. 9 ✓ “Trust \| High ( + 1 SD) \| Low (   1 SD) \| 0.050 \| [0.021, 0.082]” |  |

*Why e12_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e13 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Expected gross margin per visitor, for High AI Familiarity and High Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_est1 | main | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  |  | 0.151 | 0.151 | regression_coefficient | SDs |  | [0.094, 0.214] |  |  |  |  | p. 9 ✓ “Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) \| 0.151 \| [0.094, 0.214]” | p. 10 ✓ “For example, at high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.151 (95 % CI [0.094, 0.214])” |
| e13_est2 | supporting | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| High ( + 1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  |  | 0.108 | 0.108 | regression_coefficient | SDs |  | [0.06, 0.16] |  |  |  |  | p. 9 ✓ “Trust \| High ( + 1 SD) \| High ( + 1 SD) \| 0.108 \| [0.060, 0.160]” | p. 10 ✓ “and via trust was 0.108 (95 % CI [0.060, 0.160]).” |

*Why e13_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e14 — In Study 1: Consumer shopping task, GenAI (Enhanced PDP) versus Control (Standard PDP) on Brand awareness.

*No estimate mapped.*

### e15 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer satisfaction with decision outputs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e15_est1 | supporting | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) | Raw mean comparison | 152 | 4.22 | 0.89 | 152 | 4.58 | 0.87 | 3040 | 0.41 | 0.41 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Satisfaction (7-pt) \| 4.22 (0.89) \| 4.58 (0.87) \| 0.41” | p. 11 ✓ “Customer Satisfaction with GenAI-assisted decision outputs was significantly higher when managers used GenAI decision aids (M = 4.58, SD = 0.87) compared with the control condition (M = 4.22, SD = 0.89), representing a medium effect size (d = 0.41).” |
| e15_est2 | main | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Satisfaction) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.34 | 0.34 | regression_coefficient | SDs |  |  |  |  |  |  | p. 12 ✓ “a-path (AI → Satisfaction) \| 0.34” | p. 13 ✓ “Standardized path estimates were: a (AI → Satisfaction) = 0.34” |

*Why e15_est2 is the main estimate:* Core path coefficient from the primary structural mediation model.

### e16 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer trust in decision outputs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_est1 | supporting | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) | Raw mean comparison | 152 | 4.1 | 0.92 | 152 | 4.56 | 0.9 | 3040 | 0.51 | 0.51 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Trust (7-pt) \| 4.10 (0.92) \| 4.56 (0.90) \| 0.51” | p. 11 ✓ “relative to control (M = 4.10, SD = 0.92), d = 0.51.” |
| e16_est2 | main | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Trust) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.36 | 0.36 | regression_coefficient | SDs |  |  |  |  |  |  | p. 12 ✓ “a-path (AI → Trust) \| 0.36” | p. 13 ✓ “a (AI → Trust) = 0.36” |

*Why e16_est2 is the main estimate:* Core path coefficient from the primary structural mediation model.

### e17 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e17_est1 | supporting | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial Performance Index (FPI; z) | Raw mean comparison | 152 | -0.17 | 0.71 | 152 | 0.17 | 0.68 | 3040 | 0.49 | 0.49 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Financial Performance Index (FPI; z) \|   0.17 (0.71) \| 0.17 (0.68) \| 0.49” | p. 11 ✓ “was markedly higher under GenAI (M = 0.17, SD = 0.68) than under control (M =   0.17, SD = 0.71), d = 0.49.” |
| e17_est2 | supporting | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Direct effect c ′ (AI → FPI) | Direct effect in moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.03 | 0.03 | regression_coefficient | SDs |  |  |  |  |  |  | p. 12 ✓ “Direct effect c ′ (AI → FPI) \| 0.03” | p. 13 ✓ “The direct effect c ′ (AI → FPI) was 0.03” |
| e17_est3 | main | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Total effect c (AI → FPI) | Total effect in moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.40 | 0.4 | regression_coefficient | SDs |  |  |  |  |  |  | p. 12 ✓ “Total effect c (AI → FPI) \| 0.40” | p. 13 ✓ “and the total effect c was 0.40.” |

*Why e17_est3 is the main estimate:* The total effect best captures the overall causal impact of AI on the outcome in the primary model.

### e18 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Gross margin per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_est1 | main | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components (for appendix): Margin £ /task | Raw mean comparison | 152 | 3.1 | 0.74 | 152 | 3.42 | 0.72 | 3040 | 0.44 | 0.44 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Components (for appendix): Margin £ /task \| £ 3.10 (0.74) \| £ 3.42 (0.72) \| 0.44” | p. 11 ✓ “Gross margin per task increased from £ 3.10 (SD = 0.74) in the control condition to £ 3.42 (SD = 0.72) with GenAI assistance (d = 0.44)” |

*Why e18_est1 is the main estimate:* Only estimate of this component outcome.

### e19 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Revenue lift.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_est1 | main | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Revenue lift (%) | Raw mean comparison | 152 | 1.2 | 2.9 | 152 | 3.4 | 3.1 | 3040 | 0.73 | 0.73 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Components: Revenue lift (%) \| + 1.2 % (2.9) \| + 3.4 % (3.1) \| 0.73” | p. 11 ✓ “improved from + 1.2 percent (SD = 2.9) in the control group to + 3.4 percent (SD = 3.1) with GenAI (d = 0.73).” |

*Why e19_est1 is the main estimate:* Only estimate of this component outcome.

### e20 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Cost-to-serve minutes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_est1 | main | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Cost-to-serve minutes | Raw mean comparison | 152 | 1.11 | 0.28 | 152 | 0.91 | 0.26 | 3040 | 0.73 | 0.73 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Components: Cost-to-serve minutes \| 1.11 (0.28) \| 0.91 (0.26) \| 0.73” | p. 11 ✓ “fell from 1.11 min (SD = 0.28) to 0.91 min (SD = 0.26), d = 0.73” |

*Why e20_est1 is the main estimate:* Only estimate of this component outcome.

### e21 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer satisfaction with decision outputs, for High vs Low AI Familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e21_est1 | main | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.09 | 0.09 | interaction | SDs |  |  |  |  |  |  | p. 12 ✓ “AI × Familiarity → Satisfaction (a-path moderation) \| 0.09” | p. 13 ✓ “AI × Familiarity moderating the a-paths = 0.09 (Satisfaction)” |

*Why e21_est1 is the main estimate:* Only estimate of the interaction term.

### e22 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Customer trust in decision outputs, for High vs Low AI Familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_est1 | main | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) | Moderated parallel mediation model (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.10 | 0.1 | interaction | SDs |  |  |  |  |  |  | p. 12 ✓ “AI × Familiarity → Trust (a-path moderation) \| 0.10” | p. 13 ✓ “and 0.10 (Trust)” |

*Why e22_est1 is the main estimate:* Only estimate of the interaction term.

### e23 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for Low AI Familiarity and Low Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e23_est1 | main | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.055 | 0.055 | regression_coefficient | SDs |  | [0.026, 0.089] |  |  |  |  | p. 12 ✓ “Satisfaction \| Low (   1 SD) \| Low (   1 SD) \| 0.055 \| [0.026, 0.089]” | p. 13 ✓ “At low familiarity (   1 SD) and low risk (   1 SD), the corresponding indirects were 0.055 (95 % CI [0.026, 0.089])” |
| e23_est2 | supporting | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| Low (   1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.055 | 0.055 | regression_coefficient | SDs |  | [0.024, 0.092] |  |  |  |  | p. 12 ✓ “Trust \| Low (   1 SD) \| Low (   1 SD) \| 0.055 \| [0.024, 0.092]” | p. 13 ✓ “and 0.055 (95 % CI [0.024, 0.092]).” |

*Why e23_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e24 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for Low AI Familiarity and High Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e24_est1 | main | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.110 | 0.11 | regression_coefficient | SDs |  | [0.066, 0.16] |  |  |  |  | p. 12 ✓ “Satisfaction \| Low (   1 SD) \| High ( + 1 SD) \| 0.110 \| [0.066, 0.160]” |  |
| e24_est2 | supporting | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| High ( + 1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.101 | 0.101 | regression_coefficient | SDs |  | [0.061, 0.151] |  |  |  |  | p. 12 ✓ “Trust \| Low (   1 SD) \| High ( + 1 SD) \| 0.101 \| [0.061, 0.151]” |  |

*Why e24_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e25 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for High AI Familiarity and Low Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e25_est1 | main | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.095 | 0.095 | regression_coefficient | SDs |  | [0.058, 0.14] |  |  |  |  | p. 12 ✓ “Satisfaction \| High ( + 1 SD) \| Low (   1 SD) \| 0.095 \| [0.058, 0.140]” |  |
| e25_est2 | supporting | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| Low (   1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.097 | 0.097 | regression_coefficient | SDs |  | [0.062, 0.139] |  |  |  |  | p. 12 ✓ “Trust \| High ( + 1 SD) \| Low (   1 SD) \| 0.097 \| [0.062, 0.139]” |  |

*Why e25_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### e26 — In Study 2: Managerial decision tasks, GenAI decision aids versus Control (Standard dashboards) on Financial Performance Index (FPI), for High AI Familiarity and High Category Risk.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e26_est1 | main | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) | Conditional indirect effect via Satisfaction (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.189 | 0.189 | regression_coefficient | SDs |  | [0.13, 0.254] |  |  |  |  | p. 12 ✓ “Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) \| 0.189 \| [0.130, 0.254]” | p. 13 ✓ “At high GenAI familiarity ( + 1 SD) and high category risk ( + 1 SD), the indirect via satisfaction was 0.189 (95 % CI [0.130, 0.254])” |
| e26_est2 | supporting | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| High ( + 1 SD) | Conditional indirect effect via Trust (standardized coefficients) |  |  |  |  |  |  | 3040 | 0.179 | 0.179 | regression_coefficient | SDs |  | [0.123, 0.239] |  |  |  |  | p. 12 ✓ “Trust \| High ( + 1 SD) \| High ( + 1 SD) \| 0.179 \| [0.123, 0.239]” | p. 13 ✓ “and via trust was 0.179 (95 % CI [0.123, 0.239]).” |

*Why e26_est1 is the main estimate:* Primary conditional indirect effect via Satisfaction.

### Estimands without a number

- e6: Fig. 2 prints bar charts showing the conditional effects, but no numbers are printed for the bars, and the text describes indirect effects, not the GenAI vs Control contrast.
- e7: Fig. 2 prints bar charts showing the conditional effects, but no numbers are printed for the bars, and the text describes indirect effects, not the GenAI vs Control contrast.
- e8: Fig. 2 prints bar charts showing the conditional effects, but no numbers are printed for the bars, and the text describes indirect effects, not the GenAI vs Control contrast.
- e9: Fig. 2 prints bar charts showing the conditional effects, but no numbers are printed for the bars, and the text describes indirect effects, not the GenAI vs Control contrast.
- e14: The text mentions a TOST equivalence test margin of ±0.25 points for brand awareness but provides no point estimate for the effect itself.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Panel E, row b-path (Satisfaction → Financial performance): Effect of Satisfaction on Financial performance
- Table 1, Panel E, row b-path (Trust → Financial performance): Effect of Trust on Financial performance
- Table 1, Panel E, row Satisfaction × Category risk → Financial performance: Interaction of Satisfaction and Category risk on Financial performance
- Table 1, Panel E, row Trust × Category risk → Financial performance: Interaction of Trust and Category risk on Financial performance
- Table 1, Panel E2, row AI Familiarity (a-path) | Satisfaction: Index of moderated mediation for AI Familiarity on Satisfaction
- Table 1, Panel E2, row AI Familiarity (a-path) | Trust: Index of moderated mediation for AI Familiarity on Trust
- Table 1, Panel E2, row Category Risk (b-path) | Satisfaction: Index of moderated mediation for Category Risk on Satisfaction
- Table 1, Panel E2, row Category Risk (b-path) | Trust: Index of moderated mediation for Category Risk on Trust
- Table 2, Panel E, row b-path (Satisfaction → FPI): Effect of Satisfaction on FPI
- Table 2, Panel E, row b-path (Trust → FPI): Effect of Trust on FPI
- Table 2, Panel E, row Satisfaction × Category risk → FPI: Interaction of Satisfaction and Category risk on FPI
- Table 2, Panel E, row Trust × Category risk → FPI: Interaction of Trust and Category risk on FPI
- Table 2, Panel E2, row AI Familiarity (a-path) | Satisfaction: Index of moderated mediation for AI Familiarity on Satisfaction
- Table 2, Panel E2, row AI Familiarity (a-path) | Trust: Index of moderated mediation for AI Familiarity on Trust
- Table 2, Panel E2, row Category Risk (b-path) | Satisfaction: Index of moderated mediation for Category Risk on Satisfaction
- Table 2, Panel E2, row Category Risk (b-path) | Trust: Index of moderated mediation for Category Risk on Trust
- text, page 14: Effect of AI-generated product copy on satisfaction
- text, page 13: Association between trust and satisfaction

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 418 (p. 9 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 10 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 7 ✓) |
| study_notes | "The paper reports two experimental studies. Study 1 is a consumer-facing scenario on a sample of 418 individuals, while Study 2 is an operational-facing simulation with 304 retail managers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "simulated mobile shopping flow" |
| task_label | "evaluating_classifying" (p. 1 ✗) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants act as consumers evaluating a retail product online and are rated on purchase intentions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Standard PDP)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 10 ✓) |
| sample_population | "Adult online shoppers in the United Kingdom" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 1 ✓) |
| n_arm | 209 (p. 10 ✓) |
| arm_description | "Standard product detail page with static bullets and generic recommendations" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI (Enhanced PDP)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Adult online shoppers in the United Kingdom" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 1 ✓) |
| n_arm | 209 (p. 10 ✓) |
| arm_description | "AI-generated attribute copy, personalised recommendations, and a conversational shopping assistant" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "not_stated" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "managerial decision tasks" |
| task_label | null (p. 1 ✗) |
| soc_major_group | "11" (p. 1 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "A bundle of tasks evaluated together under a combined Financial Performance Index." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Standard dashboards)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "Retail managers and practitioners in the United Kingdom" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 1 ✓) |
| n_arm | 152 (p. 11 ✓) |
| arm_description | "Standard dashboards without GenAI decision aids" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GenAI decision aids" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Retail managers and practitioners in the United Kingdom" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 1 ✓) |
| n_arm | 152 (p. 11 ✓) |
| arm_description | "GenAI decision aids for pricing, assortment, and customer-service tasks" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 58 result row(s) (21 reference-arm rows, 36 marked main). Quotes found: 160/164.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Customer satisfaction | full sample |  | reference |  |  | 4.25 | 0.92 |  |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) |
| T1 | T1 | C | Customer satisfaction | full sample |  | supporting |  |  | 4.73 | 0.9 | 0.52 |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) |
| T1 | T1 | C | Customer satisfaction | full sample |  | main | ✓ |  |  |  | 0.35 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Satisfaction) |
| T1 | C |  | Customer trust | full sample |  | reference |  |  | 4.3 | 0.95 |  |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) |
| T1 | T1 | C | Customer trust | full sample |  | supporting |  |  | 4.68 | 0.93 | 0.40 |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) |
| T1 | T1 | C | Customer trust | full sample |  | main | ✓ |  |  |  | 0.30 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Trust) |
| T1 | C |  | Expected gross margin per visitor | full sample |  | reference |  |  | 3.2 | 1.08 |  |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial performance: E [Gross margin] ( £ /visitor) |
| T1 | T1 | C | Expected gross margin per visitor | full sample |  | supporting |  |  | 3.58 | 1.1 | 0.35 |  |  | Table 1, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial performance: E [Gross margin] ( £ /visitor) |
| T1 | T1 | C | Expected gross margin per visitor | full sample |  | supporting |  |  |  |  | 0.05 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Direct effect c ′ (AI → Financial performance) |
| T1 | T1 | C | Expected gross margin per visitor | full sample |  | main | ✓ |  |  |  | 0.28 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Total effect c (AI → Financial performance) |
| T1 | C |  | Customer satisfaction | High vs Low AI Familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) |
| T1 | T1 | C | Customer satisfaction | High vs Low AI Familiarity |  | main | ✓ |  |  |  | 0.08 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) |
| T1 | C |  | Customer trust | High vs Low AI Familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) |
| T1 | T1 | C | Customer trust | High vs Low AI Familiarity |  | main | ✓ |  |  |  | 0.06 |  |  | Table 1, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) |
| T1 | C |  | Expected gross margin per visitor | Low AI Familiarity and Low Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | Low AI Familiarity and Low Category Risk |  | main | ✓ |  |  |  | 0.041 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | Low AI Familiarity and Low Category Risk |  | supporting |  |  |  |  | 0.034 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| Low (   1 SD) |
| T1 | C |  | Expected gross margin per visitor | Low AI Familiarity and High Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | Low AI Familiarity and High Category Risk |  | main | ✓ |  |  |  | 0.095 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | Low AI Familiarity and High Category Risk |  | supporting |  |  |  |  | 0.072 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| High ( + 1 SD) |
| T1 | C |  | Expected gross margin per visitor | High AI Familiarity and Low Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | High AI Familiarity and Low Category Risk |  | main | ✓ |  |  |  | 0.065 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | High AI Familiarity and Low Category Risk |  | supporting |  |  |  |  | 0.050 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| Low (   1 SD) |
| T1 | C |  | Expected gross margin per visitor | High AI Familiarity and High Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | High AI Familiarity and High Category Risk |  | main | ✓ |  |  |  | 0.151 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) |
| T1 | T1 | C | Expected gross margin per visitor | High AI Familiarity and High Category Risk |  | supporting |  |  |  |  | 0.108 |  |  | Table 1, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| High ( + 1 SD) |
| T2 | C2 |  | Customer satisfaction with decision outputs | full sample |  | reference |  | 152 | 4.22 | 0.89 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) |
| T2 | T2 | C2 | Customer satisfaction with decision outputs | full sample |  | supporting |  | 152 | 4.58 | 0.87 | 0.41 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Satisfaction (7-pt) |
| T2 | T2 | C2 | Customer satisfaction with decision outputs | full sample |  | main | ✓ |  |  |  | 0.34 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Satisfaction) |
| T2 | C2 |  | Customer trust in decision outputs | full sample |  | reference |  | 152 | 4.1 | 0.92 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) |
| T2 | T2 | C2 | Customer trust in decision outputs | full sample |  | supporting |  | 152 | 4.56 | 0.9 | 0.51 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Trust (7-pt) |
| T2 | T2 | C2 | Customer trust in decision outputs | full sample |  | main | ✓ |  |  |  | 0.36 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row a-path (AI → Trust) |
| T2 | C2 |  | Financial Performance Index (FPI) | full sample |  | reference |  | 152 | -0.17 | 0.71 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial Performance Index (FPI; z) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | full sample |  | supporting |  | 152 | 0.17 | 0.68 | 0.49 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Financial Performance Index (FPI; z) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | full sample |  | supporting |  |  |  |  | 0.03 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Direct effect c ′ (AI → FPI) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | full sample |  | main | ✓ |  |  |  | 0.40 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row Total effect c (AI → FPI) |
| T2 | C2 |  | Gross margin per task | full sample |  | reference | ✓ | 152 | 3.1 | 0.74 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components (for appendix): Margin £ /task |
| T2 | T2 | C2 | Gross margin per task | full sample |  | main | ✓ | 152 | 3.42 | 0.72 | 0.44 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components (for appendix): Margin £ /task |
| T2 | C2 |  | Revenue lift | full sample |  | reference | ✓ | 152 | 1.2 | 2.9 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Revenue lift (%) |
| T2 | T2 | C2 | Revenue lift | full sample |  | main | ✓ | 152 | 3.4 | 3.1 | 0.73 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Revenue lift (%) |
| T2 | C2 |  | Cost-to-serve minutes | full sample |  | reference | ✓ | 152 | 1.11 | 0.28 |  |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Cost-to-serve minutes |
| T2 | T2 | C2 | Cost-to-serve minutes | full sample |  | main | ✓ | 152 | 0.91 | 0.26 | 0.73 |  |  | Table 2, panel Panel D. Descriptives and between-group differences, col Effect size (d), row Components: Cost-to-serve minutes |
| T2 | C2 |  | Customer satisfaction with decision outputs | High vs Low AI Familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) |
| T2 | T2 | C2 | Customer satisfaction with decision outputs | High vs Low AI Familiarity |  | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Satisfaction (a-path moderation) |
| T2 | C2 |  | Customer trust in decision outputs | High vs Low AI Familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) |
| T2 | T2 | C2 | Customer trust in decision outputs | High vs Low AI Familiarity |  | main | ✓ |  |  |  | 0.10 |  |  | Table 2, panel Panel E. Moderated parallel mediation (standardized coefficients), col Estimate, row AI × Familiarity → Trust (a-path moderation) |
| T2 | C2 |  | Financial Performance Index (FPI) | Low AI Familiarity and Low Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | Low AI Familiarity and Low Category Risk |  | main | ✓ |  |  |  | 0.055 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| Low (   1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | Low AI Familiarity and Low Category Risk |  | supporting |  |  |  |  | 0.055 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| Low (   1 SD) |
| T2 | C2 |  | Financial Performance Index (FPI) | Low AI Familiarity and High Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | Low AI Familiarity and High Category Risk |  | main | ✓ |  |  |  | 0.110 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| Low (   1 SD) \| High ( + 1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | Low AI Familiarity and High Category Risk |  | supporting |  |  |  |  | 0.101 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| Low (   1 SD) \| High ( + 1 SD) |
| T2 | C2 |  | Financial Performance Index (FPI) | High AI Familiarity and Low Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | High AI Familiarity and Low Category Risk |  | main | ✓ |  |  |  | 0.095 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| Low (   1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | High AI Familiarity and Low Category Risk |  | supporting |  |  |  |  | 0.097 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| Low (   1 SD) |
| T2 | C2 |  | Financial Performance Index (FPI) | High AI Familiarity and High Category Risk |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | High AI Familiarity and High Category Risk |  | main | ✓ |  |  |  | 0.189 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Satisfaction \| High ( + 1 SD) \| High ( + 1 SD) |
| T2 | T2 | C2 | Financial Performance Index (FPI) | High AI Familiarity and High Category Risk |  | supporting |  |  |  |  | 0.179 |  |  | Table 2, panel Panel E1. Conditional indirect effects by AI Familiarity and Category Risk, col Indirect (a × b), row Trust \| High ( + 1 SD) \| High ( + 1 SD) |

### Checks: 20 failing, 88 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "viewing a product detail page (PDP) and answered survey measures"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "viewing a product detail page (PDP) and answered survey measures"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "Control (Standard PDP)"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 1): "a set of retail tasks including promotional pricing, assortment curation, and customer-service triage"
- **fail** `estimates[e11_est1]` source_cell_mismatch: effect 0.095 is not printed in the cited cell “0.041” (Table 1, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e11_est2]` source_cell_mismatch: effect 0.072 is not printed in the cited cell “0.034” (Table 1, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e12_est1]` source_cell_mismatch: effect 0.065 is not printed in the cited cell “0.041” (Table 1, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e12_est2]` source_cell_mismatch: effect 0.05 is not printed in the cited cell “0.034” (Table 1, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e13_est1]` source_cell_mismatch: effect 0.151 is not printed in the cited cell “0.041” (Table 1, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e13_est2]` source_cell_mismatch: effect 0.108 is not printed in the cited cell “0.034” (Table 1, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e24_est1]` source_cell_mismatch: effect 0.11 is not printed in the cited cell “0.055” (Table 2, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e24_est2]` source_cell_mismatch: effect 0.101 is not printed in the cited cell “0.055” (Table 2, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e25_est1]` source_cell_mismatch: effect 0.095 is not printed in the cited cell “0.055” (Table 2, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e25_est2]` source_cell_mismatch: effect 0.097 is not printed in the cited cell “0.055” (Table 2, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e26_est1]` source_cell_mismatch: effect 0.189 is not printed in the cited cell “0.055” (Table 2, row “Satisfaction”, column “Indirect (a × b)”)
- **fail** `estimates[e26_est2]` source_cell_mismatch: effect 0.179 is not printed in the cited cell “0.055” (Table 2, row “Trust”, column “Indirect (a × b)”)
- **fail** `estimates[e10_est1]` duplicate_source_cell: 4 estimates cite the same cell (Table 1, row 0, column 3): e10_est1, e11_est1, e12_est1, e13_est1
- **fail** `estimates[e10_est2]` duplicate_source_cell: 4 estimates cite the same cell (Table 1, row 4, column 3): e10_est2, e11_est2, e12_est2, e13_est2
- **fail** `estimates[e23_est1]` duplicate_source_cell: 4 estimates cite the same cell (Table 2, row 0, column 3): e23_est1, e24_est1, e25_est1, e26_est1
- **fail** `estimates[e23_est2]` duplicate_source_cell: 4 estimates cite the same cell (Table 2, row 4, column 3): e23_est2, e24_est2, e25_est2, e26_est2
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 3040 is on the cited page but not in the quote
- **warn** `estimates[e11_est1]` number_not_in_source_row: ci_low = 0.054 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e11_est1]` number_not_in_source_row: ci_high = 0.142 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e11_est2]` number_not_in_source_row: ci_low = 0.035 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e11_est2]` number_not_in_source_row: ci_high = 0.116 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e12_est1]` number_not_in_source_row: ci_low = 0.031 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e12_est1]` number_not_in_source_row: ci_high = 0.099 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e12_est2]` number_not_in_source_row: ci_low = 0.021 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e12_est2]` number_not_in_source_row: ci_high = 0.082 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e13_est1]` number_not_in_source_row: ci_low = 0.094 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e13_est1]` number_not_in_source_row: ci_high = 0.214 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e13_est2]` number_not_in_source_row: ci_low = 0.06 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e13_est2]` number_not_in_source_row: ci_high = 0.16 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e24_est1]` number_not_in_source_row: ci_low = 0.066 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e24_est1]` number_not_in_source_row: ci_high = 0.16 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e24_est2]` number_not_in_source_row: ci_low = 0.061 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e24_est2]` number_not_in_source_row: ci_high = 0.151 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e25_est1]` number_not_in_source_row: ci_low = 0.058 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e25_est1]` number_not_in_source_row: ci_high = 0.14 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e25_est2]` number_not_in_source_row: ci_low = 0.062 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e25_est2]` number_not_in_source_row: ci_high = 0.139 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e26_est1]` number_not_in_source_row: ci_low = 0.13 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e26_est1]` number_not_in_source_row: ci_high = 0.254 is not in the cited row “Satisfaction” nor its SE row
- **warn** `estimates[e26_est2]` number_not_in_source_row: ci_low = 0.123 is not in the cited row “Trust” nor its SE row
- **warn** `estimates[e26_est2]` number_not_in_source_row: ci_high = 0.239 is not in the cited row “Trust” nor its SE row
- **warn** `exhibits[Table 1].panels[3].header[1]` exhibit_column_unreferenced: column “Control (M, SD)” of Table 1 Table 1. Panel D. Descriptives and between-group differences is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[3].header[2]` exhibit_column_unreferenced: column “GenAI (M, SD)” of Table 1 Table 1. Panel D. Descriptives and between-group differences is never cited although the panel is in use
- **info** `exhibits[Table 1].panels[5].rows[1]` exhibit_row_unreferenced: row “Satisfaction” of Table 1 Table 1. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[5].rows[2]` exhibit_row_unreferenced: row “Satisfaction” of Table 1 Table 1. Panel E1. Conditional indirect effects by AI Familiarity and Category Risk carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 10 of 10
- estimands: 26 in both runs, 0 only here, 0 only in r2
- estimates: 37 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 6/8, arms 30/32
- design cells over 0 runs and the primary: 47 agree, 6 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].task_label`: 'evaluating_classifying' by 2 of 3 readings; also None (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].task_structure`: 3 readings, no majority: open_ended (1), closed (1), None (1)
