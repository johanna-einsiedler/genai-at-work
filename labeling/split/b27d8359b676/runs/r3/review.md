# Split extraction, a trial — Generative AI and Physician Productivity (b27d8359b676)

Four passes run 2026-11-17 11:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 34,599 input and 8,126 output tokens, about $0.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Outpatient clinical documentation | Providers conducting outpatient clinical encounters and completing EHR documentation. | 2,094 providers (physicians, advanced practice providers, residents/fellows) in a large East Coast healthcare system | p. 7 ✓ “Our empirical setting is a large East Coast healthcare system that implemented an ambient AI documentation tool across a broad set of outpatient clinics.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Never-treated / Not-yet-treated) | Standard manual clinical documentation without ambient AI. | Providers who never adopted the tool, plus pre-adoption periods of adopters. | 1692 | p. 15 ✓ “a control group of 1,692 providers who never adopted the tool during the study window.” | p. 15 ✓ “This approach compares newly treated providers against a control group of 1,692 providers who never adopted the tool during the study window.” |
| T1 | T1 |  |  | Ambient AI tool | An ambient AI documentation tool that passively listens to patient-provider encounters and automatically generates a structured draft clinical note. | Providers who adopted the AI tool during the observation window. | 402 | p. 12 ✓ “The total study population consists of N=2,094 providers, of whom 402 adopted the AI tool during the observation window.” | p. 12 ✓ “The total study population consists of N=2,094 providers, of whom 402 adopted the AI tool during the observation window.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | NoteTime | log minutes | down | performance | duration | productivity_time | worker | Monthly minutes spent on clinical note documentation, extracted from the EHR system logs. | p. 15 ✓ “Our primary dependent variable is the log-transformed monthly documentation time (log(NoteTime)).” |
| O2 | SystemTime | log minutes | down | performance | duration | productivity_time | worker | Monthly minutes spent active within the EHR system. | p. 3 ✓ “we evaluate outcomes that map directly to core operational constructs: time spent on note activities, total time in the EHR, after-hours documentation, and productivity measures tied to reimbursement, specifically relative value units (RVUs) and patient charges.” |
| O3 | PajamaTime | log minutes | down | performance | duration | productivity_time | worker | Monthly minutes spent in the EHR outside of standard clinical hours. | p. 3 ✓ “we evaluate outcomes that map directly to core operational constructs: time spent on note activities, total time in the EHR, after-hours documentation, and productivity measures tied to reimbursement, specifically relative value units (RVUs) and patient charges.” |
| O4 | RVU | log RVUs | up | performance | output_count | productivity_time | worker | Monthly total Relative Value Units (RVUs) generated. | p. 3 ✓ “we evaluate outcomes that map directly to core operational constructs: time spent on note activities, total time in the EHR, after-hours documentation, and productivity measures tied to reimbursement, specifically relative value units (RVUs) and patient charges.” |
| O5 | Charges | log dollars | up | performance | other | other | worker | Monthly clinical charges billed by the provider. | p. 3 ✓ “we evaluate outcomes that map directly to core operational constructs: time spent on note activities, total time in the EHR, after-hours documentation, and productivity measures tied to reimbursement, specifically relative value units (RVUs) and patient charges.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample | Simple Aggregate | ai_vs_no_ai |  | Table 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Simple Aggregate | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E2 | T1 | T1 vs C | O1 | Full sample | Group Aggregate | ai_vs_no_ai |  | Table 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Group Aggregate | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E3 | T1 | T1 vs C | O1 | Full sample | Dynamic Aggregate | ai_vs_no_ai |  | Table 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Dynamic Aggregate | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E4 | T1 | T1 vs C | O1 | Full sample | Month -14 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -14 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E5 | T1 | T1 vs C | O1 | Full sample | Month -13 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -13 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E6 | T1 | T1 vs C | O1 | Full sample | Month -12 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -12 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E7 | T1 | T1 vs C | O1 | Full sample | Month -11 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -11 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E8 | T1 | T1 vs C | O1 | Full sample | Month -10 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -10 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E9 | T1 | T1 vs C | O1 | Full sample | Month -9 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -9 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E10 | T1 | T1 vs C | O1 | Full sample | Month -8 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -8 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E11 | T1 | T1 vs C | O1 | Full sample | Month -7 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -7 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E12 | T1 | T1 vs C | O1 | Full sample | Month -6 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -6 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E13 | T1 | T1 vs C | O1 | Full sample | Month -5 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -5 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E14 | T1 | T1 vs C | O1 | Full sample | Month -4 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -4 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E15 | T1 | T1 vs C | O1 | Full sample | Month -3 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -3 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E16 | T1 | T1 vs C | O1 | Full sample | Month -2 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -2 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E17 | T1 | T1 vs C | O1 | Full sample | Month -1 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -1 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E18 | T1 | T1 vs C | O1 | Full sample | Month 0 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 0 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E19 | T1 | T1 vs C | O1 | Full sample | Month 1 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 1 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E20 | T1 | T1 vs C | O1 | Full sample | Month 2 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 2 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E21 | T1 | T1 vs C | O1 | Full sample | Month 3 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 3 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E22 | T1 | T1 vs C | O1 | Full sample | Month 4 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 4 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E23 | T1 | T1 vs C | O1 | Full sample | Month 5 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 5 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E24 | T1 | T1 vs C | O1 | Full sample | Month 6 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 6 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E25 | T1 | T1 vs C | O1 | Full sample | Month 7 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 7 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E26 | T1 | T1 vs C | O1 | Full sample | Month 8 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 8 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E27 | T1 | T1 vs C | O1 | Full sample | Month 9 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 9 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E28 | T1 | T1 vs C | O1 | Full sample | Month 10 | ai_vs_no_ai |  | Table 4, Figure 3 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 10 | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E29 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E30 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on SystemTime, for Full sample | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E31 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on PajamaTime, for Full sample | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E32 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on RVU, for Full sample | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E33 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on Charges, for Full sample | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E34 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample | p. 20 ✓ “We evaluate the functional relationship between utilization intensity and documentation time using two complementary approaches... As shown in Figure 4(a)” |
| E35 | T1 | T1 vs C | O1 | Utilization quartile 0-13% |  | ai_vs_no_ai |  | Figure 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 0-13% | p. 20 ✓ “we also estimate a discretized specification where utilization is binned into quartiles. As illustrated in Figure 4(b)” |
| E36 | T1 | T1 vs C | O1 | Utilization quartile 13-42% |  | ai_vs_no_ai |  | Figure 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 13-42% | p. 20 ✓ “we also estimate a discretized specification where utilization is binned into quartiles. As illustrated in Figure 4(b)” |
| E37 | T1 | T1 vs C | O1 | Utilization quartile 42-68% |  | ai_vs_no_ai |  | Figure 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 42-68% | p. 20 ✓ “we also estimate a discretized specification where utilization is binned into quartiles. As illustrated in Figure 4(b)” |
| E38 | T1 | T1 vs C | O1 | Utilization quartile 68-100% |  | ai_vs_no_ai |  | Figure 4 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 68-100% | p. 20 ✓ “we also estimate a discretized specification where utilization is binned into quartiles. As illustrated in Figure 4(b)” |
| E39 | T1 | T1 vs C | O1 | Experience 10-19 years vs 0-9 years |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 10-19 years vs 0-9 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E40 | T1 | T1 vs C | O1 | Experience 20-29 years vs 0-9 years |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 20-29 years vs 0-9 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E41 | T1 | T1 vs C | O1 | Experience 30-65 years vs 0-9 years |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 30-65 years vs 0-9 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E42 | T1 | T1 vs C | O1 | Proficiency Moderate vs Low |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency Moderate vs Low | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E43 | T1 | T1 vs C | O1 | Proficiency High vs Low |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency High vs Low | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E44 | T1 | T1 vs C | O1 | Physician vs APP |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Physician vs APP | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E45 | T1 | T1 vs C | O1 | Resident/Fellow vs APP |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Resident/Fellow vs APP | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E46 | T1 | T1 vs C | O1 | Primary Care vs Non-Primary Care |  | interaction |  | Table 6 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Primary Care vs Non-Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E47 | T1 | T1 vs C | O1 | Experience 0-9 years |  | ai_vs_no_ai |  | Table 6, Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 0-9 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E48 | T1 | T1 vs C | O1 | Experience 10-19 years |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 10-19 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E49 | T1 | T1 vs C | O1 | Experience 20-29 years |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 20-29 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E50 | T1 | T1 vs C | O1 | Experience 30-65 years |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 30-65 years | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E51 | T1 | T1 vs C | O1 | Low Proficiency |  | ai_vs_no_ai |  | Table 6, Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Low Proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E52 | T1 | T1 vs C | O1 | Moderate Proficiency |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Moderate Proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E53 | T1 | T1 vs C | O1 | High Proficiency |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for High Proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E54 | T1 | T1 vs C | O1 | Advanced Practice Provider |  | ai_vs_no_ai |  | Table 6, Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Advanced Practice Provider | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E55 | T1 | T1 vs C | O1 | Physician |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Physician | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E56 | T1 | T1 vs C | O1 | Resident/Fellow |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Resident/Fellow | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E57 | T1 | T1 vs C | O1 | Non-Primary Care |  | ai_vs_no_ai |  | Table 6, Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Non-Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E58 | T1 | T1 vs C | O1 | Primary Care |  | ai_vs_no_ai |  | Figure 5 | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |

