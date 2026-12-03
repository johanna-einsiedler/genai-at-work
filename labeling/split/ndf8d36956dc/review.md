# Split extraction, a trial — ARTIFICIAL INTELLIGENCE IN HEALTHCARE WITH EMPHASIS ON SURGICAL DISCIPLINES: A MIXED-METHODS EVALUATION OF IMPLEMENTATION AND OUTCOMES (ndf8d36956dc)

Four passes run 2026-12-03 01:06 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 84,660 input and 96,424 output tokens, about $1.33. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Surgical cases | 320 consecutive adult surgical cases | 320 consecutive adult surgical cases | p. 4 ✓ “The quantitative sample comprised 352 surgical records assessed for eligibility... leaving 320 for analysis (Figure 1).” |
| T2 | Staff responses | Staff responses linked to cases | Perioperative staff linked to cases | p. 4 ✓ “A brief structured staff response was collected for each included case (n=320), recording the respondent’s role...” |
| T3 | Aggregate service metrics | Operational indicators extracted from theatre and hospital systems | Theatre and hospital systems | p. 4 ✓ “Key operational indicators were extracted from theatre and hospital systems and compared pre versus post...” |
| T4 | Safety events tracking | AI safety events and audit trail summary | AI-supported cases | p. 9 ✓ “A total of 28 safety events were logged, 8.75%, most were minor, 18 (5.62%), with fewer moderate, 8 (2.5%), and rare severe events, 2 (0.625%).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_prior | Pre-implementation | Routine care before full AI implementation | Pre-implementation cohort | 160 | p. 4 ✓ “Cases were evenly split into pre-implementation (n=160) and post-implementation (n=160) cohorts.” | p. 4 ✓ “Cases were evenly split into pre-implementation (n=160) and post-implementation (n=160) cohorts.” |
| T1 | T1, T2, T3 |  |  | Post-implementation | AI-enabled perioperative decision-support and workflow tools embedded into routine workflows | Post-implementation cohort | 160 | p. 4 ✓ “Cases were evenly split into pre-implementation (n=160) and post-implementation (n=160) cohorts.” | p. 3 ✓ “The AI intervention comprised AI-enabled perioperative tools embedded into routine workflows to support, not replace, clinician decision-making.” |
| C2 | T4 | yes | other | Baseline | Early period of AI use | AI-supported cases |  |  | p. 9 ✓ “Safety events per 100 AI-supported cases baseline to 6 months 4.5 to 2.2” |
| T2 | T4 |  |  | 6 months | 6 months of AI use | AI-supported cases |  |  | p. 9 ✓ “Safety events per 100 AI-supported cases improved over time, from 4.5 at baseline to 2.2 by 6 months, suggesting better calibration, governance response, or user adaptation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_AI_used | AI-supported cases | Cases | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “AI-supported cases increased sharply from 43.8% (70/160) pre to 74.4% (119/160) post, p<0.001, with “not used” dropping from 56.2% to 25.6%.” |
| O_AI_preop | Primary AI use point: Pre-op planning | Cases | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “pre-op planning rose from 17.5% to 32.5%, intra-op decision support from 7.5% to 11.9%, and post-op monitoring from 6.9% to 12.5%, all within an overall significant distribution change, p<0.001.” |
| O_AI_intraop | Primary AI use point: Intra-op decision support | Cases | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “Intra-op decision support 12 (7.5%) 19 (11.9%)” |
| O_AI_postop | Primary AI use point: Post-op monitoring | Cases | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “Post-op monitoring 11 (6.9%) 20 (12.5%)” |
| O_AI_admin | Primary AI use point: Admin/scheduling | Cases | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “Admin/scheduling 19 (11.9%) 28 (17.5%)” |
| O_Act_followed | Clinician action: Followed | Proportion | up | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “Followed (AI cases only) 48/70 (68.6%) 88/119 (73.9%) 0.612” |
| O_Act_partial | Clinician action: Partially followed | Proportion | neutral | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 6 ✓ “Partially followed (AI cases only) 11/70 (15.7%) 18/119 (15.1%)” |
| O_Act_overrode | Clinician action: Overrode | Proportion | down | behaviour |  | adoption_usage | worker | derived from perioperative documentation and system use logs | p. 7 ✓ “Overrode (AI cases only) 11/70 (15.7%) 13/119 (10.9%)” |
| O_Op_time | Operative time | Minutes | down | performance | duration | productivity_time | worker | extracted from routine systems | p. 7 ✓ “Operative time was slightly lower post, 116.0 ± 35.1 to 110.5 ± 36.4 minutes, but not significant, p=0.178.” |
| O_LOS | Length of stay | Days | down | performance | duration | productivity_time | recipient | extracted from routine systems | p. 7 ✓ “Length of stay decreased significantly, 4.57 ± 3.07 to 3.62 ± 2.32 days, p=0.002.” |
| O_Complication | Any postoperative complication | Proportion | down | performance | error_count | productivity_quality | recipient | extracted from routine systems | p. 7 ✓ “while overall postoperative complications declined from 18.1% to 12.5% without statistical significance, p=0.214.” |
| O_ICU | ICU admission | Proportion | down | performance | error_count | productivity_quality | recipient | extracted from routine systems | p. 7 ✓ “ICU admissions dropped substantially, 16.2% to 6.2%, p=0.008” |
| O_Readmission | 30-day readmission | Proportion | down | performance | error_count | productivity_quality | recipient | extracted from routine systems | p. 7 ✓ “Readmissions trended down, 14.4% to 7.5%, borderline, p=0.073” |
| O_Mortality | In-hospital mortality | Proportion | down | performance | error_count | productivity_quality | recipient | extracted from routine systems | p. 7 ✓ “and mortality was unchanged, 0.6% in both groups, p=1.” |
| O_Training | Formal AI training completed | Proportion | up | behaviour |  | adoption_usage | worker | A brief structured staff response | p. 7 ✓ “The standout change was formal AI training, rising from 31.2% pre to 76.9% post, with “no training” dropping from 68.8% to 23.1%.” |
| O_PE | Performance expectancy | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “Performance expectancy also increased meaningfully, 3.66 ± 0.71 to 4.07 ± 0.72, p<0.001” |
| O_EE | Effort expectancy | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “while effort expectancy rose more modestly, 3.52 ± 0.75 to 3.75 ± 0.72, p=0.005.” |
| O_FC | Facilitating conditions | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “All perception constructs improved post-implementation, with the largest gains in facilitating conditions, 2.99 ± 0.73 to 3.64 ± 0.71” |
| O_Trust | Trust, safety, governance | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance, each p<0.001.” |
| O_Privacy | Privacy and ethics | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “Privacy and ethics 3.03 ± 0.81 3.52 ± 0.72 <0.001” |
| O_Intention | Behavioral intention to use | Score (1-5) | up | subjective |  | adoption_usage | worker | rated on 1–5 Likert scales | p. 7 ✓ “and behavioral intention to use, 3.53 ± 0.75 to 4.06 ± 0.70, both p<0.001.” |
| O_Impact | Perceived impact on team and work | Score (1-5) | up | subjective |  | secondary_outcome | worker | rated on 1–5 Likert scales | p. 7 ✓ “Perceived impact on team and work 3.27 ± 0.76 3.78 ± 0.67 <0.001” |
| O_Cancel | Same-day cancellation rate | Proportion | down | performance | error_count | productivity_quality | worker | extracted from theatre and hospital systems | p. 7 ✓ “Service-level throughput metrics improved post, same-day cancellations decreased from 8.0% to 5.5%” |
| O_Turnover | OR turnover time | Minutes | down | performance | duration | productivity_time | worker | extracted from theatre and hospital systems | p. 7 ✓ “and median OR turnover time shortened from 42 to 36 minutes.” |
| O_DecisionIncision | Time from decision to incision for urgent cases | Minutes | down | performance | duration | productivity_time | worker | extracted from theatre and hospital systems | p. 7 ✓ “For urgent cases, time from decision to incision improved from 210 to 175 minutes.” |
| O_RadTurnaround | Radiology report turnaround time | Hours | down | performance | duration | productivity_time | worker | extracted from theatre and hospital systems | p. 7 ✓ “Supporting processes also sped up, radiology turnaround improved from 5.8 to 4.2 hours” |
| O_DischargeTime | Discharge summary completion time | Hours | down | performance | duration | productivity_time | worker | extracted from theatre and hospital systems | p. 7 ✓ “discharge summary completion from 18 to 12 hours” |
| O_Abx | Antibiotic stewardship time-out compliance | Proportion | up | performance | pass_rate | productivity_quality | worker | extracted from theatre and hospital systems | p. 7 ✓ “and antibiotic time-out compliance rose from 64% to 78%.” |
| O_SafetyRate | Safety events per 100 AI-supported cases | Rate | down | performance | error_count | productivity_quality | output | captured from incident and governance logs | p. 4 ✓ “summarized as counts and as events per 100 AI-supported cases over baseline, 3 months, and 6 months.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_AI_used | full sample |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on AI-supported cases, for full sample. | p. 6 ✓ “AI-supported cases increased sharply from 43.8% (70/160) pre to 74.4% (119/160) post, p<0.001” |
| E2 | T1 | T1 vs C | O_AI_preop | full sample |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Pre-op planning, for full sample. | p. 6 ✓ “pre-op planning rose from 17.5% to 32.5%” |
| E3 | T1 | T1 vs C | O_AI_intraop | full sample |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Intra-op decision support, for full sample. | p. 6 ✓ “intra-op decision support from 7.5% to 11.9%” |
| E4 | T1 | T1 vs C | O_AI_postop | full sample |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Post-op monitoring, for full sample. | p. 6 ✓ “post-op monitoring from 6.9% to 12.5%” |
| E5 | T1 | T1 vs C | O_AI_admin | full sample |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Admin/scheduling, for full sample. | p. 6 ✓ “Admin/scheduling 19 (11.9%) 28 (17.5%)” |
| E6 | T1 | T1 vs C | O_Act_followed | AI-supported cases |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Followed, for AI-supported cases. | p. 6 ✓ “followed 68.6% to 73.9%” |
| E7 | T1 | T1 vs C | O_Act_partial | AI-supported cases |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Partially followed, for AI-supported cases. | p. 6 ✓ “partially followed 15.7% to 15.1%” |
| E8 | T1 | T1 vs C | O_Act_overrode | AI-supported cases |  | pre_vs_post |  | Table 3 | In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Overrode, for AI-supported cases. | p. 6 ✓ “overrode 15.7% to 10.9%” |
| E9 | T1 | T1 vs C | O_Op_time | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on Operative time, for full sample. | p. 7 ✓ “Operative time was slightly lower post, 116.0 ± 35.1 to 110.5 ± 36.4 minutes” |
| E10 | T1 | T1 vs C | O_LOS | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on Length of stay, for full sample. | p. 7 ✓ “Length of stay decreased significantly, 4.57 ± 3.07 to 3.62 ± 2.32 days” |
| E11 | T1 | T1 vs C | O_Complication | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on Any postoperative complication, for full sample. | p. 7 ✓ “overall postoperative complications declined from 18.1% to 12.5%” |
| E12 | T1 | T1 vs C | O_ICU | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on ICU admission, for full sample. | p. 7 ✓ “ICU admissions dropped substantially, 16.2% to 6.2%” |
| E13 | T1 | T1 vs C | O_Readmission | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on 30-day readmission, for full sample. | p. 7 ✓ “Readmissions trended down, 14.4% to 7.5%” |
| E14 | T1 | T1 vs C | O_Mortality | full sample |  | pre_vs_post |  | Table 6 | In Surgical cases, Post-implementation versus Pre-implementation on In-hospital mortality, for full sample. | p. 7 ✓ “mortality was unchanged, 0.6% in both groups” |
| E15 | T2 | T1 vs C | O_Training | full sample |  | pre_vs_post |  | Table 4 | In Staff responses, Post-implementation versus Pre-implementation on Formal AI training completed, for full sample. | p. 7 ✓ “formal AI training, rising from 31.2% pre to 76.9% post” |
| E16 | T2 | T1 vs C | O_PE | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Performance expectancy, for full sample. | p. 7 ✓ “Performance expectancy also increased meaningfully, 3.66 ± 0.71 to 4.07 ± 0.72” |
| E17 | T2 | T1 vs C | O_EE | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Effort expectancy, for full sample. | p. 7 ✓ “effort expectancy rose more modestly, 3.52 ± 0.75 to 3.75 ± 0.72” |
| E18 | T2 | T1 vs C | O_FC | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Facilitating conditions, for full sample. | p. 7 ✓ “facilitating conditions, 2.99 ± 0.73 to 3.64 ± 0.71” |
| E19 | T2 | T1 vs C | O_Trust | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Trust, safety, governance, for full sample. | p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance” |
| E20 | T2 | T1 vs C | O_Privacy | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Privacy and ethics, for full sample. | p. 7 ✓ “Privacy and ethics 3.03 ± 0.81 3.52 ± 0.72” |
| E21 | T2 | T1 vs C | O_Intention | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Behavioral intention to use, for full sample. | p. 7 ✓ “behavioral intention to use, 3.53 ± 0.75 to 4.06 ± 0.70” |
| E22 | T2 | T1 vs C | O_Impact | full sample |  | pre_vs_post |  | Table 5 | In Staff responses, Post-implementation versus Pre-implementation on Perceived impact on team and work, for full sample. | p. 7 ✓ “Perceived impact on team and work 3.27 ± 0.76 3.78 ± 0.67” |
| E23 | T3 | T1 vs C | O_Cancel | full sample |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on Same-day cancellation rate, for full sample. | p. 7 ✓ “same-day cancellations decreased from 8.0% to 5.5%” |
| E24 | T3 | T1 vs C | O_Turnover | full sample |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on OR turnover time, for full sample. | p. 7 ✓ “median OR turnover time shortened from 42 to 36 minutes.” |
| E25 | T3 | T1 vs C | O_DecisionIncision | Urgent cases |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on Time from decision to incision for urgent cases, for Urgent cases. | p. 7 ✓ “time from decision to incision improved from 210 to 175 minutes.” |
| E26 | T3 | T1 vs C | O_RadTurnaround | full sample |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on Radiology report turnaround time, for full sample. | p. 7 ✓ “radiology turnaround improved from 5.8 to 4.2 hours” |
| E27 | T3 | T1 vs C | O_DischargeTime | full sample |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on Discharge summary completion time, for full sample. | p. 7 ✓ “discharge summary completion from 18 to 12 hours” |
| E28 | T3 | T1 vs C | O_Abx | full sample |  | pre_vs_post |  | Table 7 | In Aggregate service metrics, Post-implementation versus Pre-implementation on Antibiotic stewardship time-out compliance, for full sample. | p. 7 ✓ “antibiotic time-out compliance rose from 64% to 78%.” |
| E29 | T4 | T2 vs C2 | O_SafetyRate | full sample |  | other |  | Table 8 | In Safety events tracking, 6 months versus Baseline on Safety events per 100 AI-supported cases, for full sample. | p. 9 ✓ “Safety events per 100 AI-supported cases improved over time” |

