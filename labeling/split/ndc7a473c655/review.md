# Split extraction, a trial — WHEN THE MACHINE THINKS IT KNOWS: GENERATIVE AI, PROFESSIONAL SCEPTICISM, AND AUDIT QUALITY – EVIDENCE FROM THE NIGERIAN AUDIT MARKET (ndc7a473c655)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 58,016 input and 60,292 output tokens, about $0.84. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Survey on GenAI adoption and audit quality | A cross-sectional survey of auditors assessing GenAI adoption intensity, professional scepticism, and audit quality, including moderation and mediation analyses. | 412 auditors registered with ICAN | p. 2 ✓ “Drawing on a stratified survey of 412 auditors registered with the Institute of Chartered Accountants of Nigeria (ICAN)” |
| T2 | Scenario-based experiment | A realistic audit scenario where auditors evaluated a client's revenue-recognition position with a GenAI assistant providing either a correct or a flawed recommendation, under varying accountability frames. | 412 auditors registered with ICAN | p. 5 ✓ “all respondents completed a realistic audit scenario (evaluation of a client’s revenue-recognition position) with a GenAI assistant whose recommendation varied randomly” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Lower GenAI adoption | Lower scores on the GenAI adoption intensity index (0–10) | 412 auditors | 412 | p. 5 ✓ “412 usable responses remained” | p. 5 ✓ “GenAI adoption intensity is a composite index (0–10) of tool inventory, usage frequency, and task coverage across the audit cycle.” |
| T1 | T1 |  |  | Higher GenAI adoption | Higher scores on the GenAI adoption intensity index (0–10) | 412 auditors | 412 | p. 5 ✓ “412 usable responses remained” | p. 3 ✓ “adoption is real but uneven: international-network firms deploy global platforms while many mid-tier and small firms remain spreadsheet-based.” |
| C2 | T2 | yes | other_ai | Team-level accountability (Flawed recommendation) | GenAI assistant with a plausible but flawed recommendation, framed as team-level use with no personal sign-off required. | Auditors assigned to the flawed recommendation and team-level accountability condition |  |  | p. 8 ✓ “exposed to the flawed-recommendation condition failed to detect the hallucinated standards citation or the unverified management assertion when GenAI use was framed as team-level and no personal sign-off was required” |
| T2 | T2 |  |  | Individual accountability (Flawed recommendation) | GenAI assistant with a plausible but flawed recommendation, in an individual-accountability condition. | Auditors assigned to the flawed recommendation and individual accountability condition |  |  | p. 8 ✓ “versus 34 per cent in the individual-accountability condition” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Professional scepticism | 1-7 scale | up | behaviour |  | secondary_outcome | worker | Rated by the respondent on a behavioural checklist measuring probing of evidence, requests for corroboration, and suspension of judgment. | p. 5 ✓ “a behavioural checklist adapted from Hurtt (2010) and Hurtt et al. (2013) – probing of evidence, requests for corroboration, suspension of judgment” |
| O2 | Audit quality proxy | 1-10 scale | up | performance | rating | productivity_quality | output | Composite index proxying audit quality based on restatement avoidance, going-concern assessment accuracy, and modified-opinion timeliness. | p. 5 ✓ “proxied by a composite in the DeFond and Zhang (2014) tradition: restatement avoidance, going-concern assessment accuracy, modified-opinion timeliness” |
| O3 | Failure to detect flawed recommendation | percentage | down | performance | pass_rate | productivity_quality | worker | The share of respondents who failed to detect the hallucinated standards citation or the unverified management assertion in the embedded scenario. | p. 8 ✓ “failed to detect the hallucinated standards citation or the unverified management assertion” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | association |  |  | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for full sample. | p. 6 ✓ “GenAI adoption is positively and significantly associated with the professional scepticism exercised” |
| E2 | T1 | T1 vs C | O1 | -1 SD GenAI literacy |  | association |  | Table 2 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for -1 SD GenAI literacy. | p. 7 ✓ “Simple slopes show adoption’s effect on scepticism more than tripling from low literacy (−1 SD: b = 0.091)” |
| E3 | T1 | T1 vs C | O1 | +1 SD GenAI literacy |  | association |  | Table 2 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for +1 SD GenAI literacy. | p. 7 ✓ “to high literacy (+1 SD: b = 0.290).” |
| E4 | T1 | T1 vs C | O1 | +1 SD vs -1 SD GenAI literacy |  | interaction |  | Table 2, Figure 1 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for +1 SD vs -1 SD GenAI literacy. | p. 7 ✓ “H1 is supported: the adoption × literacy interaction is positive and significant” |
| E5 | T1 | T1 vs C | O1 | high vs low explainability |  | interaction |  | Table 2 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low explainability. | p. 7 ✓ “H2 is supported (b = 0.057, p = .004): grounded, traceable deployments support critical assessment while opaque outputs suppress it.” |
| E6 | T1 | T1 vs C | O1 | high vs low low-judgment task usage |  | interaction |  | Table 2, Figure 1 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low low-judgment task usage. | p. 7 ✓ “routine-task deployment amplifies scepticism (b = 0.071, p = .003)” |
| E7 | T1 | T1 vs C | O1 | high vs low high-judgment delegation |  | interaction |  | Table 2, Figure 1 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low high-judgment delegation. | p. 7 ✓ “whereas high-judgment delegation erodes it (b = −0.050, p = .003)” |
| E8 | T1 | T1 vs C | O1 | high vs low individual accountability |  | interaction |  | Table 2 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low individual accountability. | p. 7 ✓ “H4 is supported (b = 0.044, p = .033): individual, documented accountability attenuates automation bias.” |
| E9 | T1 | T1 vs C | O1 | high vs low QM culture |  | interaction |  | Table 2 | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low QM culture. | p. 7 ✓ “H5 is supported (b = 0.052, p = .012): an ISQM 1-aligned quality management culture amplifies the augmentation pathway.” |
| E10 | T1 | T1 vs C | O2 | full sample |  | association |  |  | In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Audit quality proxy, for full sample. | p. 7 ✓ “The direct path from adoption to audit quality shrinks from b = 0.133 (p < .001) to b = 0.045” |
| E11 | T2 | T2 vs C2 | O3 | full sample |  | ai_variant |  |  | In Scenario-based experiment, Individual accountability (Flawed recommendation) versus Team-level accountability (Flawed recommendation) on Failure to detect flawed recommendation, for full sample. | p. 8 ✓ “71 per cent of respondents exposed to the flawed-recommendation condition failed to detect the hallucinated standards citation or the unverified management assertion when GenAI use was framed as team-level and no personal sign-off was required, versus 34 per cent in the individual-accountability condition” |

