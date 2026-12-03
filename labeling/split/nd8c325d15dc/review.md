# Split extraction, a trial — The Effect of Ambient Artificial Intelligence Documentation on Clinician Workload, Efficiency, and Patient Experience in a Multisite Emergency Department Network (nd8c325d15dc)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 109,540 input and 94,963 output tokens, about $1.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | ED clinical documentation and patient experience | Clinicians documented emergency department encounters, and their documentation efficiency, timeliness, and patient experience were measured. | ED attending physicians and advanced practice providers | p. 3 ✓ “All ED clinician-authored notes with valid timestamps during the study period were eligible for inclusion.” |
| T2 | NASA-TLX cognitive burden assessment | Clinicians completed the NASA-TLX survey to assess their perceived cognitive burden before and after implementation of the ambient AI tool. | Active ED clinicians | p. 4 ✓ “Pre- and postimplementation clinician surveys included the 3-item short form of the NASA-TLX, assessing mental demand, temporal demand, and effort.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Usual documentation (control) | conventional manual entry without ambient AI | ED clinicians | 163 | p. 5 ✓ “Control arm = clinicians who authored notes exclusively without ambient AI ( N = 163)” | p. 4 ✓ “Clinicians who did not adopt the AI system documented using the same updated clinical note template with conventional manual entry.” |
| T1 | T1 |  |  | Ambient AI documentation | ambient scribe documentation system generating context-aware notes | ED clinicians | 166 | p. 5 ✓ “Intervention arm = clinicians who used the ambient AI scribe for ≥1 note during the study period ( N = 166)” | p. 3 ✓ “The intervention was an ambient scribe documentation system (Abridge AI Inc.) that generates context-aware notes integrated into Epic” |
| T2 | T1 |  |  | Additional minute of ambient audio recording | each additional minute of recorded ambient audio | ED encounters with ambient recording |  |  | p. 8 ✓ “Each additional minute of recorded ambient audio was associated with higher odds of a top-box rating” |
| C2 | T2 | yes | no_ai_prior | Preimplementation survey (control) | usual clinical workflow before ambient AI rollout | ED clinicians | 25 | p. 5 ✓ “25 (7.6%) responded preimplementation and 15 (4.6%) postimplementation.” | p. 4 ✓ “Clinician workload surveys were administered 2 weeks of preimplementation and 8 weeks of postimplementation.” |
| T3 | T2 |  |  | Postimplementation survey | active use of ambient AI documentation tool | ED clinicians | 15 | p. 5 ✓ “25 (7.6%) responded preimplementation and 15 (4.6%) postimplementation.” | p. 8 ✓ “All 15 postimplementation respondents were active users of the ambient AI documentation tool.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | probability of top-box rating for 'Doctors took the time to listen' | probability | up | subjective |  | secondary_outcome | recipient | proportion of respondents selecting the highest response category (score = 5) on the Press Ganey survey | p. 4 ✓ “We defined “top-box” as the proportion of respondents selecting the highest response category” |
| O2 | probability of top-box rating for 'Likelihood to recommend the ED clinician' | probability | up | subjective |  | secondary_outcome | recipient | proportion of respondents selecting the highest response category (score = 5) on the Press Ganey survey | p. 4 ✓ “The two items analyzed, “Doctors took the time to listen ” and “Likelihood to recommend,” are individual survey questions” |
| O3 | completion within 24 h | percent | up | performance | completion_share | productivity_time | worker | percent of notes completed within 24 hours of disposition | p. 4 ✓ “the odds of meeting on-time completion benchmarks ( ≤24 h for admitted patients, ≤72 h for discharged patients).” |
| O4 | completion within 72 h | percent | up | performance | completion_share | productivity_time | worker | percent of notes completed within 72 hours of disposition | p. 8 ✓ “Among ED discharges, AI use increased the odds of note completion within 72 h by 56%” |
| O5 | disposition-to-note completion time | hours | down | performance | duration | productivity_time | worker | the elapsed hours from patient disposition to note finalization | p. 4 ✓ “disposition-to-completion time, the elapsed hours from patient disposition to note finalization” |
| O6 | active editing time | minutes | down | performance | duration | productivity_time | worker | cumulative seconds the clinician spent with the note open in active editing mode within the EHR | p. 4 ✓ “cumulative seconds the clinician spent with the note open in active editing mode within the EHR” |
| O7 | characters manually typed per note | characters | down | performance | other | productivity_time | worker | captured from EHR metadata, including manually typed characters | p. 4 ✓ “Process and efficiency measures were captured from EHR metadata, including manually typed characters and time spent editing.” |
| O8 | copied-forward content | probability | down | performance | other | productivity_quality | worker | predicted probability of copied-forward characters from prior documentation sources | p. 8 ✓ “The predicted probability of copied-forward content was 9.4% for AI-assisted notes compared with 18.3% for conventional notes” |
| O9 | NASA-TLX total perceived cognitive burden | points | down | subjective |  | secondary_outcome | worker | 3-item short form of the NASA-TLX linearly rescaled to 0 to 100 | p. 8 ✓ “The total perceived cognitive burden score, as measured by the NASA-TLX, decreased by 40.2 points postimplementation” |
| O10 | NASA-TLX effort | points | down | subjective |  | secondary_outcome | worker | NASA-TLX effort subscale linearly rescaled to 0 to 100 | p. 8 ✓ “Substantial reductions were observed across all three subscales: temporal demand decreased by 44.4 points, effort by 39.3 points” |
| O11 | NASA-TLX temporal demand | points | down | subjective |  | secondary_outcome | worker | NASA-TLX temporal demand subscale linearly rescaled to 0 to 100 | p. 8 ✓ “temporal demand decreased by 44.4 points, effort by 39.3 points, and mental demand by 37.1 Fig. 2 The” |
| O12 | NASA-TLX mental demand | points | down | subjective |  | secondary_outcome | worker | NASA-TLX mental demand subscale linearly rescaled to 0 to 100 | p. 4 ✓ “Pre- and postimplementation clinician surveys included the 3-item short form of the NASA-TLX, assessing mental demand, temporal demand, and effort.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Doctors took the time to listen'. | p. 7 ✓ “AI-assisted encounters had a significantly higher adjusted (for confounders in Table 3 ) probability of a top-box rating” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Likelihood to recommend the ED clinician'. | p. 8 ✓ “the adjusted top-box probability was 77.6% (95% CI: 74.0 –81.1) for AI-assisted encounters versus 75.0%” |
| E3 | T1 | T2 vs T1 | O2 | full sample |  | dose |  | Fig. 2 | In ED clinical documentation and patient experience, Additional minute of ambient audio recording versus Ambient AI documentation on probability of top-box rating for 'Likelihood to recommend the ED clinician'. | p. 8 ✓ “Each additional minute of recorded ambient audio was associated with higher odds of a top-box rating for both “Likelihood to Recommend”” |
| E4 | T1 | T2 vs T1 | O1 | full sample |  | dose |  | Fig. 2 | In ED clinical documentation and patient experience, Additional minute of ambient audio recording versus Ambient AI documentation on probability of top-box rating for 'Doctors took the time to listen'. | p. 8 ✓ “Each additional minute of recorded ambient audio was associated with higher odds of a top-box rating for both “Likelihood to Recommend”” |
| E5 | T1 | T1 vs C | O3 | admitted/observation encounters |  | ai_vs_no_ai |  | Fig. 3 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 24 h, for admitted/observation encounters. | p. 8 ✓ “Among ED clinical notes, AI use increased the odds of note completion within 24 h by 20%” |
| E6 | T1 | T1 vs C | O4 | discharged encounters |  | ai_vs_no_ai |  | Fig. 3 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 72 h, for discharged encounters. | p. 8 ✓ “Among ED discharges, AI use increased the odds of note completion within 72 h by 56%” |
| E7 | T1 | T1 vs C | O5 | admitted/observation encounters |  | ai_vs_no_ai |  | Fig. 3 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, for admitted/observation encounters. | p. 8 ✓ “AI use increased the odds of note completion within 24 h by 20% (OR: 1.20; 95% CI: 1.08 –1.34), and notes were completed 3.4 h earlier” |
| E8 | T1 | T1 vs C | O5 | discharged encounters |  | ai_vs_no_ai |  | Fig. 3 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, for discharged encounters. | p. 8 ✓ “Among ED discharges, AI use increased the odds of note completion within 72 h by 56% (OR: 1.56; 95% CI: 1.34 –1.67), and notes were completed 6.0 h earlier” |
| E9 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on characters manually typed per note. | p. 8 ✓ “clinicians manually typed 722 fewer characters per AI-assisted note and spent 22 fewer seconds in active editing per note” |
| E10 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on active editing time. | p. 8 ✓ “Compared with usual documentation, clinicians manually typed 722 fewer characters per AI-assisted note and spent 22 fewer seconds in active editing per note in unadjusted note-level comparisons.” |
| E11 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on copied-forward content. | p. 8 ✓ “The predicted probability of copied-forward content was 9.4% for AI-assisted notes compared with 18.3% for conventional notes” |
| E12 | T1 | T1 vs C | O6 | Mixed-Use clinicians |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on active editing time, for Mixed-Use clinicians. | p. 8 ✓ “In the within-clinician paired analysis among 164 Mixed-Use clinicians, active editing time did not differ significantly between AI-assisted and conventional notes” |
| E13 | T1 | T1 vs C | O4 | Mixed-Use clinicians |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 72 h, for Mixed-Use clinicians. | p. 9 ✓ “Among 116 Mixed-Use clinicians with both AI and non-AI notes, AI-assisted notes had higher odds of completion within 72 h” |
| E14 | T1 | T1 vs C | O1 | Mixed-Use clinicians |  | ai_vs_no_ai |  |  | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Doctors took the time to listen', for Mixed-Use clinicians. | p. 9 ✗ “PG top-box Listening scores were also higher for AI-assisted encounters among the same clinicians” |
| E15 | T1 | T1 vs C | O5 | full sample | preintervention | ai_vs_no_ai |  | Table 2 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, at preintervention. | p. 9 ✓ “In the preintervention pilot phase (April–June 2024), two to three clinicians using the AI system completed notes substantially faster than the 248 control clinicians” |
| E16 | T1 | T1 vs C | O5 | full sample | postintervention | ai_vs_no_ai |  | Table 2 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, at postintervention. | p. 9 ✓ “Following the enterprise rollout beginning March 2025, 166 AI-using clinicians continued to complete notes more quickly than 179 nonusers” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time. | p. 9 ✓ “The DiD estimator was +5.06 h ( p = 0.337), indicating that the pilot cohort’s early advantage attenuated but that the result was not statistically significant.” |
| E19 | T2 | T3 vs C2 | O9 | full sample |  | pre_vs_post |  | Table 4 | In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX total perceived cognitive burden. | p. 8 ✓ “The total perceived cognitive burden score, as measured by the NASA-TLX, decreased by 40.2 points postimplementation” |
| E20 | T2 | T3 vs C2 | O10 | full sample |  | pre_vs_post |  | Table 4 | In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX effort. | p. 8 ✓ “Substantial reductions were observed across all three subscales: temporal demand decreased by 44.4 points, effort by 39.3 points, and mental demand by 37.1 Fig. 2 The” |
| E21 | T2 | T3 vs C2 | O11 | full sample |  | pre_vs_post |  | Table 4 | In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX temporal demand. | p. 8 ✓ “Substantial reductions were observed across all three subscales: temporal demand decreased by 44.4 points, effort by 39.3 points, and mental demand by 37.1 Fig. 2 The” |
| E22 | T2 | T3 vs C2 | O12 | full sample |  | pre_vs_post |  | Table 4 | In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX mental demand. | p. 8 ✓ “Substantial reductions were observed across all three subscales: temporal demand decreased by 44.4 points, effort by 39.3 points, and mental demand by 37.1 Fig. 2 The” |