## b. The exhibits as printed

### Table 1 (p. 14) — Summary of the categorical variables

Cells found on the page: 19/19 (table_cells).

| Category | Proportion |
|---|---|
| Gender |  |
| Female | 39% |
| Male | 39% |
| NA | 23% |
| Provider Type |  |
| APP | 20% |
| Physician | 72% |
| Residents and Fellows | 7.8% |
| Primary Care |  |
| FALSE | 66% |
| TRUE | 11% |
| NA | 23% |
| Specialty |  |
| Cardiology | 7.3% |
| Family Medicine | 8.7% |
| Gastroenterology | 4.0% |
| Hematology and Oncology | 3.2% |
| Internal Medicine | 10% |
| Neurology | 5.0% |
| Orthopaedics | 3.1% |
| Psychiatry | 3.6% |
| Other* | 52% |
| NA | 2.3% |

*Notes:* * There are 82 unique specialties. Specialties with a proportion of less than 3% are grouped into the Other category.

### Table 2 (p. 14) — Summary of the numeric variables

Cells found on the page: 60/60 (table_cells).

|  | Minimum | 1st Quartile | Median | Mean | 3rd Quartile | Maximum | # NA |
|---|---|---|---|---|---|---|---|
| UtilRate (among adopters) | 0.00 | 0.02 | 0.26 | 0.34 | 0.62 | 1.00 | 0 |
| UtilRate | 0.00 | 0.00 | 0.00 | 0.04 | 0.00 | 1.00 | 0 |
| Appt | 1 | 30 | 80 | 101 | 151 | 751 | 0 |
| NoteTime | 0 | 198 | 491 | 690 | 978 | 5,889 | 0 |
| SystemTime | 2 | 674 | 1,480 | 1,899 | 2,692 | 12,698 | 0 |
| PajamaTime | 0 | 1 | 100 | 264 | 332 | 6,268 | 0 |
| RVU | 0 | 301 | 622 | 778 | 1,061 | 5,877 | 3,042 |
| Charges | $0 | $42,485 | $91,776 | $131,092 | $168,111 | $1,725,539 | 3,042 |
| Experience | 1 | 12 | 18 | 21 | 28 | 61 | 5,931 |
| Proficiency | 0.00 | 2.12 | 3.60 | 3.90 | 5.59 | 9.96 | 0 |

### Table 3 (p. 15) — Description of Variables

Cells found on the page: 2/2 (table_cells).

| Variable | Description |
|---|---|
| Outcome (Dependent) Variables |  |
| NoteTime | Monthly minutes spent on clinical note documentation. |
| SystemTime | Monthly minutes spent active within the EHR system. |
| PajamaTime | Monthly minutes spent in the EHR outside of standard clinical hours.. |
| RVUTotal | Monthly total Relative Value Units (RVUs) generated. |
| Charges | Monthly clinical charges ($) billed by the provider. |
| Treatment and Intensity Variables |  |
| Adoption | 1 if the provider adopted the AI tool by the given month, 0 otherwise. |
| UtilRate | Proportion of monthly clinical notes generated using the AI tool. |
| Control and Moderating Variables |  |
| Appt | Total monthly patient appointments (workload control). |
| Experience | Years elapsed since the provider’s medical school graduation. |
| Proficiency | Baseline metric quantifying a provider’s proficiency with EHR efficiency features (e.g., shortcuts, templates) prior to the AI rollout. |
| Provider Type | Categorical classification: APP, Physician, or Resident/Fellow. |
| Primary Care | 1 if the provider’s primary practice is in primary care, 0 otherwise. |
| Specialty | The provider’s medical specialty (e.g., Cardiology, Internal Medicine). |

### Table 4 (p. 18) — Callaway and Sant’Anna DiD Results for AI Tool Impact

Cells found on the page: 60/60 (table_cells).

|  | Estimate | Std. Error |
|---|---|---|
| A. Aggregated Average Effects |  |  |
| Simple Aggregate | -0.112 | (0.029)*** |
| Group Aggregate | -0.082 | (0.024)*** |
| Dynamic Aggregate | -0.127 | (0.033)*** |
| B. Event Study |  |  |
| -14 | 0.086 | (0.078) |
| -13 | -0.015 | (0.050) |
| -12 | 0.053 | (0.048) |
| -11 | 0.067 | (0.052) |
| -10 | 0.057 | (0.046) |
| -9 | -0.010 | (0.043) |
| -8 | -0.012 | (0.044) |
| -7 | 0.032 | (0.036) |
| -6 | 0.018 | (0.031) |
| -5 | 0.048 | (0.031) |
| -4 | 0.016 | (0.026) |
| -3 | 0.027 | (0.025) |
| -2 | 0.002 | (0.029) |
| -1 | 0.012 | (0.027) |
| 0 | 0.024 | (0.026) |
| 1 | -0.108 | (0.033)*** |
| 2 | -0.123 | (0.034)*** |
| 3 | -0.137 | (0.036)*** |
| 4 | -0.153 | (0.035)*** |
| 5 | -0.083 | (0.036)** |
| 6 | -0.149 | (0.044)*** |
| 7 | -0.193 | (0.053)*** |
| 8 | -0.166 | (0.053)*** |
| 9 | -0.120 | (0.058)** |
| 10 | -0.189 | (0.073)*** |

*Notes:* Notes:Our primary outcome is the natural logarithm of documentation time (log(NoteTime)), with the counterfactual established using the never-treated sample. ***p <0.01; **p <0.05; *p <0.1

### Table 5 (p. 19) — Main effects

Cells found on the page: 25/25 (table_cells).

|  | Dependent Variables: log(NoteTime) | log(SystemTime) | log(PajamaTime) | log(RVU) | log(Charges) |
|---|---|---|---|---|---|
| UtilRate | -0.4072 *** | -0.1087*** | -0.1493 | 0.1058 *** | 0.1091*** |
| UtilRate (SE) | (0.0377) | (0.0166) | (0.0945) | (0.0281) | (0.0281) |
| log(nAppt) | 0.8029 *** | 0.7321*** | 1.266*** | 0.6218*** | 0.6267*** |
| log(nAppt) (SE) | (0.0129) | (0.0115) | (0.0431) | (0.0250) | (0.0269) |
| Fixed-effects |  |  |  |  |  |
| Provider | Yes | Yes | Yes | Yes | Yes |
| Month | Yes | Yes | Yes | Yes | Yes |
| Observations | 22,939 | 22,939 | 22,939 | 20,062 | 20,062 |