## b. The exhibits as printed

### Table 1 (p. 6) — Table 1. Descriptive statistics and collinearity diagnostics (N = 412).

Cells found on the page: 51/51 (table_cells).

| Variable | Mean | SD | Min | Max | VIF |
|---|---|---|---|---|---|
| GenAI adoption intensity | 2.83 | 1.58 | 0.00 | 7.22 | 2.41 |
| GenAI literacy (1 7) | 5.10 | 1.44 | 1.00 | 7.00 | 1.16 |
| Explainability (1 7) | 3.59 | 1.25 | 1.00 | 7.00 | 1.03 |
| Individual accountability (1 7) | 4.06 | 1.30 | 1.00 | 7.00 | 1.02 |
| Quality management culture (1 7) | 3.92 | 1.35 | 1.00 | 7.00 | 1.02 |
| Low-judgment task usage (1 7) | 1.91 | 1.05 | 1.00 | 6.02 | 1.54 |
| High-judgment delegation (0 10) | 2.78 | 1.45 | 0.00 | 7.44 | 1.67 |
| Professional scepticism (1 7) | 3.92 | 0.91 | 1.98 | 7.00 |  |
| Audit quality proxy (1 10) | 6.02 | 0.86 | 3.29 | 8.45 |  |

### Table 2 (p. 7) — Table 2. Moderated regression results: GenAI adoption → professional scepticism (HC3 standard errors).

