# Split extraction, a trial — Does AI-Powered Clinical Documentation Enhance Clinician Efficiency? A Longitudinal Study (90402e2ce8c7)

Four passes run 2026-12-03 06:41 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 79,871 input and 110,438 output tokens, about $1.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Routine clinical work and documentation | Outpatient clinicians conducted patient visits and documented the encounters in the EHR over a 180-day period. | 215 clinicians specializing in family medicine, internal medicine, and general pediatrics | p. 2 ✓ “Atrium Health conducted a rigorous outcomes evaluation of using DAX in primary care settings, to determine whether using DAX improves efficiency for clinicians (as measured by EHR use metrics) and financial performance for the health system.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Routine clinical documentation without DAX | clinicians specializing in family medicine, internal medicine, and general pediatrics | 103 | p. 3 ✓ “The final analytic sample included 112 clinicians in the intervention group and 103 clinicians in the control group.” | p. 2 ✓ “A control group not utilizing DAX was also recruited in five waves using two methods aimed at matching practice locations and specialties with the intervention group” |
| T1 | T1 |  |  | DAX Users | DAX Copilot, an electronic health record (EHR)–integrated AI-enabled scribe software | clinicians specializing in family medicine, internal medicine, and general pediatrics | 112 | p. 3 ✓ “The final analytic sample included 112 clinicians in the intervention group and 103 clinicians in the control group.” | p. 2 ✓ “This study enrolled 238 clinicians specializing in family medicine, internal medicine, and general pediatrics (including physicians and advanced practice providers) from outpatient clinics in North Carolina and Georgia.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time in EHR (EHR-Time8) | Means ratio | down | performance | duration | productivity_time | worker | Log-transformed, using 8 hours of scheduled patient time to normalize time spent in the EHR | p. 3 ✓ “EHR use metrics include time in EHR (EHR-Time 8 ), work time outside of work (WOW 8 ), time in note (Note-Time 8 ), completed appointment rate, same-day closure rate, and note length.” |
| O2 | Work time outside of work (WOW8) | Means ratio | down | performance | duration | productivity_time | worker | Log-transformed, using 8 hours of scheduled patient time to normalize time spent in the EHR | p. 3 ✓ “EHR-Time8 , WOW8 , and Note-Time8 used 8 hours of scheduled patient time to normalize time spent in the EHR as described by the American Medical Association (AMA).” |
| O3 | Time in note (Note-Time8) | Means ratio | down | performance | duration | productivity_time | worker | Log-transformed, using 8 hours of scheduled patient time to normalize time spent in the EHR | p. 4 ✓ “Outcomes (except for completed appointment rate and same-day closure rate) were log-transformed to handle substantial skewness in their distributions.” |
| O4 | Completed appointment rate | Percentage | up | performance | completion_share | productivity_time | worker | Analyzed as percentages without log-transformation | p. 6 ✓ “DAX also showed small effects on completed appointment rates among high-volume clinicians (mean difference [MD] 2.62%, 95% CI 1.33 to 3.90) and on same-day closure rate” |
| O5 | Same-day closure rate | Percentage | up | performance | completion_share | productivity_time | worker | Analyzed as percentages without log-transformation | p. 5 ✓ “Completed appointment rate and same-day closure rate were analyzed as percentages.” |
| O6 | Gross revenue per visit | Means ratio | up | performance | other | other | worker | Extracted from billing data, log-transformed | p. 3 ✓ “Financial metrics include gross revenue per visit and work relative value units (wRVUs) per visit.” |
| O7 | wRVU per visit | Means ratio | up | performance | throughput | productivity_time | worker | Extracted from billing data, log-transformed | p. 2 ✓ “Clinical, user action log, and billing data were extracted using the same approach from both Epic installations.” |
| O8 | Progress note length | Means ratio | neutral | performance | other | other | output | Extracted from EHR, log-transformed | p. 3 ✓ “The rest of the metrics were analyzed using non-normalized data.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E2 | T1 | T1 vs C | O1 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E3 | T1 | T1 vs C | O1 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E4 | T1 | T1 vs C | O1 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E5 | T1 | T1 vs C | O1 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E6 | T1 | T1 vs C | O1 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E7 | T1 | T1 vs C | O1 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E8 | T1 | T1 vs C | O1 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E9 | T1 | T1 vs C | O1 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E10 | T1 | T1 vs C | O2 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E11 | T1 | T1 vs C | O2 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E12 | T1 | T1 vs C | O2 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E13 | T1 | T1 vs C | O2 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E14 | T1 | T1 vs C | O2 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E15 | T1 | T1 vs C | O2 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E16 | T1 | T1 vs C | O2 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E17 | T1 | T1 vs C | O2 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E18 | T1 | T1 vs C | O2 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E19 | T1 | T1 vs C | O3 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E20 | T1 | T1 vs C | O3 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E21 | T1 | T1 vs C | O3 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E22 | T1 | T1 vs C | O3 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E23 | T1 | T1 vs C | O3 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E24 | T1 | T1 vs C | O3 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E25 | T1 | T1 vs C | O3 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E26 | T1 | T1 vs C | O3 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E27 | T1 | T1 vs C | O3 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E28 | T1 | T1 vs C | O4 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E29 | T1 | T1 vs C | O4 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E30 | T1 | T1 vs C | O4 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E31 | T1 | T1 vs C | O4 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E32 | T1 | T1 vs C | O4 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E33 | T1 | T1 vs C | O4 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E34 | T1 | T1 vs C | O4 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E35 | T1 | T1 vs C | O4 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E36 | T1 | T1 vs C | O4 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E37 | T1 | T1 vs C | O5 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E38 | T1 | T1 vs C | O5 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E39 | T1 | T1 vs C | O5 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E40 | T1 | T1 vs C | O5 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E41 | T1 | T1 vs C | O5 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E42 | T1 | T1 vs C | O5 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E43 | T1 | T1 vs C | O5 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E44 | T1 | T1 vs C | O5 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E45 | T1 | T1 vs C | O5 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E46 | T1 | T1 vs C | O6 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E47 | T1 | T1 vs C | O6 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E48 | T1 | T1 vs C | O6 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E49 | T1 | T1 vs C | O6 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E50 | T1 | T1 vs C | O6 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E51 | T1 | T1 vs C | O6 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E52 | T1 | T1 vs C | O6 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E53 | T1 | T1 vs C | O6 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E54 | T1 | T1 vs C | O6 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E55 | T1 | T1 vs C | O7 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E56 | T1 | T1 vs C | O7 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E57 | T1 | T1 vs C | O7 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E58 | T1 | T1 vs C | O7 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E59 | T1 | T1 vs C | O7 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E60 | T1 | T1 vs C | O7 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E61 | T1 | T1 vs C | O7 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E62 | T1 | T1 vs C | O7 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E63 | T1 | T1 vs C | O7 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E64 | T1 | T1 vs C | O8 | full sample | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for full sample, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E65 | T1 | T1 vs C | O8 | Active DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Active DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E66 | T1 | T1 vs C | O8 | High DAX Users | 180 days post-index date | ai_vs_no_ai |  | Table 2 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for High DAX Users, at 180 days post-index date | p. 5 ✓ “Table 2. Linear Mixed Models on EHR Use Metrics and Financial Metrics.*” |
| E67 | T1 | T1 vs C | O8 | Low Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Low Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E68 | T1 | T1 vs C | O8 | Medium Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Medium Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E69 | T1 | T1 vs C | O8 | High Volume | 180 days post-index date | ai_vs_no_ai |  | Table 3 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for High Volume, at 180 days post-index date | p. 5 ✓ “Table 3. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*” |
| E70 | T1 | T1 vs C | O8 | Family Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Family Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E71 | T1 | T1 vs C | O8 | Internal Medicine | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Internal Medicine, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |
| E72 | T1 | T1 vs C | O8 | Pediatrics | 180 days post-index date | ai_vs_no_ai |  | Table 4 | In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Pediatrics, at 180 days post-index date | p. 6 ✓ “Table 4. Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*” |

