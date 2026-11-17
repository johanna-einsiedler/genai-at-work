# The abstract's claims — Generative AI and Physician Productivity (b27d8359b676)

Two calls run 2026-11-17 13:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,604 input and 5,251 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (10,979 characters, ending at heading: 2. Institutional Setting and Ambient Doc), 66 sentences.

10 sentences, 4 results: 1 with a number, 3 without (0 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 0 none; 2/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Clinical documentation imposes a significant burden on healthcare providers, consuming substantial clinician time and contributing to after-hours work that extends well beyond the clinical day. |  |  |  |  |  |  |
| A2 | background | We study whether a rapidly diffusing generative AI application, ambient clinical documentation, can meaningfully reduce this burden. |  |  |  |  |  |  |
| A3 | method | We partner with a large East Coast healthcare system that implemented an ambient AI tool across a range of outpatient settings and provider types. |  |  |  |  |  |  |
| A4 | method | We link detailed adoption and utilization data to operational outcomes measured in the EHR: note activity time, total EHR time, after-hours documentation, and productivity measures tied to reimbursement, specifically relative value units (RVUs) and patient charges. |  |  |  |  |  |  |
| A5 | method | Leveraging staggered adoption, we employ a difference-in-differences design complemented by models that exploit variation in utilization intensity. |  |  |  |  |  |  |
| A6 | result | We find that adoption reduces note activity time by approximately 12% on average, with reductions exceeding 20% among higher-utilization adopters. | 12%, 20% | I37 (p. 3): “On average, adoption reduces note activity time by approximately 12%, with reductions exceeding 20% among higher-utilization adopters.” | E1_1, E3 | partial | 12% (abstract): rounded in E3.text_quote; 20% (abstract): not printed; 12% (I37): rounded in E3.text_quote; 20% (I37): not printed | The record supports the average reduction of approximately 12% (corresponding to -0.112 or -0.127 log points), but does not print the numerical estimates for higher-utilization adopters to support the 20% figure. |
| A7 | result | The benefits arise immediately, extend to reductions in total EHR time and after-hours work, and are accompanied by increases in RVUs and charges. |  | I36 (p. 3): “We find that GenAI-enabled ambient documentation meaningfully reduces documentationrelated administrative burden, and that the benefits arise immediately rather than after an extended learning period.” I38 (p. 3): “These efficiency gains extend beyond the narrow task of note writing: higher utilization is associated with significant reductions in total EHR time and after-hours documentation.” I42 (p. 3): “Following adoption, providers record higher RVUs and associated charges.” | E19, E30, E31, E32, E33 | consistent |  |  |
| A8 | result | Effects are heterogeneous and scale with intensity of use. |  | I47 (p. 4): “Finally, we find that the impact of ambient documentation is heterogeneous, with benefits varying systematically by intensity of use.” | E29 | consistent |  |  |
| A9 | result | The largest gains accrue to less experienced clinicians, advanced practice providers, and primary care settings. |  | I48 (p. 4): “The largest efficiency gains accrue to less experienced clinicians, advanced practice providers (APPs), and primary care settings, contexts where documentation workload is high and where the tool has greater opportunity to substitute for clerical work.” | E39, E40, E41, E44, E45, E46, E47, E54, E57 | consistent |  |  |
| A10 | implication | Taken together, the findings provide strong evidence that ambient GenAI can simultaneously reduce administrative burden and improve operational and financial performance across a wide range of provider types and practice contexts. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “We find that adoption reduces note activity time by approximately 12% on average, with reductions exceeding 20% among higher-utilization adopters.” — The record supports the average reduction of approximately 12% (corresponding to -0.112 or -0.127 log points), but does not print the numerical estimates for higher-utilization adopters to support the 20% figure.

## Main estimates no claim rests on

- E2: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Group Aggregate — -0.082 (Table 4, panel A. Aggregated Average Effects, col Estimate, row Group Aggregate)
- E4: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -14 — 0.086 (Table 4, panel B. Event Study, col Estimate, row -14)
- E5: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -13 — -0.015 (Table 4, panel B. Event Study, col Estimate, row -13)
- E6: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -12 — 0.053 (Table 4, panel B. Event Study, col Estimate, row -12)
- E7: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -11 — 0.067 (Table 4, panel B. Event Study, col Estimate, row -11)
- E8: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -10 — 0.057 (Table 4, panel B. Event Study, col Estimate, row -10)
- E9: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -9 — -0.010 (Table 4, panel B. Event Study, col Estimate, row -9)
- E10: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -8 — -0.012 (Table 4, panel B. Event Study, col Estimate, row -8)
- E11: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -7 — 0.032 (Table 4, panel B. Event Study, col Estimate, row -7)
- E12: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -6 — 0.018 (Table 4, panel B. Event Study, col Estimate, row -6)
- E13: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -5 — 0.048 (Table 4, panel B. Event Study, col Estimate, row -5)
- E14: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -4 — 0.016 (Table 4, panel B. Event Study, col Estimate, row -4)
- E15: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -3 — 0.027 (Table 4, panel B. Event Study, col Estimate, row -3)
- E16: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -2 — 0.002 (Table 4, panel B. Event Study, col Estimate, row -2)
- E17: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month -1 — 0.012 (Table 4, panel B. Event Study, col Estimate, row -1)
- E18: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 0 — 0.024 (Table 4, panel B. Event Study, col Estimate, row 0)
- E20: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 2 — -0.123 (Table 4, panel B. Event Study, col Estimate, row 2)
- E21: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 3 — -0.137 (Table 4, panel B. Event Study, col Estimate, row 3)
- E22: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 4 — -0.153 (Table 4, panel B. Event Study, col Estimate, row 4)
- E23: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 5 — -0.083 (Table 4, panel B. Event Study, col Estimate, row 5)
- E24: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 6 — -0.149 (Table 4, panel B. Event Study, col Estimate, row 6)
- E25: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 7 — -0.193 (Table 4, panel B. Event Study, col Estimate, row 7)
- E26: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 8 — -0.166 (Table 4, panel B. Event Study, col Estimate, row 8)
- E27: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 9 — -0.120 (Table 4, panel B. Event Study, col Estimate, row 9)
- E28: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 10 — -0.189 (Table 4, panel B. Event Study, col Estimate, row 10)
- E42: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency Moderate vs Low — 0.0238 (Table 6, col Col 2, row UtilRate×ProficiencyModerate)
- E43: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Proficiency High vs Low — -0.2005 ** (Table 6, col Col 2, row UtilRate×ProficiencyHigh)
- E51: In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Low Proficiency — -0.3010*** (Table 6, col Col 2, row UtilRate)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Simple Aggregate | -0.112 | A6 |
| E3 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Dynamic Aggregate | -0.127 | A6 |
| E19 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample, at Month 1 | -0.108 | A7 |
| E30 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on SystemTime, for Full sample | -0.1087*** | A7 |
| E31 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on PajamaTime, for Full sample | -0.1493 | A7 |
| E32 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on RVU, for Full sample | 0.1058 *** | A7 |
| E33 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on Charges, for Full sample | 0.1091*** | A7 |
| E29 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Full sample | -0.4072 *** | A8 |
| E39 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 10-19 years vs 0-9 year | 0.2596 ** | A9 |
| E40 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 20-29 years vs 0-9 year | 0.2483 ** | A9 |
| E41 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 30-65 years vs 0-9 year | 0.2874 ** | A9 |
| E44 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Physician vs APP | 0.1287 | A9 |
| E45 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Resident/Fellow vs APP | 0.2054 | A9 |
| E46 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Primary Care vs Non-Primary Care | -0.1574 * | A9 |
| E47 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Experience 0-9 years | -0.6215 *** | A9 |
| E54 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Advanced Practice Provider | -0.5146*** | A9 |
| E57 | main | In Outpatient clinical documentation, Ambient AI tool versus Control on NoteTime, for Non-Primary Care | -0.3619*** | A9 |