## b. The exhibits as printed

### Table 1 (p. 3) — Design elements supporting within-clinician comparison: function and contribution to robust comparisons.

Cells found on the page: 3/3 (table_cells).

| Element of the design | Description in this s tudy | Contribution to staggered-adoption structure | Contribution to robust comparison |
|---|---|---|---|
| Staggered rollout phases (pilot → early expansion → enterprise rollout) | Clinicians gained access at different times from May 2024 to March 2025 | Creates sequential “steps ” where clusters transition from unexposed to exposed | Allows comparison of clinicians before and after their own adoption while controlling time trends |
| Preenterprise adopter cohort (31 clinicians) | Used the system before the formal rollout | Represents the earliest adoption step | Provides pre/post data and enables difference-in-differences to quantify early-adopter effects |
| Enterprise rollo ut as principal step | The majority of clinicians gained access in March 2025 | Major transition point in the rollout | Creates contemporaneous controls among later adopters |
| Note-level exposure classification | Each note labeled AI vs. non-AI | Exposure varies within each rollout step | Enables within-clinician comparisons under similar conditions |
| Selective, note-by-note use | Clinicians produce both AI and non-AI notes | N a t u r a lc r o s s o v e rw i t h i ne a c hs t e p . | E a c hc l i n i c i a ns e r v e sa st h e i ro w n control, reducing confounding |
| Clinician-clustered models | Accounts for repeated measures | Aligns with the clustered, staggered-adoption design | Produces valid inference despite correlated outcomes |
| Sensitivity analyses (DiD, IPTW) | Explicitly leverage staggered adoption | Models ’ sequential treatment timing | Tests robustness to early-adopter bias and secular trends |

*Notes:* Abbreviations: AI, artificial intelligence; DiD, difference-in-differences; IPTW, inverse probability of treatment weighting.
Note: The staggered rollout of the ambient AI documentation system across 14 emergency departments allowed clinicians to transition from unexposed to exposed status at different points in time, enabling both within-clinician and between-clinician comparisons.

### Table 2 (p. 4) — Sensitivity analysis: difference-in-di fferences decomposition of mean emergency department note completion time (h).

Cells found on the page: 14/14 (table_cells).

**Panel Panel A. primary DiD analysis (full cohort)**

**Panel A. primary DiD analysis (full cohort)**
|  | Preintervention | Postintervention | Difference (post –pre) | p-Value |
|---|---|---|---|---|
| Control group (no AI note) | 27.67 | 24.86 | −2.81 |  |
| N (clinicians/notes) | 248/248,634 | 179/880,063 |  |  |
| Treatment group (AI note) | 19.06 | 21.31 | +2.25 |  |
| N (clinicians/notes) | 2 –3/205 | 166/26,583 |  |  |
| Difference (treatment − control) | −8.61 | −3.55 | DiD = +5.06 | 0.337 a |

*Notes:* Abbreviations: AI, artificial intelligence; DiD, difference-in-differences; ED, emergency department.
Notes: Values are predicted mean hours from ED disposition to note completion, derived from generalized linear models with clinician-clustered rob ust standard errors, adjusted for confounders present in Table 3 .
Preintervention = April –June 2024 (pilot phase, 2 –3 clinicians); postintervention = March –December 2025 (enterprise rollout, 113 –178 clinicians/month).
The DiD estimator represents the difference between pre-to-post changes in the treatment and control groups: (+2.25) − (−2.81) = +5.06 h. A positive value indicates the treatment group ’s early advantage attenuated relative to controls.
aThe DiD estimator of +5.06 h was not statistically significant ( p = 0.337). The nonsignificant result reflects the small preimplementation treatment cell (2–3 pilot clinicians vs. 248 controls), yielding insufficient statistical power to detect a differential trend. The preintervention treatment mean ( 19.06 h) is based on approximately 205 notes from the pilot cohort, whereas the control mean (27.67 h) derives from 248,634 notes, creating a >1000-fold sample-size imbalance.

