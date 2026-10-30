# Screener t3v1 (b86fd498d3_gemini-3.1-pro-preview_low) on split 'test'

98 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 1 (records lost from the review: 11); mean per-criterion agreement 0.618.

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
| t3_ai_treatment_exposure | 54 | 0.63 | 0.63 | 0.42 | 0/17 = 0.00 [0.00, 0.18] | 0.12 |
| t3_labour_outcome | 56 | 0.59 | 0.59 | 0.33 | 3/14 = 0.21 [0.08, 0.48] | 0.19 |
| t3_data | 61 | 0.67 | 0.67 | 0.39 | 0/12 = 0.00 [0.00, 0.24] | 0.18 |
| t3_mapped_units | 31 | 0.58 | 0.58 | 0.31 | 0/13 = 0.00 [0.00, 0.23] | 0.05 |

## Decision level

### T1  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T2  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T3  (reference {'full_text': 15, 'exclude': 75, 'include': 8}; model {'exclude': 74, 'full_text': 15, 'include': 9})

- not excluded: sensitivity 0.52 [0.33, 0.71] (weighted 0.52, n=23); specificity 0.84 [0.74, 0.91] (weighted 0.84, n=75); PPV 0.50 [0.31, 0.69] (weighted 0.50, n=24); NPV 0.85 [0.75, 0.91] (weighted 0.85, n=74)
- included directly: sensitivity 0.62 [0.31, 0.86] (weighted 0.62, n=8); PPV 0.56 [0.27, 0.81] (weighted 0.56, n=9)
- reference includes the model excludes: 1

### Record (any tier)

- not excluded: sensitivity 0.52 [0.33, 0.71] (weighted 0.52, n=23); specificity 0.84 [0.74, 0.91] (weighted 0.84, n=75)

## Run to run

- share of (record, criterion) with unanimous runs: 0.84
- aggregated 'unclear' caused by run disagreement alone: 24

## Read these: reference includes the model excluded

- [T3] Research on the Transformation Acceleration of Financial Institutions and Governance Effic — t3_labour_outcome: The study examines the impact of AI integration on financial institutions, but the measured outcomes (ROA, operational e