## b. The exhibits as printed

### Table 1 (p. 5) — Table 1. Baseline characteristics of surgical cases (n=320)

Cells found on the page: 34/34 (table_cells).

| Variable | Category | Pre (n=160) n (%) | Post (n=160) n (%) | p-value |
|---|---|---|---|---|
| Age (years), mean ± SD |  | 44.9 ± 12.9 | 42.9 ± 13.9 | 0.175 |
| BMI (kg/m²), mean ± SD |  | 28.0 ± 4.6 | 28.5 ± 4.4 | 0.314 |
| Site | Abu Dhabi tertiary center | 69 (43.1%) | 65 (40.6%) | 0.304 |
|  | Dubai tertiary center | 71 (44.4%) | 65 (40.6%) |  |
|  | Sharjah tertiary center | 20 (12.5%) | 30 (18.8%) |  |
| Gender | Male | 84 (52.5%) | 83 (51.9%) | 1 |
|  | Female | 76 (47.5%) | 77 (48.1%) |  |
| ASA class | I | 34 (21.2%) | 34 (21.2%) | 0.916 |
|  | II | 71 (44.4%) | 72 (45.0%) |  |
|  | III | 46 (28.8%) | 50 (31.2%) |  |
|  | IV–V | 9 (5.6%) | 4 (2.5%) |  |
| Case urgency | Elective | 111 (69.4%) | 106 (66.2%) | 0.032 |
|  | Urgent | 45 (28.1%) | 31 (19.4%) |  |
|  | Emergency | 4 (2.5%) | 23 (14.4%) |  |

