# Split extraction, a trial — Generative AI and Physician Productivity (b27d8359b676)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 95,974 input and 86,953 output tokens, about $1.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical documentation in outpatient settings | Healthcare providers used an ambient AI documentation tool to automatically draft structured clinical notes during outpatient patient encounters, while their EHR usage and clinical productivity were tracked. | 2,094 providers (physicians, advanced practice providers, residents, and fellows) in a large East Coast healthcare system | p. 12 ✓ “The primary data source is the system’s EHR, which records provider activities at the provider-month level. The study period spans April 2023 to July 2024, yielding 15 months of longitudinal observation” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Never-treated providers | Did not adopt the AI documentation tool during the study period. | Providers who never adopted the tool | 1692 | p. 15 ✓ “This approach compares newly treated providers against a control group of 1,692 providers who never adopted the tool during the study window.” | p. 15 ✓ “This approach compares newly treated providers against a control group of 1,692 providers who never adopted the tool during the study window.” |
| T1 | T1 |  |  | AI Adopters | Adopted the ambient AI documentation tool with varying levels of utilization intensity. | Providers who adopted the tool | 402 | p. 12 ✓ “The total study population consists of N= 2,094 providers, of whom 402 adopted the AI tool during the observation window.” | p. 12 ✓ “The total study population consists of N= 2,094 providers, of whom 402 adopted the AI tool during the observation window.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_NoteTime | Monthly minutes spent on clinical note documentation | log minutes | down | performance | duration | productivity_time | worker | Derived from the EHR system logs recording time spent on note activities | p. 15 ✓ “Our primary dependent variable is the log-transformed monthly documentation time (log(NoteTime)).” |
| O_SystemTime | Monthly minutes spent active within the EHR system | log minutes | down | performance | duration | productivity_time | worker | Derived from the EHR system logs recording total active system time | p. 13 ✓ “Most notably, the mean Note Time is 690 minutes per month (approximately 11.5 hours), while total System Time averages 1,899 minutes per month.” |
| O_PajamaTime | Monthly minutes spent in the EHR outside of standard clinical hours | log minutes | down | performance | duration | productivity_time | worker | Derived from the EHR system logs recording activity outside clinical hours | p. 13 ✓ “Providers spend an average of 264 minutes per month on after-hours EHR activity, representing approximately 14% of total system time” |
| O_RVU | Monthly total Relative Value Units generated | log RVUs | up | performance | output_count | productivity_time | worker | Derived from financial records tied to provider billing performance | p. 11 ✓ “This capture efficiency should produce a measurable increase in clinical productivity, as reflected in RVUs and total billing charges, even if patient volume remains constant.” |
| O_Charges | Monthly clinical charges billed by the provider | log dollars | up | performance | other | productivity_time | worker | Derived from financial records tied to provider billing amounts | p. 4 ✓ “Third, we expand the set of evaluated outcomes beyond documentation time to include after-hours work and revenue-relevant productivity — specifically RVUs and patient charges” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_NoteTime | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation | p. 16 ✓ “The simple aggregate average treatment effect on the treated (ATT) indicates that adoption leads to a statistically significant 10.6% (1−e −0.112) reduction in monthly note-related work.” |
| E2 | T1 | T1 vs C | O_NoteTime | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation | p. 17 ✓ “Detailed coefficients for the dynamic and aggregated effects are provided in Table 4.” |
| E3 | T1 | T1 vs C | O_NoteTime | full sample |  | ai_vs_no_ai |  | Table 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation | p. 16 ✓ “When aggregated by exposure length (dynamic aggregate), this effect size increases slightly to 11.9%.” |
| E4 | T1 | T1 vs C | O_NoteTime | full sample | month -14 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -14 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E5 | T1 | T1 vs C | O_NoteTime | full sample | month -13 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -13 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E6 | T1 | T1 vs C | O_NoteTime | full sample | month -12 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -12 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E7 | T1 | T1 vs C | O_NoteTime | full sample | month -11 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -11 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E8 | T1 | T1 vs C | O_NoteTime | full sample | month -10 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -10 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E9 | T1 | T1 vs C | O_NoteTime | full sample | month -9 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -9 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E10 | T1 | T1 vs C | O_NoteTime | full sample | month -8 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -8 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E11 | T1 | T1 vs C | O_NoteTime | full sample | month -7 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -7 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E12 | T1 | T1 vs C | O_NoteTime | full sample | month -6 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -6 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E13 | T1 | T1 vs C | O_NoteTime | full sample | month -5 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -5 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E14 | T1 | T1 vs C | O_NoteTime | full sample | month -4 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -4 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E15 | T1 | T1 vs C | O_NoteTime | full sample | month -3 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -3 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E16 | T1 | T1 vs C | O_NoteTime | full sample | month -2 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -2 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E17 | T1 | T1 vs C | O_NoteTime | full sample | month -1 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -1 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E18 | T1 | T1 vs C | O_NoteTime | full sample | month 0 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 0 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E19 | T1 | T1 vs C | O_NoteTime | full sample | month 1 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 1 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E20 | T1 | T1 vs C | O_NoteTime | full sample | month 2 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 2 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E21 | T1 | T1 vs C | O_NoteTime | full sample | month 3 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 3 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E22 | T1 | T1 vs C | O_NoteTime | full sample | month 4 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 4 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E23 | T1 | T1 vs C | O_NoteTime | full sample | month 5 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 5 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E24 | T1 | T1 vs C | O_NoteTime | full sample | month 6 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 6 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E25 | T1 | T1 vs C | O_NoteTime | full sample | month 7 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 7 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E26 | T1 | T1 vs C | O_NoteTime | full sample | month 8 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 8 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E27 | T1 | T1 vs C | O_NoteTime | full sample | month 9 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 9 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E28 | T1 | T1 vs C | O_NoteTime | full sample | month 10 | ai_vs_no_ai |  | Table 4, Figure 3 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 10 | p. 17 ✓ “Figure 3 ... Event study estimates for the impact of the AI ambient documentation tool on provider note activity.” |
| E29 | T1 | T1 vs C | O_NoteTime | full sample |  | ai_vs_no_ai |  | Table 5, Figure 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E30 | T1 | T1 vs C | O_SystemTime | full sample |  | ai_vs_no_ai |  | Table 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent active within the EHR system | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E31 | T1 | T1 vs C | O_PajamaTime | full sample |  | ai_vs_no_ai |  | Table 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent in the EHR outside of standard clinical hours | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E32 | T1 | T1 vs C | O_RVU | full sample |  | ai_vs_no_ai |  | Table 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly total Relative Value Units generated | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E33 | T1 | T1 vs C | O_Charges | full sample |  | ai_vs_no_ai |  | Table 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly clinical charges billed by the provider | p. 19 ✓ “The results, summarized in Table 5, show that as providers increase tool usage across a larger share of their encounters, the benefits scale significantly.” |
| E34 | T1 | T1 vs C | O_NoteTime | 0-13% utilization |  | ai_vs_no_ai |  | Figure 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 0-13% utilization | p. 20 ✓ “As illustrated in Figure 4(b), the estimated impact follows a clear, monotonic progression across all four cohorts.” |
| E35 | T1 | T1 vs C | O_NoteTime | 13-42% utilization |  | ai_vs_no_ai |  | Figure 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 13-42% utilization | p. 20 ✓ “As illustrated in Figure 4(b), the estimated impact follows a clear, monotonic progression across all four cohorts.” |
| E36 | T1 | T1 vs C | O_NoteTime | 42-68% utilization |  | ai_vs_no_ai |  | Figure 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 42-68% utilization | p. 20 ✓ “As illustrated in Figure 4(b), the estimated impact follows a clear, monotonic progression across all four cohorts.” |
| E37 | T1 | T1 vs C | O_NoteTime | 68-100% utilization |  | ai_vs_no_ai |  | Figure 4 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 68-100% utilization | p. 20 ✓ “As illustrated in Figure 4(b), the estimated impact follows a clear, monotonic progression across all four cohorts.” |
| E38 | T1 | T1 vs C | O_NoteTime | 0-9 years of experience |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 0-9 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E39 | T1 | T1 vs C | O_NoteTime | 10-19 years of experience |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 10-19 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E40 | T1 | T1 vs C | O_NoteTime | 20-29 years of experience |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 20-29 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E41 | T1 | T1 vs C | O_NoteTime | 30-69 years of experience |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 30-69 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E42 | T1 | T1 vs C | O_NoteTime | Low proficiency |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Low proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E43 | T1 | T1 vs C | O_NoteTime | Moderate proficiency |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Moderate proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E44 | T1 | T1 vs C | O_NoteTime | High proficiency |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for High proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E45 | T1 | T1 vs C | O_NoteTime | Non-Primary Care |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Non-Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E46 | T1 | T1 vs C | O_NoteTime | Primary Care |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E47 | T1 | T1 vs C | O_NoteTime | Advanced Practice Provider |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Advanced Practice Provider | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E48 | T1 | T1 vs C | O_NoteTime | Physician |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Physician | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E49 | T1 | T1 vs C | O_NoteTime | Resident/Fellow |  | ai_vs_no_ai |  | Figure 5 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Resident/Fellow | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E50 | T1 | T1 vs C | O_NoteTime | 10-19 years vs 0-9 years of experience |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 10-19 years vs 0-9 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E51 | T1 | T1 vs C | O_NoteTime | 20-29 years vs 0-9 years of experience |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 20-29 years vs 0-9 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E52 | T1 | T1 vs C | O_NoteTime | 30-65 years vs 0-9 years of experience |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 30-65 years vs 0-9 years of experience | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E53 | T1 | T1 vs C | O_NoteTime | Moderate vs Low proficiency |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Moderate vs Low proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E54 | T1 | T1 vs C | O_NoteTime | High vs Low proficiency |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for High vs Low proficiency | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E55 | T1 | T1 vs C | O_NoteTime | Physician vs Advanced Practice Provider |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Physician vs Advanced Practice Provider | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E56 | T1 | T1 vs C | O_NoteTime | Resident/Fellow vs Advanced Practice Provider |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Resident/Fellow vs Advanced Practice Provider | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |
| E57 | T1 | T1 vs C | O_NoteTime | Primary Care vs Non-Primary Care |  | interaction |  | Table 6 | In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Primary Care vs Non-Primary Care | p. 22 ✓ “These results, detailed in Table 6 and visualized in Figure 5, show that while the tool is broadly effective, its operational impact is significantly shaped by the provider’s professional background” |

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