*Notes:* Clustered (Provider) standard-errors in parentheses
Signif. Codes: ***: 0.01, **: 0.05, *: 0.1

### Table 6 (p. 21) — Moderating effects

Cells found on the page: 42/42 (table_cells).

|  | Dependent Variable: log(NoteTime) |  |  |  |
|---|---|---|---|---|
| UtilRate | -0.6215 *** | -0.3010*** | -0.5146*** | -0.3619*** |
| UtilRate (SE) | (0.1054) | (0.0819) | (0.0847) | (0.0526) |
| log(nAppt) | 0.8080 *** | 0.8034*** | 0.8026*** | 0.8045*** |
| log(nAppt) (SE) | (0.0132) | (0.0130) | (0.0129) | (0.0131) |
| UtilRate×Experience10-19 | 0.2596 ** |  |  |  |
| UtilRate×Experience10-19 (SE) | (0.1211) |  |  |  |
| UtilRate×Experience20-29 | 0.2483 ** |  |  |  |
| UtilRate×Experience20-29 (SE) | (0.1249) |  |  |  |
| UtilRate×Experience30-65 | 0.2874 ** |  |  |  |
| UtilRate×Experience30-65 (SE) | (0.1462) |  |  |  |
| UtilRate×ProficiencyModerate |  | 0.0238 |  |  |
| UtilRate×ProficiencyModerate (SE) |  | (0.1082) |  |  |
| UtilRate×ProficiencyHigh |  | -0.2005 ** |  |  |
| UtilRate×ProficiencyHigh (SE) |  | (0.0955) |  |  |
| UtilRate×TypePhysician |  |  | 0.1287 |  |
| UtilRate×TypePhysician (SE) |  |  | (0.0947) |  |
| UtilRate×TypeRF |  |  | 0.2054 |  |
| UtilRate×TypeRF (SE) |  |  | (0.1353) |  |
| UtilRate×PrimaryCare |  |  |  | -0.1574 * |
| UtilRate×PrimaryCare (SE) |  |  |  | (0.0819) |
| Fixed-effects |  |  |  |  |
| Provider | Yes | Yes | Yes | Yes |
| Month | Yes | Yes | Yes | Yes |
| Observations | 17,202 | 22,814 | 22,939 | 17,849 |

*Notes:* Clustered (Provider) standard-errors in parentheses
Signif. Codes: ***: 0.01, **: 0.05, *: 0.1

### Figure 1 (p. 7) — Ambient AI Documentation Interface

This figure illustrates the generative-AI documentation interface.

### Figure 2 (p. 13) — Step-wedge rollout of the AI tool across provider cohorts

Illustrates staggered adoption counts across time for cohorts.

| label | value |
|---|---|
| Number of Providers | 1692 |
| Number of Providers | 38 |
| Number of Providers | 22 |
| Number of Providers | 23 |
| Number of Providers | 39 |
| Number of Providers | 28 |
| Number of Providers | 25 |
| Number of Providers | 29 |
| Number of Providers | 65 |
| Number of Providers | 66 |
| x-axis | 2023-04 |
| x-axis | 2023-06 |
| x-axis | 2023-09 |
| x-axis | 2023-11 |
| x-axis | 2024-01 |
| x-axis | 2024-03 |
| x-axis | 2024-05 |
| x-axis | 2024-07 |

Numbers found on the page: 18/18.

### Figure 3 (p. 17) — Dynamic Treatment Effects of AI Documentation Tool Adoption on Note Activity

Event study estimates for the impact of the AI ambient documentation tool on provider note activity.

| label | value |
|---|---|
| Effect on Note Activity (log minutes) | -0.3 |
| Effect on Note Activity (log minutes) | -0.2 |
| Effect on Note Activity (log minutes) | -0.1 |
| Effect on Note Activity (log minutes) | 0.0 |
| Effect on Note Activity (log minutes) | 0.1 |
| Effect on Note Activity (log minutes) | 0.2 |
| Relative months | -14 |
| Relative months | -12 |
| Relative months | -10 |
| Relative months | -8 |
| Relative months | -6 |
| Relative months | -4 |
| Relative months | -2 |
| Relative months | 0 |
| Relative months | 2 |
| Relative months | 4 |
| Relative months | 6 |
| Relative months | 8 |
| Relative months | 10 |

Numbers found on the page: 19/19.

### Figure 4 (p. 20) — Absence of Diminishing Returns

Documentation efficiency scaling with AI usage intensity, quadratic fit and utilization quartiles.

| label | value |
|---|---|
| (a) y-axis | -33 % |
| (a) y-axis | -26 % |
| (a) y-axis | -18 % |
| (a) y-axis | -10 % |
| (a) y-axis | 0 % |
| Utilization Rate | 0% |
| Utilization Rate | 20% |
| Utilization Rate | 40% |
| Utilization Rate | 60% |
| Utilization Rate | 80% |
| Utilization Rate | 100% |
| (b) y-axis | -30% |
| (b) y-axis | -20% |
| (b) y-axis | -10% |
| (b) y-axis | 0% |
| AI tool utilization quartiles | 0-13% |
| AI tool utilization quartiles | 13-42% |
| AI tool utilization quartiles | 42-68% |
| AI tool utilization quartiles | 68-100% |

Numbers found on the page: 19/19.

### Figure 5 (p. 23) — Heterogeneous Effects of AI Documentation Utilization on Provider Note Time

Heterogeneous effects by professional experience, technical literacy, clinical setting, and provider role.

| label | value |
|---|---|
| (a) y-axis | -30% |
| (a) y-axis | -20% |
| (a) y-axis | -10% |
| (a) y-axis | 0% |
| Years since graduation | 0-9 |
| Years since graduation | 10-19 |
| Years since graduation | 20-29 |
| Years since graduation | 30-69 |
| (b) y-axis | -25% |
| (b) y-axis | -20% |
| (b) y-axis | -15% |
| (b) y-axis | -10% |
| (b) y-axis | -5% |
| (b) y-axis | 0% |
| (c) y-axis | -25% |
| (c) y-axis | -20% |
| (c) y-axis | -15% |
| (c) y-axis | -10% |
| (c) y-axis | -5% |
| (c) y-axis | 0% |
| (d) y-axis | -20% |
| (d) y-axis | -10% |
| (d) y-axis | 0% |

Numbers found on the page: 23/23.

### Numbers stated in the text