### Table 2 (p. 6) — Table 2. Surgical case-mix by specialty (n=320)

Cells found on the page: 17/17 (table_cells).

| Specialty | Pre (n=160) n (%) | Post (n=160) n (%) | p-value |
|---|---|---|---|
| General surgery | 49 (30.6%) | 46 (28.8%) | 0.234 |
| Orthopedics | 36 (22.5%) | 33 (20.6%) |  |
| Urology | 12 (7.5%) | 21 (13.1%) |  |
| Neurosurgery | 16 (10.0%) | 13 (8.1%) |  |
| Cardiac/Thoracic | 6 (3.8%) | 9 (5.6%) |  |
| ENT | 10 (6.2%) | 11 (6.9%) |  |
| ObGyn | 13 (8.1%) | 12 (7.5%) |  |
| Other | 18 (11.2%) | 15 (9.4%) |  |

### Table 3 (p. 6) — Table 3. AI use patterns and clinician action (n=320)

Cells found on the page: 23/23 (table_cells).

| Variable | Category | Pre (n=160) n (%) | Post (n=160) n (%) | p-value |
|---|---|---|---|---|
| AI-supported cases | Yes | 70 (43.8%) | 119 (74.4%) | <0.001 |
|  | No | 90 (56.2%) | 41 (25.6%) |  |
| Primary AI use point | Pre-op planning | 28 (17.5%) | 52 (32.5%) | <0.001 |
|  | Intra-op decision support | 12 (7.5%) | 19 (11.9%) |  |
|  | Post-op monitoring | 11 (6.9%) | 20 (12.5%) |  |
|  | Admin/scheduling | 19 (11.9%) | 28 (17.5%) |  |
|  | Not used | 90 (56.2%) | 41 (25.6%) |  |
| Clinician action | Followed (AI cases only) | 48/70 (68.6%) | 88/119 (73.9%) | 0.612 |
|  | Partially followed (AI cases only) | 11/70 (15.7%) | 18/119 (15.1%) |  |
|  | Overrode (AI cases only) | 11/70 (15.7%) | 13/119 (10.9%) |  |

### Table 4 (p. 7) — Table 4. Staff respondent profile linked to cases (n=320 responses)

Cells found on the page: 27/27 (table_cells).

| Variable | Category | Overall (n=320) n (%) | Pre (n=160) n (%) | Post (n=160) n (%) |
|---|---|---|---|---|
| Years in practice, mean ± SD |  | 9.0 ± 6.0 | 9.0 ± 5.9 | 9.1 ± 6.1 |
| Role | Surgeon | 154 (48.1%) | 80 (50.0%) | 74 (46.2%) |
|  | Anesthesiologist | 64 (20.0%) | 34 (21.2%) | 30 (18.8%) |
|  | OR nurse | 59 (18.4%) | 27 (16.9%) | 32 (20.0%) |
|  | Radiology | 13 (4.1%) | 6 (3.8%) | 7 (4.4%) |
|  | IT/Clinical informatics | 18 (5.6%) | 7 (4.4%) | 11 (6.9%) |
|  | Administration/Quality | 12 (3.8%) | 6 (3.8%) | 6 (3.8%) |
| Formal AI training completed | Yes | 173 (54.1%) | 50 (31.2%) | 123 (76.9%) |
|  | No | 147 (45.9%) | 110 (68.8%) | 37 (23.1%) |

### Table 5 (p. 7) — Table 5. Staff perceptions, construct scores (1–5)

Cells found on the page: 21/21 (table_cells).

| Construct | Pre (Mean ± SD) | Post (Mean ± SD) | p-value |
|---|---|---|---|
| Performance expectancy | 3.66 ± 0.71 | 4.07 ± 0.72 | <0.001 |
| Effort expectancy | 3.52 ± 0.75 | 3.75 ± 0.72 | 0.005 |
| Facilitating conditions | 2.99 ± 0.73 | 3.64 ± 0.71 | <0.001 |
| Trust, safety, governance | 3.18 ± 0.77 | 3.62 ± 0.67 | <0.001 |
| Privacy and ethics | 3.03 ± 0.81 | 3.52 ± 0.72 | <0.001 |
| Behavioral intention to use | 3.53 ± 0.75 | 4.06 ± 0.70 | <0.001 |
| Perceived impact on team and work | 3.27 ± 0.76 | 3.78 ± 0.67 | <0.001 |

### Table 6 (p. 7) — Table 6. Patient and case-level outcomes (n=320)

Cells found on the page: 19/19 (table_cells).

| Outcome | Pre (n=160) n (%) | Post (n=160) n (%) | p-value |
|---|---|---|---|
| Operative time (min), mean ± SD | 116.0 ± 35.1 | 110.5 ± 36.4 | 0.178 |
| Length of stay (days), mean ± SD | 4.57 ± 3.07 | 3.62 ± 2.32 | 0.002 |
| Any postoperative complication, n (%) | 29 (18.1%) | 20 (12.5%) | 0.214 |
| ICU admission, n (%) | 26 (16.2%) | 10 (6.2%) | 0.008 |
| 30-day readmission, n (%) | 23 (14.4%) | 12 (7.5%) | 0.073 |
| In-hospital mortality, n (%) | 1 (0.6%) | 1 (0.6%) | 1 |

### Table 7 (p. 9) — Table 7. Aggregate service metrics, pre vs post implementation (illustrative, Middle-East tertiary operations)

Cells found on the page: 12/12 (table_cells).

| Metric | Pre | Post |
|---|---|---|
| Same-day cancellation rate | 8.00% | 5.50% |
| OR turnover time, median | 42 min | 36 min |
| Time from decision to incision for urgent cases, median | 210 min | 175 min |
| Radiology report turnaround time, median | 5.8 h | 4.2 h |
| Discharge summary completion time, median | 18 h | 12 h |
| Antibiotic stewardship time-out compliance | 64% | 78% |

### Table 8 (p. 9) — Table 8. AI safety events and audit trail summary (illustrative)

Cells found on the page: 7/7 (table_cells).

| Safety measure | Category | n (%) |
|---|---|---|
| Total safety events logged |  | 28 (8.75%) |
| Severity | Minor | 18 (5.62%) |
|  | Moderate | 8 (2.5%) |
|  | Severe | 2 (0.625%) |
| Most common event type | False positive alerts | 9 (2.81%) |
| Safety events per 100 AI-supported cases baseline to 6 months |  | 4.5 to 2.2 |

### Table 9 (p. 9) — Table 9. Key informant interview sample characteristics (n=30)

Cells found on the page: 10/10 (table_cells).

| Variable | Category | n (%) |
|---|---|---|
| Site | Abu Dhabi tertiary center | 11 (36.7%) |
|  | Dubai tertiary center | 12 (40.0%) |
|  | Sharjah tertiary center | 7 (23.3%) |
| Role | Consultant surgeon | 8 (26.7%) |
|  | Anesthesiologist | 5 (16.7%) |
|  | OR nurse lead | 6 (20.0%) |
|  | ICU physician or nurse lead | 3 (10.0%) |
|  | Radiology lead | 2 (6.7%) |
|  | IT or clinical informatics | 4 (13.3%) |
|  | Quality and safety / administration | 2 (6.7%) |

### Table 10 (p. 10) — Table 10. Thematic analysis summary from key informant interviews (n=30)

Cells found on the page: 10/10 (table_cells).