### E1 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate | Staggered Difference-in-Differences |  | 690 |  |  |  |  |  | -0.112 | -0.112 | difference_in_differences | log_points | 0.029 |  |  | *** |  |  | p. 18 ✓ “Simple Aggregate \| -0.112 \| (0.029)***” | p. 16 ✓ “The simple aggregate average treatment effect on the treated (ATT) indicates that adoption leads to a statistically significant 10.6% (1−e −0.112) reduction in monthly note-related work.” |
| E1_robust | robustness | text | Staggered Difference-in-Differences with not-yet-treated providers in control group |  | 690 |  |  |  |  |  | -0.113 | -0.113 | difference_in_differences | log_points |  |  |  |  |  |  | p. 18 ✓ “with a nearly identical simple aggregate effect of -0.113 compared to our primary -0.112 estimate.” |  |

*Why E1_main is the main estimate:* Primary aggregated ATT estimate from the main results table.

### E2 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_supp | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate | Staggered Difference-in-Differences |  | 690 |  |  |  |  |  | -0.082 | -0.082 | difference_in_differences | log_points | 0.024 |  |  | *** |  |  | p. 18 ✓ “Group Aggregate \| -0.082 \| (0.024)***” |  |

*Why E2_supp is the main estimate:* Alternative aggregation of the treatment effect reported alongside the main specification.