Cells found on the page: 25/25 (table_cells).

| Hypothesis | Interaction | (b) | p | Model R² | Simple slopes (−1 SD / +1 SD) |
|---|---|---|---|---|---|
| H1: | × GenAI literacy | 0.069 | < .001 | .376 | 0.091 / 0.290 |
| H2: | × explainability | 0.057 | .004 | .297 |  |
| H3a: | × low-judgment tasks | 0.071 | .003 | .446 |  |
| H3b: | × high-judgment delegation | −0.050 | .003 | .446 |  |
| H4: | × individual accountability | 0.044 | .033 | .298 |  |
| H5: | × QM culture | 0.052 | .012 | .253 |  |

### Numbers stated in the text

- p. 2 ✓ “Drawing on a stratified survey of 412 auditors registered with the Institute of Chartered Accountants of Nigeria (ICAN) deliberately oversampling mid -tier and small firms to correct the Big Four bias of prior evidence together with a scenario -based experiment embedded in the instrument, the study tests the full conditional model” — Survey sample size.
- p. 3 ✓ “Recent Nigerian survey evidence finds a significant positive association between AI adoption and audit quality (explanatory power of roughly 62 per cent), yet none of these studies opens the black box between adoption and quality.” — Explanatory power from prior studies.
- p. 5 ✓ “Of 1,180 instruments distributed, 486 were returned; after excluding incomplete responses, non -audit staff, and straight -lining on the behavioural checklist, 412 usable responses remained (effective response rate 34.9 per cent): 93 international network (22.6 per cent), 123 large indigenous (29.9 per cent), and 196 mid-tier/small (47.6 per cent).” — Survey response rates and firm tier breakdown.
- p. 5 ✓ “Respondents averaged 7.4 years of audit experience (SD 4.8); 41 per cent were female; 55 per cent held manager rank or above.” — Demographics of the respondents.
- p. 5 ✓ “Embedded in the instrument, all respondents completed a realistic audit scenario (evaluation of a client’s revenue -recognition position) with a GenAI assistant whose recommendation varied randomly: correct and well-grounded (n = 206) versus plausible but flawed, embedding a hallucinated standards citation and an unverified management assertion (n = 206).” — Experimental arm sample sizes.
- p. 6 ✓ “Mean GenAI adoption intensity is 2.83 (SD 1.58) on the 0 10 index real but uneven, concentrated in international -network firms (M = 3.62) relative to large indigenous (M = 2.57) and mid-tier/small firms (M = 2.30).” — GenAI adoption intensity descriptive statistics.
- p. 6 ✓ “Mean behavioural scepticism is 3.92 (SD 0.91) on a 1 7 scale, with the composite audit quality proxy averaging 6.02 (SD 0.86).” — Scepticism and audit quality descriptive statistics.
- p. 7 ✓ “H1 is supported: the adoption × literacy interaction is positive and significant (b = 0.069, p < .001; model R² = .376).” — Effect size and significance for the literacy interaction.
- p. 7 ✓ “Simple slopes show adoption’s effect on scepticism more than tripling from low literacy (−1 SD: b = 0.091) to high literacy (+1 SD: b = 0.290).” — Simple slopes for the literacy moderation effect.
- p. 7 ✓ “H2 is supported (b = 0.057, p = .004): grounded, traceable deployments support critical assessment while opaque outputs suppress it.” — Effect size and significance for the explainability interaction.
- p. 7 ✓ “H3 is supported in both directions: routine -task deployment amplifies scepticism (b = 0.071, p = .003) whereas high-judgment delegation erodes it (b = −0.050, p = .003; joint model R² = .446, the largest of any hypothesis).” — Effect sizes and significance for the task judgment delegation interactions.
- p. 7 ✓ “H4 is supported (b = 0.044, p = .033): individual, documented accountability attenuates automation bias.” — Effect size and significance for individual accountability.
- p. 7 ✓ “H5 is supported (b = 0.052, p = .012): an ISQM 1-aligned quality management culture amplifies the augmentation pathway.” — Effect size and significance for quality management culture.
- p. 7 ✓ “In the full scepticism model (R² = .673), GenAI adoption significantly predicts scepticism (a-path: b = 0.168, p < .001).” — Direct effect of GenAI adoption on scepticism.
- p. 7 ✓ “Scepticism strongly predicts the audit quality proxy (b-path: b = 0.471, p < .001), and the indirect effect is positive and significant (0.079, bootstrap 95% CI [0.053, 0.108]).” — Effect of scepticism on audit quality and the indirect effect estimate.
- p. 7 ✓ “The direct path from adoption to audit quality shrinks from b = 0.133 (p < .001) to b = 0.045 (p = .048) once scepticism enters, indicating partial mediation: scepticism is the dominant, but not the only, channel.” — Change in the direct effect in the mediation model.
- p. 7 ✓ “Roughly 60 per cent of GenAI’s quality effect travels through the auditor’s scepticism the mechanism prior adoption-to-quality studies left unopened.” — Proportion of the effect mediated by scepticism.
- p. 8 ✓ “In the embedded experiment, 71 per cent of respondents exposed to the flawed -recommendation condition failed to detect the hallucinated standards citation or the unverified management assertion when GenAI use was framed as team-level and no personal sign-off was required, versus 34 per cent in the individual-accountability condition (χ² = 58.4, p < .001)” — Detection failure rates across experimental accountability conditions.
- p. 8 ✓ “Scenario-measured scepticism correlates r = .61 with the field behavioural checklist, validating the field instrument.” — Correlation coefficient between scepticism measures.
- p. 8 ✓ “Full collinearity VIFs are below 2.5 throughout, and Harman’s single -factor test explains 28 per cent of variance below conventional thresholds.” — Variance explained and collinearity statistics for robustness.
- p. 9 ✓ “The evidence from 412 Nigerian auditors is unambiguous: the technology is Janus -faced by design, and which face a firm meet is a measurable function of competence, explainability, task allocation, accountability, and quality management culture.” — Overall sample size concluding the study evidence.

