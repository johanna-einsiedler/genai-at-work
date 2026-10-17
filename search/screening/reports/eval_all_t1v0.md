# Screener t1v0 (8c17a4b271_gemini-3.1-pro-preview_default) on split 'all'

3 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 0 (records lost from the review: 0); mean per-criterion agreement 0.833.

## Per criterion

| criterion | n | agreement | weighted | kappa | lost (ref true -> model false) | unclear when ref decided |
|---|---|---|---|---|---|---|
| t1_ai_treatment | 2 | 0.50 | 0.50 | 0.00 | 0/0 = nan [nan, nan] | 0.00 |
| t1_work_outcome | 1 | 1.00 | 1.00 | 1.00 | 0/0 = nan [nan, nan] | 0.00 |
| t1_per_person_team | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t1_design | 1 | 1.00 | 1.00 | 1.00 | 0/0 = nan [nan, nan] | 0.00 |
| t2_construct | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_unit_work | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_measurement_contribution | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t2_quantitative | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_ai_treatment_exposure | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_labour_outcome | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_data | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |
| t3_mapped_units | 0 | nan | nan | nan | 0/0 = nan [nan, nan] | nan |

## Decision level

### T1  (reference {'exclude': 3}; model {'exclude': 2, 'include': 1})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity 0.67 [0.21, 0.94] (weighted 0.67, n=3); PPV 0.00 [0.00, 0.79] (weighted 0.00, n=1); NPV 1.00 [0.34, 1.00] (weighted 1.00, n=2)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV 0.00 [0.00, 0.79] (weighted 0.00, n=1)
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

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity 0.67 [0.21, 0.94] (weighted 0.67, n=3)

## Run to run

- share of (record, criterion) with unanimous runs: 1.00
- aggregated 'unclear' caused by run disagreement alone: 0