### E3 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_supp | main | Table 4, panel A. Aggregated Average Effects, col Estimate, row Dynamic Aggregate | Staggered Difference-in-Differences |  | 690 |  |  |  |  |  | -0.127 | -0.127 | difference_in_differences | log_points | 0.033 |  |  | *** |  |  | p. 18 ✓ “Dynamic Aggregate \| -0.127 \| (0.033)***” | p. 16 ✓ “When aggregated by exposure length (dynamic aggregate), this effect size increases slightly to 11.9%.” |

*Why E3_supp is the main estimate:* Alternative aggregation of the treatment effect reported alongside the main specification.

### E4 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -14

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 4, panel B. Event Study, col Estimate, row -14 | Staggered Difference-in-Differences, relative month -14 |  | 690 |  |  |  |  |  | 0.086 | 0.086 | difference_in_differences | log_points | 0.078 |  |  |  |  |  | p. 18 ✓ “-14 \| 0.086 \| (0.078)” |  |

*Why E4_main is the main estimate:* Event study estimate presented in the main results table.

### E5 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 4, panel B. Event Study, col Estimate, row -13 | Staggered Difference-in-Differences, relative month -13 |  | 690 |  |  |  |  |  | -0.015 | -0.015 | difference_in_differences | log_points | 0.05 |  |  |  |  |  | p. 18 ✓ “-13 \| -0.015 \| (0.050)” |  |

*Why E5_main is the main estimate:* Event study estimate presented in the main results table.

### E6 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 4, panel B. Event Study, col Estimate, row -12 | Staggered Difference-in-Differences, relative month -12 |  | 690 |  |  |  |  |  | 0.053 | 0.053 | difference_in_differences | log_points | 0.048 |  |  |  |  |  | p. 18 ✓ “-12 \| 0.053 \| (0.048)” |  |

*Why E6_main is the main estimate:* Event study estimate presented in the main results table.

### E7 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 4, panel B. Event Study, col Estimate, row -11 | Staggered Difference-in-Differences, relative month -11 |  | 690 |  |  |  |  |  | 0.067 | 0.067 | difference_in_differences | log_points | 0.052 |  |  |  |  |  | p. 18 ✓ “-11 \| 0.067 \| (0.052)” |  |

*Why E7_main is the main estimate:* Event study estimate presented in the main results table.

### E8 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 4, panel B. Event Study, col Estimate, row -10 | Staggered Difference-in-Differences, relative month -10 |  | 690 |  |  |  |  |  | 0.057 | 0.057 | difference_in_differences | log_points | 0.046 |  |  |  |  |  | p. 18 ✓ “-10 \| 0.057 \| (0.046)” |  |

*Why E8_main is the main estimate:* Event study estimate presented in the main results table.

### E9 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 4, panel B. Event Study, col Estimate, row -9 | Staggered Difference-in-Differences, relative month -9 |  | 690 |  |  |  |  |  | -0.010 | -0.01 | difference_in_differences | log_points | 0.043 |  |  |  |  |  | p. 18 ✓ “-9 \| -0.010 \| (0.043)” |  |

*Why E9_main is the main estimate:* Event study estimate presented in the main results table.

### E10 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 4, panel B. Event Study, col Estimate, row -8 | Staggered Difference-in-Differences, relative month -8 |  | 690 |  |  |  |  |  | -0.012 | -0.012 | difference_in_differences | log_points | 0.044 |  |  |  |  |  | p. 18 ✓ “-8 \| -0.012 \| (0.044)” |  |

*Why E10_main is the main estimate:* Event study estimate presented in the main results table.

### E11 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 4, panel B. Event Study, col Estimate, row -7 | Staggered Difference-in-Differences, relative month -7 |  | 690 |  |  |  |  |  | 0.032 | 0.032 | difference_in_differences | log_points | 0.036 |  |  |  |  |  | p. 18 ✓ “-7 \| 0.032 \| (0.036)” |  |

*Why E11_main is the main estimate:* Event study estimate presented in the main results table.

### E12 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 4, panel B. Event Study, col Estimate, row -6 | Staggered Difference-in-Differences, relative month -6 |  | 690 |  |  |  |  |  | 0.018 | 0.018 | difference_in_differences | log_points | 0.031 |  |  |  |  |  | p. 18 ✓ “-6 \| 0.018 \| (0.031)” |  |

*Why E12_main is the main estimate:* Event study estimate presented in the main results table.

### E13 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 4, panel B. Event Study, col Estimate, row -5 | Staggered Difference-in-Differences, relative month -5 |  | 690 |  |  |  |  |  | 0.048 | 0.048 | difference_in_differences | log_points | 0.031 |  |  |  |  |  | p. 18 ✓ “-5 \| 0.048 \| (0.031)” |  |

*Why E13_main is the main estimate:* Event study estimate presented in the main results table.

### E14 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 4, panel B. Event Study, col Estimate, row -4 | Staggered Difference-in-Differences, relative month -4 |  | 690 |  |  |  |  |  | 0.016 | 0.016 | difference_in_differences | log_points | 0.026 |  |  |  |  |  | p. 18 ✓ “-4 \| 0.016 \| (0.026)” |  |

*Why E14_main is the main estimate:* Event study estimate presented in the main results table.

### E15 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 4, panel B. Event Study, col Estimate, row -3 | Staggered Difference-in-Differences, relative month -3 |  | 690 |  |  |  |  |  | 0.027 | 0.027 | difference_in_differences | log_points | 0.025 |  |  |  |  |  | p. 18 ✓ “-3 \| 0.027 \| (0.025)” |  |