## c. The estimates mapped to the estimands

### E1 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Mediation analysis a-path (full scepticism model) |  | 3.92 |  |  |  |  | 412 | 0.168 | 0.168 | regression_coefficient | outcome_units |  |  |  | < .001 |  |  | p. 7 ✓ “In the full scepticism model (R² = .673), GenAI adoption significantly predicts scepticism (a-path: b = 0.168, p < .001).” |  |

*Why est_E1 is the main estimate:* Reported in text as the main effect of adoption on scepticism.

### E2 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for -1 SD GenAI literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: | Moderated regression simple slope at -1 SD GenAI literacy |  | 3.92 |  |  |  |  | 412 | 0.091 | 0.091 | regression_coefficient | outcome_units |  |  |  |  |  | HC3 standard errors | p. 7 ✓ “H1: \| × GenAI literacy \| 0.069 \| < .001 \| .376 \| 0.091 / 0.290” | p. 7 ✓ “Simple slopes show adoption’s effect on scepticism more than tripling from low literacy (−1 SD: b = 0.091) to high literacy (+1 SD: b = 0.290).” |

*Why est_E2 is the main estimate:* Only estimate reported for this subgroup.

### E3 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for +1 SD GenAI literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: | Moderated regression simple slope at +1 SD GenAI literacy |  | 3.92 |  |  |  |  | 412 | 0.290 | 0.29 | regression_coefficient | outcome_units |  |  |  |  |  | HC3 standard errors | p. 7 ✓ “H1: \| × GenAI literacy \| 0.069 \| < .001 \| .376 \| 0.091 / 0.290” | p. 7 ✓ “Simple slopes show adoption’s effect on scepticism more than tripling from low literacy (−1 SD: b = 0.091) to high literacy (+1 SD: b = 0.290).” |