### Table 3 (p. 5) — Baseline characteristics of clinicians and emergency department encounters by study group.

Cells found on the page: 60/60 (table_cells).

**Panel Part A: clinician characteristics**

**Part A: clinician characteristics**
| Characteristics | Category | Control, N =1 6 3 | Ambient AI, N =1 6 6 | SMD |
|---|---|---|---|---|
| Clinician years since medical school graduation |  |  |  |  |
|  | Mean (SD) | 15.9 (9.1) | 17.1 (8.8) | 0.13 |
|  | 3–5 y | 6 (3.7%) | 0 (0.0%) | 0.28 |
|  | 5–10 y | 30 (18.4%) | 24 (14.5%) | 0.11 |
|  | 10–20 y | 43 (26.4%) | 57 (34.3%) | 0.17 |
|  | >20 y | 32 (19.6%) | 36 (21.7%) | 0.05 |
|  | Unknown | 52 (31.9%) | 49 (29.5%) | 0.05 |
| Clinician note volume during study period (quartile) |  |  |  |  |
|  | Bottom quartile | 0 (0.0%) | 2 (1.2%) | 0.16 |
|  | Second quartile | 7 (4.3%) | 10 (6.0%) | 0.08 |
|  | Third quartile | 64 (39.3%) | 61 (36.7%) | 0.05 |
|  | Top quartile | 92 (56.4%) | 93 (56.0%) | 0.01 |
| Clinician gender |  |  |  |  |
|  | Female | 84 (51.5%) | 97 (58.4%) | 0.14 |
|  | Male | 63 (38.7%) | 66 (39.8%) | 0.02 |
|  | Unknown | 16 (9.8%) | 3 (1.8%) | 0.35 |
| Clinician professional degree |  |  |  |  |
|  | MD | 102 (62.6%) | 104 (62.7%) | 0.00 |
|  | DO | 8 (4.9%) | 12 (7.2%) | 0.10 |
|  | PA | 28 (17.2%) | 28 (16.9%) | 0.01 |
|  | NP | 3 (1.8%) | 9 (5.4%) | 0.19 |
|  | FNP | 5 (3.1%) | 7 (4.2%) | 0.06 |
|  | DNP, FNP | 0 (0.0%) | 1 (0.6%) | 0.11 |
|  | MD, PhD | 1 (0.6%) | 2 (1.2%) | 0.06 |
|  | Unknown | 16 (9.8%) | 3 (1.8%) | 0.35 |

**Panel Part B: Emergency department encounter characteristics**

**Part B: Emergency department encounter characteristics**
| Characteristics | Usual documentation, n = 216,370 | Ambient AI, n = 42,610 | p-Value |
|---|---|---|---|
| Patient demographics |  |  |  |
| Age, mean ± SD, y | 40.7 ± 26.3 | 42.5 ± 25.5 | <0.001 |
| Age, median [IQR], y | 39.0 [19 –62] | 41.0 [22 –63] | <0.001 |
| Pediatric (<18 y), n (%) | 51,779 (23.9) | 8246 (19.4) | <0.001 |
| Adult (18 –64 y), n (%) | 115,783 (53.5) | 24,310 (57.1) | <0.001 |
| Older adult ( ≥65 y), n (%) | 48,808 (22.6) | 10,054 (23.6) | 0.001 |
| Acuity level (emergency severity index) |  |  |  |
| ESI 1: immediate, n (%) | 4096 (1.9) | 405 (1.0) | <0.001 |
| ESI 2: emergent, n (%) | 40,568 (18.7) | 7705 (18.1) | 0.02 |
| ESI 3: urgent, n (%) | 111,274 (51.4) | 23,384 (54.9) | <0.001 |
| ESI 4: less urgent, n (%) | 58,096 (26.9) | 10,762 (25.3) | <0.001 |
| ESI 5: nonurgent, n (%) | 1957 (0.9) | 319 (0.7) | 0.02 |
| Not triaged/unspecified, n (%) | 379 (0.2) | 35 (0.1) | 0.02 |
| Arrival method |  |  |  |
| Walk-in/private vehicle, n (%) | 174,795 (80.8) | 35,393 (83.1) | <0.001 |
| EMS/ambulance, n (%) | 38,590 (17.8) | 6659 (15.6) | <0.001 |
| Other/unknown, n (%) | 2985 (1.4) | 558 (1.3) | 0.29 |
| ED disposition |  |  |  |
| Discharge, n (%) | 166,502 (77.0) | 33,149 (77.8) | 0.003 |
| Admit, n (%) | 26,780 (12.4) | 4709 (11.1) | <0.001 |
| Observation, n (%) | 16,241 (7.5) | 3469 (8.1) | 0.001 |
| Transfer, n (%) | 4685 (2.2) | 927 (2.2) | 0.97 |
| Against medical advice, n (%) | 1243 (0.6) | 280 (0.7) | 0.12 |
| Left without being seen, n (%) | 587 (0.3) | 46 (0.1) | <0.001 |
| Expired, n (%) | 229 (0.1) | 20 (0.0) | 0.10 |
| Admit level of care (% of admitted/observation encounters) |  |  |  |
| Level 1: ICU/critical care, n (%) | 858 (2.1) | 92 (1.2) | 0.001 |
| Level 2: intermediate care, n (%) | 1167 (2.9) | 157 (2.1) | 0.003 |
| Level 3: progressive care, n (%) | 6558 (16.1) | 1140 (15.0) | 0.04 |
| Level 4: acute, n (%) | 26,587 (65.1) | 4909 (64.5) | 0.37 |
| Level 5: general, n (%) | 5628 (13.8) | 1306 (17.2) | <0.001 |
| Hospice, n (%) | 25 (0.1) | 7 (0.1) | 0.73 |
| Facility level of service |  |  |  |
| Level 1: critical, n (%) | 519 (0.2) | 84 (0.2) | 0.82 |
| Level 2: high, n (%) | 6795 (3.1) | 1128 (2.6) | 0.001 |
| Level 3: moderate, n (%) | 61,189 (28.3) | 11,248 (26.4) | <0.001 |
| Level 4: low, n (%) | 79,520 (36.8) | 17,013 (39.9) | <0.001 |
| Level 5: minor, n (%) | 45,051 (20.8) | 9058 (21.3) | 0.10 |
| Unspecified, n (%) | 23,296 (10.8) | 4079 (9.6) | <0.001 |

*Notes:* Abbreviations: AI, artificial intelligence; SD, standard deviation; SMD, standardized mean difference.
Note: Control arm = clinicians who authored notes exclusively without ambient AI ( N = 163); Intervention arm = clinicians who used the ambient AI scribe for ≥1 note during the study period ( N = 166); together comprising all 329 active clinicians. Years since graduation reported as mean (SD); band percentages exclude Unknown from the denominator. Note-volume quartile thresholds based on the distribution across all 329 clinicians. Unknown gender and degree values are shown explicitly. SMD = absolute standardized mean difference, computed from the reported group proportions (categorical) or means and SDs (continuous); SMD < 0.20 indicates adequate balance.
“Unknown” cells arise from incomplete HR-derived credential and graduation-year fields in the clinician master, missing at the clinician level independent of AI use; the asymmetry (9.8% control vs. 1.8% AI) reflects more complete records among the more recently credentialed adopter group.
Abbreviations: AI, artificial intelligence; ED, emergency department; EM S, emergency medical services; ESI, Emergency Severity Index; ICU, inte nsive care unit; IQR, interquartile range: SD, standard deviation.
Note: Unless otherwise indicated, data are presented as n (%). p-Values are approximate; categorical variables compared by chi-square test, continuous variables by Mann –Whitney U test. The unit of analysis is the ED encounter (unique visit). A total of 258,980 encounters are included, of which 42,610 (16.4%) had ≥1 ambient AI note and 216,370 (83.6%) had no ambient AI note during the visit. The manuscript reports 315,242 total notes (26,583 AI notes, 8.6%), which is the note-level count; encounter counts differ because a single encounter may generate multiple notes, and AI-adopting clinicians tend to do cument more frequently. Admit level of care percentages are among admitted and observation encounters only.

