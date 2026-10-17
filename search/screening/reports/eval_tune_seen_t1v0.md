# Screener t1v0 (8c17a4b271_gemini-3.1-pro-preview_default) on split 'tune_seen'

69 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 0 (records lost from the review: 1); mean per-criterion agreement 0.787.

## Per criterion

| criterion | n | agreement | weighted | kappa | lost (ref true -> model false) | unclear when ref decided |
|---|---|---|---|---|---|---|
| t1_ai_treatment | 34 | 0.56 | 0.56 | 0.35 | 0/9 = 0.00 [0.00, 0.30] | 0.32 |
| t1_work_outcome | 49 | 0.94 | 0.94 | 0.80 | 0/7 = 0.00 [0.00, 0.35] | 0.04 |
| t1_per_person_team | 15 | 0.87 | 0.87 | 0.75 | 0/9 = 0.00 [0.00, 0.30] | 0.13 |
| t1_design | 23 | 0.78 | 0.78 | 0.61 | 0/8 = 0.00 [0.00, 0.32] | 0.05 |
| t2_construct | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_unit_work | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_measurement_contribution | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_quantitative | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_ai_treatment_exposure | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_labour_outcome | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_data | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_mapped_units | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |

## Decision level

### T1  (reference {'exclude': 60, 'full_text': 3, 'include': 6}; model {'exclude': 57, 'include': 9, 'full_text': 3})

- not excluded: sensitivity 0.89 [0.56, 0.98] (weighted 0.89, n=9); specificity 0.93 [0.84, 0.97] (weighted 0.93, n=60); PPV 0.67 [0.39, 0.86] (weighted 0.67, n=12); NPV 0.98 [0.91, 1.00] (weighted 0.98, n=57)
- included directly: sensitivity 0.83 [0.44, 0.97] (weighted 0.83, n=6); PPV 0.56 [0.27, 0.81] (weighted 0.56, n=9)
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

- not excluded: sensitivity 0.89 [0.56, 0.98] (weighted 0.89, n=9); specificity 0.93 [0.84, 0.97] (weighted 0.93, n=60)

## Run to run

- share of (record, criterion) with unanimous runs: 0.88
- aggregated 'unclear' caused by run disagreement alone: 16