*Why est_E3 is the main estimate:* Only estimate reported for this subgroup.

### E4 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for +1 SD vs -1 SD GenAI literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, col (b), row H1: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | 0.069 | 0.069 | interaction | outcome_units |  |  |  | < .001 |  | HC3 standard errors | p. 7 ✓ “H1: \| × GenAI literacy \| 0.069 \| < .001 \| .376 \| 0.091 / 0.290” | p. 7 ✓ “H1 is supported: the adoption × literacy interaction is positive and significant (b = 0.069, p < .001; model R² = .376).” |

*Why est_E4 is the main estimate:* Main table for interaction results.

### E5 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low explainability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, col (b), row H2: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | 0.057 | 0.057 | interaction | outcome_units |  |  | 0.004 | .004 |  | HC3 standard errors | p. 7 ✓ “H2: \| × explainability \| 0.057 \| .004 \| .297 \|” | p. 7 ✓ “H2 is supported (b = 0.057, p = .004): grounded, traceable deployments support critical assessment while opaque outputs suppress it.” |

*Why est_E5 is the main estimate:* Main table for interaction results.

### E6 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low low-judgment task usage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, col (b), row H3a: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | 0.071 | 0.071 | interaction | outcome_units |  |  | 0.003 | .003 |  | HC3 standard errors | p. 7 ✓ “H3a: \| × low-judgment tasks \| 0.071 \| .003 \| .446 \|” | p. 7 ✓ “H3 is supported in both directions: routine -task deployment amplifies scepticism (b = 0.071, p = .003) whereas high-judgment delegation erodes it (b = −0.050, p = .003; joint model R² = .446, the largest of any hypothesis).” |

*Why est_E6 is the main estimate:* Main table for interaction results.

### E7 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low high-judgment delegation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 2, col (b), row H3b: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | −0.050 | -0.05 | interaction | outcome_units |  |  | 0.003 | .003 |  | HC3 standard errors | p. 7 ✓ “H3b: \| × high-judgment delegation \| −0.050 \| .003 \| .446 \|” | p. 7 ✓ “H3 is supported in both directions: routine -task deployment amplifies scepticism (b = 0.071, p = .003) whereas high-judgment delegation erodes it (b = −0.050, p = .003; joint model R² = .446, the largest of any hypothesis).” |

*Why est_E7 is the main estimate:* Main table for interaction results.

### E8 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low individual accountability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 2, col (b), row H4: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | 0.044 | 0.044 | interaction | outcome_units |  |  | 0.033 | .033 |  | HC3 standard errors | p. 7 ✓ “H4: \| × individual accountability \| 0.044 \| .033 \| .298 \|” | p. 7 ✓ “H4 is supported (b = 0.044, p = .033): individual, documented accountability attenuates automation bias.” |

*Why est_E8 is the main estimate:* Main table for interaction results.

### E9 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Professional scepticism, for high vs low QM culture.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 2, col (b), row H5: | Moderated regression interaction term |  | 3.92 |  |  |  |  | 412 | 0.052 | 0.052 | interaction | outcome_units |  |  | 0.012 | .012 |  | HC3 standard errors | p. 7 ✓ “H5: \| × QM culture \| 0.052 \| .012 \| .253 \|” | p. 7 ✓ “H5 is supported (b = 0.052, p = .012): an ISQM 1-aligned quality management culture amplifies the augmentation pathway.” |

*Why est_E9 is the main estimate:* Main table for interaction results.