| Theme | Interviews mentioning theme, n (%) | How it showed up in practice |
|---|---|---|
| Governance visibility builds trust | 23 (76.7%) | Clinicians were more willing to use AI when they saw named ownership, documentation of validation, and a clear escalation pathway; tools gained credibility when override reasons were reviewed in governance huddles. |
| Workflow fit determines adoption | 26 (86.7%) | Tools were ignored when they increased clicks, arrived at the wrong moment in the perioperative pathway, or went to the wrong role; adoption improved when AI outputs were embedded into existing EHR order sets, PACS workflows, and OR checklists. |
| Training and local champions drive routine use | 21 (70.0%) | Hands-on simulations, short in-service sessions, and champion- led reinforcement made AI feel “standard practice”; juniors used tools more consistently after structured training and when seniors modeled documentation of AI decisions. |
| Alert fatigue threatens safety and engagement | 24 (80.0%) | High-frequency alerts reduced attention to warnings; teams asked for severity-based routing and thresholds tuned to local case-mix; false positives were commonly described as the fastest way to disengage. |
| AI treated like a clinical device, pause-and-review expected | 18 (60.0%) | Participants supported stop rules after major incidents, structured incident reporting, and regular drift checks; confidence increased when the hospital had authority to pause a tool, not only the vendor. |
| Multilingual documentation is a practical barrier | 17 (56.7%) | Mixed Arabic and English notes, abbreviations, and variable templates reduced NLP performance and created inconsistencies; standard templates and bilingual phrase libraries improved usability and perceived accuracy. |
| Equity and representativeness matter in multinational populations | 19 (63.3%) | Staff repeatedly asked whether the tool performed similarly for GCC nationals and expatriate groups, and across different baseline risk profiles; subgroup monitoring and fairness dashboards were perceived as necessary for safe scaling. |
| Data quality and integration are the hidden determinants | 22 (73.3%) | Missing lab values, delayed interfaces, and inconsistent coding produced unreliable outputs; frontline staff developed informal workarounds, for example manually rechecking risk flags, when integration was unstable. |
| Operational value drives acceptance more than “AI novelty” | 22 (73.3%) | Value was framed as time saved, fewer cancellations, smoother throughput, reduced documentation time, and fewer coordination calls; improved flow, rather than headline clinical outcomes, was what made teams advocate for scale-up. |
| Professional identity, accountability, and override culture | 15 (50.0%) | Clinicians emphasized that responsibility stays with the human, AI is advisory; acceptance improved when override documentation was normalized and non-punitive, and when AI recommendations were framed as “support” rather than “instruction.” |

### Table 11 (p. 11) — Table 11. Joint display, qualitative themes mapped to quantitative signals

Cells found on the page: 0/0 (empty).



### Figure 1 (p. 3) — Figure 1. Quantitative sample flow diagram

Flow diagram showing quantitative sample selection.

### Figure 2 (p. 5) — Figure 2. Qualitative interview sampling flow

Flow diagram showing qualitative interview sampling process.

### Numbers stated in the text

- p. 3 ✓ “During the study period, 320 consecutive surgical cases and 30 completed staff interviews were analyzed.” — Study sample size.
- p. 4 ✓ “The quantitative sample comprised 352 surgical records assessed for eligibility; 32 were excluded due to age <18 years (n=8), cancelled or non-operative encounters (n=10), or missing core outcome data (n=14), leaving 320 for analysis (Figure 1).” — Sample selection and exclusion criteria.
- p. 4 ✓ “Cases were evenly split into pre-implementation (n=160) and post-implementation (n=160) cohorts.” — Sample cohort sizes.
- p. 5 ✓ “Of 42 staff approached, 32 consented, 2 did not complete interviews due to scheduling conflicts, leaving 30 completed interviews included in thematic analysis.” — Interview sample selection.
- p. 5 ✓ “The pre and post cohorts were broadly comparable, mean age 44.9 ± 12.9 vs 42.9 ± 13.9 years, BMI 28.0 ± 4.6 vs 28.5 ± 4.4 kg/m², with similar site distribution and gender mix, male 52.5% vs 51.9%.” — Baseline characteristics.
- p. 5 ✓ “ASA class was also stable, class II was most common, 44.4% vs 45.0%.” — Baseline ASA class distribution.
- p. 5 ✓ “The main shift was case urgency, elective cases fell slightly, 69.4% to 66.2%, urgent cases decreased, 28.1% to 19.4%, while emergencies rose markedly, 2.5% to 14.4%, and this difference was statistically significant, p=0.032.” — Case urgency shifts.
- p. 6 ✓ “General surgery and orthopedics remained the largest groups, 30.6% to 28.8% and 22.5% to 20.6%.” — Specialty case-mix changes.
- p. 6 ✓ “The most noticeable directional change was urology increasing from 7.5% to 13.1%, while “other” declined modestly, 11.2% to 9.4%.” — Specialty case-mix changes.
- p. 6 ✓ “AI-supported cases increased sharply from 43.8% (70/160) pre to 74.4% (119/160) post, p<0.001, with “not used” dropping from 56.2% to 25.6%.” — AI utilization rates.
- p. 6 ✓ “The primary use point shifted toward more perioperative embedding, pre-op planning rose from 17.5% to 32.5%, intra-op decision support from 7.5% to 11.9%, and post-op monitoring from 6.9% to 12.5%, all within an overall significant distribution change, p<0.001.” — Primary AI use points.
- p. 6 ✓ “Among AI-supported cases only, clinician adherence was similar, followed 68.6% to 73.9%, partially followed 15.7% to 15.1%, overrode 15.7% to 10.9%, with no significant difference, p=0.612.” — Clinician adherence to AI.
- p. 7 ✓ “Respondents linked to cases had a mean of about 9 years in practice in both periods, 9.0 ± 5.9 pre vs 9.1 ± 6.1 post.” — Staff respondent experience.
- p. 7 ✓ “Roles were balanced across time, surgeons were the largest group overall, 48.1%, followed by anesthesiologists, 20.0%, and OR nurses, 18.4%.” — Role distribution of respondents.
- p. 7 ✓ “The standout change was formal AI training, rising from 31.2% pre to 76.9% post, with “no training” dropping from 68.8% to 23.1%.” — Formal AI training adoption.
- p. 7 ✓ “All perception constructs improved post-implementation, with the largest gains in facilitating conditions, 2.99 ± 0.73 to 3.64 ± 0.71, and behavioral intention to use, 3.53 ± 0.75 to 4.06 ± 0.70, both p<0.001.” — Staff perception outcomes.
- p. 7 ✓ “Performance expectancy also increased meaningfully, 3.66 ± 0.71 to 4.07 ± 0.72, p<0.001, while effort expectancy rose more modestly, 3.52 ± 0.75 to 3.75 ± 0.72, p=0.005.” — Staff perception outcomes.
- p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance, each p<0.001.” — Staff perception outcome improvements.
- p. 7 ✓ “Operative time was slightly lower post, 116.0 ± 35.1 to 110.5 ± 36.4 minutes, but not significant, p=0.178.” — Operative time outcome.
- p. 7 ✓ “Length of stay decreased significantly, 4.57 ± 3.07 to 3.62 ± 2.32 days, p=0.002.” — Length of stay outcome.
- p. 7 ✓ “ICU admissions dropped substantially, 16.2% to 6.2%, p=0.008, while overall postoperative complications declined from 18.1% to 12.5% without statistical significance, p=0.214.” — ICU admission and complications outcomes.
- p. 7 ✓ “Readmissions trended down, 14.4% to 7.5%, borderline, p=0.073, and mortality was unchanged, 0.6% in both groups, p=1.” — Readmissions and mortality outcomes.
- p. 7 ✓ “Service-level throughput metrics improved post, same-day cancellations decreased from 8.0% to 5.5%, and median OR turnover time shortened from 42 to 36 minutes.” — Service throughput outcomes.
- p. 7 ✓ “For urgent cases, time from decision to incision improved from 210 to 175 minutes.” — Service metric outcome.
- p. 7 ✓ “Supporting processes also sped up, radiology turnaround improved from 5.8 to 4.2 hours, discharge summary completion from 18 to 12 hours, and antibiotic time-out compliance rose from 64% to 78%.” — Supporting process outcomes.
- p. 9 ✓ “A total of 28 safety events were logged, 8.75%, most were minor, 18 (5.62%), with fewer moderate, 8 (2.5%), and rare severe events, 2 (0.625%).” — Safety event occurrences.
- p. 9 ✓ “The most common event type was false positive alerts, 9 (2.81%).” — Common safety event type.
- p. 9 ✓ “Safety events per 100 AI-supported cases improved over time, from 4.5 at baseline to 2.2 by 6 months, suggesting better calibration, governance response, or user adaptation.” — Safety event trends.
- p. 9 ✓ “The interview sample was distributed across sites, Dubai 40.0%, Abu Dhabi 36.7%, Sharjah 23.3%.” — Interview site distribution.
- p. 9 ✓ “By role, consultant surgeons were most represented, 26.7%, followed by OR nurse leads, 20.0%, anesthesiologists, 16.7%, and IT or clinical informatics, 13.3%, with smaller inputs from ICU leads, radiology leads, and quality or administration.” — Interview role distribution.
- p. 9 ✓ “The most frequently cited themes were workflow fit, 86.7%, and alert fatigue, 80.0%, both describing very practical adoption barriers, wrong timing, extra clicks, too many notifications, and the need for severity-based routing.” — Qualitative theme prevalence.
- p. 9 ✓ “Governance visibility was also prominent, 76.7%, as was data quality and integration, 73.3%, and operational value, 73.3%, pointing to trust being earned through ownership, validation, and reliable interfaces, not “AI novelty.”” — Qualitative theme prevalence.
- p. 9 ✓ “Training and champions were mentioned by 70.0%, equity and representativeness by 63.3%, and the idea of treating AI like a clinical device with pause-and-review expectations by 60.0%, while multilingual documentation was a recurring technical barrier, 56.7%, and accountability culture, including non-punitive override documentation, was noted by 50.0%.” — Qualitative theme prevalence.
- p. 11 ✓ “AI-supported cases increased substantially from 43.8% pre-implementation to 74.4% post-implementation, and the dominant use-point moved toward pre- operative planning, consistent with current real-world deployment patterns where the earliest scalable gains tend to occur in risk stratification, pathway coordination, and decision preparation rather than in fully “intra-operative automation” [6,16,17].” — AI utilization shifts.
- p. 11 ✓ “Formal AI training rose from 31.2% to 76.9%, and all perception constructs improved, with particularly large gains in facilitating conditions and governance- related trust domains.” — Training and perception outcomes.