- p. 3 ✓ “We observe a panel of 2,094 providers, from which a subset adopted the tool at different points between April 2023 and July 2024, and link detailed adoption and usage data to operational outcomes measured in the EHR.” — Sample size and timeline.
- p. 3 ✓ “On average, adoption reduces note activity time by approximately 12%, with reductions exceeding 20% among higher-utilization adopters.” — Effect on note activity.
- p. 12 ✓ “The study period spans April 2023 to July 2024, yielding 15 months of longitudinal observation (excluding August 2023 due to data gaps discussed in§4.1).” — Observation window.
- p. 12 ✓ “The total study population consists of N=2,094 providers, of whom 402 adopted the AI tool during the observation window.” — Sample size and treatment group size.
- p. 12 ✓ “As illustrated in Figure 2, the first cohort of adopters (n= 66) began usage in September 2023, with subsequent cohorts adopting the tool throughout the remainder of the study period.” — Treatment cohort size and start date.
- p. 13 ✓ “The study population consists of N= 2,094 providers observed from April 2023 to July 2024 (excluding August 2023 due to data gaps discussed below).” — Sample size.
- p. 13 ✓ “The cohort is predominantly composed of physicians (72%) and advanced practice providers (20%), with the remaining 7.8% representing residents and fellows.” — Sample breakdown.
- p. 13 ✗ “In terms of specialty distribution, internal medicine (10%), family medicine (8.7%), and cardiology (7.3%) represent the most prevalent groups among the 82 unique specialties captured in our data.” — Sample specialty breakdown.
- p. 14 ✓ “Most notably, the mean Note Time is 690 minutes per month (approximately 11.5 hours), while total System Time averages 1,899 minutes per month.” — Baseline outcomes.
- p. 14 ✓ “Providers spend an average of 264 minutes per month on after-hours EHR activity, representing approximately 14% of total system time and reflecting meaningful potential for the tool to reduce work-life encroachment.” — Baseline after-hours time.
- p. 14 ✓ “Among adopters, the mean utilization rate is 34%, indicating that while the tool was integrated into clinical workflows, its usage remained selective.” — Baseline usage intensity.
- p. 14 ✓ “The average provider in our sample has 21 years of experience since graduation, reflecting a seasoned professional population.” — Baseline experience.
- p. 15 ✓ “To account for the twelve distinct adoption cohorts, we employ the Callaway and Sant’ Anna (2021) staggered difference-in-differences estimator estimator.” — Number of cohorts.
- p. 15 ✓ “This approach compares newly treated providers against a control group of 1,692 providers who never adopted the tool during the study window.” — Control group size.
- p. 16 ✓ “The simple aggregate average treatment effect on the treated (ATT) indicates that adoption leads to a statistically significant 10.6% (1−e −0.112) reduction in monthly note-related work.” — Primary treatment effect.
- p. 16 ✓ “When aggregated by exposure length (dynamic aggregate), this effect size increases slightly to 11.9%.” — Dynamic effect.
- p. 17 ✓ “The average effect is substantial, but reductions reach approximately 20% among high-utilization adopters, suggesting that the binary adoption effect captured by the staggered DiD understates the efficiencies available to providers who integrate the tool more deeply into their workflows.” — Effect by utilization.
- p. 18 ✓ “Our findings are remarkably stable across both specifications, with a nearly identical simple aggregate effect of -0.113 compared to our primary -0.112 estimate.” — Robustness effect.
- p. 18 ✓ “This consistency, combined with the lack of significant pre-adoption trends in the dynamic effects figure, provides strong evidence that the observed≈11% reduction in documentation time is a direct result of the AI tool rather than inherent differences between provider types or pre-existing productivity trends.” — Summarized primary effect.
- p. 19 ✓ “Specifically, a 50 percentage point increase in AI utilization is associated with an 18% reduction in note-related activities and a 5% decrease in total system time.” — Scaling effects of usage.
- p. 19 ✓ “The tool also appears to mitigate administrative burden outside of clinical hours, as evidenced by a 7% decline in after-hours documentation time, although this coefficient is just shy of conventional statistical significance (p= 0.11).” — Effect on after-hours work.
- p. 19 ✓ “Importantly, these administrative time savings translate into tangible productivity gains; we find a 5% increase in both Relative Value Units and total charges.” — Effect on RVUs and charges.
- p. 20 ✓ “Notably, providers in the highest utilization quartile (68–100%) realize reductions that are nearly triple those of the second quartile (13–42%), confirming that the efficiency gains scale proportionally with usage.” — Effect size relative comparison across quartiles.
- p. 24 ✓ “We find that on average, adoption reduces note activity time by approximately 12%, with reductions exceeding 20% among higher-utilization adopters.” — Summarized primary effect.

## c. The estimates mapped to the estimands

### E1 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Simple Aggregate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.112 | -0.112 | difference_in_differences | log points | 0.029 |  |  | *** |  |  | p. 18 ✓ “Simple Aggregate \| -0.112 \| (0.029)***” | p. 16 ✓ “The simple aggregate average treatment effect on the treated (ATT) indicates that adoption leads to a statistically significant 10.6% (1−e −0.112) reduction in monthly note-related work.” |
| E1_2 | robustness | text | Staggered difference-in-differences with expanded control group |  |  |  |  |  |  |  | -0.113 | -0.113 | difference_in_differences | log points |  |  |  |  |  |  | p. 18 ✓ “Our findings are remarkably stable across both specifications, with a nearly identical simple aggregate effect of -0.113 compared to our primary -0.112 estimate.” |  |

*Why E1_1 is the main estimate:* Described in the text as the primary average treatment effect on the treated.

### E2 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Group Aggregate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2 | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.082 | -0.082 | difference_in_differences | log points | 0.024 |  |  | *** |  |  | p. 18 ✓ “Group Aggregate \| -0.082 \| (0.024)***” |  |

*Why E2 is the main estimate:* Secondary aggregate effect presented alongside the main estimate.

### E3 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Dynamic Aggregate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3 | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Dynamic Aggregate | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.127 | -0.127 | difference_in_differences | log points | 0.033 |  |  | *** |  |  | p. 18 ✓ “Dynamic Aggregate \| -0.127 \| (0.033)***” | p. 16 ✓ “When aggregated by exposure length (dynamic aggregate), this effect size increases slightly to 11.9%.” |

*Why E3 is the main estimate:* Secondary aggregate effect by exposure length presented alongside the main estimate.

### E4 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -14

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4 | main | Table 4, panel B. Event Study, col Estimate, row -14 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.086 | 0.086 | difference_in_differences | log points | 0.078 |  |  |  |  |  | p. 18 ✓ “-14 \| 0.086 \| (0.078)” |  |

*Why E4 is the main estimate:* Event study components presented alongside the aggregate effects.

### E5 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5 | main | Table 4, panel B. Event Study, col Estimate, row -13 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.015 | -0.015 | difference_in_differences | log points | 0.05 |  |  |  |  |  | p. 18 ✓ “-13 \| -0.015 \| (0.050)” |  |

*Why E5 is the main estimate:* Event study components presented alongside the aggregate effects.

### E6 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6 | main | Table 4, panel B. Event Study, col Estimate, row -12 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.053 | 0.053 | difference_in_differences | log points | 0.048 |  |  |  |  |  | p. 18 ✓ “-12 \| 0.053 \| (0.048)” |  |

*Why E6 is the main estimate:* Event study components presented alongside the aggregate effects.

### E7 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7 | main | Table 4, panel B. Event Study, col Estimate, row -11 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.067 | 0.067 | difference_in_differences | log points | 0.052 |  |  |  |  |  | p. 18 ✓ “-11 \| 0.067 \| (0.052)” |  |

*Why E7 is the main estimate:* Event study components presented alongside the aggregate effects.

### E8 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8 | main | Table 4, panel B. Event Study, col Estimate, row -10 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.057 | 0.057 | difference_in_differences | log points | 0.046 |  |  |  |  |  | p. 18 ✓ “-10 \| 0.057 \| (0.046)” |  |

*Why E8 is the main estimate:* Event study components presented alongside the aggregate effects.

### E9 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9 | main | Table 4, panel B. Event Study, col Estimate, row -9 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.010 | -0.01 | difference_in_differences | log points | 0.043 |  |  |  |  |  | p. 18 ✓ “-9 \| -0.010 \| (0.043)” |  |

*Why E9 is the main estimate:* Event study components presented alongside the aggregate effects.

### E10 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10 | main | Table 4, panel B. Event Study, col Estimate, row -8 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.012 | -0.012 | difference_in_differences | log points | 0.044 |  |  |  |  |  | p. 18 ✓ “-8 \| -0.012 \| (0.044)” |  |

*Why E10 is the main estimate:* Event study components presented alongside the aggregate effects.

### E11 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11 | main | Table 4, panel B. Event Study, col Estimate, row -7 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.032 | 0.032 | difference_in_differences | log points | 0.036 |  |  |  |  |  | p. 18 ✓ “-7 \| 0.032 \| (0.036)” |  |

*Why E11 is the main estimate:* Event study components presented alongside the aggregate effects.

### E12 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12 | main | Table 4, panel B. Event Study, col Estimate, row -6 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.018 | 0.018 | difference_in_differences | log points | 0.031 |  |  |  |  |  | p. 18 ✓ “-6 \| 0.018 \| (0.031)” |  |

*Why E12 is the main estimate:* Event study components presented alongside the aggregate effects.

### E13 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13 | main | Table 4, panel B. Event Study, col Estimate, row -5 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.048 | 0.048 | difference_in_differences | log points | 0.031 |  |  |  |  |  | p. 18 ✓ “-5 \| 0.048 \| (0.031)” |  |