### Table 4 (p. 9) — Clinician-perceived cognitive burden before an d after implementation of ambient artificial intelligence documentation, measured by the NASA Task Load Index.

Cells found on the page: 24/24 (table_cells).

| Cognitive burden measure | Before ( n = 25), mean ± SD | After ( n = 15), mean ± SD | Mean difference | 95% CI | t | p -Value |
|---|---|---|---|---|---|---|
| NASA-TLX total | 72.13 ± 13.52 | 31.89 ± 16.88 | 40.24 | 30.43 –50.06 | 8.30 | <0.001 |
| Effort | 71.60 ± 17.60 | 32.33 ± 16.99 | 39.27 | 27.78 –50.76 | 6.92 | <0.001 |
| Temporal demand | 77.40 ± 13.32 | 33.00 ± 24.91 | 44.40 | 32.20 –56.60 | 7.37 | <0.001 |
| Mental demand | 67.40 ± 20.11 | 30.33 ± 15.17 | 37.07 | 24.87 –49.26 | 6.15 | <0.001 |

*Notes:* Abbreviations: CI, confidence interval; NASA-TLX, National Aeronautics and Space Administration Task Load Index; SD, standard deviation.
Note: Scores range from 0 to 100; higher scores indicate greater perceived cognitive burden. Mean difference = before − after. Comparisons by independent- samples t test.

### Fig. 1 (p. 2) — Study design overview: staggered implementation of ambient AI documentation across 14 Inova Health System emergency departments (May 2024 –June 2025). AI, artificial intelligence.

Study design overview showing the implementation timeline across 14 emergency departments.

### Fig. 2 (p. 8) — The relationship between top-box scores on “Likelihood to Recommend ” and “Doctors took the time to listen ” and the duration of the ambient audio recording.

Graphs depicting the relationship between top-box scores and audio duration.

### Fig. 3 (p. 9) — The relationship between use of an AI-generated note and the percent of notes completed within 24 h (admitted/observation) and 72 h (discharge), and the time required for clinicians to complete documentation for patients who were admitted/observed or discharged. AI, artificial intelligence .

Charts showing documentation completion time and percentage by AI note usage.

### Numbers stated in the text