## b. The exhibits as printed

### Table 1 (p. 4) — Characteristics of DAX Copilot Participants.*

Cells found on the page: 60/60 (table_cells).

| Characteristic | Control (n=103) | DAX Users (n=112) | P Value | Active DAX Users (n=84) | P Value | High DAX Users (n=67) | P Value |
|---|---|---|---|---|---|---|---|
| Age, median (IQR) | 43.5 (36.3–52.1) | 43.7 (37.6–50.9) | 0.910 | 44.9 (37.8–51.3) | 0.984 | 43.7 (37.9–50.7) | 0.945 |
| Female, n (%) | 71 (68.9) | 66 (58.9) | 0.156 | 45 (53.6) | 0.035 | 36 (53.7) | 0.052 |
| Provider type, n (%) |  |  | 0.471 |  | 0.619 |  | 0.560 |
| Physician | 71 (68.9) | 85 (75.9) |  | 63 (75.0) |  | 51 (76.1) |  |
| Physician Assistant | 16 (15.5) | 12 (10.7) |  | 9 (10.7) |  | 7 (10.4) |  |
| Nurse Practitioner | 16 (15.5) | 15 (13.4) |  | 12 (14.3) |  | 9 (13.4) |  |
| Specialty, n (%) |  |  | 0.087 |  | 0.044 |  | 0.075 |
| Family medicine | 49 (47.6) | 67 (59.8) |  | 55 (65.5) |  | 44 (65.7) |  |
| Internal medicine | 32 (31.1) | 21 (18.8) |  | 15 (17.9) |  | 14 (20.9) |  |
| Pediatrics | 22 (21.4) | 24 (21.4) |  | 14 (16.7) |  | 9 (13.4) |  |
| Patient volume, n (%) |  |  | 0.120 |  | 0.171 |  | 0.159 |
| Low volume | 29 (28.2) | 24 (21.4) |  | 18 (21.4) |  | 15 (22.4) |  |
| Medium volume | 55 (53.4) | 54 (48.2) |  | 41 (48.8) |  | 31 (46.3) |  |
| High volume | 19 (18.4) | 34 (30.4) |  | 25 (29.8) |  | 21 (31.3) |  |
| Years of practice, median (IQR) | 14.2 (8.2–16.9) | 15.2 (9.1–17.0) | 0.606 | 15.9 (9.1–17.0) | 0.475 | 15.2 (9.1–17.0) | 0.680 |
| Wave, n (%) |  |  | 0.003 |  | 0.001 |  | <0.001 |
| 1 | 24 (23.3) | 28 (25.0) |  | 20 (23.8) |  | 17 (25.4) |  |
| 2 | 43 (41.7) | 36 (32.1) |  | 26 (31.0) |  | 18 (26.9) |  |
| 3 | 32 (31.1) | 32 (28.6) |  | 23 (27.4) |  | 20 (29.9) |  |
| 4 | 3 (2.9) | 1 (0.9) |  | 1 (1.2) |  | 0 (0.0) |  |
| 5 | 1 (1.0) | 15 (13.4) |  | 14 (16.7) |  | 12 (17.9) |  |
| Use of DAX transfer, n (%) |  |  |  |  |  |  |  |
| <25% | – | 28 (25.0) |  |  |  |  |  |
| 25–49% | – | 5 (4.5) |  |  |  |  |  |
| 50–74% | – | 26 (23.2) |  |  |  |  |  |
| ≥75% | – | 53 (47.3) |  |  |  |  |  |

*Notes:* *P values were calculated for DAX/DAX subgroups versus control group. DAX denotes Dragon Ambient eXperience; and IQR, interquartile range.

### Table 2 (p. 5) — Linear Mixed Models on EHR Use Metrics and Financial Metrics.*

Cells found on the page: 35/35 (table_cells).