*Why E15_main is the main estimate:* Event study estimate presented in the main results table.

### E16 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 4, panel B. Event Study, col Estimate, row -2 | Staggered Difference-in-Differences, relative month -2 |  | 690 |  |  |  |  |  | 0.002 | 0.002 | difference_in_differences | log_points | 0.029 |  |  |  |  |  | p. 18 ✓ “-2 \| 0.002 \| (0.029)” |  |

*Why E16_main is the main estimate:* Event study estimate presented in the main results table.

### E17 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month -1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 4, panel B. Event Study, col Estimate, row -1 | Staggered Difference-in-Differences, relative month -1 |  | 690 |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences | log_points | 0.027 |  |  |  |  |  | p. 18 ✓ “-1 \| 0.012 \| (0.027)” |  |

*Why E17_main is the main estimate:* Event study estimate presented in the main results table.

### E18 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 4, panel B. Event Study, col Estimate, row 0 | Staggered Difference-in-Differences, relative month 0 |  | 690 |  |  |  |  |  | 0.024 | 0.024 | difference_in_differences | log_points | 0.026 |  |  |  |  |  | p. 18 ✓ “0 \| 0.024 \| (0.026)” |  |

*Why E18_main is the main estimate:* Event study estimate presented in the main results table.

### E19 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 4, panel B. Event Study, col Estimate, row 1 | Staggered Difference-in-Differences, relative month 1 |  | 690 |  |  |  |  |  | -0.108 | -0.108 | difference_in_differences | log_points | 0.033 |  |  | *** |  |  | p. 18 ✓ “1 \| -0.108 \| (0.033)***” |  |

*Why E19_main is the main estimate:* Event study estimate presented in the main results table.

### E20 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 4, panel B. Event Study, col Estimate, row 2 | Staggered Difference-in-Differences, relative month 2 |  | 690 |  |  |  |  |  | -0.123 | -0.123 | difference_in_differences | log_points | 0.034 |  |  | *** |  |  | p. 18 ✓ “2 \| -0.123 \| (0.034)***” |  |

*Why E20_main is the main estimate:* Event study estimate presented in the main results table.

### E21 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 4, panel B. Event Study, col Estimate, row 3 | Staggered Difference-in-Differences, relative month 3 |  | 690 |  |  |  |  |  | -0.137 | -0.137 | difference_in_differences | log_points | 0.036 |  |  | *** |  |  | p. 18 ✓ “3 \| -0.137 \| (0.036)***” |  |

*Why E21_main is the main estimate:* Event study estimate presented in the main results table.

### E22 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 4, panel B. Event Study, col Estimate, row 4 | Staggered Difference-in-Differences, relative month 4 |  | 690 |  |  |  |  |  | -0.153 | -0.153 | difference_in_differences | log_points | 0.035 |  |  | *** |  |  | p. 18 ✓ “4 \| -0.153 \| (0.035)***” |  |

*Why E22_main is the main estimate:* Event study estimate presented in the main results table.

### E23 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 4, panel B. Event Study, col Estimate, row 5 | Staggered Difference-in-Differences, relative month 5 |  | 690 |  |  |  |  |  | -0.083 | -0.083 | difference_in_differences | log_points | 0.036 |  |  | ** |  |  | p. 18 ✓ “5 \| -0.083 \| (0.036)**” |  |

*Why E23_main is the main estimate:* Event study estimate presented in the main results table.

### E24 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 4, panel B. Event Study, col Estimate, row 6 | Staggered Difference-in-Differences, relative month 6 |  | 690 |  |  |  |  |  | -0.149 | -0.149 | difference_in_differences | log_points | 0.044 |  |  | *** |  |  | p. 18 ✓ “6 \| -0.149 \| (0.044)***” |  |

*Why E24_main is the main estimate:* Event study estimate presented in the main results table.

### E25 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 4, panel B. Event Study, col Estimate, row 7 | Staggered Difference-in-Differences, relative month 7 |  | 690 |  |  |  |  |  | -0.193 | -0.193 | difference_in_differences | log_points | 0.053 |  |  | *** |  |  | p. 18 ✓ “7 \| -0.193 \| (0.053)***” |  |

*Why E25_main is the main estimate:* Event study estimate presented in the main results table.

### E26 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 4, panel B. Event Study, col Estimate, row 8 | Staggered Difference-in-Differences, relative month 8 |  | 690 |  |  |  |  |  | -0.166 | -0.166 | difference_in_differences | log_points | 0.053 |  |  | *** |  |  | p. 18 ✓ “8 \| -0.166 \| (0.053)***” |  |

*Why E26_main is the main estimate:* Event study estimate presented in the main results table.

### E27 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 4, panel B. Event Study, col Estimate, row 9 | Staggered Difference-in-Differences, relative month 9 |  | 690 |  |  |  |  |  | -0.120 | -0.12 | difference_in_differences | log_points | 0.058 |  |  | ** |  |  | p. 18 ✓ “9 \| -0.120 \| (0.058)**” |  |

*Why E27_main is the main estimate:* Event study estimate presented in the main results table.

### E28 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, at month 10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 4, panel B. Event Study, col Estimate, row 10 | Staggered Difference-in-Differences, relative month 10 |  | 690 |  |  |  |  |  | -0.189 | -0.189 | difference_in_differences | log_points | 0.073 |  |  | *** |  |  | p. 18 ✓ “10 \| -0.189 \| (0.073)***” |  |

*Why E28_main is the main estimate:* Event study estimate presented in the main results table.

### E29 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 5, col log(NoteTime), row UtilRate | Two-way fixed effects with continuous utilization rate |  | 690 |  |  |  |  | 22939 | -0.4072 *** | -0.4072 | regression_coefficient | log_points | 0.0377 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Specifically, a 50 percentage point increase in AI utilization is associated with an 18% reduction in note-related activities” |

