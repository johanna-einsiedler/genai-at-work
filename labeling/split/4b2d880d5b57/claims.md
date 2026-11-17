# The abstract's claims — Use of an AI Scribe and Electronic Health Record Efficiency (4b2d880d5b57)

Two calls run 2026-11-17 12:42 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,774 input and 13,614 output tokens, about $0.19. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–2 (3,198 characters, ending at heading: Methods), 14 sentences.

13 sentences, 4 results: 3 with a number, 1 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 1 consistent, 2 partial, 1 none; 26/43 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | IMPORTANCE Time spent interacting with electronic health records (EHRs) is strongly associated with clinician burnout. |  |  |  |  |  |  |
| A2 | background | Artificial intelligence (AI) scribes may offer a promising solution to EHR-related burnout. |  |  |  |  |  |  |
| A3 | background | However, previous studies on their effectiveness are limited by selection bias. |  |  |  |  |  |  |
| A4 | background | OBJECTIVE To evaluate the association of an AI scribe with EHR efficiency using a pre-post analysis among AI scribe users and a comparison of AI scribe users with a covariate-balanced control group of nonusers. |  |  |  |  |  |  |
| A5 | method | DESIGN, SETTING, AND PARTICIPANTS This retrospective cohort study included ambulatory clinicians at an academic health system during a 3-month pilot period (July 1 to September 30, 2024). | 3, 1, 30, 2024 |  |  |  |  |  |
| A6 | method | EXPOSURE Use of an AI scribe. |  |  |  |  |  |  |
| A7 | method | MAIN OUTCOMES AND MEASURES Primary outcomes were time spent in the EHR, time spent in notes, and after-hours time spent documenting (“pajama time”) (all per appointment). |  |  |  |  |  |  |
| A8 | method | Secondary outcomes were time to close encounters, appointment length, and monthly appointment volume. |  |  |  |  |  |  |
| A9 | method | Two analyses were conducted: a within-individual pre-post comparison of AI scribe users (n = 125) and nonusers (n = 478), and a between-group comparison of AI scribe users and nonusers using propensity score overlap weighting to balance covariates. | Two, 125, 478 |  |  |  |  |  |
| A10 | result | RESULTS A total of 125 AI scribe users (83 women [66.4%]; 69 [55.2%] with >10 years in practice; 46 [36.8%] in a medical subspecialty, 45 [36.0%] in surgery, and 34 [27 .2%] in primary care) and 478 covariate-balanced AI scribe nonusers (267 women [55.9%]; 248 [51.9%] with >10 years in practice; 233 [48.7%] in a medical subspecialty, 155 [32.4%] in surgery, and 90 [18.8%] in primary care) were included. | 66.4%, 55.2%, >10, 36.8%, 36.0%, 27 .2%, 55.9%, 51.9%, 48.7%, 32.4%, 18.8% | I3 (p. 1): “Findings In this cohort study including 125 AI scribe users and 478 covariatebalanced nonusers, clinicians who used an AI scribe had reductions in time spent in the EHR system and time in notes (per appointment) compared with the control group.” |  | none | 66.4% (abstract): not printed; 55.2% (abstract): not printed; 10 (abstract): not printed; 36.8% (abstract): not printed; 36.0% (abstract): not printed; 27 (abstract): not printed; 55.9% (abstract): not printed; 51.9% (abstract): not printed; 48.7% (abstract): not printed; 32.4% (abstract): not printed; 18.8% (abstract): not printed; 125 (I3): not printed; 478 (I3): not printed | the record only lists the total sample sizes (125 and 478) in the arm definitions but lacks estimates for the baseline demographic percentages and counts stated in the claim (note: Describes the sample characteristics. Sample sizes omitted per instructions.) |
| A11 | result | In the pre-post analysis, AI scribe users experienced significant reductions in median time in the EHR per appointment (baseline: median, 22.2 minutes [IQR, 12.1-37 .0 minutes]; intervention period: median, 20.2 minutes [IQR, 11.5-31.4 minutes]; difference, −2.0 minutes;P < .001), time in notes per appointment (baseline: median, 7 .5 minutes [IQR, 4.3-13.4 minutes]; intervention period: median, 7 .0 minutes [IQR, 3.6-10.8 minutes]; difference, −0.5 minutes;P < .001), and time to close encounters (baseline: median, 24.4 hours [IQR, 7 .7-94.0 hours]; intervention period: median, 17 .3 hours [IQR, 5.4-57 .0 hours]; difference, −7 .1 hours;P < .001), with no significant differences in afterhours time spent documenting, appointment length, or appointment volume. | 22.2, 12.1, 37 .0, 20.2, 11.5, 31.4, −2.0, 7 .5, 4.3, 13.4, 7 .0, 3.6, 10.8, −0.5, 24.4, 7 .7, 94.0, 17 .3, 5.4, 57 .0, −7 .1 |  | est_E7, est_E8, est_E9, est_E10, est_E11, est_E12 | partial | 22.2 (abstract): exact in est_E7.mean_ref; 12.1 (abstract): exact in est_E7.quote; 37 (abstract): exact in est_E7.quote; 20.2 (abstract): exact in est_E7.mean_treat; 11.5 (abstract): exact in est_E7.quote; 31.4 (abstract): exact in est_E7.quote; −2.0 (abstract): exact in est_E7.effect_reported; 7 (abstract): exact in est_E8.mean_treat; 4.3 (abstract): exact in est_E8.quote; 13.4 (abstract): exact in est_E8.quote; 3.6 (abstract): exact in est_E8.quote; 10.8 (abstract): exact in est_E8.quote; −0.5 (abstract): exact in est_E8.effect_reported; 24.4 (abstract): exact in est_E10.mean_ref; 94.0 (abstract): exact in est_E10.quote; 17 (abstract): exact in est_E10.text_quote; 5.4 (abstract): exact in est_E10.quote; 57 (abstract): exact in est_E10.quote | the record includes the medians and differences but lacks the IQR values for the baseline and intervention periods ⚑ every stated number printed, but not called exact (note: The introduction restates only the between-group comparison outcomes and explicitly contradicts this pre-post finding of reduced time to close encounters, so this sentence has no matches in the intro.) |
| A12 | result | In the weighted generalized linear regression, AI scribe use was associated with an 8.5% (95% CI, −12.8% to −3.9%; P < .001) lower mean EHR time (ie, 2.4 minutes) and a 15.9% (95% CI −21.2% to −10.4%;P < .001) lower mean time in notes (ie, 1.8 minutes) with no significant differences in other outcomes. | 8.5%, −12.8%, −3.9%, 2.4, 15.9%, −21.2%, −10.4%, 1.8 | I3 (p. 1): “Findings In this cohort study including 125 AI scribe users and 478 covariatebalanced nonusers, clinicians who used an AI scribe had reductions in time spent in the EHR system and time in notes (per appointment) compared with the control group.” I4 (p. 1): “No changes were identified in after-hours time spent documenting per appointment, mean time to close encounter, mean appointment length, or monthly number of completed office visits.” | est_E1, est_E2, est_E3 | partial | 8.5% (abstract): exact in est_E1.effect_reported; −12.8% (abstract): exact in est_E1.ci_low; −3.9% (abstract): exact in est_E1.ci_high; 2.4 (abstract): exact in est_E1.text_quote; 15.9% (abstract): exact in est_E2.effect_reported; −21.2% (abstract): exact in est_E2.ci_low; −10.4% (abstract): exact in est_E2.ci_high; 1.8 (abstract): exact in est_E2.text_quote; 125 (I3): not printed; 478 (I3): not printed | the record includes the percentage reductions and confidence intervals but lacks the equivalent absolute minute reductions of 2.4 and 1.8 minutes |
| A13 | result | CONCLUSIONS AND RELEVANCE In this retrospective cohort study, clinicians using an AI scribe spent significantly less time in the EHR and in notes in both pre-post and propensity score analyses. |  | I3 (p. 1): “Findings In this cohort study including 125 AI scribe users and 478 covariatebalanced nonusers, clinicians who used an AI scribe had reductions in time spent in the EHR system and time in notes (per appointment) compared with the control group.” I5 (p. 1): “Meaning These findings suggest that AI scribes are associated with reductions in the amount of time clinicians spend documenting and writing notes in the EHR. + Supplemental content Author affiliations and article information are listed at the end of this article.” | est_E1, est_E2, est_E7, est_E8 | consistent | 125 (I3): not printed; 478 (I3): not printed |  |