| Outcome | DAX Estimate (95% Bonferroni-Corrected CI) | P Value | Active DAX Estimate (95% CI) | High DAX Estimate (95% CI) |
|---|---|---|---|---|
| EHR-Time8 (MR) | 0.99 (0.95 to 1.04) | 0.572 | 0.99 (0.96 to 1.02) | 0.99 (0.96 to 1.03) |
| WOW8 (MR) | 1.01 (0.92 to 1.12) | 0.704 | 1.01 (0.94 to 1.09) | 1.01 (0.93 to 1.09) |
| Note-Time8 (MR) | 0.96 (0.89 to 1.02) | 0.072 | 0.95 (0.90 to 1.00) | 0.93 (0.88 to 0.98) |
| Completed appointment rate (MD)† | 0.41 (−0.47 to 1.29) | 0.204 | 0.21 (−0.42 to 0.83) | 0.11 (−0.56 to 0.78) |
| Same-day closure rate (MD)† | 0.16 (−1.17 to 1.49) | 0.743 | 0.20 (−0.75 to 1.15) | 0.34 (−0.69 to 1.36 |
| Gross revenue per visit (MR) | 0.95 (0.82 to 1.09) | 0.303 | 1.00 (0.93 to 1.08) | 1.02 (0.95 to 1.10) |
| wRVU per visit (MR) | 0.98 (0.92 to 1.03) | 0.242 | 0.99 (0.96 to 1.03) | 1.00 (0.96 to 1.04) |
| Progress note length (MR) | 1.01 (0.86 to 1.19) | 0.892 | 1.04 (0.93 to 1.16) | 1.07 (0.96 to 1.19) |

*Notes:* * CI denotes confidence interval; DAX, Dragon Ambient eXperience; EHR, electronic health record; MD, means difference; MR, means ratio; WOW, work time outside of work; and wRVU, work relative value unit.
† Completed appointment rate and same-day closure rate were analyzed as percentages.

### Table 3 (p. 5) — Linear Mixed Models on EHR Use Metrics and Financial Metrics by Patient Volume.*

Cells found on the page: 27/27 (table_cells).

| Outcome | Low Volume Estimate (95% CI) | Medium Volume Estimate (95% CI) | High Volume Estimate (95% CI) |
|---|---|---|---|
| EHR-Time8 (MR) | 0.96 (0.90 to 1.03) | 1.00 (0.95 to 1.04) | 1.03 (0.96 to 1.09) |
| WOW8 (MR) | 0.96 (0.79 to 1.18) | 1.03 (0.94 to 1.13) | 1.06 (0.96 to 1.18) |
| Note-Time8 (MR) | 0.91 (0.83 to 0.99) | 0.99 (0.91 to 1.07) | 0.95 (0.86 to 1.05) |
| Completed appointment rate (MD)† | −1.40 (−2.81 to 0.00) | −0.57 (−1.50 to 0.35) | 2.62 (1.33 to 3.90) |
| Same-day closure rate (MD)† | 3.13 (1.06 to 5.20) | −0.30 (−1.53 to 0.93) | −0.07 (−1.87 to 1.74) |
| Gross revenue per visit (MR) | 1.12 (0.94 to 1.32) | 0.90 (0.78 to 1.04) | 0.91 (0.71 to 1.17) |
| wRVU per visit (MR) | 1.07 (0.98 to 1.16) | 0.95 (0.89 to 1.02) | 0.93 (0.85 to 1.01) |
| Progress note length (MR) | 1.02 (0.84 to 1.23) | 1.03 (0.88 to 1.22) | 0.95 (0.72 to 1.27) |

*Notes:* * CI denotes confidence interval; EHR, electronic health record; MD, means difference; MR, means ratio; WOW, work time outside of work; and wRVU, work relative value unit.
† Completed appointment rate and same-day closure rate were analyzed as percentages.

### Table 4 (p. 6) — Linear Mixed Models on EHR Use Metrics and Financial Metrics by Clinician Specialty.*

Cells found on the page: 27/27 (table_cells).

| Outcome | Family Medicine Estimate (95% CI) | Internal Medicine Estimate (95% CI) | Pediatrics Estimate (95% CI) |
|---|---|---|---|
| EHR-Time8 (MR) | 0.98 (0.94 to 1.03) | 1.01 (0.94 to 1.08) | 0.97 (0.91 to 1.03) |
| WOW8 (MR) | 1.03 (0.94 to 1.14) | 0.97 (0.83 to 1.14) | 0.99 (0.87 to 1.12) |
| Note-Time8 (MR) | 0.91 (0.85 to 0.98) | 1.03 (0.93 to 1.15) | 0.98 (0.90 to 1.08) |
| Completed appointment rate (MD)† | 1.02 (0.20 to 1.83) | −1.10 (−2.48 to 0.27) | −0.77 (−2.47 to 0.93) |
| Same-day closure rate (MD)† | −0.76 (−2.03 to 0.51) | 0.07 (−1.90 to 2.04) | 2.92 (1.07 to 4.76) |
| Gross revenue per visit (MR) | 1.00 (0.86 to 1.16) | 0.88 (0.75 to 1.02) | 0.88 (0.76 to 1.02) |
| wRVU per visit (MR) | 0.98 (0.92 to 1.05) | 0.96 (0.91 to 1.01) | 0.97 (0.90 to 1.05) |
| Progress note length (MR) | 0.96 (0.80 to 1.15) | 1.00 (0.81 to 1.24) | 1.01 (0.83 to 1.24) |

*Notes:* * CI denotes confidence interval; EHR, electronic health record; MD, means difference; MR, means ratio; WOW, work time outside of work; and wRVU, work relative value unit.
† Completed appointment rate and same-day closure rate were analyzed as percentages.

### Figure 1 (p. 3) — Participant Selection Flowchart*

*DAX denotes Dragon Ambient eXperience.

| label | value |
|---|---|
| participated in DAX Copilot (intervention group) | n=127 |
| Recruited participants in the control group | 111 |
| Exclude preceptors | 11 |
| preceptors in intervention group | 4 |
| preceptors in control group | 7 |
| Intervention group (after preceptors excluded) | n=123 |
| Intervention group (after inactive excluded) | n=113 |
| active Dax users | 84 |
| high Dax users | 67 |
| Intervention group (final analytic sample) | n=112 |
| Control group (after preceptors excluded) | n=104 |
| Control group (after dummy exclusion/flow step) | n=104 |
| Control group (final analytic sample) | n=103 |
| Exclude inactive DAX participants | 10 |
| never activated license | 7 |
| had the same first-use and last-use DAX date | 3 |
| Exclude participants with missing ages | 2 |
| missing age in intervention group | 1 |
| missing age in control group | 1 |

Numbers found on the page: 19/19.

### Numbers stated in the text

- p. 2 ✓ “Atrium Health has more than 900 care facilities, includ - ing hospitals, urgent care centers, hospices, and palliative care facilities, as well as various medical practices across North Carolina, South Carolina, Georgia, and Alabama.” — Number of care facilities in Atrium Health.
- p. 2 ✓ “Approximately 11,000 employed physicians and 20,000 nurses provide services within these facilities.” — Number of employed physicians and nurses.
- p. 2 ✓ “Once the visit is complete, the clinician turns off the recording and DAX drafts the note within 30 seconds.” — Time taken for DAX to draft notes.
- p. 2 ✓ “This study enrolled 238 clinicians specializing in fam - ily medicine, internal medicine, and general pediatrics (including physicians and advanced practice providers) from outpatient clinics in North Carolina and Georgia.” — Total number of clinicians enrolled in the study.
- p. 2 ✓ “Among all DAX users, clinicians who transferred more than 25% of their DAX notes to EHR system were defined as active DAX users, and those who transferred more than 60% of their DAX notes were considered high DAX users.” — Definitions for active and high DAX users based on transfer rates.
- p. 3 ✓ “Clinicians were excluded from the analysis for the following reasons: they were preceptors (n=11), they were identified as DAX participants and either never opened DAX or did not open DAX after their training date (n=10), or their age was miss - ing (n=2).” — Reasons and sample sizes for clinician exclusions.
- p. 3 ✓ “The final analytic sample included 112 clinicians in the intervention group and 103 clinicians in the control group.” — Final sample sizes for the intervention and control groups.
- p. 3 ✓ “Our quantitative endpoints measured 180 days post-index date among both groups.” — Timeframe for measuring quantitative endpoints.
- p. 3 ✓ “EHR-Time8 , WOW8 , and Note-Time8 used 8 hours of scheduled patient time to normalize time spent in the EHR as described by the American Medical Association (AMA).” — Normalization metric for EHR time metrics.
- p. 4 ✓ “We estimated that 83 providers per treatment group would provide at least 80% power in detecting an overall treat - ment effect (i.e., time-averaged difference) equal to 50% of the standard deviation of a single observation.” — Power analysis estimation for required sample size and effect.
- p. 4 ✓ “The power analysis was performed assuming a compound symmetry or a first-order autoregressive (AR[1]) error structure, with the autocorrelation coefficient ranging between 0.2 and 0.8 and with a significance level of 0.05/8.” — Statistical parameters for the power analysis.
- p. 5 ✓ “Among 215 participants, 63.7% were female.” — Total participants and proportion of female participants.
- p. 5 ✓ “Participants had a median age of 43.7 years and a median of 15.2 years of practice.” — Median age and years of practice of participants.
- p. 5 ✓ “Participants’ specialties were 54.0% family medicine, 24.7% internal medicine, and 21.4% pediatrics.” — Proportion of participants in each specialty.
- p. 5 ✓ “Three fourths of DAX users (84/112) transferred more than 25% of their DAX notes to Epic (i.e., active DAX users); and approximately 60% of DAX users (67/112) transferred more than 60% of their DAX notes (i.e., high DAX users).” — Proportions and counts of active and high DAX users.
- p. 5 ✓ “Exploratory results showed high DAX users had an overall decrease of around 7% (means ratio [MR] 0.93, 95% CI 0.88 to 0.98) in documen - tation hours (Note-Time 8 ) compared with the control group.” — Decrease in documentation hours for high DAX users.
- p. 5 ✓ “Exploratory subgroup analyses showed that documentation hours (Note-Time 8 ) in DAX users were lower than in the control group within the subcohorts of low-volume clinicians (MR 0.91, 95% CI 0.83 to 0.99) and family medicine clinicians (MR 0.91, 95% CI 0.85 to 0.98).” — Documentation hours ratio for low-volume and family medicine clinicians.
- p. 6 ✓ “DAX also showed small effects on completed appointment rates among high-volume clinicians (mean difference [MD] 2.62%, 95% CI 1.33 to 3.90) and on same-day closure rate among low-volume clinicians (MD 3.13%, 95% CI 1.06 to 5.20) and pediatricians (MD 2.92%, 95% CI 1.07 to 4.76).” — Effects on completed appointment and same-day closure rates.
- p. 6 ✓ “For example, 18% of partic - ipants saw a reduction of more than 1 hour a day in the EHR.” — Proportion of participants with a significant reduction in EHR time.
- p. 7 ✓ “DAX can also perform near real-time note creation, allowing clinicians to retrieve transcribed notes within 30 seconds of complet - ing the visit; this rapidity addresses clinical workflow chal - lenges identified with older solutions.” — Time taken for DAX to generate transcribed notes.
- p. 7 ✓ “However, our observations sug - gest that most clinicians transferred the drafted note into Epic prior to review and editing, because approximately 85% of recordings did not have edit times provided by DAX.” — Proportion of DAX recordings without edit times.
- p. 7 ✓ “Of the approximately 15% of recordings with an edit time, the average time was 177 seconds (about 3 minutes).” — Proportion of recordings with edit time and the average edit time.

## c. The estimates mapped to the estimands

### E1 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.95, 1.04] | 0.572 | 0.572 |  |  | p. 5 ✓ “0.99 (0.95 to 1.04)” |  |

*Why est_1 is the main estimate:* Only estimate of this estimand.

### E2 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 2, col Active DAX Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.96, 1.02] |  |  |  |  | p. 5 ✓ “0.99 (0.96 to 1.02)” |  |

*Why est_2 is the main estimate:* Only estimate of this estimand.

### E3 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 2, col High DAX Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.96, 1.03] |  |  |  |  | p. 5 ✓ “0.99 (0.96 to 1.03)” |  |

*Why est_3 is the main estimate:* Only estimate of this estimand.

### E4 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, col Low Volume Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.9, 1.03] |  |  |  |  | p. 5 ✓ “0.96 (0.90 to 1.03)” |  |

*Why est_4 is the main estimate:* Only estimate of this estimand.

### E5 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col Medium Volume Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.00 | 1.0 | ratio | ratio |  | [0.95, 1.04] |  |  |  |  | p. 5 ✓ “1.00 (0.95 to 1.04)” |  |

*Why est_5 is the main estimate:* Only estimate of this estimand.

### E6 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, col High Volume Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [0.96, 1.09] |  |  |  |  | p. 5 ✓ “1.03 (0.96 to 1.09)” |  |

*Why est_6 is the main estimate:* Only estimate of this estimand.

### E7 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 4, col Family Medicine Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.98 | 0.98 | ratio | ratio |  | [0.94, 1.03] |  |  |  |  | p. 6 ✓ “0.98 (0.94 to 1.03)” |  |

*Why est_7 is the main estimate:* Only estimate of this estimand.

### E8 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 4, col Internal Medicine Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.94, 1.08] |  |  |  |  | p. 6 ✓ “1.01 (0.94 to 1.08)” |  |

*Why est_8 is the main estimate:* Only estimate of this estimand.

### E9 — In Routine clinical work and documentation, DAX Users versus Control on Time in EHR (EHR-Time8), for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 4, col Pediatrics Estimate (95% CI), row EHR-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.97 | 0.97 | ratio | ratio |  | [0.91, 1.03] |  |  |  |  | p. 6 ✓ “0.97 (0.91 to 1.03)” |  |

*Why est_9 is the main estimate:* Only estimate of this estimand.

### E10 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.92, 1.12] | 0.704 | 0.704 |  |  | p. 5 ✓ “1.01 (0.92 to 1.12)” |  |

*Why est_10 is the main estimate:* Only estimate of this estimand.

### E11 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, col Active DAX Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.94, 1.09] |  |  |  |  | p. 5 ✓ “1.01 (0.94 to 1.09)” |  |

*Why est_11 is the main estimate:* Only estimate of this estimand.

### E12 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, col High DAX Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.93, 1.09] |  |  |  |  | p. 5 ✓ “1.01 (0.93 to 1.09)” |  |

*Why est_12 is the main estimate:* Only estimate of this estimand.

### E13 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 3, col Low Volume Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.79, 1.18] |  |  |  |  | p. 5 ✓ “0.96 (0.79 to 1.18)” |  |

*Why est_13 is the main estimate:* Only estimate of this estimand.

### E14 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 3, col Medium Volume Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [0.94, 1.13] |  |  |  |  | p. 5 ✓ “1.03 (0.94 to 1.13)” |  |

*Why est_14 is the main estimate:* Only estimate of this estimand.

### E15 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 3, col High Volume Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.06 | 1.06 | ratio | ratio |  | [0.96, 1.18] |  |  |  |  | p. 5 ✓ “1.06 (0.96 to 1.18)” |  |

*Why est_15 is the main estimate:* Only estimate of this estimand.

### E16 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 4, col Family Medicine Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [0.94, 1.14] |  |  |  |  | p. 6 ✓ “1.03 (0.94 to 1.14)” |  |

*Why est_16 is the main estimate:* Only estimate of this estimand.

### E17 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 4, col Internal Medicine Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.97 | 0.97 | ratio | ratio |  | [0.83, 1.14] |  |  |  |  | p. 6 ✓ “0.97 (0.83 to 1.14)” |  |

*Why est_17 is the main estimate:* Only estimate of this estimand.

### E18 — In Routine clinical work and documentation, DAX Users versus Control on Work time outside of work (WOW8), for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 4, col Pediatrics Estimate (95% CI), row WOW8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.87, 1.12] |  |  |  |  | p. 6 ✓ “0.99 (0.87 to 1.12)” |  |

*Why est_18 is the main estimate:* Only estimate of this estimand.

### E19 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.89, 1.02] | 0.072 | 0.072 |  |  | p. 5 ✓ “0.96 (0.89 to 1.02)” |  |

*Why est_19 is the main estimate:* Only estimate of this estimand.

### E20 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, col Active DAX Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.95 | 0.95 | ratio | ratio |  | [0.9, 1.0] |  |  |  |  | p. 5 ✓ “0.95 (0.90 to 1.00)” |  |

*Why est_20 is the main estimate:* Only estimate of this estimand.

### E21 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, col High DAX Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio | ratio |  | [0.88, 0.98] |  |  |  |  | p. 5 ✓ “0.93 (0.88 to 0.98)” | p. 5 ✓ “Exploratory results showed high DAX users had an overall decrease of around 7% (means ratio [MR] 0.93, 95% CI 0.88 to 0.98) in documen - tation hours (Note-Time 8 ) compared with the control group.” |

*Why est_21 is the main estimate:* Only estimate of this estimand.

### E22 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 3, col Low Volume Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.91 | 0.91 | ratio | ratio |  | [0.83, 0.99] |  |  |  |  | p. 5 ✓ “0.91 (0.83 to 0.99)” | p. 5 ✓ “Exploratory subgroup analyses showed that documentation hours (Note-Time 8 ) in DAX users were lower than in the control group within the subcohorts of low-volume clinicians (MR 0.91, 95% CI 0.83 to 0.99) and family medicine clinicians (MR 0.91, 95% CI 0.85 to 0.98).” |

*Why est_22 is the main estimate:* Only estimate of this estimand.

### E23 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 3, col Medium Volume Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.91, 1.07] |  |  |  |  | p. 5 ✓ “0.99 (0.91 to 1.07)” |  |

*Why est_23 is the main estimate:* Only estimate of this estimand.

### E24 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 3, col High Volume Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.95 | 0.95 | ratio | ratio |  | [0.86, 1.05] |  |  |  |  | p. 5 ✓ “0.95 (0.86 to 1.05)” |  |

*Why est_24 is the main estimate:* Only estimate of this estimand.

### E25 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 4, col Family Medicine Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.91 | 0.91 | ratio | ratio |  | [0.85, 0.98] |  |  |  |  | p. 6 ✓ “0.91 (0.85 to 0.98)” | p. 5 ✓ “Exploratory subgroup analyses showed that documentation hours (Note-Time 8 ) in DAX users were lower than in the control group within the subcohorts of low-volume clinicians (MR 0.91, 95% CI 0.83 to 0.99) and family medicine clinicians (MR 0.91, 95% CI 0.85 to 0.98).” |

*Why est_25 is the main estimate:* Only estimate of this estimand.

### E26 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 4, col Internal Medicine Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [0.93, 1.15] |  |  |  |  | p. 6 ✓ “1.03 (0.93 to 1.15)” |  |

*Why est_26 is the main estimate:* Only estimate of this estimand.

### E27 — In Routine clinical work and documentation, DAX Users versus Control on Time in note (Note-Time8), for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 4, col Pediatrics Estimate (95% CI), row Note-Time8 (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.98 | 0.98 | ratio | ratio |  | [0.9, 1.08] |  |  |  |  | p. 6 ✓ “0.98 (0.90 to 1.08)” |  |

*Why est_27 is the main estimate:* Only estimate of this estimand.

### E28 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | percentage points |  | [-0.47, 1.29] | 0.204 | 0.204 |  |  | p. 5 ✓ “0.41 (−0.47 to 1.29)” |  |

*Why est_28 is the main estimate:* Only estimate of this estimand.

### E29 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 2, col Active DAX Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.21 | 0.21 | mean_difference | percentage points |  | [-0.42, 0.83] |  |  |  |  | p. 5 ✓ “0.21 (−0.42 to 0.83)” |  |

*Why est_29 is the main estimate:* Only estimate of this estimand.

### E30 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 2, col High DAX Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.11 | 0.11 | mean_difference | percentage points |  | [-0.56, 0.78] |  |  |  |  | p. 5 ✓ “0.11 (−0.56 to 0.78)” |  |

*Why est_30 is the main estimate:* Only estimate of this estimand.

### E31 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 3, col Low Volume Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −1.40 | -1.4 | mean_difference | percentage points |  | [-2.81, 0.0] |  |  |  |  | p. 5 ✓ “−1.40 (−2.81 to 0.00)” |  |

*Why est_31 is the main estimate:* Only estimate of this estimand.

### E32 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 3, col Medium Volume Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −0.57 | -0.57 | mean_difference | percentage points |  | [-1.5, 0.35] |  |  |  |  | p. 5 ✓ “−0.57 (−1.50 to 0.35)” |  |

*Why est_32 is the main estimate:* Only estimate of this estimand.

### E33 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 3, col High Volume Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 2.62 | 2.62 | mean_difference | percentage points |  | [1.33, 3.9] |  |  |  |  | p. 5 ✓ “2.62 (1.33 to 3.90)” | p. 6 ✓ “DAX also showed small effects on completed appointment rates among high-volume clinicians (mean difference [MD] 2.62%, 95% CI 1.33 to 3.90) and on same-day closure rate among low-volume clinicians (MD 3.13%, 95% CI 1.06 to 5.20) and pediatricians (MD 2.92%, 95% CI 1.07 to 4.76).” |

*Why est_33 is the main estimate:* Only estimate of this estimand.

### E34 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 4, col Family Medicine Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 1.02 | 1.02 | mean_difference | percentage points |  | [0.2, 1.83] |  |  |  |  | p. 6 ✓ “1.02 (0.20 to 1.83)” |  |

*Why est_34 is the main estimate:* Only estimate of this estimand.

### E35 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 4, col Internal Medicine Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −1.10 | -1.1 | mean_difference | percentage points |  | [-2.48, 0.27] |  |  |  |  | p. 6 ✓ “−1.10 (−2.48 to 0.27)” |  |

*Why est_35 is the main estimate:* Only estimate of this estimand.

### E36 — In Routine clinical work and documentation, DAX Users versus Control on Completed appointment rate, for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 4, col Pediatrics Estimate (95% CI), row Completed appointment rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −0.77 | -0.77 | mean_difference | percentage points |  | [-2.47, 0.93] |  |  |  |  | p. 6 ✓ “−0.77 (−2.47 to 0.93)” |  |

*Why est_36 is the main estimate:* Only estimate of this estimand.

### E37 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.16 | 0.16 | mean_difference | percentage points |  | [-1.17, 1.49] | 0.743 | 0.743 |  |  | p. 5 ✓ “0.16 (−1.17 to 1.49)” |  |

*Why est_37 is the main estimate:* Only estimate of this estimand.

### E38 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 2, col Active DAX Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.20 | 0.2 | mean_difference | percentage points |  | [-0.75, 1.15] |  |  |  |  | p. 5 ✓ “0.20 (−0.75 to 1.15)” |  |

*Why est_38 is the main estimate:* Only estimate of this estimand.

### E39 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 2, col High DAX Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.34 | 0.34 | mean_difference | percentage points |  | [-0.69, 1.36] |  |  |  |  | p. 5 ✓ “0.34 (−0.69 to 1.36” |  |

*Why est_39 is the main estimate:* Only estimate of this estimand.

### E40 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 3, col Low Volume Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 3.13 | 3.13 | mean_difference | percentage points |  | [1.06, 5.2] |  |  |  |  | p. 5 ✓ “3.13 (1.06 to 5.20)” | p. 6 ✓ “DAX also showed small effects on completed appointment rates among high-volume clinicians (mean difference [MD] 2.62%, 95% CI 1.33 to 3.90) and on same-day closure rate among low-volume clinicians (MD 3.13%, 95% CI 1.06 to 5.20) and pediatricians (MD 2.92%, 95% CI 1.07 to 4.76).” |

*Why est_40 is the main estimate:* Only estimate of this estimand.

### E41 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 3, col Medium Volume Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −0.30 | -0.3 | mean_difference | percentage points |  | [-1.53, 0.93] |  |  |  |  | p. 5 ✓ “−0.30 (−1.53 to 0.93)” |  |

*Why est_41 is the main estimate:* Only estimate of this estimand.

### E42 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 3, col High Volume Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −0.07 | -0.07 | mean_difference | percentage points |  | [-1.87, 1.74] |  |  |  |  | p. 5 ✓ “−0.07 (−1.87 to 1.74)” |  |

*Why est_42 is the main estimate:* Only estimate of this estimand.

### E43 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 4, col Family Medicine Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | −0.76 | -0.76 | mean_difference | percentage points |  | [-2.03, 0.51] |  |  |  |  | p. 6 ✓ “−0.76 (−2.03 to 0.51)” |  |

*Why est_43 is the main estimate:* Only estimate of this estimand.

### E44 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 4, col Internal Medicine Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 0.07 | 0.07 | mean_difference | percentage points |  | [-1.9, 2.04] |  |  |  |  | p. 6 ✓ “0.07 (−1.90 to 2.04)” |  |

*Why est_44 is the main estimate:* Only estimate of this estimand.

### E45 — In Routine clinical work and documentation, DAX Users versus Control on Same-day closure rate, for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 4, col Pediatrics Estimate (95% CI), row Same-day closure rate (MD)† | Linear Mixed Models |  |  |  |  |  |  |  | 2.92 | 2.92 | mean_difference | percentage points |  | [1.07, 4.76] |  |  |  |  | p. 6 ✓ “2.92 (1.07 to 4.76)” | p. 6 ✓ “DAX also showed small effects on completed appointment rates among high-volume clinicians (mean difference [MD] 2.62%, 95% CI 1.33 to 3.90) and on same-day closure rate among low-volume clinicians (MD 3.13%, 95% CI 1.06 to 5.20) and pediatricians (MD 2.92%, 95% CI 1.07 to 4.76).” |

*Why est_45 is the main estimate:* Only estimate of this estimand.

### E46 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.95 | 0.95 | ratio | ratio |  | [0.82, 1.09] | 0.303 | 0.303 |  |  | p. 5 ✓ “0.95 (0.82 to 1.09)” |  |

*Why est_46 is the main estimate:* Only estimate of this estimand.

### E47 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 2, col Active DAX Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.00 | 1.0 | ratio | ratio |  | [0.93, 1.08] |  |  |  |  | p. 5 ✓ “1.00 (0.93 to 1.08)” |  |

*Why est_47 is the main estimate:* Only estimate of this estimand.

### E48 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 2, col High DAX Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio | ratio |  | [0.95, 1.1] |  |  |  |  | p. 5 ✓ “1.02 (0.95 to 1.10)” |  |

*Why est_48 is the main estimate:* Only estimate of this estimand.

### E49 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 3, col Low Volume Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.12 | 1.12 | ratio | ratio |  | [0.94, 1.32] |  |  |  |  | p. 5 ✓ “1.12 (0.94 to 1.32)” |  |

*Why est_49 is the main estimate:* Only estimate of this estimand.

### E50 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 3, col Medium Volume Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.90 | 0.9 | ratio | ratio |  | [0.78, 1.04] |  |  |  |  | p. 5 ✓ “0.90 (0.78 to 1.04)” |  |

*Why est_50 is the main estimate:* Only estimate of this estimand.

### E51 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 3, col High Volume Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.91 | 0.91 | ratio | ratio |  | [0.71, 1.17] |  |  |  |  | p. 5 ✓ “0.91 (0.71 to 1.17)” |  |

*Why est_51 is the main estimate:* Only estimate of this estimand.

### E52 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 4, col Family Medicine Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.00 | 1.0 | ratio | ratio |  | [0.86, 1.16] |  |  |  |  | p. 6 ✓ “1.00 (0.86 to 1.16)” |  |

*Why est_52 is the main estimate:* Only estimate of this estimand.

### E53 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 4, col Internal Medicine Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.88 | 0.88 | ratio | ratio |  | [0.75, 1.02] |  |  |  |  | p. 6 ✓ “0.88 (0.75 to 1.02)” |  |

*Why est_53 is the main estimate:* Only estimate of this estimand.

### E54 — In Routine clinical work and documentation, DAX Users versus Control on Gross revenue per visit, for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 4, col Pediatrics Estimate (95% CI), row Gross revenue per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.88 | 0.88 | ratio | ratio |  | [0.76, 1.02] |  |  |  |  | p. 6 ✓ “0.88 (0.76 to 1.02)” |  |

*Why est_54 is the main estimate:* Only estimate of this estimand.

### E55 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.98 | 0.98 | ratio | ratio |  | [0.92, 1.03] | 0.242 | 0.242 |  |  | p. 5 ✓ “0.98 (0.92 to 1.03)” |  |

*Why est_55 is the main estimate:* Only estimate of this estimand.

### E56 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 2, col Active DAX Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.99 | 0.99 | ratio | ratio |  | [0.96, 1.03] |  |  |  |  | p. 5 ✓ “0.99 (0.96 to 1.03)” |  |

*Why est_56 is the main estimate:* Only estimate of this estimand.

### E57 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 2, col High DAX Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.00 | 1.0 | ratio | ratio |  | [0.96, 1.04] |  |  |  |  | p. 5 ✓ “1.00 (0.96 to 1.04)” |  |

*Why est_57 is the main estimate:* Only estimate of this estimand.

### E58 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table 3, col Low Volume Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.07 | 1.07 | ratio | ratio |  | [0.98, 1.16] |  |  |  |  | p. 5 ✓ “1.07 (0.98 to 1.16)” |  |

*Why est_58 is the main estimate:* Only estimate of this estimand.

### E59 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 3, col Medium Volume Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.95 | 0.95 | ratio | ratio |  | [0.89, 1.02] |  |  |  |  | p. 5 ✓ “0.95 (0.89 to 1.02)” |  |

*Why est_59 is the main estimate:* Only estimate of this estimand.

### E60 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table 3, col High Volume Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio | ratio |  | [0.85, 1.01] |  |  |  |  | p. 5 ✓ “0.93 (0.85 to 1.01)” |  |

*Why est_60 is the main estimate:* Only estimate of this estimand.

### E61 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table 4, col Family Medicine Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.98 | 0.98 | ratio | ratio |  | [0.92, 1.05] |  |  |  |  | p. 6 ✓ “0.98 (0.92 to 1.05)” |  |

*Why est_61 is the main estimate:* Only estimate of this estimand.

### E62 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table 4, col Internal Medicine Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.91, 1.01] |  |  |  |  | p. 6 ✓ “0.96 (0.91 to 1.01)” |  |

*Why est_62 is the main estimate:* Only estimate of this estimand.

### E63 — In Routine clinical work and documentation, DAX Users versus Control on wRVU per visit, for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table 4, col Pediatrics Estimate (95% CI), row wRVU per visit (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.97 | 0.97 | ratio | ratio |  | [0.9, 1.05] |  |  |  |  | p. 6 ✓ “0.97 (0.90 to 1.05)” |  |

*Why est_63 is the main estimate:* Only estimate of this estimand.

### E64 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for full sample, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.86, 1.19] | 0.892 | 0.892 |  |  | p. 5 ✓ “1.01 (0.86 to 1.19)” |  |

*Why est_64 is the main estimate:* Only estimate of this estimand.

### E65 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Active DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table 2, col Active DAX Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.04 | 1.04 | ratio | ratio |  | [0.93, 1.16] |  |  |  |  | p. 5 ✓ “1.04 (0.93 to 1.16)” |  |

*Why est_65 is the main estimate:* Only estimate of this estimand.

### E66 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for High DAX Users, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table 2, col High DAX Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.07 | 1.07 | ratio | ratio |  | [0.96, 1.19] |  |  |  |  | p. 5 ✓ “1.07 (0.96 to 1.19)” |  |

*Why est_66 is the main estimate:* Only estimate of this estimand.

### E67 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Low Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table 3, col Low Volume Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio | ratio |  | [0.84, 1.23] |  |  |  |  | p. 5 ✓ “1.02 (0.84 to 1.23)” |  |

*Why est_67 is the main estimate:* Only estimate of this estimand.

### E68 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Medium Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table 3, col Medium Volume Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.03 | 1.03 | ratio | ratio |  | [0.88, 1.22] |  |  |  |  | p. 5 ✓ “1.03 (0.88 to 1.22)” |  |

*Why est_68 is the main estimate:* Only estimate of this estimand.

### E69 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for High Volume, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 3, col High Volume Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.95 | 0.95 | ratio | ratio |  | [0.72, 1.27] |  |  |  |  | p. 5 ✓ “0.95 (0.72 to 1.27)” |  |

*Why est_69 is the main estimate:* Only estimate of this estimand.

### E70 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Family Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 4, col Family Medicine Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.8, 1.15] |  |  |  |  | p. 6 ✓ “0.96 (0.80 to 1.15)” |  |

*Why est_70 is the main estimate:* Only estimate of this estimand.

### E71 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Internal Medicine, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 4, col Internal Medicine Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.00 | 1.0 | ratio | ratio |  | [0.81, 1.24] |  |  |  |  | p. 6 ✓ “1.00 (0.81 to 1.24)” |  |

*Why est_71 is the main estimate:* Only estimate of this estimand.

### E72 — In Routine clinical work and documentation, DAX Users versus Control on Progress note length, for Pediatrics, at 180 days post-index date

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 4, col Pediatrics Estimate (95% CI), row Progress note length (MR) | Linear Mixed Models |  |  |  |  |  |  |  | 1.01 | 1.01 | ratio | ratio |  | [0.83, 1.24] |  |  |  |  | p. 6 ✓ “1.01 (0.83 to 1.24)” |  |

*Why est_72 is the main estimate:* Only estimate of this estimand.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "regression_adjustment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["private_admin_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 6 |
| period_end_year | null |
| period_end_month | null |
| sample_size | 215 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | "A separately reported substudy evaluated the effects on clinician-reported experience outcomes." (p. 2 ✓) |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Routine clinical work and documentation" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "co_present" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "clinicians in the control group" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 103 (p. 3 ✓) |
| arm_description | "Routine clinical documentation without DAX" (p. 2 ✓) |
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
| arm_label | "DAX Users" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "clinicians in the intervention group" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 112 (p. 3 ✓) |
| arm_description | "DAX Copilot, an electronic health record (EHR)–integrated AI-enabled scribe software" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Nuance’s Dragon Ambient eXperience (DAX) Copilot" (p. 2 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 144 result row(s) (72 reference-arm rows, 144 marked main). Quotes found: 255/256.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in EHR (EHR-Time8) | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  | 0.572 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  |  | Table 2, col Active DAX Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  |  | Table 2, col High DAX Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 0.96 |  |  | Table 3, col Low Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 1.00 |  |  | Table 3, col Medium Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | High Volume | 180 days post-index date | main | ✓ |  |  |  | 1.03 |  |  | Table 3, col High Volume Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.98 |  |  | Table 4, col Family Medicine Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Time in EHR (EHR-Time8) | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | T1 | C | Time in EHR (EHR-Time8) | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 0.97 |  |  | Table 4, col Pediatrics Estimate (95% CI), row EHR-Time8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | full sample | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  | 0.704 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  |  | Table 2, col Active DAX Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  |  | Table 2, col High DAX Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 0.96 |  |  | Table 3, col Low Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 1.03 |  |  | Table 3, col Medium Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | High Volume | 180 days post-index date | main | ✓ |  |  |  | 1.06 |  |  | Table 3, col High Volume Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.03 |  |  | Table 4, col Family Medicine Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.97 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Work time outside of work (WOW8) | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row WOW8 (MR) |
| T1 | T1 | C | Work time outside of work (WOW8) | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  |  | Table 4, col Pediatrics Estimate (95% CI), row WOW8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.96 |  | 0.072 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.95 |  |  | Table 2, col Active DAX Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.93 |  |  | Table 2, col High DAX Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 0.91 |  |  | Table 3, col Low Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  |  | Table 3, col Medium Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | High Volume | 180 days post-index date | main | ✓ |  |  |  | 0.95 |  |  | Table 3, col High Volume Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.91 |  |  | Table 4, col Family Medicine Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.03 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Time in note (Note-Time8) | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row Note-Time8 (MR) |
| T1 | T1 | C | Time in note (Note-Time8) | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 0.98 |  |  | Table 4, col Pediatrics Estimate (95% CI), row Note-Time8 (MR) |
| T1 | C |  | Completed appointment rate | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.41 |  | 0.204 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.21 |  |  | Table 2, col Active DAX Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.11 |  |  | Table 2, col High DAX Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Low Volume | 180 days post-index date | main | ✓ |  |  |  | −1.40 |  |  | Table 3, col Low Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | −0.57 |  |  | Table 3, col Medium Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | High Volume | 180 days post-index date | main | ✓ |  |  |  | 2.62 |  |  | Table 3, col High Volume Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.02 |  |  | Table 4, col Family Medicine Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | −1.10 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Completed appointment rate | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | T1 | C | Completed appointment rate | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | −0.77 |  |  | Table 4, col Pediatrics Estimate (95% CI), row Completed appointment rate (MD)† |
| T1 | C |  | Same-day closure rate | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.16 |  | 0.743 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.20 |  |  | Table 2, col Active DAX Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.34 |  |  | Table 2, col High DAX Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 3.13 |  |  | Table 3, col Low Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | −0.30 |  |  | Table 3, col Medium Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | High Volume | 180 days post-index date | main | ✓ |  |  |  | −0.07 |  |  | Table 3, col High Volume Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | −0.76 |  |  | Table 4, col Family Medicine Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.07 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Same-day closure rate | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | T1 | C | Same-day closure rate | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 2.92 |  |  | Table 4, col Pediatrics Estimate (95% CI), row Same-day closure rate (MD)† |
| T1 | C |  | Gross revenue per visit | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.95 |  | 0.303 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.00 |  |  | Table 2, col Active DAX Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.02 |  |  | Table 2, col High DAX Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 1.12 |  |  | Table 3, col Low Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 0.90 |  |  | Table 3, col Medium Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | High Volume | 180 days post-index date | main | ✓ |  |  |  | 0.91 |  |  | Table 3, col High Volume Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.00 |  |  | Table 4, col Family Medicine Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.88 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | Gross revenue per visit | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | T1 | C | Gross revenue per visit | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 0.88 |  |  | Table 4, col Pediatrics Estimate (95% CI), row Gross revenue per visit (MR) |
| T1 | C |  | wRVU per visit | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | full sample | 180 days post-index date | main | ✓ |  |  |  | 0.98 |  | 0.242 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 0.99 |  |  | Table 2, col Active DAX Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.00 |  |  | Table 2, col High DAX Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 1.07 |  |  | Table 3, col Low Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 0.95 |  |  | Table 3, col Medium Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | High Volume | 180 days post-index date | main | ✓ |  |  |  | 0.93 |  |  | Table 3, col High Volume Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.98 |  |  | Table 4, col Family Medicine Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.96 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | wRVU per visit | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row wRVU per visit (MR) |
| T1 | T1 | C | wRVU per visit | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 0.97 |  |  | Table 4, col Pediatrics Estimate (95% CI), row wRVU per visit (MR) |
| T1 | C |  | Progress note length | full sample | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | full sample | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  | 0.892 | Table 2, col DAX Estimate (95% Bonferroni-Corrected CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Active DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col Active DAX Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Active DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.04 |  |  | Table 2, col Active DAX Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | High DAX Users | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 2, col High DAX Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | High DAX Users | 180 days post-index date | main | ✓ |  |  |  | 1.07 |  |  | Table 2, col High DAX Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Low Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Low Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Low Volume | 180 days post-index date | main | ✓ |  |  |  | 1.02 |  |  | Table 3, col Low Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Medium Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col Medium Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Medium Volume | 180 days post-index date | main | ✓ |  |  |  | 1.03 |  |  | Table 3, col Medium Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | High Volume | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 3, col High Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | High Volume | 180 days post-index date | main | ✓ |  |  |  | 0.95 |  |  | Table 3, col High Volume Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Family Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Family Medicine Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Family Medicine | 180 days post-index date | main | ✓ |  |  |  | 0.96 |  |  | Table 4, col Family Medicine Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Internal Medicine | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Internal Medicine | 180 days post-index date | main | ✓ |  |  |  | 1.00 |  |  | Table 4, col Internal Medicine Estimate (95% CI), row Progress note length (MR) |
| T1 | C |  | Progress note length | Pediatrics | 180 days post-index date | reference | ✓ |  |  |  |  |  |  | Table 4, col Pediatrics Estimate (95% CI), row Progress note length (MR) |
| T1 | T1 | C | Progress note length | Pediatrics | 180 days post-index date | main | ✓ |  |  |  | 1.01 |  |  | Table 4, col Pediatrics Estimate (95% CI), row Progress note length (MR) |

### Checks: 2 failing, 27 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "conducted patient visits and documented the encounters in the EHR over a 180-day period."
- **fail** `study.sample_size` number_not_in_quote: sample_size = 215 does not appear in its quote
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.572 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.704 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:p_value` number_on_page_not_in_quote: p_value = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:p_value` number_on_page_not_in_quote: p_value = 0.204 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:p_value` number_on_page_not_in_quote: p_value = 0.743 is on the cited page but not in the quote
- **warn** `tasks[0].results[91].effect:p_value` number_on_page_not_in_quote: p_value = 0.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[109].effect:p_value` number_on_page_not_in_quote: p_value = 0.242 is on the cited page but not in the quote
- **warn** `tasks[0].results[127].effect:p_value` number_on_page_not_in_quote: p_value = 0.892 is on the cited page but not in the quote
- **warn** `estimates[est_3]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.99, ci_low = 0.96, ci_high = 1.03) under estimands E3, E56: est_3, est_56
- **info** `estimates[est_28]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_29]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_30]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_31]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_32]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_33]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_34]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_35]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_36]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_37]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_38]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_39]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_40]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_41]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_42]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_43]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_44]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_45]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 72 in both runs, 0 only here, 0 only in r2
- estimates: 72 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