*Why E13 is the main estimate:* Event study components presented alongside the aggregate effects.

### E14 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14 | main | Table 4, panel B. Event Study, col Estimate, row -4 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.016 | 0.016 | difference_in_differences | log points | 0.026 |  |  |  |  |  | p. 18 ✓ “-4 \| 0.016 \| (0.026)” |  |

*Why E14 is the main estimate:* Event study components presented alongside the aggregate effects.

### E15 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15 | main | Table 4, panel B. Event Study, col Estimate, row -3 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.027 | 0.027 | difference_in_differences | log points | 0.025 |  |  |  |  |  | p. 18 ✓ “-3 \| 0.027 \| (0.025)” |  |

*Why E15 is the main estimate:* Event study components presented alongside the aggregate effects.

### E16 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16 | main | Table 4, panel B. Event Study, col Estimate, row -2 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.002 | 0.002 | difference_in_differences | log points | 0.029 |  |  |  |  |  | p. 18 ✓ “-2 \| 0.002 \| (0.029)” |  |

*Why E16 is the main estimate:* Event study components presented alongside the aggregate effects.

### E17 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17 | main | Table 4, panel B. Event Study, col Estimate, row -1 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences | log points | 0.027 |  |  |  |  |  | p. 18 ✓ “-1 \| 0.012 \| (0.027)” |  |

*Why E17 is the main estimate:* Event study components presented alongside the aggregate effects.

### E18 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18 | main | Table 4, panel B. Event Study, col Estimate, row 0 | Staggered difference-in-differences |  |  |  |  |  |  |  | 0.024 | 0.024 | difference_in_differences | log points | 0.026 |  |  |  |  |  | p. 18 ✓ “0 \| 0.024 \| (0.026)” |  |

*Why E18 is the main estimate:* Event study components presented alongside the aggregate effects.

### E19 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19 | main | Table 4, panel B. Event Study, col Estimate, row 1 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.108 | -0.108 | difference_in_differences | log points | 0.033 |  |  | *** |  |  | p. 18 ✓ “1 \| -0.108 \| (0.033)***” |  |

*Why E19 is the main estimate:* Event study components presented alongside the aggregate effects.

### E20 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20 | main | Table 4, panel B. Event Study, col Estimate, row 2 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.123 | -0.123 | difference_in_differences | log points | 0.034 |  |  | *** |  |  | p. 18 ✓ “2 \| -0.123 \| (0.034)***” |  |

*Why E20 is the main estimate:* Event study components presented alongside the aggregate effects.

### E21 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21 | main | Table 4, panel B. Event Study, col Estimate, row 3 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.137 | -0.137 | difference_in_differences | log points | 0.036 |  |  | *** |  |  | p. 18 ✓ “3 \| -0.137 \| (0.036)***” |  |

*Why E21 is the main estimate:* Event study components presented alongside the aggregate effects.

### E22 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22 | main | Table 4, panel B. Event Study, col Estimate, row 4 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.153 | -0.153 | difference_in_differences | log points | 0.035 |  |  | *** |  |  | p. 18 ✓ “4 \| -0.153 \| (0.035)***” |  |

*Why E22 is the main estimate:* Event study components presented alongside the aggregate effects.

### E23 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23 | main | Table 4, panel B. Event Study, col Estimate, row 5 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.083 | -0.083 | difference_in_differences | log points | 0.036 |  |  | ** |  |  | p. 18 ✓ “5 \| -0.083 \| (0.036)**” |  |

*Why E23 is the main estimate:* Event study components presented alongside the aggregate effects.

### E24 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24 | main | Table 4, panel B. Event Study, col Estimate, row 6 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.149 | -0.149 | difference_in_differences | log points | 0.044 |  |  | *** |  |  | p. 18 ✓ “6 \| -0.149 \| (0.044)***” |  |

*Why E24 is the main estimate:* Event study components presented alongside the aggregate effects.

### E25 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25 | main | Table 4, panel B. Event Study, col Estimate, row 7 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.193 | -0.193 | difference_in_differences | log points | 0.053 |  |  | *** |  |  | p. 18 ✓ “7 \| -0.193 \| (0.053)***” |  |

*Why E25 is the main estimate:* Event study components presented alongside the aggregate effects.

### E26 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26 | main | Table 4, panel B. Event Study, col Estimate, row 8 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.166 | -0.166 | difference_in_differences | log points | 0.053 |  |  | *** |  |  | p. 18 ✓ “8 \| -0.166 \| (0.053)***” |  |

*Why E26 is the main estimate:* Event study components presented alongside the aggregate effects.

### E27 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27 | main | Table 4, panel B. Event Study, col Estimate, row 9 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.120 | -0.12 | difference_in_differences | log points | 0.058 |  |  | ** |  |  | p. 18 ✓ “9 \| -0.120 \| (0.058)**” |  |

*Why E27 is the main estimate:* Event study components presented alongside the aggregate effects.

### E28 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28 | main | Table 4, panel B. Event Study, col Estimate, row 10 | Staggered difference-in-differences |  |  |  |  |  |  |  | -0.189 | -0.189 | difference_in_differences | log points | 0.073 |  |  | *** |  |  | p. 18 ✓ “10 \| -0.189 \| (0.073)***” |  |

*Why E28 is the main estimate:* Event study components presented alongside the aggregate effects.

### E29 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29 | main | Table 5, col log(NoteTime), row UtilRate | Two-way fixed effects with continuous treatment |  |  |  |  |  |  | 22939 | -0.4072 *** | -0.4072 | regression_coefficient |  | 0.0377 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Specifically, a 50 percentage point increase in AI utilization is associated with an 18% reduction in note-related activities” |

*Why E29 is the main estimate:* Main table evaluating continuous usage intensity effects.

### E30 — In Outpatient clinical documentation, Ambient AI tool versus Control on SystemTime, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30 | main | Table 5, col log(SystemTime), row UtilRate | Two-way fixed effects with continuous treatment |  |  |  |  |  |  | 22939 | -0.1087*** | -0.1087 | regression_coefficient |  | 0.0166 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “and a 5% decrease in total system time.” |

*Why E30 is the main estimate:* Main table evaluating continuous usage intensity effects across different outcomes.

### E31 — In Outpatient clinical documentation, Ambient AI tool versus Control on PajamaTime, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31 | main | Table 5, col log(PajamaTime), row UtilRate | Two-way fixed effects with continuous treatment |  |  |  |  |  |  | 22939 | -0.1493 | -0.1493 | regression_coefficient |  | 0.0945 |  | 0.11 |  |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “The tool also appears to mitigate administrative burden outside of clinical hours, as evidenced by a 7% decline in after-hours documentation time, although this coefficient is just shy of conventional statistical significance (p= 0.11).” |

*Why E31 is the main estimate:* Main table evaluating continuous usage intensity effects across different outcomes.

### E32 — In Outpatient clinical documentation, Ambient AI tool versus Control on RVU, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32 | main | Table 5, col log(RVU), row UtilRate | Two-way fixed effects with continuous treatment |  |  |  |  |  |  | 20062 | 0.1058 *** | 0.1058 | regression_coefficient |  | 0.0281 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Importantly, these administrative time savings translate into tangible productivity gains; we find a 5% increase in both Relative Value Units and total charges.” |

*Why E32 is the main estimate:* Main table evaluating continuous usage intensity effects across different outcomes.

### E33 — In Outpatient clinical documentation, Ambient AI tool versus Control on Charges, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33 | main | Table 5, col log(Charges), row UtilRate | Two-way fixed effects with continuous treatment |  |  |  |  |  |  | 20062 | 0.1091*** | 0.1091 | regression_coefficient |  | 0.0281 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Importantly, these administrative time savings translate into tangible productivity gains; we find a 5% increase in both Relative Value Units and total charges.” |

*Why E33 is the main estimate:* Main table evaluating continuous usage intensity effects across different outcomes.

### E34 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample

*No estimate mapped.*

### E35 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 0-13%