## c. The estimates mapped to the estimands

### E1 — In Surgical cases, Post-implementation versus Pre-implementation on AI-supported cases, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, row AI-supported cases - Yes | Unadjusted comparison | 160 | 43.8 |  | 160 | 74.4 |  | 320 |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “Yes \| 70 (43.8%) \| 119 (74.4%) \| <0.001” | p. 6 ✓ “AI-supported cases increased sharply from 43.8% (70/160) pre to 74.4% (119/160) post, p<0.001” |

*Why est_1 is the main estimate:* Main table reporting AI usage outcomes

### E2 — In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Pre-op planning, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 3, row Primary AI use point - Pre-op planning | Unadjusted comparison | 160 | 17.5 |  | 160 | 32.5 |  | 320 |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “Pre-op planning \| 28 (17.5%) \| 52 (32.5%) \| <0.001” | p. 6 ✓ “pre-op planning rose from 17.5% to 32.5%” |

*Why est_2 is the main estimate:* Main table reporting specific AI use endpoints

### E3 — In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Intra-op decision support, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, row Intra-op decision support | Unadjusted comparison | 160 | 7.5 |  | 160 | 11.9 |  | 320 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Intra-op decision support \| 12 (7.5%) \| 19 (11.9%) \|” | p. 6 ✓ “intra-op decision support from 7.5% to 11.9%” |

*Why est_3 is the main estimate:* Main table reporting specific AI use endpoints

### E4 — In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Post-op monitoring, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, row Post-op monitoring | Unadjusted comparison | 160 | 6.9 |  | 160 | 12.5 |  | 320 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Post-op monitoring \| 11 (6.9%) \| 20 (12.5%) \|” | p. 6 ✓ “and post-op monitoring from 6.9% to 12.5%” |

*Why est_4 is the main estimate:* Main table reporting specific AI use endpoints

### E5 — In Surgical cases, Post-implementation versus Pre-implementation on Primary AI use point: Admin/scheduling, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, row Admin/scheduling | Unadjusted comparison | 160 | 11.9 |  | 160 | 17.5 |  | 320 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Admin/scheduling \| 19 (11.9%) \| 28 (17.5%) \|” |  |

*Why est_5 is the main estimate:* Main table reporting specific AI use endpoints

### E6 — In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Followed, for AI-supported cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, row Followed (AI cases only) | Unadjusted comparison | 70 | 68.6 |  | 119 | 73.9 |  | 189 |  |  |  |  |  |  | 0.612 | 0.612 |  |  | p. 6 ✓ “Followed (AI cases only) \| 48/70 (68.6%) \| 88/119 (73.9%) \| 0.612” | p. 6 ✓ “Among AI-supported cases only, clinician adherence was similar, followed 68.6% to 73.9%, partially followed 15.7% to 15.1%, overrode 15.7% to 10.9%, with no significant difference, p=0.612.” |

*Why est_6 is the main estimate:* Main table reporting clinician adherence outcomes

### E7 — In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Partially followed, for AI-supported cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, row Partially followed (AI cases only) | Unadjusted comparison | 70 | 15.7 |  | 119 | 15.1 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Partially followed (AI cases only) \| 11/70 (15.7%) \| 18/119 (15.1%) \|” | p. 6 ✓ “Among AI-supported cases only, clinician adherence was similar, followed 68.6% to 73.9%, partially followed 15.7% to 15.1%, overrode 15.7% to 10.9%, with no significant difference, p=0.612.” |

*Why est_7 is the main estimate:* Main table reporting clinician adherence outcomes

### E8 — In Surgical cases, Post-implementation versus Pre-implementation on Clinician action: Overrode, for AI-supported cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, row Overrode (AI cases only) | Unadjusted comparison | 70 | 15.7 |  | 119 | 10.9 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Overrode (AI cases only) \| 11/70 (15.7%) \| 13/119 (10.9%) \|” | p. 6 ✓ “Among AI-supported cases only, clinician adherence was similar, followed 68.6% to 73.9%, partially followed 15.7% to 15.1%, overrode 15.7% to 10.9%, with no significant difference, p=0.612.” |

*Why est_8 is the main estimate:* Main table reporting clinician adherence outcomes

### E9 — In Surgical cases, Post-implementation versus Pre-implementation on Operative time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 6, row Operative time (min), mean ± SD | Unadjusted comparison | 160 | 116.0 | 35.1 | 160 | 110.5 | 36.4 | 320 |  |  |  |  |  |  | 0.178 | 0.178 |  |  | p. 7 ✓ “Operative time (min), mean ± SD \| 116.0 ± 35.1 \| 110.5 ± 36.4 \| 0.178” | p. 7 ✓ “Operative time was slightly lower post, 116.0 ± 35.1 to 110.5 ± 36.4 minutes, but not significant, p=0.178.” |

*Why est_9 is the main estimate:* Main table reporting clinical outcomes

### E10 — In Surgical cases, Post-implementation versus Pre-implementation on Length of stay, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 6, row Length of stay (days), mean ± SD | Unadjusted comparison | 160 | 4.57 | 3.07 | 160 | 3.62 | 2.32 | 320 |  |  |  |  |  |  | 0.002 | 0.002 |  |  | p. 7 ✓ “Length of stay (days), mean ± SD \| 4.57 ± 3.07 \| 3.62 ± 2.32 \| 0.002” | p. 7 ✓ “Length of stay decreased significantly, 4.57 ± 3.07 to 3.62 ± 2.32 days, p=0.002.” |

*Why est_10 is the main estimate:* Main table reporting clinical outcomes