## Claims the record does not back in full

- **A10** (none): “RESULTS A total of 125 AI scribe users (83 women [66.4%]; 69 [55.2%] with >10 years in practice; 46 [36.8%] in a medical subspecialty, 45 [36.0%] in surgery, and 34 [27 .2%] in primary care) and 478 covariate-balanced AI scribe nonusers (267 women [55.9%]; 248 [51.9%] with >10 years in practice; 233 [48.7%] in a medical subspecialty, 155 [32.4%] in surgery, and 90 [18.8%] in primary care) were included.” — the record only lists the total sample sizes (125 and 478) in the arm definitions but lacks estimates for the baseline demographic percentages and counts stated in the claim
- **A11** (partial): “In the pre-post analysis, AI scribe users experienced significant reductions in median time in the EHR per appointment (baseline: median, 22.2 minutes [IQR, 12.1-37 .0 minutes]; intervention period: median, 20.2 minutes [IQR, 11.5-31.4 minutes]; difference, −2.0 minutes;P < .001), time in notes per appointment (baseline: median, 7 .5 minutes [IQR, 4.3-13.4 minutes]; intervention period: median, 7 .0 minutes [IQR, 3.6-10.8 minutes]; difference, −0.5 minutes;P < .001), and time to close encounters (baseline: median, 24.4 hours [IQR, 7 .7-94.0 hours]; intervention period: median, 17 .3 hours [IQR, 5.4-57 .0 hours]; difference, −7 .1 hours;P < .001), with no significant differences in afterhours time spent documenting, appointment length, or appointment volume.” — the record includes the medians and differences but lacks the IQR values for the baseline and intervention periods
- **A12** (partial): “In the weighted generalized linear regression, AI scribe use was associated with an 8.5% (95% CI, −12.8% to −3.9%; P < .001) lower mean EHR time (ie, 2.4 minutes) and a 15.9% (95% CI −21.2% to −10.4%;P < .001) lower mean time in notes (ie, 1.8 minutes) with no significant differences in other outcomes.” — the record includes the percentage reductions and confidence intervals but lacks the equivalent absolute minute reductions of 2.4 and 1.8 minutes