*No estimate mapped.*

### E36 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 13-42%

*No estimate mapped.*

### E37 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 42-68%

*No estimate mapped.*

### E38 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Utilization quartile 68-100%

*No estimate mapped.*

### E39 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 10-19 years vs 0-9 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39 | main | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience10-19 | Two-way fixed effects with interactions |  |  |  |  |  |  | 17202 | 0.2596 ** | 0.2596 | interaction |  | 0.1211 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience10-19 \| 0.2596 ** \| \| \| \|” |  |

*Why E39 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E40 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 20-29 years vs 0-9 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40 | main | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience20-29 | Two-way fixed effects with interactions |  |  |  |  |  |  | 17202 | 0.2483 ** | 0.2483 | interaction |  | 0.1249 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience20-29 \| 0.2483 ** \| \| \| \|” |  |

*Why E40 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E41 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 30-65 years vs 0-9 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41 | main | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience30-65 | Two-way fixed effects with interactions |  |  |  |  |  |  | 17202 | 0.2874 ** | 0.2874 | interaction |  | 0.1462 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience30-65 \| 0.2874 ** \| \| \| \|” |  |

*Why E41 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E42 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency Moderate vs Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42 | main | Table 6, col Col 2, row UtilRate×ProficiencyModerate | Two-way fixed effects with interactions |  |  |  |  |  |  | 22814 | 0.0238 | 0.0238 | interaction |  | 0.1082 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×ProficiencyModerate \| \| 0.0238 \| \| \|” |  |

*Why E42 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E43 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency High vs Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43 | main | Table 6, col Col 2, row UtilRate×ProficiencyHigh | Two-way fixed effects with interactions |  |  |  |  |  |  | 22814 | -0.2005 ** | -0.2005 | interaction |  | 0.0955 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×ProficiencyHigh \| \| -0.2005 ** \| \| \|” |  |

*Why E43 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E44 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Physician vs APP

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44 | main | Table 6, col Col 3, row UtilRate×TypePhysician | Two-way fixed effects with interactions |  |  |  |  |  |  | 22939 | 0.1287 | 0.1287 | interaction |  | 0.0947 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×TypePhysician \| \| \| 0.1287 \| \|” |  |

*Why E44 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E45 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Resident/Fellow vs APP

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45 | main | Table 6, col Col 3, row UtilRate×TypeRF | Two-way fixed effects with interactions |  |  |  |  |  |  | 22939 | 0.2054 | 0.2054 | interaction |  | 0.1353 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×TypeRF \| \| \| 0.2054 \| \|” |  |

*Why E45 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E46 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Primary Care vs Non-Primary Care

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46 | main | Table 6, col Col 4, row UtilRate×PrimaryCare | Two-way fixed effects with interactions |  |  |  |  |  |  | 17849 | -0.1574 * | -0.1574 | interaction |  | 0.0819 |  |  | * |  | Provider | p. 21 ✓ “UtilRate×PrimaryCare \| \| \| \| -0.1574 * \|” |  |

*Why E46 is the main estimate:* Main table evaluating moderation by provider background characteristics.

### E47 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 0-9 years

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47 | main | Table 6, col Dependent Variable: log(NoteTime), row UtilRate | Two-way fixed effects |  |  |  |  |  |  | 17202 | -0.6215 *** | -0.6215 | regression_coefficient |  | 0.1054 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.6215 *** \| -0.3010*** \| -0.5146*** \| -0.3619***” |  |

*Why E47 is the main estimate:* Base effect for the reference category in the moderation analysis table.

### E48 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 10-19 years

*No estimate mapped.*

### E49 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 20-29 years

*No estimate mapped.*

### E50 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 30-65 years

*No estimate mapped.*

### E51 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Low Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51 | main | Table 6, col Col 2, row UtilRate | Two-way fixed effects |  |  |  |  |  |  | 22814 | -0.3010*** | -0.301 | regression_coefficient |  | 0.0819 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.6215 *** \| -0.3010*** \| -0.5146*** \| -0.3619***” |  |

*Why E51 is the main estimate:* Base effect for the reference category in the moderation analysis table.

### E52 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Moderate Proficiency

*No estimate mapped.*

### E53 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for High Proficiency

*No estimate mapped.*

### E54 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Advanced Practice Provider

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54 | main | Table 6, col Col 3, row UtilRate | Two-way fixed effects |  |  |  |  |  |  | 22939 | -0.5146*** | -0.5146 | regression_coefficient |  | 0.0847 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.6215 *** \| -0.3010*** \| -0.5146*** \| -0.3619***” |  |

*Why E54 is the main estimate:* Base effect for the reference category in the moderation analysis table.

### E55 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Physician

*No estimate mapped.*

### E56 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Resident/Fellow

*No estimate mapped.*

### E57 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Non-Primary Care

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57 | main | Table 6, col Col 4, row UtilRate | Two-way fixed effects |  |  |  |  |  |  | 17849 | -0.3619*** | -0.3619 | regression_coefficient |  | 0.0526 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.6215 *** \| -0.3010*** \| -0.5146*** \| -0.3619***” |  |

*Why E57 is the main estimate:* Base effect for the reference category in the moderation analysis table.

### E58 — In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Primary Care

*No estimate mapped.*

### Estimands without a number