- p. 2 ✓ “We performed a retrospective, within-clinician observational cohort study of a staggered implementation of an ambient documentation system across 14 EDs in a single integrated health system from May 2024 to June 2025.” — Study design and setting
- p. 3 ✓ “A subset of 31 clinicians had early access to the AI scribe system prior to the enterprise rollout (pilot and early-expansion phases).” — Preenterprise adopter cohort size
- p. 5 ✓ “ED clinicians ( N = 329); 25 (7.6%) responded preimplementation and 15 (4.6%) postimplementation” — Clinician survey response rates
- p. 7 ✓ “During the study period, 166 of 329 active clinicians (50.5%) used the ambient AI scribe, generating 26,583 AI-generated notes, representing 8.6% of all 315,242 notes authored ( Fig. 1 ).” — Adoption rate and note volume of ambient AI
- p. 7 ✓ “The remaining 216,370 encounters (83.6%) were documented exclusively with usual (non-AI scribe) notes.” — Encounters without AI documentation
- p. 7 ✓ “Among mixed-use clinicians, the median AI adoption rate was 16.2% (interquartile range [IQR]: 4.2 –31.3%), with a median of 286 AI-assisted notes per clinician (IQR: 55 –663) out of a median total of 2671 notes (IQR: 1659 –3387).” — AI adoption rate among mixed-use clinicians
- p. 7 ✓ “Among 17,780 encounters with an ambient recording session, the mean audio duration was 5.9 min (SD: 3.9; median 5.1; IQR: 3.3–7.5; Supplementary Table S1 (available in online version only).” — Duration characteristics of ambient recording sessions
- p. 7 ✓ “Of these, 13,400 resulted in an AI-generated note and 4379 were recordings without a generated n ote.” — Output proportion of ambient recording sessions
- p. 7 ✓ “For “Doctors took the time to listen ” (n = 8872 surveys; 123 clinician clusters), AI-assisted encounters had a significantly higher adjusted (for confounders in Table 3 ) probability of a top-box rating (82.0%; 95% CI: 78.7 –85.2) than conventional encounters (76.6%; 95% CI, 75.0 –78.2), an absolute difference of +5.4 percentage points (95% CI: +2.1 to +8.6; OR: 1.39; 95% CI: 1.12 –1.72; p = 0.003).” — Effect of AI on patient-reported listening scores
- p. 8 ✓ “For “Likelihood to Recommend the ED Clinician ” (n =8 9 2 3s u r - veys; 123 clinician clusters), the adjusted top-box probability was 77.6% (95% CI: 74.0 –81.1) for AI-assisted encounters versus 75.0% (95% CI: 73.5 –76.5) for conventional encounters (absolute differ- ence +2.6 percentage points; 95% CI: −1.1 to +6.3; OR: 1.15; 95% CI: 0.93–1.42; p = 0.185).” — Effect of AI on likelihood to recommend
- p. 8 ✓ “Each additional minute of recorded ambient audio was associ- ated with higher odds of a top-box rating for both “Likelihood to Recommend” (OR: 1.03; 95% CI: 1.00 –1.08) and “Doctors lis- tened” (OR: 1.05; 95% CI: 1.01 –1.10; Fig. 2 ).” — Audio duration effect on patient experience scores
- p. 8 ✓ “Among ED clinical notes, AI use increased the odds of note com- pletion within 24 h by 20% (OR: 1.20; 95% CI: 1.08 –1.34), and notes were completed 3.4 h earlier ( Fig. 3 ).” — AI effect on 24-hour note completion
- p. 8 ✓ “Among ED dis- charges, AI use increased the odds of note completion within 72 h by 56% (OR: 1.56; 95% CI: 1.34 –1.67), and notes were com- pleted 6.0 h earlier ( Fig. 3 ).” — AI effect on 72-hour note completion
- p. 8 ✓ “Compared with usual documentation, clinicians manually typed 722 fewer characters per AI-assisted note and spent 22 fewer seconds in active editing per note in unadjusted note- level comparisons.” — Unadjusted efficiency outcomes of AI notes
- p. 8 ✓ “The predicted probability of copied-forward content was 9.4% for AI-assisted notes compared with 18.3% for conventional notes (absolute difference: −8.9 percentage points; 95% CI: −11.6 to −6.2; OR: 0.46; 95% CI: 0.36 –0.60; p < 0.001; Supplementary Table S3 , available in online version only).” — Effect of AI on copied-forward content
- p. 8 ✓ “The total perceived cognitive burden score, as measured by the NASA-TLX, decreased by 40.2 points postimplementation (pre: 72.1 ± 13.5; post: 31.9 ± 16.9; 95% CI for difference, 30.4–50.1; t = 8.30, p < 0.001).” — Cognitive burden reduction
- p. 9 ✓ “In the preintervention pilot phase (April –June 2024), two to three clinicians using the AI system completed notes substantially faster than the 248 control clinicians (19.06 vs. 27.67 h, delta = −8.61 h).” — Preintervention note completion time difference
- p. 9 ✓ “Following the enterprise rollout beginning March 2025, 166 AI-using clinicians continued to complete notes more quickly than 179 nonusers (21.31 vs. 24.86 h, delta = −3.55 h).” — Postintervention note completion time difference
- p. 9 ✓ “Among 116 Mixed-Use clinicians with both AI and non- AI notes, AI-assisted notes had higher odds of completion within 72 h (OR: 1.60; 95% CI: 1.21 –2.11; p = 0.001; predicted probabil- ity 94.0% vs. 90.7%; absolute difference +3.3 percentage points; Supplementary Table S4 , available in online version only).” — Within-clinician note completion rate for mixed-use clinicians
- p. 10 ✓ “encounters among the same clinicians (82.0% vs. 76.6%; +5.3 percentage points; 95% CI: +2.1 to +8.6; p = 0.001; Supplementary Table S5 (available in online version only” — Within-clinician listening scores
- p. 10 ✓ “Among postimplementation encounters, AI-assisted notes were still completed 3.55 h earlier than conventional notes documented within the identical template (21.31 vs. 24.86 h; Table 2, postintervention column).” — Postimplementation note completion time difference controlling for template
- p. 10 ✓ “Among 414 clinicians measured approximately 1-year postdeployment, 202 (48.8%) remained Active Ambient Users and only 20 (4.8%) were classified as dropouts, yielding a 90-day retention rate of approximately 91% among ever-users ( Supplementary Fig. S1 , available in online version only).” — Long-term retention rate of AI users
- p. 11 ✓ “Adopters used the tool in a minority of their notes even after sus- tained access (median adoption rate: 16.2%), and case complex- ity did not account for this selectivity.” — Adoption frequency despite sustained access

## c. The estimates mapped to the estimands

### E1 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Doctors took the time to listen'.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | Adjusted generalized linear model |  | 76.6 |  |  | 82.0 |  | 8872 | +5.4 | 5.4 | mean_difference | percentage points |  | [2.1, 8.6] | 0.003 | p = 0.003 |  | clinician | p. 7 ✓ “For “Doctors took the time to listen ” (n = 8872 surveys; 123 clinician clusters), AI-assisted encounters had a significantly higher adjusted (for confounders in Table 3 ) probability of a top-box rating (82.0%; 95% CI: 78.7 –85.2) than conventional encounters (76.6%; 95% CI, 75.0 –78.2), an absolute difference of +5.4 percentage points (95% CI: +2.1 to +8.6; OR: 1.39; 95% CI: 1.12 –1.72; p = 0.003).” |  |
| E1_est2 | supporting | text | Adjusted generalized linear model |  | 76.6 |  |  | 82.0 |  | 8872 | 1.39 | 1.39 | ratio | ratio |  | [1.12, 1.72] | 0.003 | p = 0.003 |  | clinician | p. 7 ✓ “For “Doctors took the time to listen ” (n = 8872 surveys; 123 clinician clusters), AI-assisted encounters had a significantly higher adjusted (for confounders in Table 3 ) probability of a top-box rating (82.0%; 95% CI: 78.7 –85.2) than conventional encounters (76.6%; 95% CI, 75.0 –78.2), an absolute difference of +5.4 percentage points (95% CI: +2.1 to +8.6; OR: 1.39; 95% CI: 1.12 –1.72; p = 0.003).” |  |

*Why E1_est1 is the main estimate:* Primary metric for patient-reported listening reported in text.

### E2 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Likelihood to recommend the ED clinician'.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | text | Adjusted generalized linear model |  | 75.0 |  |  | 77.6 |  | 8923 | +2.6 | 2.6 | mean_difference | percentage points |  | [-1.1, 6.3] | 0.185 | p = 0.185 |  | clinician | p. 8 ✓ “For “Likelihood to Recommend the ED Clinician ” (n =8 9 2 3s u r - veys; 123 clinician clusters), the adjusted top-box probability was 77.6% (95% CI: 74.0 –81.1) for AI-assisted encounters versus 75.0% (95% CI: 73.5 –76.5) for conventional encounters (absolute differ- ence +2.6 percentage points; 95% CI: −1.1 to +6.3; OR: 1.15; 95% CI: 0.93–1.42; p = 0.185).” |  |
| E2_est2 | supporting | text | Adjusted generalized linear model |  | 75.0 |  |  | 77.6 |  | 8923 | 1.15 | 1.15 | ratio | ratio |  | [0.93, 1.42] | 0.185 | p = 0.185 |  | clinician | p. 8 ✓ “For “Likelihood to Recommend the ED Clinician ” (n =8 9 2 3s u r - veys; 123 clinician clusters), the adjusted top-box probability was 77.6% (95% CI: 74.0 –81.1) for AI-assisted encounters versus 75.0% (95% CI: 73.5 –76.5) for conventional encounters (absolute differ- ence +2.6 percentage points; 95% CI: −1.1 to +6.3; OR: 1.15; 95% CI: 0.93–1.42; p = 0.185).” |  |

*Why E2_est1 is the main estimate:* Primary metric for likelihood to recommend reported in text.

### E3 — In ED clinical documentation and patient experience, Additional minute of ambient audio recording versus Ambient AI documentation on probability of top-box rating for 'Likelihood to recommend the ED clinician'.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | text | Generalized linear model per minute of audio |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [1.0, 1.08] |  |  |  | clinician | p. 8 ✓ “Each additional minute of recorded ambient audio was associ- ated with higher odds of a top-box rating for both “Likelihood to Recommend” (OR: 1.03; 95% CI: 1.00 –1.08) and “Doctors lis- tened” (OR: 1.05; 95% CI: 1.01 –1.10; Fig. 2 ).” |  |

*Why E3_est1 is the main estimate:* Primary evaluation of the audio duration dose-response.

### E4 — In ED clinical documentation and patient experience, Additional minute of ambient audio recording versus Ambient AI documentation on probability of top-box rating for 'Doctors took the time to listen'.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | text | Generalized linear model per minute of audio |  |  |  |  |  |  |  | 1.05 | 1.05 | ratio | ratio |  | [1.01, 1.1] |  |  |  | clinician | p. 8 ✓ “Each additional minute of recorded ambient audio was associ- ated with higher odds of a top-box rating for both “Likelihood to Recommend” (OR: 1.03; 95% CI: 1.00 –1.08) and “Doctors lis- tened” (OR: 1.05; 95% CI: 1.01 –1.10; Fig. 2 ).” |  |

*Why E4_est1 is the main estimate:* Primary evaluation of the audio duration dose-response.

### E5 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 24 h, for admitted/observation encounters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | text | Logistic regression |  |  |  |  |  |  |  | 1.20 | 1.2 | ratio | ratio |  | [1.08, 1.34] |  |  |  | clinician | p. 8 ✓ “Among ED clinical notes, AI use increased the odds of note com- pletion within 24 h by 20% (OR: 1.20; 95% CI: 1.08 –1.34), and notes were completed 3.4 h earlier ( Fig. 3 ).” |  |

*Why E5_est1 is the main estimate:* Primary text result for completion within 24 h.

### E6 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 72 h, for discharged encounters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | text | Logistic regression |  |  |  |  |  |  |  | 1.56 | 1.56 | ratio | ratio |  | [1.34, 1.67] |  |  |  | clinician | p. 8 ✓ “Among ED dis- charges, AI use increased the odds of note completion within 72 h by 56% (OR: 1.56; 95% CI: 1.34 –1.67), and notes were com- pleted 6.0 h earlier ( Fig. 3 ).” |  |

*Why E6_est1 is the main estimate:* Primary text result for completion within 72 h.

### E7 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, for admitted/observation encounters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | text | Difference in hours |  |  |  |  |  |  |  | 3.4 | 3.4 | mean_difference | hours |  |  |  |  |  |  | p. 8 ✓ “Among ED clinical notes, AI use increased the odds of note com- pletion within 24 h by 20% (OR: 1.20; 95% CI: 1.08 –1.34), and notes were completed 3.4 h earlier ( Fig. 3 ).” |  |

*Why E7_est1 is the main estimate:* Primary text result for absolute difference in note completion time for admitted/observation.

### E8 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, for discharged encounters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | text | Difference in hours |  |  |  |  |  |  |  | 6.0 | 6.0 | mean_difference | hours |  |  |  |  |  |  | p. 8 ✓ “Among ED dis- charges, AI use increased the odds of note completion within 72 h by 56% (OR: 1.56; 95% CI: 1.34 –1.67), and notes were com- pleted 6.0 h earlier ( Fig. 3 ).” |  |

*Why E8_est1 is the main estimate:* Primary text result for absolute difference in note completion time for discharged.

### E9 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on characters manually typed per note.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | text | Unadjusted note-level comparison |  |  |  |  |  |  |  | 722 | -722 | mean_difference | characters |  |  |  |  |  |  | p. 8 ✓ “Compared with usual documentation, clinicians manually typed 722 fewer characters per AI-assisted note and spent 22 fewer seconds in active editing per note in unadjusted note- level comparisons.” |  |

*Why E9_est1 is the main estimate:* Only estimate for characters manually typed.

### E10 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on active editing time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | text | Unadjusted note-level comparison |  |  |  |  |  |  |  | 22 | -22 | mean_difference | seconds |  |  |  |  |  |  | p. 8 ✓ “Compared with usual documentation, clinicians manually typed 722 fewer characters per AI-assisted note and spent 22 fewer seconds in active editing per note in unadjusted note- level comparisons.” |  |

*Why E10_est1 is the main estimate:* Only estimate for active editing time in the full sample.

### E11 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on copied-forward content.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | text | Adjusted model percentage points |  | 18.3 |  |  | 9.4 |  |  | −8.9 | -8.9 | mean_difference | percentage points |  | [-11.6, -6.2] | 0.001 | p < 0.001 |  | clinician | p. 8 ✓ “The predicted probability of copied-forward content was 9.4% for AI-assisted notes compared with 18.3% for conventional notes (absolute difference: −8.9 percentage points; 95% CI: −11.6 to −6.2; OR: 0.46; 95% CI: 0.36 –0.60; p < 0.001; Supplementary Table S3 , available in online version only).” |  |
| E11_est2 | supporting | text | Adjusted model odds ratio |  | 18.3 |  |  | 9.4 |  |  | 0.46 | 0.46 | ratio | ratio |  | [0.36, 0.6] | 0.001 | p < 0.001 |  | clinician | p. 8 ✓ “The predicted probability of copied-forward content was 9.4% for AI-assisted notes compared with 18.3% for conventional notes (absolute difference: −8.9 percentage points; 95% CI: −11.6 to −6.2; OR: 0.46; 95% CI: 0.36 –0.60; p < 0.001; Supplementary Table S3 , available in online version only).” |  |

*Why E11_est1 is the main estimate:* Primary metric for copied-forward content.

### E12 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on active editing time, for Mixed-Use clinicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | text | Within-clinician paired Wilcoxon signed-rank |  | 18.4 |  |  | 19.2 |  |  | +0.17 | 0.17 | mean_difference | minutes |  | [-1.0, 1.55] | 0.349 | p = 0.349 |  |  | p. 8 ✓ “In the within-clinician paired analysis among 164 Mixed-Use clinicians, active editing time did not differ signif- icantly between AI-assisted and conventional notes (clinician- level median 19.2 vs. 18.4 min; median paired difference +0.17 min; bootstrap 95% CI: −1.00 to +1.55; Wilcoxon signed- rank, p = 0.349; Supplementary Table S2 , available in online ver- sion only).” |  |

*Why E12_est1 is the main estimate:* Primary metric for editing time among Mixed-Use clinicians.

### E13 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on completion within 72 h, for Mixed-Use clinicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | text | Within-clinician paired analysis percentage points |  | 90.7 |  |  | 94.0 |  |  | +3.3 | 3.3 | mean_difference | percentage points |  |  |  |  |  | clinician | p. 9 ✓ “Among 116 Mixed-Use clinicians with both AI and non- AI notes, AI-assisted notes had higher odds of completion within 72 h (OR: 1.60; 95% CI: 1.21 –2.11; p = 0.001; predicted probabil- ity 94.0% vs. 90.7%; absolute difference +3.3 percentage points; Supplementary Table S4 , available in online version only).” |  |
| E13_est2 | supporting | text | Within-clinician paired analysis odds ratio |  | 90.7 |  |  | 94.0 |  |  | 1.60 | 1.6 | ratio | ratio |  | [1.21, 2.11] | 0.001 | p = 0.001 |  | clinician | p. 9 ✓ “Among 116 Mixed-Use clinicians with both AI and non- AI notes, AI-assisted notes had higher odds of completion within 72 h (OR: 1.60; 95% CI: 1.21 –2.11; p = 0.001; predicted probabil- ity 94.0% vs. 90.7%; absolute difference +3.3 percentage points; Supplementary Table S4 , available in online version only).” |  |

*Why E13_est1 is the main estimate:* Primary metric for 72 h completion among Mixed-Use clinicians.

### E14 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on probability of top-box rating for 'Doctors took the time to listen', for Mixed-Use clinicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | text | Within-clinician paired analysis percentage points |  | 76.6 |  |  | 82.0 |  |  | +5.3 | 5.3 | mean_difference | percentage points |  | [2.1, 8.6] | 0.001 | p = 0.001 |  | clinician | p. 10 ✓ “encounters among the same clinicians (82.0% vs. 76.6%; +5.3 percentage points; 95% CI: +2.1 to +8.6; p = 0.001; Supplementary Table S5 (available in online version only” |  |

*Why E14_est1 is the main estimate:* Primary metric for listening scores among Mixed-Use clinicians.

### E15 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, at preintervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 2, panel Panel A. primary DiD analysis (full cohort), col Preintervention, row Difference (treatment − control) | Predicted mean hours derived from generalized linear models | 248634 | 27.67 |  | 205 | 19.06 |  |  | −8.61 | -8.61 | mean_difference | hours |  |  |  |  |  | clinician | p. 4 ✓ “Difference (treatment − control) \| −8.61” | p. 9 ✓ “In the preintervention pilot phase (April –June 2024), two to three clinicians using the AI system completed notes substantially faster than the 248 control clinicians (19.06 vs. 27.67 h, delta = −8.61 h).” |

*Why E15_est1 is the main estimate:* Primary cross-sectional comparison during preintervention.

### E16 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time, at postintervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 2, panel Panel A. primary DiD analysis (full cohort), col Postintervention, row Difference (treatment − control) | Predicted mean hours derived from generalized linear models | 880063 | 24.86 |  | 26583 | 21.31 |  |  | −3.55 | -3.55 | mean_difference | hours |  |  |  |  |  | clinician | p. 4 ✓ “Difference (treatment − control) \| −8.61 \| −3.55” | p. 9 ✓ “Following the enterprise rollout beginning March 2025, 166 AI-using clinicians continued to complete notes more quickly than 179 nonusers (21.31 vs. 24.86 h, delta = −3.55 h).” |

*Why E16_est1 is the main estimate:* Primary cross-sectional comparison during postintervention.

### E17 — In ED clinical documentation and patient experience, Ambient AI documentation versus Usual documentation (control) on disposition-to-note completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Table 2, panel Panel A. primary DiD analysis (full cohort), col Difference (post –pre), row Difference (treatment − control) | Difference-in-differences estimator |  | 27.67 |  |  |  |  |  | +5.06 | 5.06 | difference_in_differences | hours |  |  | 0.337 | 0.337 a |  | clinician | p. 4 ✓ “Difference (treatment − control) \| −8.61 \| −3.55 \| DiD = +5.06 \| 0.337 a” |  |

*Why E17_est1 is the main estimate:* Difference-in-differences estimator.

### E19 — In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX total perceived cognitive burden.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_est1 | main | Table 4, col Mean difference, row NASA-TLX total | Independent-samples t test | 25 | 72.13 | 13.52 | 15 | 31.89 | 16.88 |  | 40.24 | 40.24 | mean_difference | points |  | [30.43, 50.06] | 0.001 | <0.001 | 8.30 |  | p. 9 ✓ “NASA-TLX total \| 72.13 ± 13.52 \| 31.89 ± 16.88 \| 40.24 \| 30.43 –50.06 \| 8.30 \| <0.001” | p. 8 ✓ “The total perceived cognitive burden score, as measured by the NASA-TLX, decreased by 40.2 points postimplementation (pre: 72.1 ± 13.5; post: 31.9 ± 16.9; 95% CI for difference, 30.4–50.1; t = 8.30, p < 0.001).” |

*Why E19_est1 is the main estimate:* Primary metric for cognitive burden total score.

### E20 — In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_est1 | main | Table 4, col Mean difference, row Effort | Independent-samples t test | 25 | 71.6 | 17.6 | 15 | 32.33 | 16.99 |  | 39.27 | 39.27 | mean_difference | points |  | [27.78, 50.76] | 0.001 | <0.001 | 6.92 |  | p. 9 ✓ “Effort \| 71.60 ± 17.60 \| 32.33 ± 16.99 \| 39.27 \| 27.78 –50.76 \| 6.92 \| <0.001” |  |

*Why E20_est1 is the main estimate:* Primary metric for cognitive burden effort subscale.

### E21 — In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX temporal demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_est1 | main | Table 4, col Mean difference, row Temporal demand | Independent-samples t test | 25 | 77.4 | 13.32 | 15 | 33.0 | 24.91 |  | 44.40 | 44.4 | mean_difference | points |  | [32.2, 56.6] | 0.001 | <0.001 | 7.37 |  | p. 9 ✓ “Temporal demand \| 77.40 ± 13.32 \| 33.00 ± 24.91 \| 44.40 \| 32.20 –56.60 \| 7.37 \| <0.001” |  |

*Why E21_est1 is the main estimate:* Primary metric for cognitive burden temporal demand subscale.

### E22 — In NASA-TLX cognitive burden assessment, Postimplementation survey versus Preimplementation survey (control) on NASA-TLX mental demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_est1 | main | Table 4, col Mean difference, row Mental demand | Independent-samples t test | 25 | 67.4 | 20.11 | 15 | 30.33 | 15.17 |  | 37.07 | 37.07 | mean_difference | points |  | [24.87, 49.26] | 0.001 | <0.001 | 6.15 |  | p. 9 ✓ “Mental demand \| 67.40 ± 20.11 \| 30.33 ± 15.17 \| 37.07 \| 24.87 –49.26 \| 6.15 \| <0.001” |  |

*Why E22_est1 is the main estimate:* Primary metric for cognitive burden mental demand subscale.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 2 ✓) |
| identification_strategy | "regression_adjustment" (p. 7 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "other" [proposed: clinical note] (p. 3 ✓) |
| data_source | ["private_admin_data", "worker_household_survey"] (p. 4 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 5 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 6 |
| sample_size | 329 (p. 7 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| preregistration_id | null (p. 2 ✓) |
| also_reported_in | null (p. 2 ✓) |
| incentivized | "not_stated" (p. 13 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes EHR logs of clinical note authoring across an integrated health system." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "ED clinical documentation and patient experience" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "co_present" (p. 5 ✓) |
| task_notes | "Clinicians conducted patient encounters and finalized clinical notes. Outcomes span documentation efficiency (time, length) and patient experience surveys." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Usual documentation (control)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "ED attending physicians and advanced practice providers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 163 (p. 5 ✓) |
| arm_description | "conventional manual entry without ambient AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✗) |
| ai_use_required | null (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Ambient AI documentation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "ED attending physicians and advanced practice providers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 166 (p. 5 ✓) |
| arm_description | "ambient scribe documentation system generating context-aware notes" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Abridge AI Inc." (p. 3 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Additional minute of ambient audio recording" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "ED encounters with ambient recording" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "each additional minute of recorded ambient audio" (p. 8 ✓) |
| arm_notes | "Analyzed as a continuous variable for recording intensity." |
| ai_model | "Abridge AI Inc." (p. 3 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "NASA-TLX cognitive burden assessment" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | null (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Survey measurement of workload; the task itself is taking the survey, which generated no work product." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Preimplementation survey (control)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Active ED clinicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 25 (p. 5 ✓) |
| arm_description | "usual clinical workflow before ambient AI rollout" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Postimplementation survey" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Active ED clinicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 15 (p. 5 ✓) |
| arm_description | "active use of ambient AI documentation tool" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Abridge AI Inc." (p. 3 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "adoption" (p. 8 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 46 result row(s) (21 reference-arm rows, 42 marked main). Quotes found: 167/168.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | probability of top-box rating for 'Doctors took the time to listen' | full sample |  | reference | ✓ |  | 76.6 |  |  |  |  | text |
| T1 | T1 | C | probability of top-box rating for 'Doctors took the time to listen' | full sample |  | main | ✓ |  | 82.0 |  | +5.4 |  | 0.003 | text |
| T1 | T1 | C | probability of top-box rating for 'Doctors took the time to listen' | full sample |  | supporting |  |  | 82.0 |  | 1.39 |  | 0.003 | text |
| T1 | C |  | probability of top-box rating for 'Likelihood to recommend the ED clinician' | full sample |  | reference | ✓ |  | 75.0 |  |  |  |  | text |
| T1 | T1 | C | probability of top-box rating for 'Likelihood to recommend the ED clinician' | full sample |  | main | ✓ |  | 77.6 |  | +2.6 |  | 0.185 | text |
| T1 | T1 | C | probability of top-box rating for 'Likelihood to recommend the ED clinician' | full sample |  | supporting |  |  | 77.6 |  | 1.15 |  | 0.185 | text |
| T1 | T1 |  | probability of top-box rating for 'Likelihood to recommend the ED clinician' | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | probability of top-box rating for 'Likelihood to recommend the ED clinician' | full sample |  | main | ✓ |  |  |  | 1.03 |  |  | text |
| T1 | T1 |  | probability of top-box rating for 'Doctors took the time to listen' | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | probability of top-box rating for 'Doctors took the time to listen' | full sample |  | main | ✓ |  |  |  | 1.05 |  |  | text |
| T1 | C |  | completion within 24 h | admitted/observation encounters |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | completion within 24 h | admitted/observation encounters |  | main | ✓ |  |  |  | 1.20 |  |  | text |
| T1 | C |  | completion within 72 h | discharged encounters |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | completion within 72 h | discharged encounters |  | main | ✓ |  |  |  | 1.56 |  |  | text |
| T1 | C |  | disposition-to-note completion time | admitted/observation encounters |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | disposition-to-note completion time | admitted/observation encounters |  | main | ✓ |  |  |  | 3.4 |  |  | text |
| T1 | C |  | disposition-to-note completion time | discharged encounters |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | disposition-to-note completion time | discharged encounters |  | main | ✓ |  |  |  | 6.0 |  |  | text |
| T1 | C |  | characters manually typed per note | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | characters manually typed per note | full sample |  | main | ✓ |  |  |  | 722 |  |  | text |
| T1 | C |  | active editing time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | active editing time | full sample |  | main | ✓ |  |  |  | 22 |  |  | text |
| T1 | C |  | copied-forward content | full sample |  | reference | ✓ |  | 18.3 |  |  |  |  | text |
| T1 | T1 | C | copied-forward content | full sample |  | main | ✓ |  | 9.4 |  | −8.9 |  | p < 0.001 | text |
| T1 | T1 | C | copied-forward content | full sample |  | supporting |  |  | 9.4 |  | 0.46 |  | p < 0.001 | text |
| T1 | C |  | active editing time | Mixed-Use clinicians |  | reference | ✓ |  | 18.4 |  |  |  |  | text |
| T1 | T1 | C | active editing time | Mixed-Use clinicians |  | main | ✓ |  | 19.2 |  | +0.17 |  | 0.349 | text |
| T1 | C |  | completion within 72 h | Mixed-Use clinicians |  | reference | ✓ |  | 90.7 |  |  |  |  | text |
| T1 | T1 | C | completion within 72 h | Mixed-Use clinicians |  | main | ✓ |  | 94.0 |  | +3.3 |  |  | text |
| T1 | T1 | C | completion within 72 h | Mixed-Use clinicians |  | supporting |  |  | 94.0 |  | 1.60 |  | 0.001 | text |
| T1 | C |  | probability of top-box rating for 'Doctors took the time to listen' | Mixed-Use clinicians |  | reference | ✓ |  | 76.6 |  |  |  |  | text |
| T1 | T1 | C | probability of top-box rating for 'Doctors took the time to listen' | Mixed-Use clinicians |  | main | ✓ |  | 82.0 |  | +5.3 |  | 0.001 | text |
| T1 | C |  | disposition-to-note completion time | full sample | preintervention | reference | ✓ | 248634 | 27.67 |  |  |  |  | Table 2, panel Panel A. primary DiD analysis (full cohort), col Preintervention, row Difference (treatment − control) |
| T1 | T1 | C | disposition-to-note completion time | full sample | preintervention | main | ✓ | 205 | 19.06 |  | −8.61 |  |  | Table 2, panel Panel A. primary DiD analysis (full cohort), col Preintervention, row Difference (treatment − control) |
| T1 | C |  | disposition-to-note completion time | full sample | postintervention | reference | ✓ | 880063 | 24.86 |  |  |  |  | Table 2, panel Panel A. primary DiD analysis (full cohort), col Postintervention, row Difference (treatment − control) |
| T1 | T1 | C | disposition-to-note completion time | full sample | postintervention | main | ✓ | 26583 | 21.31 |  | −3.55 |  |  | Table 2, panel Panel A. primary DiD analysis (full cohort), col Postintervention, row Difference (treatment − control) |
| T1 | C |  | disposition-to-note completion time | full sample |  | reference | ✓ |  | 27.67 |  |  |  |  | Table 2, panel Panel A. primary DiD analysis (full cohort), col Difference (post –pre), row Difference (treatment − control) |
| T1 | T1 | C | disposition-to-note completion time | full sample |  | main | ✓ |  |  |  | +5.06 |  | 0.337 | Table 2, panel Panel A. primary DiD analysis (full cohort), col Difference (post –pre), row Difference (treatment − control) |
| T2 | C2 |  | NASA-TLX total perceived cognitive burden | full sample |  | reference | ✓ | 25 | 72.13 | 13.52 |  |  |  | Table 4, col Mean difference, row NASA-TLX total |
| T2 | T3 | C2 | NASA-TLX total perceived cognitive burden | full sample |  | main | ✓ | 15 | 31.89 | 16.88 | 40.24 |  | <0.001 | Table 4, col Mean difference, row NASA-TLX total |
| T2 | C2 |  | NASA-TLX effort | full sample |  | reference | ✓ | 25 | 71.6 | 17.6 |  |  |  | Table 4, col Mean difference, row Effort |
| T2 | T3 | C2 | NASA-TLX effort | full sample |  | main | ✓ | 15 | 32.33 | 16.99 | 39.27 |  | <0.001 | Table 4, col Mean difference, row Effort |
| T2 | C2 |  | NASA-TLX temporal demand | full sample |  | reference | ✓ | 25 | 77.4 | 13.32 |  |  |  | Table 4, col Mean difference, row Temporal demand |
| T2 | T3 | C2 | NASA-TLX temporal demand | full sample |  | main | ✓ | 15 | 33.0 | 24.91 | 44.40 |  | <0.001 | Table 4, col Mean difference, row Temporal demand |
| T2 | C2 |  | NASA-TLX mental demand | full sample |  | reference | ✓ | 25 | 67.4 | 20.11 |  |  |  | Table 4, col Mean difference, row Mental demand |
| T2 | T3 | C2 | NASA-TLX mental demand | full sample |  | main | ✓ | 15 | 30.33 | 15.17 | 37.07 |  | <0.001 | Table 4, col Mean difference, row Mental demand |

### Checks: 6 failing, 40 warnings

- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "conventional manual entry without ambient AI"
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 27.67 does not appear in its quote
- **fail** `tasks[1].results[1]` sign_disagrees: effect_value 40.24 has the opposite sign of mean difference -40.24
- **fail** `tasks[1].results[3]` sign_disagrees: effect_value 39.27 has the opposite sign of mean difference -39.27
- **fail** `tasks[1].results[5]` sign_disagrees: effect_value 44.4 has the opposite sign of mean difference -44.4
- **fail** `tasks[1].results[7]` sign_disagrees: effect_value 37.07 has the opposite sign of mean difference -37.07
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 8923 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 8923 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 248634 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` n_not_in_quote: n = 880063 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].stats:n` n_not_in_quote: n = 26583 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[0].results[32]` n_exceeds_arm: n 248634 exceeds the arm's n_arm 163
- **warn** `tasks[0].results[33]` n_exceeds_arm: n 205 exceeds the arm's n_arm 166
- **warn** `tasks[0].results[34]` n_exceeds_arm: n 880063 exceeds the arm's n_arm 163
- **warn** `tasks[0].results[35]` n_exceeds_arm: n 26583 exceeds the arm's n_arm 166
- **warn** `tasks[0].results[26].effect_value` effect_vs_means: a raw difference of 0.17 but the means 19.2 vs 18.4 differ by 0.8
- **warn** `estimates[E15_est1]` number_not_in_source_row: mean_ref = 27.67 is not in the cited row “Difference (treatment − control)” nor its SE row
- **warn** `estimates[E15_est1]` number_not_in_source_row: mean_treat = 19.06 is not in the cited row “Difference (treatment − control)” nor its SE row
- **warn** `estimates[E16_est1]` number_not_in_source_row: mean_ref = 24.86 is not in the cited row “Difference (treatment − control)” nor its SE row
- **warn** `estimates[E16_est1]` number_not_in_source_row: mean_treat = 21.31 is not in the cited row “Difference (treatment − control)” nor its SE row
- **warn** `estimates[E17_est1]` number_not_in_source_row: mean_ref = 27.67 is not in the cited row “Difference (treatment − control)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Treatment group (AI note)” of Table 2 Panel A. primary DiD analysis (full cohort) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Before ( n = 25), mean ± SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “After ( n = 15), mean ± SD” of Table 4 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **warn** `estimates[E19_est1]` sign_vs_text: effect 40.24 but the sentence says it went down: “The total perceived cognitive burden score, as measured by the NASA-TLX, decreased by 40.2 points po”
- **info** `estimates[E7_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E8_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E9_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E10_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 12 of 12
- estimands: 21 in both runs, 0 only here, 0 only in r2
- estimates: 25 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 6/8, arms 40/40
- design cells over 0 runs and the primary: 57 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data', 'worker_household_survey') by 2 of 3 readings; also ('private_admin_data',) (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 29 (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also remote (1)