*Why E29_main is the main estimate:* Main effect of continuous utilization rate on documentation time.

### E30 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent active within the EHR system

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 5, col log(SystemTime), row UtilRate | Two-way fixed effects with continuous utilization rate |  | 1899 |  |  |  |  | 22939 | -0.1087*** | -0.1087 | regression_coefficient | log_points | 0.0166 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “and a 5% decrease in total system time.” |

*Why E30_main is the main estimate:* Main effect of continuous utilization rate on total EHR system time.

### E31 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent in the EHR outside of standard clinical hours

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 5, col log(PajamaTime), row UtilRate | Two-way fixed effects with continuous utilization rate |  | 264 |  |  |  |  | 22939 | -0.1493 | -0.1493 | regression_coefficient | log_points | 0.0945 |  | 0.11 |  |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “The tool also appears to mitigate administrative burden outside of clinical hours, as evidenced by a 7% decline in after-hours documentation time, although this coefficient is just shy of conventional statistical significance (p= 0.11).” |

*Why E31_main is the main estimate:* Main effect of continuous utilization rate on after-hours EHR time.

### E32 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly total Relative Value Units generated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 5, col log(RVU), row UtilRate | Two-way fixed effects with continuous utilization rate |  | 778 |  |  |  |  | 20062 | 0.1058 *** | 0.1058 | regression_coefficient | log_points | 0.0281 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Importantly, these administrative time savings translate into tangible productivity gains; we find a 5% increase in both Relative Value Units and total charges.” |

*Why E32_main is the main estimate:* Main effect of continuous utilization rate on RVUs.

### E33 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly clinical charges billed by the provider

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 5, col log(Charges), row UtilRate | Two-way fixed effects with continuous utilization rate |  | 131092 |  |  |  |  | 20062 | 0.1091*** | 0.1091 | regression_coefficient | log_points | 0.0281 |  |  | *** |  | Provider | p. 19 ✓ “UtilRate \| -0.4072 *** \| -0.1087*** \| -0.1493 \| 0.1058 *** \| 0.1091***” | p. 19 ✓ “Importantly, these administrative time savings translate into tangible productivity gains; we find a 5% increase in both Relative Value Units and total charges.” |

*Why E33_main is the main estimate:* Main effect of continuous utilization rate on charges.

### E34 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 0-13% utilization

*No estimate mapped.*

### E35 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 13-42% utilization

*No estimate mapped.*

### E36 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 42-68% utilization

*No estimate mapped.*

### E37 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 68-100% utilization

*No estimate mapped.*

### E38 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 0-9 years of experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table 6, col 1, row UtilRate | Two-way fixed effects with continuous utilization rate, interacting with Experience |  | 690 |  |  |  |  | 17202 | -0.6215 *** | -0.6215 | regression_coefficient | log_points | 0.1054 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.6215 ***” |  |

*Why E38_main is the main estimate:* Main effect of UtilRate in the interaction model where 0-9 years experience is the baseline.

### E39 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 10-19 years of experience

*No estimate mapped.*

### E40 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 20-29 years of experience

*No estimate mapped.*

### E41 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 30-69 years of experience

*No estimate mapped.*

### E42 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Low proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table 6, col 2, row UtilRate | Two-way fixed effects with continuous utilization rate, interacting with Proficiency |  | 690 |  |  |  |  | 22814 | -0.3010*** | -0.301 | regression_coefficient | log_points | 0.0819 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.3010***” |  |

*Why E42_main is the main estimate:* Main effect of UtilRate in the interaction model where Low Proficiency is the baseline.

### E43 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Moderate proficiency

*No estimate mapped.*

### E44 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for High proficiency

*No estimate mapped.*

### E45 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Non-Primary Care

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table 6, col 4, row UtilRate | Two-way fixed effects with continuous utilization rate, interacting with Primary Care |  | 690 |  |  |  |  | 17849 | -0.3619*** | -0.3619 | regression_coefficient | log_points | 0.0526 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.3619***” |  |

*Why E45_main is the main estimate:* Main effect of UtilRate in the interaction model where Non-Primary Care is the baseline.

### E46 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Primary Care

*No estimate mapped.*

### E47 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Advanced Practice Provider

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_main | main | Table 6, col 3, row UtilRate | Two-way fixed effects with continuous utilization rate, interacting with Provider Type |  | 690 |  |  |  |  | 22939 | -0.5146*** | -0.5146 | regression_coefficient | log_points | 0.0847 |  |  | *** |  | Provider | p. 21 ✓ “UtilRate \| -0.5146***” |  |

*Why E47_main is the main estimate:* Main effect of UtilRate in the interaction model where APP is the baseline.

### E48 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Physician

*No estimate mapped.*

### E49 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Resident/Fellow

*No estimate mapped.*

### E50 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 10-19 years vs 0-9 years of experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | Table 6, col 1, row UtilRate×Experience10-19 | Two-way fixed effects interacting utilization rate with Experience10-19 |  | 690 |  |  |  |  | 17202 | 0.2596 ** | 0.2596 | interaction | log_points | 0.1211 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience10-19 \| 0.2596 **” |  |

*Why E50_main is the main estimate:* Main moderation effect of 10-19 years experience relative to 0-9 years.

### E51 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 20-29 years vs 0-9 years of experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | Table 6, col 1, row UtilRate×Experience20-29 | Two-way fixed effects interacting utilization rate with Experience20-29 |  | 690 |  |  |  |  | 17202 | 0.2483 ** | 0.2483 | interaction | log_points | 0.1249 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience20-29 \| 0.2483 **” |  |

*Why E51_main is the main estimate:* Main moderation effect of 20-29 years experience relative to 0-9 years.