- E34: Figure 4(a) plots a continuous curve but does not print any exact effect numbers.
- E35: Figure 4(b) plots effect bars across quartiles but does not print the numerical estimates.
- E36: Figure 4(b) plots effect bars across quartiles but does not print the numerical estimates.
- E37: Figure 4(b) plots effect bars across quartiles but does not print the numerical estimates.
- E38: Figure 4(b) plots effect bars across quartiles but does not print the numerical estimates.
- E48: Figure 5(a) plots visual effect bars across experience groups without printing numerical estimates.
- E49: Figure 5(a) plots visual effect bars across experience groups without printing numerical estimates.
- E50: Figure 5(a) plots visual effect bars across experience groups without printing numerical estimates.
- E52: Figure 5(b) plots visual effect bars across proficiency levels without printing numerical estimates.
- E53: Figure 5(b) plots visual effect bars across proficiency levels without printing numerical estimates.
- E55: Figure 5(d) plots visual effect bars across provider types without printing numerical estimates.
- E56: Figure 5(d) plots visual effect bars across provider types without printing numerical estimates.
- E58: Figure 5(c) plots visual effect bars for clinical settings without printing numerical estimates.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 12 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 12 ✓) |
| period_start_year | 2023 (p. 12 ✓) |
| period_start_month | 4 |
| period_end_year | 2024 (p. 12 ✓) |
| period_end_month | 7 |
| sample_size | 2094 (p. 12 ✓) |
| preregistered | "not_stated" (p. 12 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "productivity" (p. 15 ✓) |
| focus_topic_secondary | [] (p. 15 ✓) |
| focus_dimension | ["supply"] (p. 15 ✓) |
| study_notes | "The study analyzes a staggered, voluntary rollout of an AI documentation tool using provider-level panel data from an EHR system." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Outpatient clinical documentation" |
| task_label | "writing" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 6 ✗) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | "Providers conduct the outpatient encounter and subsequently enter clinical documentation into the EHR." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Never-treated / Not-yet-treated)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "providers who had not yet adopted the tool at the time of observation (the not-yet-treated group) and providers who never adopted the tool during the study window (the never-treated group)" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 1692 (p. 15 ✓) |
| arm_description | "Standard manual clinical documentation without ambient AI." (p. 15 ✓) |
| arm_notes | "Serves as the reference arm including providers who never adopted the tool and those who have not yet adopted it." |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Ambient AI tool" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "providers who adopted the AI tool during the observation window" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 402 (p. 12 ✓) |
| arm_description | "An ambient AI documentation tool that passively listens to patient-provider encounters and automatically generates a structured draft clinical note." (p. 12 ✓) |
| arm_notes | "Adoption was voluntary and utilization rate varies across the treated providers." |
| ai_model | "ambient AI documentation tool" (p. 3 ✓) |
| ai_role | "human_review" (p. 6 ✗) |
| is_agentic | false (p. 6 ✗) |
| ai_measure | "adoption" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 91 result row(s) (45 reference-arm rows, 90 marked main). Quotes found: 176/180.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | NoteTime | Full sample | Simple Aggregate | reference | ✓ |  |  |  |  |  |  | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate |
| T1 | T1 | C | NoteTime | Full sample | Simple Aggregate | main | ✓ |  |  |  | -0.112 | 0.029 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate |
| T1 | T1 | C | NoteTime | Full sample | Simple Aggregate | robustness |  |  |  |  | -0.113 |  |  | text |
| T1 | C |  | NoteTime | Full sample | Group Aggregate | reference | ✓ |  |  |  |  |  |  | Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate |
| T1 | T1 | C | NoteTime | Full sample | Group Aggregate | main | ✓ |  |  |  | -0.082 | 0.024 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate |
| T1 | C |  | NoteTime | Full sample | Dynamic Aggregate | reference | ✓ |  |  |  |  |  |  | Table 4, panel A. Aggregated Average Effects, col Estimate, row Dynamic Aggregate |
| T1 | T1 | C | NoteTime | Full sample | Dynamic Aggregate | main | ✓ |  |  |  | -0.127 | 0.033 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Dynamic Aggregate |
| T1 | C |  | NoteTime | Full sample | Month -14 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -14 |
| T1 | T1 | C | NoteTime | Full sample | Month -14 | main | ✓ |  |  |  | 0.086 | 0.078 |  | Table 4, panel B. Event Study, col Estimate, row -14 |
| T1 | C |  | NoteTime | Full sample | Month -13 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -13 |
| T1 | T1 | C | NoteTime | Full sample | Month -13 | main | ✓ |  |  |  | -0.015 | 0.05 |  | Table 4, panel B. Event Study, col Estimate, row -13 |
| T1 | C |  | NoteTime | Full sample | Month -12 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -12 |
| T1 | T1 | C | NoteTime | Full sample | Month -12 | main | ✓ |  |  |  | 0.053 | 0.048 |  | Table 4, panel B. Event Study, col Estimate, row -12 |
| T1 | C |  | NoteTime | Full sample | Month -11 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -11 |
| T1 | T1 | C | NoteTime | Full sample | Month -11 | main | ✓ |  |  |  | 0.067 | 0.052 |  | Table 4, panel B. Event Study, col Estimate, row -11 |
| T1 | C |  | NoteTime | Full sample | Month -10 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -10 |
| T1 | T1 | C | NoteTime | Full sample | Month -10 | main | ✓ |  |  |  | 0.057 | 0.046 |  | Table 4, panel B. Event Study, col Estimate, row -10 |
| T1 | C |  | NoteTime | Full sample | Month -9 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -9 |
| T1 | T1 | C | NoteTime | Full sample | Month -9 | main | ✓ |  |  |  | -0.010 | 0.043 |  | Table 4, panel B. Event Study, col Estimate, row -9 |
| T1 | C |  | NoteTime | Full sample | Month -8 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -8 |
| T1 | T1 | C | NoteTime | Full sample | Month -8 | main | ✓ |  |  |  | -0.012 | 0.044 |  | Table 4, panel B. Event Study, col Estimate, row -8 |
| T1 | C |  | NoteTime | Full sample | Month -7 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -7 |
| T1 | T1 | C | NoteTime | Full sample | Month -7 | main | ✓ |  |  |  | 0.032 | 0.036 |  | Table 4, panel B. Event Study, col Estimate, row -7 |
| T1 | C |  | NoteTime | Full sample | Month -6 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -6 |
| T1 | T1 | C | NoteTime | Full sample | Month -6 | main | ✓ |  |  |  | 0.018 | 0.031 |  | Table 4, panel B. Event Study, col Estimate, row -6 |
| T1 | C |  | NoteTime | Full sample | Month -5 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -5 |
| T1 | T1 | C | NoteTime | Full sample | Month -5 | main | ✓ |  |  |  | 0.048 | 0.031 |  | Table 4, panel B. Event Study, col Estimate, row -5 |
| T1 | C |  | NoteTime | Full sample | Month -4 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -4 |
| T1 | T1 | C | NoteTime | Full sample | Month -4 | main | ✓ |  |  |  | 0.016 | 0.026 |  | Table 4, panel B. Event Study, col Estimate, row -4 |
| T1 | C |  | NoteTime | Full sample | Month -3 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -3 |
| T1 | T1 | C | NoteTime | Full sample | Month -3 | main | ✓ |  |  |  | 0.027 | 0.025 |  | Table 4, panel B. Event Study, col Estimate, row -3 |
| T1 | C |  | NoteTime | Full sample | Month -2 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -2 |
| T1 | T1 | C | NoteTime | Full sample | Month -2 | main | ✓ |  |  |  | 0.002 | 0.029 |  | Table 4, panel B. Event Study, col Estimate, row -2 |
| T1 | C |  | NoteTime | Full sample | Month -1 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -1 |
| T1 | T1 | C | NoteTime | Full sample | Month -1 | main | ✓ |  |  |  | 0.012 | 0.027 |  | Table 4, panel B. Event Study, col Estimate, row -1 |
| T1 | C |  | NoteTime | Full sample | Month 0 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 0 |
| T1 | T1 | C | NoteTime | Full sample | Month 0 | main | ✓ |  |  |  | 0.024 | 0.026 |  | Table 4, panel B. Event Study, col Estimate, row 0 |
| T1 | C |  | NoteTime | Full sample | Month 1 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 1 |
| T1 | T1 | C | NoteTime | Full sample | Month 1 | main | ✓ |  |  |  | -0.108 | 0.033 | *** | Table 4, panel B. Event Study, col Estimate, row 1 |
| T1 | C |  | NoteTime | Full sample | Month 2 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 2 |
| T1 | T1 | C | NoteTime | Full sample | Month 2 | main | ✓ |  |  |  | -0.123 | 0.034 | *** | Table 4, panel B. Event Study, col Estimate, row 2 |
| T1 | C |  | NoteTime | Full sample | Month 3 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 3 |
| T1 | T1 | C | NoteTime | Full sample | Month 3 | main | ✓ |  |  |  | -0.137 | 0.036 | *** | Table 4, panel B. Event Study, col Estimate, row 3 |
| T1 | C |  | NoteTime | Full sample | Month 4 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 4 |
| T1 | T1 | C | NoteTime | Full sample | Month 4 | main | ✓ |  |  |  | -0.153 | 0.035 | *** | Table 4, panel B. Event Study, col Estimate, row 4 |
| T1 | C |  | NoteTime | Full sample | Month 5 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 5 |
| T1 | T1 | C | NoteTime | Full sample | Month 5 | main | ✓ |  |  |  | -0.083 | 0.036 | ** | Table 4, panel B. Event Study, col Estimate, row 5 |
| T1 | C |  | NoteTime | Full sample | Month 6 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 6 |
| T1 | T1 | C | NoteTime | Full sample | Month 6 | main | ✓ |  |  |  | -0.149 | 0.044 | *** | Table 4, panel B. Event Study, col Estimate, row 6 |
| T1 | C |  | NoteTime | Full sample | Month 7 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 7 |
| T1 | T1 | C | NoteTime | Full sample | Month 7 | main | ✓ |  |  |  | -0.193 | 0.053 | *** | Table 4, panel B. Event Study, col Estimate, row 7 |
| T1 | C |  | NoteTime | Full sample | Month 8 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 8 |
| T1 | T1 | C | NoteTime | Full sample | Month 8 | main | ✓ |  |  |  | -0.166 | 0.053 | *** | Table 4, panel B. Event Study, col Estimate, row 8 |
| T1 | C |  | NoteTime | Full sample | Month 9 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 9 |
| T1 | T1 | C | NoteTime | Full sample | Month 9 | main | ✓ |  |  |  | -0.120 | 0.058 | ** | Table 4, panel B. Event Study, col Estimate, row 9 |
| T1 | C |  | NoteTime | Full sample | Month 10 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 10 |
| T1 | T1 | C | NoteTime | Full sample | Month 10 | main | ✓ |  |  |  | -0.189 | 0.073 | *** | Table 4, panel B. Event Study, col Estimate, row 10 |
| T1 | C |  | NoteTime | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(NoteTime), row UtilRate |
| T1 | T1 | C | NoteTime | Full sample |  | main | ✓ |  |  |  | -0.4072 *** | 0.0377 | *** | Table 5, col log(NoteTime), row UtilRate |
| T1 | C |  | SystemTime | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(SystemTime), row UtilRate |
| T1 | T1 | C | SystemTime | Full sample |  | main | ✓ |  |  |  | -0.1087*** | 0.0166 | *** | Table 5, col log(SystemTime), row UtilRate |
| T1 | C |  | PajamaTime | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(PajamaTime), row UtilRate |
| T1 | T1 | C | PajamaTime | Full sample |  | main | ✓ |  |  |  | -0.1493 | 0.0945 | 0.11 | Table 5, col log(PajamaTime), row UtilRate |
| T1 | C |  | RVU | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(RVU), row UtilRate |
| T1 | T1 | C | RVU | Full sample |  | main | ✓ |  |  |  | 0.1058 *** | 0.0281 | *** | Table 5, col log(RVU), row UtilRate |
| T1 | C |  | Charges | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(Charges), row UtilRate |
| T1 | T1 | C | Charges | Full sample |  | main | ✓ |  |  |  | 0.1091*** | 0.0281 | *** | Table 5, col log(Charges), row UtilRate |
| T1 | C |  | NoteTime | Experience 10-19 years vs 0-9 years |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience10-19 |
| T1 | T1 | C | NoteTime | Experience 10-19 years vs 0-9 years |  | main | ✓ |  |  |  | 0.2596 ** | 0.1211 | ** | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience10-19 |
| T1 | C |  | NoteTime | Experience 20-29 years vs 0-9 years |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience20-29 |
| T1 | T1 | C | NoteTime | Experience 20-29 years vs 0-9 years |  | main | ✓ |  |  |  | 0.2483 ** | 0.1249 | ** | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience20-29 |
| T1 | C |  | NoteTime | Experience 30-65 years vs 0-9 years |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience30-65 |
| T1 | T1 | C | NoteTime | Experience 30-65 years vs 0-9 years |  | main | ✓ |  |  |  | 0.2874 ** | 0.1462 | ** | Table 6, col Dependent Variable: log(NoteTime), row UtilRate×Experience30-65 |
| T1 | C |  | NoteTime | Proficiency Moderate vs Low |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 2, row UtilRate×ProficiencyModerate |
| T1 | T1 | C | NoteTime | Proficiency Moderate vs Low |  | main | ✓ |  |  |  | 0.0238 | 0.1082 |  | Table 6, col Col 2, row UtilRate×ProficiencyModerate |
| T1 | C |  | NoteTime | Proficiency High vs Low |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 2, row UtilRate×ProficiencyHigh |
| T1 | T1 | C | NoteTime | Proficiency High vs Low |  | main | ✓ |  |  |  | -0.2005 ** | 0.0955 | ** | Table 6, col Col 2, row UtilRate×ProficiencyHigh |
| T1 | C |  | NoteTime | Physician vs APP |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 3, row UtilRate×TypePhysician |
| T1 | T1 | C | NoteTime | Physician vs APP |  | main | ✓ |  |  |  | 0.1287 | 0.0947 |  | Table 6, col Col 3, row UtilRate×TypePhysician |
| T1 | C |  | NoteTime | Resident/Fellow vs APP |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 3, row UtilRate×TypeRF |
| T1 | T1 | C | NoteTime | Resident/Fellow vs APP |  | main | ✓ |  |  |  | 0.2054 | 0.1353 |  | Table 6, col Col 3, row UtilRate×TypeRF |
| T1 | C |  | NoteTime | Primary Care vs Non-Primary Care |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 4, row UtilRate×PrimaryCare |
| T1 | T1 | C | NoteTime | Primary Care vs Non-Primary Care |  | main | ✓ |  |  |  | -0.1574 * | 0.0819 | * | Table 6, col Col 4, row UtilRate×PrimaryCare |
| T1 | C |  | NoteTime | Experience 0-9 years |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Dependent Variable: log(NoteTime), row UtilRate |
| T1 | T1 | C | NoteTime | Experience 0-9 years |  | main | ✓ |  |  |  | -0.6215 *** | 0.1054 | *** | Table 6, col Dependent Variable: log(NoteTime), row UtilRate |
| T1 | C |  | NoteTime | Low Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 2, row UtilRate |
| T1 | T1 | C | NoteTime | Low Proficiency |  | main | ✓ |  |  |  | -0.3010*** | 0.0819 | *** | Table 6, col Col 2, row UtilRate |
| T1 | C |  | NoteTime | Advanced Practice Provider |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 3, row UtilRate |
| T1 | T1 | C | NoteTime | Advanced Practice Provider |  | main | ✓ |  |  |  | -0.5146*** | 0.0847 | *** | Table 6, col Col 3, row UtilRate |
| T1 | C |  | NoteTime | Non-Primary Care |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Col 4, row UtilRate |
| T1 | T1 | C | NoteTime | Non-Primary Care |  | main | ✓ |  |  |  | -0.3619*** | 0.0526 | *** | Table 6, col Col 4, row UtilRate |

