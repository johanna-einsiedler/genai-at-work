# Screener t3v1 (b86fd498d3_gemini-3.1-pro-preview_low) on split 'tune_dev'

30 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 1 (records lost from the review: 2); mean per-criterion agreement 0.734.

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
| t3_ai_treatment_exposure | 13 | 0.69 | 0.69 | 0.48 | 0/4 = 0.00 [0.00, 0.49] | 0.08 |
| t3_labour_outcome | 18 | 0.78 | 0.78 | 0.56 | 1/4 = 0.25 [0.05, 0.70] | 0.12 |
| t3_data | 20 | 0.80 | 0.80 | 0.56 | 0/4 = 0.00 [0.00, 0.49] | 0.11 |
| t3_mapped_units | 6 | 0.67 | 0.67 | 0.20 | 0/4 = 0.00 [0.00, 0.49] | 0.20 |

## Decision level

### T1  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T2  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T3  (reference {'exclude': 25, 'include': 4, 'full_text': 1}; model {'exclude': 23, 'full_text': 4, 'include': 3})

- not excluded: sensitivity 0.60 [0.23, 0.88] (weighted 0.60, n=5); specificity 0.84 [0.65, 0.94] (weighted 0.84, n=25); PPV 0.43 [0.16, 0.75] (weighted 0.43, n=7); NPV 0.91 [0.73, 0.98] (weighted 0.91, n=23)
- included directly: sensitivity 0.75 [0.30, 0.95] (weighted 0.75, n=4); PPV 1.00 [0.44, 1.00] (weighted 1.00, n=3)
- reference includes the model excludes: 1

### Record (any tier)

- not excluded: sensitivity 0.60 [0.23, 0.88] (weighted 0.60, n=5); specificity 0.84 [0.65, 0.94] (weighted 0.84, n=25)

## Run to run

- share of (record, criterion) with unanimous runs: 0.82
- aggregated 'unclear' caused by run disagreement alone: 9

## Read these: reference includes the model excluded

- [T3] Effect of Artificial Intelligence on the Financial Performance of Deposit Money Banks in N — t3_labour_outcome: The study examines the effect of AI on financial performance (Earnings Per Share, profitability) of banks. These are not
