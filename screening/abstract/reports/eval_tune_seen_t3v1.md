# Screener t3v1 (b86fd498d3_gemini-3.1-pro-preview_low) on split 'tune_seen'

69 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 0 (records lost from the review: 6); mean per-criterion agreement 0.736.

## Per criterion

| criterion | n | agreement | weighted | kappa | lost (ref true -> model false) | unclear when ref decided |
|---|---|---|---|---|---|---|
| t1_ai_treatment | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t1_work_outcome | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t1_per_person_team | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t1_design | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_construct | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_unit_work | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_measurement_contribution | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_quantitative | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_ai_treatment_exposure | 33 | 0.73 | 0.73 | 0.54 | 0/12 = 0.00 [0.00, 0.24] | 0.10 |
| t3_labour_outcome | 49 | 0.78 | 0.78 | 0.57 | 1/11 = 0.09 [0.02, 0.38] | 0.16 |
| t3_data | 39 | 0.69 | 0.69 | 0.43 | 0/8 = 0.00 [0.00, 0.32] | 0.12 |
| t3_mapped_units | 20 | 0.75 | 0.75 | 0.58 | 0/10 = 0.00 [0.00, 0.28] | 0.13 |

## Decision level

### T1  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T2  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T3  (reference {'exclude': 54, 'full_text': 8, 'include': 7}; model {'exclude': 57, 'full_text': 5, 'include': 7})

- not excluded: sensitivity 0.60 [0.36, 0.80] (weighted 0.60, n=15); specificity 0.94 [0.85, 0.98] (weighted 0.94, n=54); PPV 0.75 [0.47, 0.91] (weighted 0.75, n=12); NPV 0.89 [0.79, 0.95] (weighted 0.89, n=57)
- included directly: sensitivity 0.71 [0.36, 0.92] (weighted 0.71, n=7); PPV 0.71 [0.36, 0.92] (weighted 0.71, n=7)
- reference includes the model excludes: 0

### Record (any tier)

- not excluded: sensitivity 0.60 [0.36, 0.80] (weighted 0.60, n=15); specificity 0.94 [0.85, 0.98] (weighted 0.94, n=54)

## Run to run

- share of (record, criterion) with unanimous runs: 0.81
- aggregated 'unclear' caused by run disagreement alone: 17