### E11 — In Surgical cases, Post-implementation versus Pre-implementation on Any postoperative complication, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 6, row Any postoperative complication, n (%) | Unadjusted comparison | 160 | 18.1 |  | 160 | 12.5 |  | 320 |  |  |  |  |  |  | 0.214 | 0.214 |  |  | p. 7 ✓ “Any postoperative complication, n (%) \| 29 (18.1%) \| 20 (12.5%) \| 0.214” | p. 7 ✓ “overall postoperative complications declined from 18.1% to 12.5% without statistical significance, p=0.214.” |

*Why est_11 is the main estimate:* Main table reporting clinical outcomes

### E12 — In Surgical cases, Post-implementation versus Pre-implementation on ICU admission, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 6, row ICU admission, n (%) | Unadjusted comparison | 160 | 16.2 |  | 160 | 6.2 |  | 320 |  |  |  |  |  |  | 0.008 | 0.008 |  |  | p. 7 ✓ “ICU admission, n (%) \| 26 (16.2%) \| 10 (6.2%) \| 0.008” | p. 7 ✓ “ICU admissions dropped substantially, 16.2% to 6.2%, p=0.008” |

*Why est_12 is the main estimate:* Main table reporting clinical outcomes

### E13 — In Surgical cases, Post-implementation versus Pre-implementation on 30-day readmission, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 6, row 30-day readmission, n (%) | Unadjusted comparison | 160 | 14.4 |  | 160 | 7.5 |  | 320 |  |  |  |  |  |  | 0.073 | 0.073 |  |  | p. 7 ✓ “30-day readmission, n (%) \| 23 (14.4%) \| 12 (7.5%) \| 0.073” | p. 7 ✓ “Readmissions trended down, 14.4% to 7.5%, borderline, p=0.073” |

*Why est_13 is the main estimate:* Main table reporting clinical outcomes

### E14 — In Surgical cases, Post-implementation versus Pre-implementation on In-hospital mortality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 6, row In-hospital mortality, n (%) | Unadjusted comparison | 160 | 0.6 |  | 160 | 0.6 |  | 320 |  |  |  |  |  |  | 1.0 | 1 |  |  | p. 7 ✓ “In-hospital mortality, n (%) \| 1 (0.6%) \| 1 (0.6%) \| 1” | p. 7 ✓ “mortality was unchanged, 0.6% in both groups, p=1.” |

*Why est_14 is the main estimate:* Main table reporting clinical outcomes

### E15 — In Staff responses, Post-implementation versus Pre-implementation on Formal AI training completed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 4, row Formal AI training completed - Yes | Unadjusted comparison | 160 | 31.2 |  | 160 | 76.9 |  | 320 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Yes \| 173 (54.1%) \| 50 (31.2%) \| 123 (76.9%)” | p. 7 ✓ “The standout change was formal AI training, rising from 31.2% pre to 76.9% post” |

*Why est_15 is the main estimate:* Main table reporting staff readiness

### E16 — In Staff responses, Post-implementation versus Pre-implementation on Performance expectancy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 5, row Performance expectancy | Unadjusted comparison |  | 3.66 | 0.71 |  | 4.07 | 0.72 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Performance expectancy \| 3.66 ± 0.71 \| 4.07 ± 0.72 \| <0.001” | p. 7 ✓ “Performance expectancy also increased meaningfully, 3.66 ± 0.71 to 4.07 ± 0.72, p<0.001” |

*Why est_16 is the main estimate:* Main table reporting staff perception outcomes

### E17 — In Staff responses, Post-implementation versus Pre-implementation on Effort expectancy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 5, row Effort expectancy | Unadjusted comparison |  | 3.52 | 0.75 |  | 3.75 | 0.72 |  |  |  |  |  |  |  | 0.005 | 0.005 |  |  | p. 7 ✓ “Effort expectancy \| 3.52 ± 0.75 \| 3.75 ± 0.72 \| 0.005” | p. 7 ✓ “while effort expectancy rose more modestly, 3.52 ± 0.75 to 3.75 ± 0.72, p=0.005.” |

*Why est_17 is the main estimate:* Main table reporting staff perception outcomes

### E18 — In Staff responses, Post-implementation versus Pre-implementation on Facilitating conditions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 5, row Facilitating conditions | Unadjusted comparison |  | 2.99 | 0.73 |  | 3.64 | 0.71 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Facilitating conditions \| 2.99 ± 0.73 \| 3.64 ± 0.71 \| <0.001” | p. 7 ✓ “All perception constructs improved post-implementation, with the largest gains in facilitating conditions, 2.99 ± 0.73 to 3.64 ± 0.71, and behavioral intention to use, 3.53 ± 0.75 to 4.06 ± 0.70, both p<0.001.” |

*Why est_18 is the main estimate:* Main table reporting staff perception outcomes

### E19 — In Staff responses, Post-implementation versus Pre-implementation on Trust, safety, governance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 5, row Trust, safety, governance | Unadjusted comparison |  | 3.18 | 0.77 |  | 3.62 | 0.67 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Trust, safety, governance \| 3.18 ± 0.77 \| 3.62 ± 0.67 \| <0.001” | p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance, each p<0.001.” |

*Why est_19 is the main estimate:* Main table reporting staff perception outcomes

### E20 — In Staff responses, Post-implementation versus Pre-implementation on Privacy and ethics, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 5, row Privacy and ethics | Unadjusted comparison |  | 3.03 | 0.81 |  | 3.52 | 0.72 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Privacy and ethics \| 3.03 ± 0.81 \| 3.52 ± 0.72 \| <0.001” | p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance, each p<0.001.” |

*Why est_20 is the main estimate:* Main table reporting staff perception outcomes

### E21 — In Staff responses, Post-implementation versus Pre-implementation on Behavioral intention to use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 5, row Behavioral intention to use | Unadjusted comparison |  | 3.53 | 0.75 |  | 4.06 | 0.7 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Behavioral intention to use \| 3.53 ± 0.75 \| 4.06 ± 0.70 \| <0.001” | p. 7 ✓ “All perception constructs improved post-implementation, with the largest gains in facilitating conditions, 2.99 ± 0.73 to 3.64 ± 0.71, and behavioral intention to use, 3.53 ± 0.75 to 4.06 ± 0.70, both p<0.001.” |

*Why est_21 is the main estimate:* Main table reporting staff perception outcomes

### E22 — In Staff responses, Post-implementation versus Pre-implementation on Perceived impact on team and work, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 5, row Perceived impact on team and work | Unadjusted comparison |  | 3.27 | 0.76 |  | 3.78 | 0.67 |  |  |  |  |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Perceived impact on team and work \| 3.27 ± 0.76 \| 3.78 ± 0.67 \| <0.001” | p. 7 ✓ “Trust, safety, governance, privacy and ethics, and perceived team impact all improved with strong significance, each p<0.001.” |

*Why est_22 is the main estimate:* Main table reporting staff perception outcomes

### E23 — In Aggregate service metrics, Post-implementation versus Pre-implementation on Same-day cancellation rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 7, row Same-day cancellation rate | Unadjusted comparison |  | 8.0 |  |  | 5.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Same-day cancellation rate \| 8.00% \| 5.50%” | p. 7 ✓ “same-day cancellations decreased from 8.0% to 5.5%” |

*Why est_23 is the main estimate:* Main table reporting service metrics

### E24 — In Aggregate service metrics, Post-implementation versus Pre-implementation on OR turnover time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 7, row OR turnover time, median | Unadjusted comparison |  | 42.0 |  |  | 36.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “OR turnover time, median \| 42 min \| 36 min” | p. 7 ✓ “median OR turnover time shortened from 42 to 36 minutes.” |

*Why est_24 is the main estimate:* Main table reporting service metrics

### E25 — In Aggregate service metrics, Post-implementation versus Pre-implementation on Time from decision to incision for urgent cases, for Urgent cases.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 7, row Time from decision to incision for urgent cases, median | Unadjusted comparison |  | 210.0 |  |  | 175.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Time from decision to incision for urgent cases, median \| 210 min \| 175 min” | p. 7 ✓ “For urgent cases, time from decision to incision improved from 210 to 175 minutes.” |

*Why est_25 is the main estimate:* Main table reporting service metrics