### E52 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for 30-65 years vs 0-9 years of experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Table 6, col 1, row UtilRate×Experience30-65 | Two-way fixed effects interacting utilization rate with Experience30-65 |  | 690 |  |  |  |  | 17202 | 0.2874 ** | 0.2874 | interaction | log_points | 0.1462 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×Experience30-65 \| 0.2874 **” |  |

*Why E52_main is the main estimate:* Main moderation effect of 30-65 years experience relative to 0-9 years.

### E53 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Moderate vs Low proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | Table 6, col 2, row UtilRate×ProficiencyModerate | Two-way fixed effects interacting utilization rate with ProficiencyModerate |  | 690 |  |  |  |  | 22814 | 0.0238 | 0.0238 | interaction | log_points | 0.1082 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×ProficiencyModerate \| 0.0238” |  |

*Why E53_main is the main estimate:* Main moderation effect of Moderate Proficiency relative to Low Proficiency.

### E54 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for High vs Low proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_main | main | Table 6, col 2, row UtilRate×ProficiencyHigh | Two-way fixed effects interacting utilization rate with ProficiencyHigh |  | 690 |  |  |  |  | 22814 | -0.2005 ** | -0.2005 | interaction | log_points | 0.0955 |  |  | ** |  | Provider | p. 21 ✓ “UtilRate×ProficiencyHigh \| -0.2005 **” |  |

*Why E54_main is the main estimate:* Main moderation effect of High Proficiency relative to Low Proficiency.

### E55 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Physician vs Advanced Practice Provider

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_main | main | Table 6, col 3, row UtilRate×TypePhysician | Two-way fixed effects interacting utilization rate with TypePhysician |  | 690 |  |  |  |  | 22939 | 0.1287 | 0.1287 | interaction | log_points | 0.0947 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×TypePhysician \| 0.1287” |  |

*Why E55_main is the main estimate:* Main moderation effect of Physician relative to APP.

### E56 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Resident/Fellow vs Advanced Practice Provider

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_main | main | Table 6, col 3, row UtilRate×TypeRF | Two-way fixed effects interacting utilization rate with TypeRF |  | 690 |  |  |  |  | 22939 | 0.2054 | 0.2054 | interaction | log_points | 0.1353 |  |  |  |  | Provider | p. 21 ✓ “UtilRate×TypeRF \| 0.2054” |  |

*Why E56_main is the main estimate:* Main moderation effect of Resident/Fellow relative to APP.

### E57 — In Clinical documentation in outpatient settings, AI Adopters versus Never-treated providers on Monthly minutes spent on clinical note documentation, for Primary Care vs Non-Primary Care

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | Table 6, col 4, row UtilRate×PrimaryCare | Two-way fixed effects interacting utilization rate with PrimaryCare |  | 690 |  |  |  |  | 17849 | -0.1574 * | -0.1574 | interaction | log_points | 0.0819 |  |  | * |  | Provider | p. 21 ✓ “UtilRate×PrimaryCare \| -0.1574 *” |  |

*Why E57_main is the main estimate:* Main moderation effect of Primary Care relative to Non-Primary Care.

### Estimands without a number