### E10 — In Survey on GenAI adoption and audit quality, Higher GenAI adoption versus Lower GenAI adoption on Audit quality proxy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Direct path from adoption to audit quality without mediator |  | 6.02 |  |  |  |  | 412 | 0.133 | 0.133 | regression_coefficient | outcome_units |  |  |  | < .001 |  |  | p. 7 ✓ “The direct path from adoption to audit quality shrinks from b = 0.133 (p < .001) to b = 0.045 (p = .048) once scepticism enters...” |  |
| est_E10_2 | supporting | text | Direct path in mediation analysis controlling for scepticism |  | 6.02 |  |  |  |  | 412 | 0.045 | 0.045 | regression_coefficient | outcome_units |  |  | 0.048 | .048 |  |  | p. 7 ✓ “The direct path from adoption to audit quality shrinks from b = 0.133 (p < .001) to b = 0.045 (p = .048) once scepticism enters...” |  |

*Why est_E10_1 is the main estimate:* Reported in text as the total effect on audit quality.

### E11 — In Scenario-based experiment, Individual accountability (Flawed recommendation) versus Team-level accountability (Flawed recommendation) on Failure to detect flawed recommendation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Comparison of failure rates by experimental condition |  | 71.0 |  |  | 34.0 |  | 206 |  |  |  |  |  |  |  | < .001 | χ² = 58.4 |  | p. 8 ✓ “In the embedded experiment, 71 per cent of respondents exposed to the flawed -recommendation condition failed to detect the hallucinated standards citation or the unverified management assertion when GenAI use was framed as team-level and no personal sign-off was required, versus 34 per cent in the individual-accountability condition (χ² = 58.4, p < .001)” |  |