### E26 — In Aggregate service metrics, Post-implementation versus Pre-implementation on Radiology report turnaround time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 7, row Radiology report turnaround time, median | Unadjusted comparison |  | 5.8 |  |  | 4.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Radiology report turnaround time, median \| 5.8 h \| 4.2 h” | p. 7 ✓ “radiology turnaround improved from 5.8 to 4.2 hours” |

*Why est_26 is the main estimate:* Main table reporting service metrics

### E27 — In Aggregate service metrics, Post-implementation versus Pre-implementation on Discharge summary completion time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 7, row Discharge summary completion time, median | Unadjusted comparison |  | 18.0 |  |  | 12.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Discharge summary completion time, median \| 18 h \| 12 h” | p. 7 ✓ “discharge summary completion from 18 to 12 hours” |

*Why est_27 is the main estimate:* Main table reporting service metrics

### E28 — In Aggregate service metrics, Post-implementation versus Pre-implementation on Antibiotic stewardship time-out compliance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 7, row Antibiotic stewardship time-out compliance | Unadjusted comparison |  | 64.0 |  |  | 78.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Antibiotic stewardship time-out compliance \| 64% \| 78%” | p. 7 ✓ “antibiotic time-out compliance rose from 64% to 78%.” |

*Why est_28 is the main estimate:* Main table reporting service metrics

### E29 — In Safety events tracking, 6 months versus Baseline on Safety events per 100 AI-supported cases, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 8, row Safety events per 100 AI-supported cases baseline to 6 months | Unadjusted comparison |  | 4.5 |  |  | 2.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Safety events per 100 AI-supported cases baseline to 6 months \|  \| 4.5 to 2.2” | p. 9 ✓ “Safety events per 100 AI-supported cases improved over time, from 4.5 at baseline to 2.2 by 6 months” |