- E34: Estimand relies on Figure 4b, which visualizes the effects by utilization quartiles but does not print the point estimates.
- E35: Estimand relies on Figure 4b, which visualizes the effects by utilization quartiles but does not print the point estimates.
- E36: Estimand relies on Figure 4b, which visualizes the effects by utilization quartiles but does not print the point estimates.
- E37: Estimand relies on Figure 4b, which visualizes the effects by utilization quartiles but does not print the point estimates.
- E39: Estimand represents a subgroup effect (total effect for 10-19 years) visualized in Figure 5a, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E40: Estimand represents a subgroup effect (total effect for 20-29 years) visualized in Figure 5a, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E41: Estimand represents a subgroup effect (total effect for 30-65 years) visualized in Figure 5a, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E43: Estimand represents a subgroup effect (total effect for Moderate Proficiency) visualized in Figure 5b, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E44: Estimand represents a subgroup effect (total effect for High Proficiency) visualized in Figure 5b, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E46: Estimand represents a subgroup effect (total effect for Primary Care) visualized in Figure 5c, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E48: Estimand represents a subgroup effect (total effect for Physician) visualized in Figure 5d, but numbers are neither printed in the figure nor explicitly calculated in Table 6.
- E49: Estimand represents a subgroup effect (total effect for Resident/Fellow) visualized in Figure 5d, but numbers are neither printed in the figure nor explicitly calculated in Table 6.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "observational" (p. 12 ✓) |
| identification_strategy | "difference_in_differences" (p. 15 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 12 ✓) |
| period_start_year | 2023 (p. 12 ✓) |
| period_start_month | 4 |
| period_end_year | 2024 (p. 12 ✓) |
| period_end_month | 7 |
| sample_size | 2094 (p. 12 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 15 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 15 ✓) |
| study_notes | "Data for August 2023 is excluded due to missing EHR activity records." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "clinical documentation in outpatient settings" |
| task_label | "writing_editing" (p. 12 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "co_present" (p. 12 ✓) |
| task_notes | "Providers conduct patient visits and subsequently evaluate and record the clinical documentation. For the treated group, AI automates the drafting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Never-treated providers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "providers who never adopted the tool during the study window" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 12 ✓) |
| n_arm | 1692 (p. 15 ✓) |
| arm_description | "Did not adopt the AI documentation tool during the study period." (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Adopters" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "providers who adopted the AI tool during the observation window" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 12 ✓) |
| n_arm | 402 (p. 12 ✓) |
| arm_description | "Adopted the ambient AI documentation tool with varying levels of utilization intensity." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ambient documentation tool" (p. 12 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "adoption" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 88 result row(s) (42 reference-arm rows, 87 marked main). Quotes found: 175/175.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample |  | main | ✓ |  |  |  | -0.112 | 0.029 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Simple Aggregate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample |  | robustness |  |  |  |  | -0.113 |  |  | text |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample |  | main | ✓ |  |  |  | -0.082 | 0.024 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample |  | main | ✓ |  |  |  | -0.127 | 0.033 | *** | Table 4, panel A. Aggregated Average Effects, col Estimate, row Dynamic Aggregate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -14 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -14 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -14 | main | ✓ |  |  |  | 0.086 | 0.078 |  | Table 4, panel B. Event Study, col Estimate, row -14 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -13 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -13 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -13 | main | ✓ |  |  |  | -0.015 | 0.05 |  | Table 4, panel B. Event Study, col Estimate, row -13 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -12 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -12 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -12 | main | ✓ |  |  |  | 0.053 | 0.048 |  | Table 4, panel B. Event Study, col Estimate, row -12 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -11 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -11 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -11 | main | ✓ |  |  |  | 0.067 | 0.052 |  | Table 4, panel B. Event Study, col Estimate, row -11 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -10 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -10 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -10 | main | ✓ |  |  |  | 0.057 | 0.046 |  | Table 4, panel B. Event Study, col Estimate, row -10 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -9 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -9 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -9 | main | ✓ |  |  |  | -0.010 | 0.043 |  | Table 4, panel B. Event Study, col Estimate, row -9 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -8 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -8 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -8 | main | ✓ |  |  |  | -0.012 | 0.044 |  | Table 4, panel B. Event Study, col Estimate, row -8 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -7 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -7 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -7 | main | ✓ |  |  |  | 0.032 | 0.036 |  | Table 4, panel B. Event Study, col Estimate, row -7 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -6 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -6 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -6 | main | ✓ |  |  |  | 0.018 | 0.031 |  | Table 4, panel B. Event Study, col Estimate, row -6 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -5 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -5 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -5 | main | ✓ |  |  |  | 0.048 | 0.031 |  | Table 4, panel B. Event Study, col Estimate, row -5 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -4 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -4 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -4 | main | ✓ |  |  |  | 0.016 | 0.026 |  | Table 4, panel B. Event Study, col Estimate, row -4 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -3 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -3 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -3 | main | ✓ |  |  |  | 0.027 | 0.025 |  | Table 4, panel B. Event Study, col Estimate, row -3 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -2 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -2 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -2 | main | ✓ |  |  |  | 0.002 | 0.029 |  | Table 4, panel B. Event Study, col Estimate, row -2 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month -1 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row -1 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month -1 | main | ✓ |  |  |  | 0.012 | 0.027 |  | Table 4, panel B. Event Study, col Estimate, row -1 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 0 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 0 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 0 | main | ✓ |  |  |  | 0.024 | 0.026 |  | Table 4, panel B. Event Study, col Estimate, row 0 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 1 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 1 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 1 | main | ✓ |  |  |  | -0.108 | 0.033 | *** | Table 4, panel B. Event Study, col Estimate, row 1 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 2 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 2 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 2 | main | ✓ |  |  |  | -0.123 | 0.034 | *** | Table 4, panel B. Event Study, col Estimate, row 2 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 3 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 3 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 3 | main | ✓ |  |  |  | -0.137 | 0.036 | *** | Table 4, panel B. Event Study, col Estimate, row 3 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 4 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 4 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 4 | main | ✓ |  |  |  | -0.153 | 0.035 | *** | Table 4, panel B. Event Study, col Estimate, row 4 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 5 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 5 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 5 | main | ✓ |  |  |  | -0.083 | 0.036 | ** | Table 4, panel B. Event Study, col Estimate, row 5 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 6 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 6 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 6 | main | ✓ |  |  |  | -0.149 | 0.044 | *** | Table 4, panel B. Event Study, col Estimate, row 6 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 7 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 7 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 7 | main | ✓ |  |  |  | -0.193 | 0.053 | *** | Table 4, panel B. Event Study, col Estimate, row 7 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 8 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 8 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 8 | main | ✓ |  |  |  | -0.166 | 0.053 | *** | Table 4, panel B. Event Study, col Estimate, row 8 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 9 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 9 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 9 | main | ✓ |  |  |  | -0.120 | 0.058 | ** | Table 4, panel B. Event Study, col Estimate, row 9 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | full sample | month 10 | reference | ✓ |  |  |  |  |  |  | Table 4, panel B. Event Study, col Estimate, row 10 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample | month 10 | main | ✓ |  |  |  | -0.189 | 0.073 | *** | Table 4, panel B. Event Study, col Estimate, row 10 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | full sample |  | main | ✓ |  |  |  | -0.4072 *** | 0.0377 | *** | Table 5, col log(NoteTime), row UtilRate |
| T1 | C |  | Monthly minutes spent active within the EHR system | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(SystemTime), row UtilRate |
| T1 | T1 | C | Monthly minutes spent active within the EHR system | full sample |  | main | ✓ |  |  |  | -0.1087*** | 0.0166 | *** | Table 5, col log(SystemTime), row UtilRate |
| T1 | C |  | Monthly minutes spent in the EHR outside of standard clinical hours | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(PajamaTime), row UtilRate |
| T1 | T1 | C | Monthly minutes spent in the EHR outside of standard clinical hours | full sample |  | main | ✓ |  |  |  | -0.1493 | 0.0945 | 0.11 | Table 5, col log(PajamaTime), row UtilRate |
| T1 | C |  | Monthly total Relative Value Units generated | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(RVU), row UtilRate |
| T1 | T1 | C | Monthly total Relative Value Units generated | full sample |  | main | ✓ |  |  |  | 0.1058 *** | 0.0281 | *** | Table 5, col log(RVU), row UtilRate |
| T1 | C |  | Monthly clinical charges billed by the provider | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col log(Charges), row UtilRate |
| T1 | T1 | C | Monthly clinical charges billed by the provider | full sample |  | main | ✓ |  |  |  | 0.1091*** | 0.0281 | *** | Table 5, col log(Charges), row UtilRate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | 0-9 years of experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 1, row UtilRate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | 0-9 years of experience |  | main | ✓ |  |  |  | -0.6215 *** | 0.1054 | *** | Table 6, col 1, row UtilRate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Low proficiency |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 2, row UtilRate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Low proficiency |  | main | ✓ |  |  |  | -0.3010*** | 0.0819 | *** | Table 6, col 2, row UtilRate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Advanced Practice Provider |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 3, row UtilRate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Advanced Practice Provider |  | main | ✓ |  |  |  | -0.5146*** | 0.0847 | *** | Table 6, col 3, row UtilRate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Non-Primary Care |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 4, row UtilRate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Non-Primary Care |  | main | ✓ |  |  |  | -0.3619*** | 0.0526 | *** | Table 6, col 4, row UtilRate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | 10-19 years vs 0-9 years of experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 1, row UtilRate×Experience10-19 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | 10-19 years vs 0-9 years of experience |  | main | ✓ |  |  |  | 0.2596 ** | 0.1211 | ** | Table 6, col 1, row UtilRate×Experience10-19 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | 20-29 years vs 0-9 years of experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 1, row UtilRate×Experience20-29 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | 20-29 years vs 0-9 years of experience |  | main | ✓ |  |  |  | 0.2483 ** | 0.1249 | ** | Table 6, col 1, row UtilRate×Experience20-29 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | 30-65 years vs 0-9 years of experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 1, row UtilRate×Experience30-65 |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | 30-65 years vs 0-9 years of experience |  | main | ✓ |  |  |  | 0.2874 ** | 0.1462 | ** | Table 6, col 1, row UtilRate×Experience30-65 |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Moderate vs Low proficiency |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 2, row UtilRate×ProficiencyModerate |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Moderate vs Low proficiency |  | main | ✓ |  |  |  | 0.0238 | 0.1082 |  | Table 6, col 2, row UtilRate×ProficiencyModerate |
| T1 | C |  | Monthly minutes spent on clinical note documentation | High vs Low proficiency |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 2, row UtilRate×ProficiencyHigh |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | High vs Low proficiency |  | main | ✓ |  |  |  | -0.2005 ** | 0.0955 | ** | Table 6, col 2, row UtilRate×ProficiencyHigh |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Physician vs Advanced Practice Provider |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 3, row UtilRate×TypePhysician |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Physician vs Advanced Practice Provider |  | main | ✓ |  |  |  | 0.1287 | 0.0947 |  | Table 6, col 3, row UtilRate×TypePhysician |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Resident/Fellow vs Advanced Practice Provider |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 3, row UtilRate×TypeRF |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Resident/Fellow vs Advanced Practice Provider |  | main | ✓ |  |  |  | 0.2054 | 0.1353 |  | Table 6, col 3, row UtilRate×TypeRF |
| T1 | C |  | Monthly minutes spent on clinical note documentation | Primary Care vs Non-Primary Care |  | reference | ✓ |  |  |  |  |  |  | Table 6, col 4, row UtilRate×PrimaryCare |
| T1 | T1 | C | Monthly minutes spent on clinical note documentation | Primary Care vs Non-Primary Care |  | main | ✓ |  |  |  | -0.1574 * | 0.0819 | * | Table 6, col 4, row UtilRate×PrimaryCare |

### Checks: 3 failing, 156 warnings

- **fail** `tasks[0].results[3]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[4]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[55]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.0377 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0166 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.0945 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 20062 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.0281 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 20062 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.0281 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.1054 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.0819 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.0847 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 17849 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.0526 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 0.1211 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 0.1249 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:n_obs` number_on_page_not_in_quote: n_obs = 17202 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:se` number_on_page_not_in_quote: se = 0.1462 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:se` number_on_page_not_in_quote: se = 0.1082 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:n_obs` number_on_page_not_in_quote: n_obs = 22814 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:se` number_on_page_not_in_quote: se = 0.0955 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:se` number_on_page_not_in_quote: se = 0.0947 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:n_obs` number_on_page_not_in_quote: n_obs = 22939 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:se` number_on_page_not_in_quote: se = 0.1353 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:n_obs` number_on_page_not_in_quote: n_obs = 17849 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:se` number_on_page_not_in_quote: se = 0.0819 is on the cited page but not in the quote
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “Simple Aggregate” nor its SE row
- **warn** `estimates[E2_supp]` number_not_in_source_row: mean_ref = 690 is not in the cited row “Group Aggregate” nor its SE row
- **warn** `estimates[E3_supp]` number_not_in_source_row: mean_ref = 690 is not in the cited row “Dynamic Aggregate” nor its SE row
- **warn** `estimates[E4_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-14” nor its SE row
- **warn** `estimates[E5_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-13” nor its SE row
- **warn** `estimates[E6_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-12” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-11” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-10” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-9” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-8” nor its SE row
- **warn** `estimates[E11_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-7” nor its SE row
- **warn** `estimates[E12_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-6” nor its SE row
- **warn** `estimates[E13_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-5” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-4” nor its SE row
- **warn** `estimates[E15_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-3” nor its SE row
- **warn** `estimates[E16_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-2” nor its SE row
- **warn** `estimates[E17_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “-1” nor its SE row
- **warn** `estimates[E18_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “0” nor its SE row
- **warn** `estimates[E19_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “1” nor its SE row
- **warn** `estimates[E20_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “2” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “3” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “4” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “5” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “6” nor its SE row
- **warn** `estimates[E25_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “7” nor its SE row
- **warn** `estimates[E26_main]` number_not_in_source_row: mean_ref = 690 is not in the cited row “8” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 5 of 5
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 46 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