*Why est_E11 is the main estimate:* Only estimate for the experimental outcome.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "observational" (p. 2 ✓) |
| identification_strategy | "regression_adjustment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["worker_household_survey", "experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 412 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: professional scepticism and audit quality] (p. 9 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 9 ✓) |
| study_notes | "The paper uses an observational survey with a scenario-based experiment embedded within the survey instrument." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Survey on GenAI adoption and audit quality" |
| task_label | null (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | null (p. 5 ✓) |
| task_embodiment | null (p. 5 ✓) |
| task_notes | "This task captures the observational survey portion of the study measuring GenAI adoption intensity and professional scepticism." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Lower GenAI adoption" |
| is_baseline | true |
| control_type | "other" (p. 5 ✓) |
| sample_population | "external auditors in active practice registered with ICAN" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 2 ✓) |
| n_arm | 412 (p. 5 ✓) |
| arm_description | "Lower scores on the GenAI adoption intensity index (0–10)" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: GenAI adoption index] (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | "adoption" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Higher GenAI adoption" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "external auditors in active practice registered with ICAN" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 2 ✓) |
| n_arm | 412 (p. 5 ✓) |
| arm_description | "Higher scores on the GenAI adoption intensity index (0–10)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: GenAI adoption index] (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | "adoption" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Scenario-based experiment" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "An embedded experiment assessing the effect of accountability frames on detecting AI errors." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Team-level accountability (Flawed recommendation)" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "external auditors in active practice registered with ICAN" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "GenAI assistant with a plausible but flawed recommendation, framed as team-level use with no personal sign-off required." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GenAI assistant" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Individual accountability (Flawed recommendation)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "external auditors in active practice registered with ICAN" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "GenAI assistant with a plausible but flawed recommendation, in an individual-accountability condition." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GenAI assistant" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 23 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 108/108.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Professional scepticism | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Professional scepticism | full sample |  | main | ✓ |  |  |  | 0.168 |  | < .001 | text |
| T1 | C |  | Professional scepticism | -1 SD GenAI literacy |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: |
| T1 | T1 | C | Professional scepticism | -1 SD GenAI literacy |  | main | ✓ |  |  |  | 0.091 |  |  | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: |
| T1 | C |  | Professional scepticism | +1 SD GenAI literacy |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: |
| T1 | T1 | C | Professional scepticism | +1 SD GenAI literacy |  | main | ✓ |  |  |  | 0.290 |  |  | Table 2, col Simple slopes (−1 SD / +1 SD), row H1: |
| T1 | C |  | Professional scepticism | +1 SD vs -1 SD GenAI literacy |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H1: |
| T1 | T1 | C | Professional scepticism | +1 SD vs -1 SD GenAI literacy |  | main | ✓ |  |  |  | 0.069 |  | < .001 | Table 2, col (b), row H1: |
| T1 | C |  | Professional scepticism | high vs low explainability |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H2: |
| T1 | T1 | C | Professional scepticism | high vs low explainability |  | main | ✓ |  |  |  | 0.057 |  | 0.004 | Table 2, col (b), row H2: |
| T1 | C |  | Professional scepticism | high vs low low-judgment task usage |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H3a: |
| T1 | T1 | C | Professional scepticism | high vs low low-judgment task usage |  | main | ✓ |  |  |  | 0.071 |  | 0.003 | Table 2, col (b), row H3a: |
| T1 | C |  | Professional scepticism | high vs low high-judgment delegation |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H3b: |
| T1 | T1 | C | Professional scepticism | high vs low high-judgment delegation |  | main | ✓ |  |  |  | −0.050 |  | 0.003 | Table 2, col (b), row H3b: |
| T1 | C |  | Professional scepticism | high vs low individual accountability |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H4: |
| T1 | T1 | C | Professional scepticism | high vs low individual accountability |  | main | ✓ |  |  |  | 0.044 |  | 0.033 | Table 2, col (b), row H4: |
| T1 | C |  | Professional scepticism | high vs low QM culture |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (b), row H5: |
| T1 | T1 | C | Professional scepticism | high vs low QM culture |  | main | ✓ |  |  |  | 0.052 |  | 0.012 | Table 2, col (b), row H5: |
| T1 | C |  | Audit quality proxy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Audit quality proxy | full sample |  | main | ✓ |  |  |  | 0.133 |  | < .001 | text |
| T1 | T1 | C | Audit quality proxy | full sample |  | supporting |  |  |  |  | 0.045 |  | 0.048 | text |
| T2 | C2 |  | Failure to detect flawed recommendation | full sample |  | reference | ✓ |  | 71.0 |  |  |  |  | text |
| T2 | T2 | C2 | Failure to detect flawed recommendation | full sample |  | main | ✓ |  | 34.0 |  |  |  | < .001 | text |

### Checks: 2 failing, 42 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 824 exceeds sample_size 412
- **fail** `estimates[est_E2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 5): est_E2, est_E3
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 412 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 206 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[est_E2]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H1:” nor its SE row
- **warn** `estimates[est_E3]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H1:” nor its SE row
- **warn** `estimates[est_E4]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H1:” nor its SE row
- **warn** `estimates[est_E5]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H2:” nor its SE row
- **warn** `estimates[est_E6]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H3a:” nor its SE row
- **warn** `estimates[est_E7]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H3b:” nor its SE row
- **warn** `estimates[est_E8]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H4:” nor its SE row
- **warn** `estimates[est_E9]` number_not_in_source_row: mean_ref = 3.92 is not in the cited row “H5:” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Interaction” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Model R²” of Table 2 is never cited although the panel is in use
- **info** `estimates[est_E1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E3]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E4]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E4]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E5]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E5]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E6]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E7]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E7]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E8]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E8]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E9]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E10_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_E10_2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 3 of 3
- estimands: 11 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 26/32
- design cells over 0 runs and the primary: 43 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].ai_role`: 3 readings, no majority: other (1), open_ended_assistance (1), none (1)
- `tasks[0].arms[0].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[0].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also evaluating_classifying (1)
