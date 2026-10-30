# Screener t3v1 (b86fd498d3_gemini-3.1-pro-preview_low) on split 'all'

197 labelled records with decisions.

Primary tuning metric: reference includes the model excludes = 2 (records lost from the review: 19); mean per-criterion agreement 0.678.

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
| t3_ai_treatment_exposure | 100 | 0.67 | 0.67 | 0.46 | 0/33 = 0.00 [0.00, 0.10] | 0.11 |
| t3_labour_outcome | 123 | 0.69 | 0.69 | 0.45 | 5/29 = 0.17 [0.08, 0.35] | 0.17 |
| t3_data | 120 | 0.70 | 0.70 | 0.43 | 0/24 = 0.00 [0.00, 0.14] | 0.15 |
| t3_mapped_units | 57 | 0.65 | 0.65 | 0.40 | 0/27 = 0.00 [0.00, 0.12] | 0.10 |

## Decision level

### T1  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T2  (reference {}; model {})

- not excluded: sensitivity nan [nan, nan] (weighted nan, n=0); specificity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0); NPV nan [nan, nan] (weighted nan, n=0)
- included directly: sensitivity nan [nan, nan] (weighted nan, n=0); PPV nan [nan, nan] (weighted nan, n=0)
- reference includes the model excludes: 0

### T3  (reference {'exclude': 154, 'full_text': 24, 'include': 19}; model {'exclude': 154, 'full_text': 24, 'include': 19})

- not excluded: sensitivity 0.56 [0.41, 0.70] (weighted 0.56, n=43); specificity 0.88 [0.82, 0.92] (weighted 0.88, n=154); PPV 0.56 [0.41, 0.70] (weighted 0.56, n=43); NPV 0.88 [0.82, 0.92] (weighted 0.88, n=154)
- included directly: sensitivity 0.68 [0.46, 0.85] (weighted 0.68, n=19); PPV 0.68 [0.46, 0.85] (weighted 0.68, n=19)
- reference includes the model excludes: 2

### Record (any tier)

- not excluded: sensitivity 0.56 [0.41, 0.70] (weighted 0.56, n=43); specificity 0.88 [0.82, 0.92] (weighted 0.88, n=154)

## Run to run

- share of (record, criterion) with unanimous runs: 0.82
- aggregated 'unclear' caused by run disagreement alone: 50

## Read these: reference includes the model excluded

- [T3] Effect of Artificial Intelligence on the Financial Performance of Deposit Money Banks in N — t3_labour_outcome: The study examines the effect of AI on financial performance (Earnings Per Share, profitability) of banks. These are not
- [T3] Research on the Transformation Acceleration of Financial Institutions and Governance Effic — t3_labour_outcome: The study examines the impact of AI integration on financial institutions, but the measured outcomes (ROA, operational e
