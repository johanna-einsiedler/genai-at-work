# Screener t1v0 (8c17a4b271_gemini-3.1-pro-preview_default) on split 'tune_dev'

30 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 0 (records lost from the review: 0); mean per-criterion agreement 0.829.

## Per criterion

| criterion | n | agreement | weighted | kappa | lost (ref true -> model false) | unclear when ref decided |
|---|---|---|---|---|---|---|
| t1_ai_treatment | 16 | 0.75 | 0.75 | 0.58 | 0/6 = 0.00 [0.00, 0.39] | 0.20 |
| t1_work_outcome | 26 | 0.88 | 0.88 | 0.75 | 0/6 = 0.00 [0.00, 0.39] | 0.08 |
| t1_per_person_team | 14 | 0.86 | 0.86 | 0.73 | 0/7 = 0.00 [0.00, 0.35] | 0.07 |
| t1_design | 17 | 0.82 | 0.82 | 0.67 | 0/7 = 0.00 [0.00, 0.35] | 0.06 |
| t2_construct | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_unit_work | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_measurement_contribution | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_quantitative | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_ai_treatment_exposure | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_labour_outcome | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_data | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_mapped_units | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |

## Decision level

### T1  (reference {'exclude': 23, 'include': 5, 'full_text': 2}; model {'exclude': 22, 'include': 5, 'full_text': 3})

- not excluded: sensitivity 1.00 [0.65, 1.00] (weighted 1.00, n=7); specificity 0.96 [0.79, 0.99] (weighted 0.96, n=23); PPV 0.88 [0.53, 0.98] (weighted 0.88, n=8); NPV 1.00 [0.85, 1.00] (weighted 1.00, n=22)
- included directly: sensitivity 0.60 [0.23, 0.88] (weighted 0.60, n=5); PPV 0.60 [0.23, 0.88] (weighted 0.60, n=5)
- reference includes the model excludes: 0

### T2  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T3  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### Record (any tier)

- not excluded: sensitivity 1.00 [0.65, 1.00] (weighted 1.00, n=7); specificity 0.96 [0.79, 0.99] (weighted 0.96, n=23)

## Run to run

- share of (record, criterion) with unanimous runs: 0.93
- aggregated 'unclear' caused by run disagreement alone: 3