### Checks: 4 failing, 50 warnings

- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 6): "The system processes the dialogue and, at the end of the encounter, generates a draft note organized in a clinically fam"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 6): "The system processes the dialogue and, at the end of the encounter, generates a draft note organized in a clinically fam"
- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "generates a draft note organized in a clinically familiar structure, covering history, assessment, and plan. ... The cli"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "The system processes the dialogue and, at the end of the encounter, generates a draft note organized in a clinically fam"
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.0377 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.0166 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.0945 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 20062 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.0281 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 20062 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.0281 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.1211 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.1249 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:se` number_on_page_not_in_quote: se = 0.1462 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:se` number_on_page_not_in_quote: se = 0.1082 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].effect:se` number_on_page_not_in_quote: se = 0.0955 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:se` number_on_page_not_in_quote: se = 0.0947 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.1353 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` number_on_page_not_in_quote: n_obs = 17849 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:se` number_on_page_not_in_quote: se = 0.0819 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:se` number_on_page_not_in_quote: se = 0.1054 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 0.0819 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[88].effect:se` number_on_page_not_in_quote: se = 0.0847 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:n_obs` number_on_page_not_in_quote: n_obs = 17849 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:se` number_on_page_not_in_quote: se = 0.0526 is on the cited page but not in the quote
- **warn** `estimates[E31]` number_not_in_source_row: p_value = 0.11 is not in the cited row “UtilRate” nor its SE row
- **warn** `estimates[E42]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 2', 'row': 'UtilRate×ProficiencyModerate', 'page': 21}
- **warn** `estimates[E43]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 2', 'row': 'UtilRate×ProficiencyHigh', 'page': 21}
- **warn** `estimates[E44]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 3', 'row': 'UtilRate×TypePhysician', 'page': 21}
- **warn** `estimates[E45]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 3', 'row': 'UtilRate×TypeRF', 'page': 21}
- **warn** `estimates[E46]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 4', 'row': 'UtilRate×PrimaryCare', 'page': 21}
- **warn** `estimates[E51]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 2', 'row': 'UtilRate', 'page': 21}
- **warn** `estimates[E54]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 3', 'row': 'UtilRate', 'page': 21}
- **warn** `estimates[E57]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Col 4', 'row': 'UtilRate', 'page': 21}
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “log(nAppt)” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “log(nAppt) (SE)” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “log(nAppt)” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[19]` exhibit_row_unreferenced: row “UtilRate×PrimaryCare (SE)” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “” of Table 6 is never cited although the panel is in use