## Main estimates no claim rests on

- est_E13: In T1, C1 versus C3 on O1, for full sample — −0.4 (Table 2, col Control group (n = 478) Change in median, row Time in EHR per appointment, min)
- est_E14: In T1, C1 versus C3 on O2, for full sample — −0.2 (Table 2, col Control group (n = 478) Change in median, row Time in notes per appointment, min)
- est_E15: In T1, C1 versus C3 on O3, for full sample — −0.1 (Table 2, col Control group (n = 478) Change in median, row After-hours time spent documenting per appointment, min)
- est_E16: In T1, C1 versus C3 on O4, for full sample — 0.8 (Table 2, col Control group (n = 478) Change in median, row Mean time to close encounter, h)
- est_E17: In T1, C1 versus C3 on O5, for full sample — 0.0 (Table 2, col Control group (n = 478) Change in median, row Mean appointment length, h)
- est_E18: In T1, C1 versus C3 on O6, for full sample — 0.7 (Table 2, col Control group (n = 478) Change in median, row Monthly no. of completed appointments)
- est_E19: In T1, T1 versus C2 on O1, for Q4 — −5.9 (Figure 1, panel Change in median time in EHR per appointmentA, row Q4)
- est_E20: In T1, T1 versus C2 on O2, for Q4 — −3.7 (Figure 1, panel Change in median time in notesB, row Q4)
- est_E21: In T1, T1 versus C2 on O3, for Q4 — None (Figure 1, panel Change in median after-hours time spent documentingC, row Q4)
- est_E22: In T1, T1 versus C2 on O1, for Q3 — −3.9 (Figure 1, panel Change in median time in EHR per appointmentA, row Q3)
- est_E23: In T1, T1 versus C2 on O2, for Q3 — −0.5 (Figure 1, panel Change in median time in notesB, row Q3)
- est_E24: In T1, T1 versus C2 on O3, for Q3 — None (Figure 1, panel Change in median after-hours time spent documentingC, row Q3)
- est_E25: In T1, T1 versus C2 on O1, for Q2 — None (Figure 1, panel Change in median time in EHR per appointmentA, row Q2)
- est_E26: In T1, T1 versus C2 on O2, for Q2 — −0.1 (Figure 1, panel Change in median time in notesB, row Q2)
- est_E27: In T1, T1 versus C2 on O3, for Q2 — None (Figure 1, panel Change in median after-hours time spent documentingC, row Q2)
- est_E28: In T1, T1 versus C2 on O1, for Q1 — None (Figure 1, panel Change in median time in EHR per appointmentA, row Q1)
- est_E29: In T1, T1 versus C2 on O2, for Q1 — None (Figure 1, panel Change in median time in notesB, row Q1)
- est_E30: In T1, T1 versus C2 on O3, for Q1 — None (Figure 1, panel Change in median after-hours time spent documentingC, row Q1)
- est_E31: In T1, T1 versus C1 on O1, for Female — −9.8 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Female)
- est_E32: In T1, T1 versus C1 on O2, for Female — −18.4 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Female)
- est_E33: In T1, T1 versus C1 on O3, for Female — −10.3 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Female)
- est_E34: In T1, T1 versus C1 on O1, for Male — −5.1 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Male)
- est_E35: In T1, T1 versus C1 on O2, for Male — −8.2 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Male)
- est_E36: In T1, T1 versus C1 on O3, for Male — 5.7 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Male)
- est_E37: In T1, T1 versus C1 on O1, for Years since completing training: ≤10 — −3.1 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row ≤10)
- est_E38: In T1, T1 versus C1 on O2, for Years since completing training: ≤10 — −11.1 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row ≤10)
- est_E39: In T1, T1 versus C1 on O3, for Years since completing training: ≤10 — −5.2 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row ≤10)
- est_E40: In T1, T1 versus C1 on O1, for Years since completing training: 11 to 20 — −15.0 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row 11 to 20)
- est_E41: In T1, T1 versus C1 on O2, for Years since completing training: 11 to 20 — −23.4 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row 11 to 20)
- est_E42: In T1, T1 versus C1 on O3, for Years since completing training: 11 to 20 — −4.1 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row 11 to 20)
- est_E43: In T1, T1 versus C1 on O1, for Years since completing training: >20 — −7.3 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row >20)
- est_E44: In T1, T1 versus C1 on O2, for Years since completing training: >20 — −9.1 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row >20)
- est_E45: In T1, T1 versus C1 on O3, for Years since completing training: >20 — 8.4 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row >20)
- est_E46: In T1, T1 versus C1 on O1, for Hospital-based clinic: No — −2.4 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row No)
- est_E47: In T1, T1 versus C1 on O2, for Hospital-based clinic: No — −5.8 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row No)
- est_E48: In T1, T1 versus C1 on O3, for Hospital-based clinic: No — 17.5 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row No)
- est_E49: In T1, T1 versus C1 on O1, for Hospital-based clinic: Yes — −11.7 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Yes)
- est_E50: In T1, T1 versus C1 on O2, for Hospital-based clinic: Yes — −21.7 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Yes)
- est_E51: In T1, T1 versus C1 on O3, for Hospital-based clinic: Yes — −15.9 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Yes)
- est_E52: In T1, T1 versus C1 on O1, for Advanced practice professional — −14.1 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Advanced practice professional)
- est_E53: In T1, T1 versus C1 on O2, for Advanced practice professional — −16.9 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Advanced practice professional)
- est_E54: In T1, T1 versus C1 on O3, for Advanced practice professional — −24.7 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Advanced practice professional)
- est_E55: In T1, T1 versus C1 on O1, for Physician — −7.2 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Physician)
- est_E56: In T1, T1 versus C1 on O2, for Physician — −15.5 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Physician)
- est_E57: In T1, T1 versus C1 on O3, for Physician — −4.7 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Physician)
- est_E58: In T1, T1 versus C1 on O1, for Primary care — −9.7 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Primary care)
- est_E59: In T1, T1 versus C1 on O2, for Primary care — −15.8 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Primary care)
- est_E60: In T1, T1 versus C1 on O3, for Primary care — −12.4 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Primary care)
- est_E61: In T1, T1 versus C1 on O1, for Medical subspecialty — −12.5 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Medical subspecialty)
- est_E62: In T1, T1 versus C1 on O2, for Medical subspecialty — −18.4 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Medical subspecialty)
- est_E63: In T1, T1 versus C1 on O3, for Medical subspecialty — −4.9 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Medical subspecialty)
- est_E64: In T1, T1 versus C1 on O1, for Surgical or procedural — −2.5 (Table 3, col Time per appointment In EHR Change in mean % (95% CI), row Surgical or procedural)
- est_E65: In T1, T1 versus C1 on O2, for Surgical or procedural — −10.0 (Table 3, col Time per appointment In notes Change in mean % (95% CI), row Surgical or procedural)
- est_E66: In T1, T1 versus C1 on O3, for Surgical or procedural — 16.2 (Table 3, col After-hours time spent documenting Change in mean % (95% CI), row Surgical or procedural)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E7 | main | In T1, T1 versus C2 on O1, for full sample | −2.0 | A11, A13 |
| est_E8 | main | In T1, T1 versus C2 on O2, for full sample | −0.5 | A11, A13 |
| est_E9 | main | In T1, T1 versus C2 on O3, for full sample | −0.5 | A11 |
| est_E10 | main | In T1, T1 versus C2 on O4, for full sample | −7.1 | A11 |
| est_E11 | main | In T1, T1 versus C2 on O5, for full sample | 0 | A11 |
| est_E12 | main | In T1, T1 versus C2 on O6, for full sample | 3.3 | A11 |
| est_E1 | main | In T1, T1 versus C1 on O1, for full sample | −8.5 | A12, A13 |
| est_E2 | main | In T1, T1 versus C1 on O2, for full sample | −15.9 | A12, A13 |
| est_E3 | main | In T1, T1 versus C1 on O3, for full sample | 0.0 | A12 |