*Why est_29 is the main estimate:* Main table reporting safety metrics

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "quasi_experiment" (p. 1 ✓) |
| identification_strategy | "pre_post" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data"] (p. 1 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | null |
| sample_size | 320 (p. 1 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study analyzes a pre-post implementation of AI workflow tools. Outcomes span patient clinical metrics, staff survey responses, and service-level data." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Surgical cases" |
| task_label | null (p. 1 ✗) |
| soc_major_group | "29" (p. 7 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "co_present" (p. 5 ✓) |
| task_notes | "Entry measures outcomes associated with consecutive surgical cases, primarily patient-level clinical metrics." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-implementation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "consecutive adult surgical cases" (p. 1 ✓) |
| sample_population_type | "recipients" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "Routine care before full AI implementation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-implementation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "consecutive adult surgical cases" (p. 1 ✓) |
| sample_population_type | "recipients" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "AI-enabled perioperative decision-support and workflow tools embedded into routine workflows" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI-enabled perioperative tools" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Staff responses" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "29" (p. 7 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Entry for staff perceptions collected via 1-5 Likert scales." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-implementation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "staff respondent profile linked to cases" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "Routine care before full AI implementation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-implementation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "staff respondent profile linked to cases" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "AI-enabled perioperative decision-support and workflow tools embedded into routine workflows" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI-enabled perioperative tools" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Aggregate service metrics" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Programmatic analysis measuring system-level outcomes (e.g. cancellation rates)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-implementation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "theatre and hospital systems" (p. 4 ✓) |
| sample_population_type | "other" [proposed: hospital operations] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "Routine care before full AI implementation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-implementation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "theatre and hospital systems" (p. 4 ✓) |
| sample_population_type | "other" [proposed: hospital operations] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | 160 (p. 4 ✓) |
| arm_description | "AI-enabled perioperative decision-support and workflow tools embedded into routine workflows" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI-enabled perioperative tools" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Safety events tracking" |
| task_label | null (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Programmatic analysis measuring safety event rates." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline" |
| is_baseline | true |
| control_type | "other" (p. 9 ✓) |
| sample_population | "AI-supported cases" (p. 9 ✓) |
| sample_population_type | "other" [proposed: AI-supported cases] (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Early period of AI use" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI-enabled perioperative tools" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "6 months" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "AI-supported cases" (p. 9 ✓) |
| sample_population_type | "other" [proposed: AI-supported cases] (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Arab Emirates"] (p. 5 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "6 months of AI use" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "AI-enabled perioperative tools" (p. 3 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

4 task(s), 8 arm(s), 58 result row(s) (29 reference-arm rows, 58 marked main). Quotes found: 205/206.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | AI-supported cases | full sample |  | reference | ✓ | 160 | 43.8 |  |  |  |  | Table 3, row AI-supported cases - Yes |
| T1 | T1 | C | AI-supported cases | full sample |  | main | ✓ | 160 | 74.4 |  |  |  | <0.001 | Table 3, row AI-supported cases - Yes |
| T1 | C |  | Primary AI use point: Pre-op planning | full sample |  | reference | ✓ | 160 | 17.5 |  |  |  |  | Table 3, row Primary AI use point - Pre-op planning |
| T1 | T1 | C | Primary AI use point: Pre-op planning | full sample |  | main | ✓ | 160 | 32.5 |  |  |  | <0.001 | Table 3, row Primary AI use point - Pre-op planning |
| T1 | C |  | Primary AI use point: Intra-op decision support | full sample |  | reference | ✓ | 160 | 7.5 |  |  |  |  | Table 3, row Intra-op decision support |
| T1 | T1 | C | Primary AI use point: Intra-op decision support | full sample |  | main | ✓ | 160 | 11.9 |  |  |  |  | Table 3, row Intra-op decision support |
| T1 | C |  | Primary AI use point: Post-op monitoring | full sample |  | reference | ✓ | 160 | 6.9 |  |  |  |  | Table 3, row Post-op monitoring |
| T1 | T1 | C | Primary AI use point: Post-op monitoring | full sample |  | main | ✓ | 160 | 12.5 |  |  |  |  | Table 3, row Post-op monitoring |
| T1 | C |  | Primary AI use point: Admin/scheduling | full sample |  | reference | ✓ | 160 | 11.9 |  |  |  |  | Table 3, row Admin/scheduling |
| T1 | T1 | C | Primary AI use point: Admin/scheduling | full sample |  | main | ✓ | 160 | 17.5 |  |  |  |  | Table 3, row Admin/scheduling |
| T1 | C |  | Clinician action: Followed | AI-supported cases |  | reference | ✓ | 70 | 68.6 |  |  |  |  | Table 3, row Followed (AI cases only) |
| T1 | T1 | C | Clinician action: Followed | AI-supported cases |  | main | ✓ | 119 | 73.9 |  |  |  | 0.612 | Table 3, row Followed (AI cases only) |
| T1 | C |  | Clinician action: Partially followed | AI-supported cases |  | reference | ✓ | 70 | 15.7 |  |  |  |  | Table 3, row Partially followed (AI cases only) |
| T1 | T1 | C | Clinician action: Partially followed | AI-supported cases |  | main | ✓ | 119 | 15.1 |  |  |  |  | Table 3, row Partially followed (AI cases only) |
| T1 | C |  | Clinician action: Overrode | AI-supported cases |  | reference | ✓ | 70 | 15.7 |  |  |  |  | Table 3, row Overrode (AI cases only) |
| T1 | T1 | C | Clinician action: Overrode | AI-supported cases |  | main | ✓ | 119 | 10.9 |  |  |  |  | Table 3, row Overrode (AI cases only) |
| T1 | C |  | Operative time | full sample |  | reference | ✓ | 160 | 116.0 | 35.1 |  |  |  | Table 6, row Operative time (min), mean ± SD |
| T1 | T1 | C | Operative time | full sample |  | main | ✓ | 160 | 110.5 | 36.4 |  |  | 0.178 | Table 6, row Operative time (min), mean ± SD |
| T1 | C |  | Length of stay | full sample |  | reference | ✓ | 160 | 4.57 | 3.07 |  |  |  | Table 6, row Length of stay (days), mean ± SD |
| T1 | T1 | C | Length of stay | full sample |  | main | ✓ | 160 | 3.62 | 2.32 |  |  | 0.002 | Table 6, row Length of stay (days), mean ± SD |
| T1 | C |  | Any postoperative complication | full sample |  | reference | ✓ | 160 | 18.1 |  |  |  |  | Table 6, row Any postoperative complication, n (%) |
| T1 | T1 | C | Any postoperative complication | full sample |  | main | ✓ | 160 | 12.5 |  |  |  | 0.214 | Table 6, row Any postoperative complication, n (%) |
| T1 | C |  | ICU admission | full sample |  | reference | ✓ | 160 | 16.2 |  |  |  |  | Table 6, row ICU admission, n (%) |
| T1 | T1 | C | ICU admission | full sample |  | main | ✓ | 160 | 6.2 |  |  |  | 0.008 | Table 6, row ICU admission, n (%) |
| T1 | C |  | 30-day readmission | full sample |  | reference | ✓ | 160 | 14.4 |  |  |  |  | Table 6, row 30-day readmission, n (%) |
| T1 | T1 | C | 30-day readmission | full sample |  | main | ✓ | 160 | 7.5 |  |  |  | 0.073 | Table 6, row 30-day readmission, n (%) |
| T1 | C |  | In-hospital mortality | full sample |  | reference | ✓ | 160 | 0.6 |  |  |  |  | Table 6, row In-hospital mortality, n (%) |
| T1 | T1 | C | In-hospital mortality | full sample |  | main | ✓ | 160 | 0.6 |  |  |  | 1.0 | Table 6, row In-hospital mortality, n (%) |
| T2 | C |  | Formal AI training completed | full sample |  | reference | ✓ | 160 | 31.2 |  |  |  |  | Table 4, row Formal AI training completed - Yes |
| T2 | T1 | C | Formal AI training completed | full sample |  | main | ✓ | 160 | 76.9 |  |  |  |  | Table 4, row Formal AI training completed - Yes |
| T2 | C |  | Performance expectancy | full sample |  | reference | ✓ |  | 3.66 | 0.71 |  |  |  | Table 5, row Performance expectancy |
| T2 | T1 | C | Performance expectancy | full sample |  | main | ✓ |  | 4.07 | 0.72 |  |  | <0.001 | Table 5, row Performance expectancy |
| T2 | C |  | Effort expectancy | full sample |  | reference | ✓ |  | 3.52 | 0.75 |  |  |  | Table 5, row Effort expectancy |
| T2 | T1 | C | Effort expectancy | full sample |  | main | ✓ |  | 3.75 | 0.72 |  |  | 0.005 | Table 5, row Effort expectancy |
| T2 | C |  | Facilitating conditions | full sample |  | reference | ✓ |  | 2.99 | 0.73 |  |  |  | Table 5, row Facilitating conditions |
| T2 | T1 | C | Facilitating conditions | full sample |  | main | ✓ |  | 3.64 | 0.71 |  |  | <0.001 | Table 5, row Facilitating conditions |
| T2 | C |  | Trust, safety, governance | full sample |  | reference | ✓ |  | 3.18 | 0.77 |  |  |  | Table 5, row Trust, safety, governance |
| T2 | T1 | C | Trust, safety, governance | full sample |  | main | ✓ |  | 3.62 | 0.67 |  |  | <0.001 | Table 5, row Trust, safety, governance |
| T2 | C |  | Privacy and ethics | full sample |  | reference | ✓ |  | 3.03 | 0.81 |  |  |  | Table 5, row Privacy and ethics |
| T2 | T1 | C | Privacy and ethics | full sample |  | main | ✓ |  | 3.52 | 0.72 |  |  | <0.001 | Table 5, row Privacy and ethics |
| T2 | C |  | Behavioral intention to use | full sample |  | reference | ✓ |  | 3.53 | 0.75 |  |  |  | Table 5, row Behavioral intention to use |
| T2 | T1 | C | Behavioral intention to use | full sample |  | main | ✓ |  | 4.06 | 0.7 |  |  | <0.001 | Table 5, row Behavioral intention to use |
| T2 | C |  | Perceived impact on team and work | full sample |  | reference | ✓ |  | 3.27 | 0.76 |  |  |  | Table 5, row Perceived impact on team and work |
| T2 | T1 | C | Perceived impact on team and work | full sample |  | main | ✓ |  | 3.78 | 0.67 |  |  | <0.001 | Table 5, row Perceived impact on team and work |
| T3 | C |  | Same-day cancellation rate | full sample |  | reference | ✓ |  | 8.0 |  |  |  |  | Table 7, row Same-day cancellation rate |
| T3 | T1 | C | Same-day cancellation rate | full sample |  | main | ✓ |  | 5.5 |  |  |  |  | Table 7, row Same-day cancellation rate |
| T3 | C |  | OR turnover time | full sample |  | reference | ✓ |  | 42.0 |  |  |  |  | Table 7, row OR turnover time, median |
| T3 | T1 | C | OR turnover time | full sample |  | main | ✓ |  | 36.0 |  |  |  |  | Table 7, row OR turnover time, median |
| T3 | C |  | Time from decision to incision for urgent cases | Urgent cases |  | reference | ✓ |  | 210.0 |  |  |  |  | Table 7, row Time from decision to incision for urgent cases, median |
| T3 | T1 | C | Time from decision to incision for urgent cases | Urgent cases |  | main | ✓ |  | 175.0 |  |  |  |  | Table 7, row Time from decision to incision for urgent cases, median |
| T3 | C |  | Radiology report turnaround time | full sample |  | reference | ✓ |  | 5.8 |  |  |  |  | Table 7, row Radiology report turnaround time, median |
| T3 | T1 | C | Radiology report turnaround time | full sample |  | main | ✓ |  | 4.2 |  |  |  |  | Table 7, row Radiology report turnaround time, median |
| T3 | C |  | Discharge summary completion time | full sample |  | reference | ✓ |  | 18.0 |  |  |  |  | Table 7, row Discharge summary completion time, median |
| T3 | T1 | C | Discharge summary completion time | full sample |  | main | ✓ |  | 12.0 |  |  |  |  | Table 7, row Discharge summary completion time, median |
| T3 | C |  | Antibiotic stewardship time-out compliance | full sample |  | reference | ✓ |  | 64.0 |  |  |  |  | Table 7, row Antibiotic stewardship time-out compliance |
| T3 | T1 | C | Antibiotic stewardship time-out compliance | full sample |  | main | ✓ |  | 78.0 |  |  |  |  | Table 7, row Antibiotic stewardship time-out compliance |
| T4 | C2 |  | Safety events per 100 AI-supported cases | full sample |  | reference | ✓ |  | 4.5 |  |  |  |  | Table 8, row Safety events per 100 AI-supported cases baseline to 6 months |
| T4 | T2 | C2 | Safety events per 100 AI-supported cases | full sample |  | main | ✓ |  | 2.2 |  |  |  |  | Table 8, row Safety events per 100 AI-supported cases baseline to 6 months |

### Checks: 1 failing, 77 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "AI-enabled perioperative decision-support and workflow tools embedded into routine workflows"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 160 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 320 is on the cited page but not in the quote
- **warn** `tasks[3].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[est_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Intra-op decision support', 'page': 6}
- **warn** `estimates[est_4]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Post-op monitoring', 'page': 6}
- **warn** `estimates[est_5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Admin/scheduling', 'page': 6}
- **warn** `estimates[est_6]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Followed (AI cases only)', 'page': 6}
- **warn** `estimates[est_7]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Partially followed (AI cases only)', 'page': 6}
- **warn** `estimates[est_8]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': None, 'row': 'Overrode (AI cases only)', 'page': 6}
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[7]` exhibit_row_unreferenced: row “Clinician action” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[8]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[9]` exhibit_row_unreferenced: row “” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Category” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Pre (n=160) n (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “Post (n=160) n (%)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “Years in practice, mean ± SD” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “Role” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[3]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 4 of 4; outcomes 29 of 29
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 29 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 9/16, arms 59/64
- design cells over 0 runs and the primary: 74 agree, 15 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data', 'worker_household_survey') by 2 of 3 readings; also ('private_admin_data',) (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[2].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[2].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[3].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also recipients (1)
- `tasks[3].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also recipients (1)
- `tasks[3].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
