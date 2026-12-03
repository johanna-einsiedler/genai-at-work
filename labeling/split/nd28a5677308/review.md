# Split extraction, a trial — Human Trust in AI-Assisted Project Decision Systems: A Mixed-Methods Analysis of Explainability, Adoption, and Managerial Decision Quality (nd28a5677308)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 237,119 input and 114,514 output tokens, about $1.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Baseline Assessment | Participants completed baseline measures of perceived usefulness, digital readiness, perceived reliability, transparency, explainability, trust, behavioral intention, actual AI usage, recommendation acceptance, reliance, verification behavior, override behavior, risk, and organizational constructs. | Project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel from project-based organizations | p. 23 ✓ “Participants first completed eligibility screening, demographic questions, professional-experience measures, AI-familiarity measures, and baseline assessments of digital competence and prior AI usage.” |
| T2 | Standardized project decision scenarios | Participants evaluated standardized project decision scenarios (cost, schedule, resource allocation, procurement, risk) under four experimental conditions: human-only, AI-only, conventional AI-assisted, and explainable AI-assisted. Outcomes included accuracy, error rate, consistency, time, forecasting accuracy, risk-identification accuracy, resource-allocation effectiveness, benchmark agreement, decision confidence, recommendation acceptance, verification frequency, modification, reliance intensity, overrides, and appropriate reliance on correct vs erroneous AI advice. | Project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel from project-based organizations | p. 23 ✓ “They were subsequently presented with standardized project decision scenarios involving areas such as cost, schedule, resource allocation, procurement, risk, and performance control. Participants completed assigned decision tasks under human-only, AI-only, conventional AI-assisted, or explainable AI-assisted conditions according to the experimental structure.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T2 | yes | no_ai_concurrent | Human-only | Human-only decisions, no AI assistance | Project-based decision makers assigned to the human-only condition |  |  | p. 23 ✓ “Participants completed assigned decision tasks under human-only, AI-only, conventional AI-assisted, or explainable AI-assisted conditions according to the experimental structure.” |
| T1 | T2 |  |  | AI-only | AI-only recommendations | Project-based decision makers assigned to the AI-only condition |  |  | p. 23 ✓ “Participants completed assigned decision tasks under human-only, AI-only, conventional AI-assisted, or explainable AI-assisted conditions according to the experimental structure.” |
| T2 | T2 |  |  | AI-assisted (Conventional) | Conventional AI-assisted condition, providing predictions or recommendations without detailed explanatory information | Project-based decision makers assigned to the conventional AI-assisted condition |  |  | p. 23 ✓ “Conventional AI conditions provided predictions or recommendations without detailed explanatory information” |
| T3 | T2 |  |  | Explainable AI-assisted | Explainable AI-assisted condition, providing decision-relevant explanations such as influential variables, confidence information, visual summaries, or understandable reasoning | Project-based decision makers assigned to the explainable AI-assisted condition |  |  | p. 23 ✗ “whereas explainable AI conditions additionally presented decision-relevant explanations such as influential variables, confidence information, visual summaries, or understandable reasoning.” |
| C2 | T1 | yes | none | Full sample (baseline measurement) | Full baseline sample, reporting constructs | Full baseline sample | 527 | p. 24 ✓ “The final analytical sample therefore contained 527 participants” | p. 24 ✓ “The final analytical sample therefore contained 527 participants, corresponding to a retention rate of 96.2% of completed responses.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_acc | Decision accuracy | % | up | performance | pass_rate | productivity_quality | worker | Objective decision accuracy compared against validated reference outcomes | p. 24 ✓ “Objective decisions were compared with validated reference outcomes to determine accuracy and error patterns.” |
| O_acc_mean | Mean decision accuracy | % | up | performance | pass_rate | productivity_quality | worker | Mean decision accuracy | p. 30 ✓ “Mean decision accuracy, % (SD)” |
| O_acc_median | Median decision accuracy | % | up | performance | pass_rate | productivity_quality | worker | Median decision accuracy | p. 30 ✓ “Median decision accuracy, %” |
| O_err | Decision error rate | % | down | performance | error_count | productivity_quality | worker | Rate of errors in objective decisions | p. 30 ✓ “Decision error rate, %” |
| O_consist | Decision consistency | % | up | performance | dispersion | performance_dispersion (from the kind; the model said productivity_quality) | worker | Percentage of consistency across decisions | p. 30 ✓ “Decision consistency, %” |
| O_time | Decision time | min | down | performance | duration | productivity_time | worker | Recorded response times | p. 24 ✓ “Participant decisions, response times, recommendation acceptance, verification actions, modifications, and overrides were recorded.” |
| O_forecast | Forecasting accuracy | % | up | performance | pass_rate | productivity_quality | worker | Accuracy of forecasting decisions | p. 30 ✓ “Forecasting accuracy, %” |
| O_risk_acc | Risk-identification accuracy | % | up | performance | pass_rate | productivity_quality | worker | Accuracy in identifying risks | p. 30 ✓ “Risk-identification accuracy, %” |
| O_resource | Resource-allocation effectiveness | % | up | performance | rating | productivity_quality | worker | Effectiveness score of resource allocation | p. 30 ✓ “Resource-allocation effectiveness, %” |
| O_bench_agree | Benchmark agreement | % | up | performance | pass_rate | productivity_quality | worker | Agreement with validated decision benchmarks | p. 30 ✓ “Benchmark agreement, %” |
| O_conf | Decision confidence | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported confidence in decisions | p. 30 ✓ “Decision confidence, mean (1–5)” |
| O_accept | Recommendation acceptance | % | neutral | behaviour |  | adoption_usage | worker | Percentage of AI recommendations accepted | p. 31 ✓ “Recommendation acceptance, %” |
| O_verify | Verification frequency | % | neutral | behaviour |  | adoption_usage | worker | Percentage of recommendations verified | p. 31 ✓ “Verification frequency, %” |
| O_modif | Recommendation modification | % | neutral | behaviour |  | adoption_usage | worker | Percentage of recommendations modified | p. 31 ✓ “Recommendation modification, %” |
| O_rely_int | Reliance intensity | 1-5 scale | neutral | behaviour |  | adoption_usage | worker | Self-reported or observed reliance intensity | p. 31 ✓ “Reliance intensity (1–5)” |
| O_over_rate | Overall override rate | % | neutral | behaviour |  | adoption_usage | worker | Rate of overriding the AI | p. 31 ✓ “Overall override rate, %” |
| O_acc_correct | Acceptance of correct AI advice | % | up | behaviour |  | adoption_usage | worker | Acceptance rate specifically for correct advice | p. 31 ✓ “Acceptance of correct AI advice, %” |
| O_under_rely | Under-reliance on correct advice | % | down | behaviour |  | adoption_usage | worker | Unnecessary rejection rate for correct advice | p. 31 ✓ “Under-reliance on correct advice, %” |
| O_acc_err | Acceptance of erroneous AI advice | % | down | behaviour |  | adoption_usage | worker | Acceptance rate specifically for erroneous advice (automation bias) | p. 31 ✓ “Acceptance of erroneous AI advice, %” |
| O_corr_over | Corrective override of erroneous advice | % | up | behaviour |  | adoption_usage | worker | Rate of appropriately overriding erroneous advice | p. 31 ✓ “Corrective override of erroneous advice, %” |
| O_acc_after_err | Accuracy after erroneous AI advice | % | up | performance | pass_rate | productivity_quality | worker | Decision accuracy when the initial AI advice was erroneous | p. 31 ✓ “Accuracy after erroneous AI advice, %” |
| O_trust | Trust | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale of human trust in AI | p. 32 ✓ “Trust (1–5)” |
| O_adopt_scale | Adoption | 1-5 scale | up | subjective |  | adoption_usage | worker | Multi-item rating scale of AI adoption/acceptance | p. 32 ✓ “Adoption (1–5)” |
| O_reliance_scale | Reliance | 1-5 scale | neutral | behaviour |  | adoption_usage | worker | Multi-item rating scale of managerial reliance | p. 32 ✓ “Reliance (1–5)” |
| O_expl | Explainability | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Explainability” |
| O_transp | Transparency | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Transparency” |
| O_perc_rel | Perceived reliability | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Perceived reliability” |
| O_perc_use | Perceived usefulness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Perceived usefulness” |
| O_perc_risk | Perceived risk | 1-5 scale | down | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Perceived risk” |
| O_beh_int | Behavioral intention | 1-5 scale | up | subjective |  | adoption_usage | worker | Multi-item rating scale | p. 26 ✓ “Behavioral intention” |
| O_act_use | Actual AI usage intensity | 1-5 scale | up | behaviour |  | adoption_usage | worker | Multi-item rating scale/intensity | p. 26 ✓ “Actual AI usage intensity” |
| O_ver_beh | Verification behavior | 1-5 scale | neutral | behaviour |  | adoption_usage | worker | Multi-item rating scale | p. 26 ✓ “Verification behavior” |
| O_over_beh | Override behavior | 1-5 scale | neutral | behaviour |  | adoption_usage | worker | Multi-item rating scale | p. 26 ✓ “Override behavior” |
| O_gov_mat | Governance maturity | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Governance maturity” |
| O_org_dig | Organizational digital readiness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Organizational digital readiness” |
| O_man_dec_qual | Managerial decision quality | 1-5 scale | up | subjective |  | secondary_outcome | worker | Multi-item rating scale | p. 26 ✓ “Managerial decision quality” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_acc_expl_vs_hum | T2 | T3 vs C | O_acc | full sample |  | ai_vs_no_ai |  | Table 6, Table 9 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision accuracy. | p. 31 ✓ “Explainable AI vs. human-only” |
| E_acc_expl_vs_ai | T2 | T3 vs T1 | O_acc | full sample |  | ai_vs_ai |  | Table 6, Table 9 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Decision accuracy. | p. 31 ✓ “Explainable AI vs. AI-only” |
| E_acc_expl_vs_conv | T2 | T3 vs T2 | O_acc | full sample |  | ai_variant |  | Table 6, Table 9 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Decision accuracy. | p. 31 ✓ “Explainable AI vs. AI-assisted” |
| E_acc_conv_vs_hum | T2 | T2 vs C | O_acc_mean | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Mean decision accuracy. | p. 30 ✓ “Mean decision accuracy, % (SD)” |
| E_acc_aionly_vs_hum | T2 | T1 vs C | O_acc_mean | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Mean decision accuracy. | p. 30 ✓ “Mean decision accuracy, % (SD)” |
| E_acc_med_expl_vs_hum | T2 | T3 vs C | O_acc_median | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Median decision accuracy. | p. 30 ✓ “Median decision accuracy, %” |
| E_acc_med_conv_vs_hum | T2 | T2 vs C | O_acc_median | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Median decision accuracy. | p. 30 ✓ “Median decision accuracy, %” |
| E_acc_med_aionly_vs_hum | T2 | T1 vs C | O_acc_median | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Median decision accuracy. | p. 30 ✓ “Median decision accuracy, %” |
| E_err_expl_vs_hum | T2 | T3 vs C | O_err | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision error rate. | p. 30 ✓ “Decision error rate, %” |
| E_err_conv_vs_hum | T2 | T2 vs C | O_err | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision error rate. | p. 30 ✓ “Decision error rate, %” |
| E_err_aionly_vs_hum | T2 | T1 vs C | O_err | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Decision error rate. | p. 30 ✓ “Decision error rate, %” |
| E_consist_expl_vs_hum | T2 | T3 vs C | O_consist | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision consistency. | p. 30 ✓ “Decision consistency, %” |
| E_consist_conv_vs_hum | T2 | T2 vs C | O_consist | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision consistency. | p. 30 ✓ “Decision consistency, %” |
| E_consist_aionly_vs_hum | T2 | T1 vs C | O_consist | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Decision consistency. | p. 30 ✓ “Decision consistency, %” |
| E_time_expl_vs_hum | T2 | T3 vs C | O_time | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision time. | p. 30 ✓ “Mean decision time, min (SD)” |
| E_time_conv_vs_hum | T2 | T2 vs C | O_time | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision time. | p. 30 ✓ “Mean decision time, min (SD)” |
| E_time_aionly_vs_hum | T2 | T1 vs C | O_time | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Decision time. | p. 30 ✓ “Mean decision time, min (SD)” |
| E_forc_expl_vs_hum | T2 | T3 vs C | O_forecast | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Forecasting accuracy. | p. 30 ✓ “Forecasting accuracy, %” |
| E_forc_conv_vs_hum | T2 | T2 vs C | O_forecast | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Forecasting accuracy. | p. 30 ✓ “Forecasting accuracy, %” |
| E_forc_aionly_vs_hum | T2 | T1 vs C | O_forecast | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Forecasting accuracy. | p. 30 ✓ “Forecasting accuracy, %” |
| E_riskacc_expl_vs_hum | T2 | T3 vs C | O_risk_acc | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Risk-identification accuracy. | p. 30 ✓ “Risk-identification accuracy, %” |
| E_riskacc_conv_vs_hum | T2 | T2 vs C | O_risk_acc | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Risk-identification accuracy. | p. 30 ✓ “Risk-identification accuracy, %” |
| E_riskacc_aionly_vs_hum | T2 | T1 vs C | O_risk_acc | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Risk-identification accuracy. | p. 30 ✓ “Risk-identification accuracy, %” |
| E_res_expl_vs_hum | T2 | T3 vs C | O_resource | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Resource-allocation effectiveness. | p. 30 ✓ “Resource-allocation effectiveness, %” |
| E_res_conv_vs_hum | T2 | T2 vs C | O_resource | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Resource-allocation effectiveness. | p. 30 ✓ “Resource-allocation effectiveness, %” |
| E_res_aionly_vs_hum | T2 | T1 vs C | O_resource | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Resource-allocation effectiveness. | p. 30 ✓ “Resource-allocation effectiveness, %” |
| E_bench_expl_vs_hum | T2 | T3 vs C | O_bench_agree | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Benchmark agreement. | p. 30 ✓ “Benchmark agreement, %” |
| E_bench_conv_vs_hum | T2 | T2 vs C | O_bench_agree | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Benchmark agreement. | p. 30 ✓ “Benchmark agreement, %” |
| E_bench_aionly_vs_hum | T2 | T1 vs C | O_bench_agree | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Benchmark agreement. | p. 30 ✓ “Benchmark agreement, %” |
| E_conf_expl_vs_hum | T2 | T3 vs C | O_conf | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision confidence. | p. 30 ✓ “Decision confidence, mean (1–5)” |
| E_conf_conv_vs_hum | T2 | T2 vs C | O_conf | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision confidence. | p. 30 ✓ “Decision confidence, mean (1–5)” |
| E_conf_aionly_vs_hum | T2 | T1 vs C | O_conf | full sample |  | ai_vs_no_ai |  | Table 5 | In Standardized project decision scenarios, AI-only versus Human-only on Decision confidence. | p. 30 ✓ “Decision confidence, mean (1–5)” |
| E_accpt_expl_vs_ai | T2 | T3 vs T1 | O_accept | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Recommendation acceptance. | p. 31 ✓ “Recommendation acceptance, %” |
| E_accpt_expl_vs_conv | T2 | T3 vs T2 | O_accept | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Recommendation acceptance. | p. 31 ✓ “Recommendation acceptance, %” |
| E_accpt_conv_vs_ai | T2 | T2 vs T1 | O_accept | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Recommendation acceptance. | p. 31 ✓ “Recommendation acceptance, %” |
| E_verif_expl_vs_ai | T2 | T3 vs T1 | O_verify | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Verification frequency. | p. 31 ✓ “Verification frequency, %” |
| E_verif_expl_vs_conv | T2 | T3 vs T2 | O_verify | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Verification frequency. | p. 31 ✓ “Verification frequency, %” |
| E_verif_conv_vs_ai | T2 | T2 vs T1 | O_verify | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Verification frequency. | p. 31 ✓ “Verification frequency, %” |
| E_modif_expl_vs_ai | T2 | T3 vs T1 | O_modif | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Recommendation modification. | p. 31 ✓ “Recommendation modification, %” |
| E_modif_expl_vs_conv | T2 | T3 vs T2 | O_modif | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Recommendation modification. | p. 31 ✓ “Recommendation modification, %” |
| E_modif_conv_vs_ai | T2 | T2 vs T1 | O_modif | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Recommendation modification. | p. 31 ✓ “Recommendation modification, %” |
| E_relyint_expl_vs_ai | T2 | T3 vs T1 | O_rely_int | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Reliance intensity. | p. 31 ✓ “Reliance intensity (1–5)” |
| E_relyint_expl_vs_conv | T2 | T3 vs T2 | O_rely_int | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Reliance intensity. | p. 31 ✓ “Reliance intensity (1–5)” |
| E_relyint_conv_vs_ai | T2 | T2 vs T1 | O_rely_int | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Reliance intensity. | p. 31 ✓ “Reliance intensity (1–5)” |
| E_overr_expl_vs_ai | T2 | T3 vs T1 | O_over_rate | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Overall override rate. | p. 31 ✓ “Overall override rate, %” |
| E_overr_expl_vs_conv | T2 | T3 vs T2 | O_over_rate | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Overall override rate. | p. 31 ✓ “Overall override rate, %” |
| E_overr_conv_vs_ai | T2 | T2 vs T1 | O_over_rate | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Overall override rate. | p. 31 ✓ “Overall override rate, %” |
| E_acc_corr_expl_vs_ai | T2 | T3 vs T1 | O_acc_correct | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Acceptance of correct AI advice. | p. 31 ✓ “Acceptance of correct AI advice, %” |
| E_acc_corr_expl_vs_conv | T2 | T3 vs T2 | O_acc_correct | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Acceptance of correct AI advice. | p. 31 ✓ “Acceptance of correct AI advice, %” |
| E_acc_corr_conv_vs_ai | T2 | T2 vs T1 | O_acc_correct | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Acceptance of correct AI advice. | p. 31 ✓ “Acceptance of correct AI advice, %” |
| E_underrely_expl_vs_ai | T2 | T3 vs T1 | O_under_rely | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Under-reliance on correct advice. | p. 31 ✓ “Under-reliance on correct advice, %” |
| E_underrely_expl_vs_conv | T2 | T3 vs T2 | O_under_rely | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Under-reliance on correct advice. | p. 31 ✓ “Under-reliance on correct advice, %” |
| E_underrely_conv_vs_ai | T2 | T2 vs T1 | O_under_rely | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Under-reliance on correct advice. | p. 31 ✓ “Under-reliance on correct advice, %” |
| E_acc_err_expl_vs_ai | T2 | T3 vs T1 | O_acc_err | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Acceptance of erroneous AI advice. | p. 31 ✓ “Acceptance of erroneous AI advice, %” |
| E_acc_err_expl_vs_conv | T2 | T3 vs T2 | O_acc_err | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Acceptance of erroneous AI advice. | p. 31 ✓ “Acceptance of erroneous AI advice, %” |
| E_acc_err_conv_vs_ai | T2 | T2 vs T1 | O_acc_err | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Acceptance of erroneous AI advice. | p. 31 ✓ “Acceptance of erroneous AI advice, %” |
| E_corr_ov_expl_vs_ai | T2 | T3 vs T1 | O_corr_over | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Corrective override of erroneous advice. | p. 31 ✓ “Corrective override of erroneous advice, %” |
| E_corr_ov_expl_vs_conv | T2 | T3 vs T2 | O_corr_over | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Corrective override of erroneous advice. | p. 31 ✓ “Corrective override of erroneous advice, %” |
| E_corr_ov_conv_vs_ai | T2 | T2 vs T1 | O_corr_over | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Corrective override of erroneous advice. | p. 31 ✓ “Corrective override of erroneous advice, %” |
| E_acc_aft_err_expl_vs_ai | T2 | T3 vs T1 | O_acc_after_err | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Accuracy after erroneous AI advice. | p. 31 ✓ “Accuracy after erroneous AI advice, %” |
| E_acc_aft_err_expl_vs_conv | T2 | T3 vs T2 | O_acc_after_err | full sample |  | ai_variant |  | Table 6 | In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Accuracy after erroneous AI advice. | p. 31 ✓ “Accuracy after erroneous AI advice, %” |
| E_acc_aft_err_conv_vs_ai | T2 | T2 vs T1 | O_acc_after_err | full sample |  | ai_vs_ai |  | Table 6 | In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Accuracy after erroneous AI advice. | p. 31 ✓ “Accuracy after erroneous AI advice, %” |

## b. The exhibits as printed

### Table 1 (p. 25) — Table 1. Final Participant, Organizational, and Project Characteristics

Cells found on the page: 26/26 (table_cells).

| Characteristic | Numerical result |
|---|---|
| Individuals screened | 684 |
| Eligible participants | 612 |
| Completed responses | 548 |
| Final analytical sample | 527 |
| Completion rate | 89.5% |
| Final retention rate | 96.2% |
| Participating organizations | 46 |
| Large organizations | 41.6% |
| Medium organizations | 36.4% |
| Small organizations | 22.0% |
| Private ownership | 61.7% |
| Public ownership | 24.1% |
| Mixed/other ownership | 14.2% |
| Project/program managers | 31.7% |
| Engineers/technical specialists | 24.5% |
| Project-control/risk professionals | 18.8% |
| Senior/functional managers | 14.6% |
| Analysts/decision-support personnel | 10.4% |
| Professional experience, mean (SD) | 11.8 (6.7) years |
| Managerial experience, mean (SD) | 7.4 (5.2) years |
| Previous AI-assisted project use | 72.9% |
| AI/analytics training exposure | 64.7% |
| Weekly or greater AI use | 43.6% |
| High-complexity projects | 38.7% |
| High decision-risk projects | 34.9% |
| Median project duration (IQR) | 24 (15–38) months |

### Table 2 (p. 26) — Table 2. Baseline Human–AI Decision Constructs and Performance Indicators

Cells found on the page: 57/57 (table_cells).

| Measure | Mean (SD) / Value | 95% CI | Cronbach’s α |
|---|---|---|---|
| Explainability | 3.66 (0.72) | 3.60–3.72 | .90 |
| Transparency | 3.68 (0.73) | 3.62–3.74 | .88 |
| Perceived reliability | 3.74 (0.70) | 3.68–3.80 | .91 |
| Human trust | 3.71 (0.69) | 3.65–3.77 | .93 |
| Perceived usefulness | 3.92 (0.68) | 3.86–3.98 | .89 |
| Perceived risk | 2.84 (0.77) | 2.77–2.91 | .82 |
| Behavioral intention | 3.83 (0.71) | 3.77–3.89 | .88 |
| Actual AI usage intensity | 3.42 (0.86) | 3.35–3.49 | .85 |
| Recommendation acceptance | 3.58 (0.76) | 3.52–3.64 | .86 |
| Managerial reliance | 3.47 (0.79) | 3.40–3.54 | .87 |
| Verification behavior | 3.81 (0.74) | 3.75–3.87 | .84 |
| Override behavior | 2.63 (0.82) | 2.56–2.70 | .83 |
| Governance maturity | 3.69 (0.70) | 3.63–3.75 | .89 |
| Organizational digital readiness | 3.78 (0.66) | 3.72–3.84 | .91 |
| Managerial decision quality | 3.76 (0.67) | 3.70–3.82 | .92 |
| Objective decision accuracy | 78.6% | 75.1–82.1% | — |
| Decision consistency | 81.4% | 78.2–84.6% | — |
| Risk-identification accuracy | 79.1% | 75.7–82.5% | — |
| Resource-allocation effectiveness | 77.8% | 74.2–81.4% | — |
| Validated benchmark agreement | 80.2% | 76.9–83.5% | — |
| Overall decision error rate | 21.4% | 17.9–24.9% | — |

### Table 3 (p. 28) — Table 3. Correlations Among Explainability, Trust, Adoption, Reliance, and Decision Outcomes

Cells found on the page: 60/60 (table_cells).

| Relationship | Pearson r | Spearman ρ | 95% CI for r | p |
|---|---|---|---|---|
| Explainability–Trust | .64 | .62 | [.59, .69] | < .001 |
| Transparency–Trust | .61 | .59 | [.55, .66] | < .001 |
| Reliability–Trust | .68 | .66 | [.63, .72] | < .001 |
| Usefulness–Behavioral intention | .66 | .64 | [.61, .71] | < .001 |
| Trust–Behavioral intention | .62 | .60 | [.56, .67] | < .001 |
| Trust–Actual AI usage | .47 | .45 | [.40, .53] | < .001 |
| Trust–Recommendation acceptance | .58 | .56 | [.52, .63] | < .001 |
| Trust–Managerial reliance | .56 | .54 | [.50, .62] | < .001 |
| Explainability–Recommendation acceptance | .49 | .47 | [.42, .55] | < .001 |
| Explainability–Objective decision performance | .38 | .36 | [.30, .45] | < .001 |
| Adoption–Managerial reliance | .52 | .50 | [.45, .58] | < .001 |
| Reliance–Objective decision performance | .43 | .41 | [.36, .50] | < .001 |
| Perceived risk–Trust | −.41 | −.39 | [−.48, −.34] | < .001 |
| Perceived risk–Adoption | −.35 | −.33 | [−.42, −.27] | < .001 |
| Perceived risk–Reliance | −.32 | −.30 | [−.40, −.24] | < .001 |

### Table 4 (p. 29) — Table 4. Multivariable, Mediation, and Objective Decision-Quality Results

Cells found on the page: 58/58 (table_cells).

| Outcome / pathway | Main predictor | Standardized effect | 95% CI | p | Model R² |
|---|---|---|---|---|---|
| Human trust | Explainability | β = .36 | [.29, .43] | < .001 | .578 |
| Human trust | Perceived reliability | β = .31 | [.24, .38] | < .001 | .578 |
| Human trust | Perceived risk | β = −.18 | [−.25, −.11] | < .001 | .578 |
| Behavioral intention | Trust | β = .34 | [.27, .41] | < .001 | .546 |
| Behavioral intention | Perceived usefulness | β = .38 | [.31, .45] | < .001 | .546 |
| Actual AI usage | Trust | β = .23 | [.15, .31] | < .001 | .389 |
| Managerial reliance | AI adoption | β = .41 | [.34, .48] | < .001 | .487 |
| Managerial reliance | Trust | β = .29 | [.22, .36] | < .001 | .487 |
| Decision quality | Calibrated reliance | β = .32 | [.24, .40] | < .001 | .462 |
| Decision quality | Explainability | β = .18 | [.10, .26] | < .001 | .462 |
| Explainability → Trust → Adoption | Indirect effect | .22 | [.17, .28] | < .001 | — |
| Trust → Reliance → Decision quality | Indirect effect | .17 | [.12, .23] | < .001 | — |
| High calibrated reliance | Decision accuracy | 84.1% | [81.0, 87.2] | < .001 | — |
| Moderate reliance | Decision accuracy | 77.6% | [74.3, 80.9] | < .001 | — |
| Low reliance | Decision accuracy | 71.8% | [68.1, 75.5] | < .001 | — |
| High calibrated reliance | Benchmark agreement | 85.3% | [82.3, 88.3] | < .001 | — |

### Table 5 (p. 30) — Table 5. Decision Performance Across the Four Experimental Conditions

Cells found on the page: 41/41 (table_cells).

| Performance indicator | Human-only | AI-only | AI-assisted | Explainable AI-assisted |
|---|---|---|---|---|
| Mean decision accuracy, % (SD) | 73.8 (9.4) | 79.3 (8.6) | 82.1 (8.0) | 86.4 (7.2) |
| Median decision accuracy, % | 74.0 | 80.0 | 83.0 | 87.0 |
| Decision error rate, % | 26.2 | 20.7 | 17.9 | 13.6 |
| Decision consistency, % | 76.4 | 86.3 | 84.7 | 89.1 |
| Mean decision time, min (SD) | 14.7 (3.6) | 8.9 (2.5) | 11.3 (2.8) | 10.6 (2.7) |
| Forecasting accuracy, % | 72.6 | 78.8 | 83.4 | 87.2 |
| Risk-identification accuracy, % | 74.1 | 80.5 | 84.6 | 88.3 |
| Resource-allocation effectiveness, % | 71.8 | 77.2 | 81.9 | 85.7 |
| Benchmark agreement, % | 73.1 | 79.8 | 83.7 | 88.0 |
| Decision confidence, mean (1–5) | 3.42 | 3.71 | 3.89 | 4.16 |

### Table 6 (p. 31) — Table 6. Inferential Comparisons, Reliance Calibration, and Automation-Bias Outcomes

Cells found on the page: 36/36 (table_cells).

| Statistical/behavioral indicator | Human-only | AI-only | AI-assisted | Explainable AI-assisted |
|---|---|---|---|---|
| Recommendation acceptance, % | — | 68.7 | 76.9 | 81.8 |
| Verification frequency, % | — | 47.6 | 61.5 | 72.4 |
| Recommendation modification, % | — | 17.3 | 23.8 | 27.1 |
| Reliance intensity (1–5) | — | 3.44 | 3.72 | 3.96 |
| Overall override rate, % | — | 22.8 | 19.4 | 17.6 |
| Acceptance of correct AI advice, % | — | 76.8 | 84.2 | 90.6 |
| Under-reliance on correct advice, % | — | 23.2 | 15.8 | 9.4 |
| Acceptance of erroneous AI advice, % | — | 28.7 | 21.5 | 13.2 |
| Corrective override of erroneous advice, % | — | 54.8 | 63.7 | 71.6 |
| Accuracy after erroneous AI advice, % | — | 69.4 | 76.8 | 84.7 |
| Accuracy ANOVA | \multicolumn{4}{c}{F(3,523) = 54.72, p < .001, partial η² = .239} |  |  |  |
| Adjusted accuracy ANCOVA | \multicolumn{4}{c}{F(3,518) = 47.86, p < .001, partial η² = .217} |  |  |  |
| Explainable AI vs. human-only | \multicolumn{4}{c}{Mean difference = 12.6%, 95% CI [10.1, 15.1], d = 1.50} |  |  |  |
| Explainable AI vs. AI-only | \multicolumn{4}{c}{Mean difference = 7.1%, 95% CI [4.8, 9.4], d = 0.90} |  |  |  |
| Explainable AI vs. AI-assisted | \multicolumn{4}{c}{Mean difference = 4.3%, 95% CI [2.2, 6.4], d = 0.56} |  |  |  |

### Table 7 (p. 32) — Table 7. Managerial and Individual Subgroup Differences in Human–AI Decision Outcomes

Cells found on the page: 60/60 (table_cells).

| Subgroup | Trust (1–5) | Adoption (1–5) | Reliance (1–5) | Verification (%) | Decision accuracy (%) | Statistical comparison |
|---|---|---|---|---|---|---|
| Low AI familiarity | 3.39 | 3.31 | 3.18 | 54.2 | 73.6 | F = 31.84, p < .001, η²p = .108 |
| Moderate AI familiarity | 3.72 | 3.69 | 3.51 | 63.8 | 79.5 | — |
| High AI familiarity | 4.02 | 4.08 | 3.91 | 70.7 | 85.2 | — |
| Low digital literacy | 3.41 | 3.34 | 3.21 | 52.8 | 73.9 | F = 27.16, p < .001, η²p = .094 |
| Moderate digital literacy | 3.70 | 3.71 | 3.49 | 62.9 | 79.1 | — |
| High digital literacy | 4.00 | 4.04 | 3.87 | 71.4 | 84.8 | — |
| AI-trained participants | 3.86 | 3.91 | 3.70 | 68.3 | 82.9 | p < .001, d = 0.79 |
| No formal AI training | 3.44 | 3.46 | 3.25 | 55.7 | 74.8 | — |
| ≤5 years experience | 3.57 | 3.66 | 3.52 | 55.9 | 76.8 | F = 9.72, p < .001, η²p = .036 |
| 6–15 years experience | 3.81 | 3.87 | 3.72 | 64.8 | 82.3 | — |
| >15 years experience | 3.74 | 3.69 | 3.46 | 72.1 | 81.0 | — |

### Table 8 (p. 34) — Table 8. Organizational, Project, and Cross-Country Subgroup Differences

Cells found on the page: 60/60 (table_cells).

| Subgroup | Trust | Adoption | Reliance | Verification (%) | Decision accuracy (%) | Effect/statistical result |
|---|---|---|---|---|---|---|
| Low digital maturity | 3.38 | 3.29 | 3.19 | 53.4 | 72.8 | F = 38.62, p < .001, η²p = .128 |
| Moderate digital maturity | 3.70 | 3.72 | 3.49 | 62.7 | 79.4 | — |
| High digital maturity | 4.03 | 4.11 | 3.91 | 71.2 | 85.6 | — |
| Weak governance | 3.34 | 3.31 | 3.25 | 51.8 | 73.1 | F = 34.27, p < .001, η²p = .116 |
| Moderate governance | 3.72 | 3.70 | 3.51 | 63.9 | 79.7 | — |
| Strong governance | 4.06 | 4.04 | 3.86 | 73.5 | 85.9 | — |
| Low project complexity | 3.78 | 3.82 | 3.76 | 54.9 | 80.7 | p = .002, η²p = .031 |
| High project complexity | 3.66 | 3.67 | 3.48 | 72.8 | 78.9 | — |
| Low decision risk | 3.84 | 3.88 | 3.76 | 53.8 | 82.0 | p < .001, d = 0.57 |
| High decision risk | 3.59 | 3.57 | 3.41 | 74.1 | 77.3 | — |
| High technological readiness | 3.93 | 4.02 | 3.82 | 70.8 | 84.2 | Adjusted F = 18.94, p < .001, η²p = .068 |
| Moderate technological readiness | 3.71 | 3.74 | 3.51 | 64.6 | 79.5 | — |
| Developing technological readiness | 3.46 | 3.39 | 3.27 | 56.1 | 74.6 | — |

### Table 9 (p. 35) — Table 9. Integrated Multivariable Predictors and Effect-Size Evidence

Cells found on the page: 52/52 (table_cells).

| Predictor / comparison | Standardized β / difference | 95% CI | p | Effect size |
|---|---|---|---|---|
| Explainability → decision quality | .17 | [.09, .25] | < .001 | — |
| Trust → decision quality | .15 | [.07, .23] | < .001 | — |
| Perceived usefulness → decision quality | .09 | [.02, .16] | .012 | — |
| Perceived risk → decision quality | −.13 | [−.20, −.06] | < .001 | — |
| Adoption → decision quality | .11 | [.04, .18] | .003 | — |
| Calibrated reliance → decision quality | .29 | [.21, .37] | < .001 | — |
| AI familiarity → decision quality | .10 | [.03, .17] | .006 | — |
| Professional experience → decision quality | .07 | [.01, .13] | .029 | — |
| Project complexity → decision quality | −.09 | [−.16, −.02] | .011 | — |
| Decision risk → decision quality | −.11 | [−.18, −.04] | .002 | — |
| Governance maturity → decision quality | .14 | [.07, .21] | < .001 | — |
| Digital readiness → decision quality | .12 | [.05, .19] | .001 | — |
| Explainable AI vs. human-only | +12.6 percentage points | [10.1, 15.1] | < .001 | d = 1.50 |
| Explainable AI vs. AI-only | +7.1 percentage points | [4.8, 9.4] | < .001 | d = 0.90 |
| Explainable AI vs. conventional AI -assisted | +4.3 percentage points | [2.2, 6.4] | < .001 | d = 0.56 |
| Overall experimental-condition effect | — | — | < .001 | η²p = .239 |
| Adjusted experimental-condition effect | — | — | < .001 | η²p = .217 |

### Table 10 (p. 37) — Table 10. Mediation, Moderation, Logistic Prediction, and Robustness Results

Cells found on the page: 46/46 (table_cells).

| Validation component | Statistical result | 95% CI / performance | p |
|---|---|---|---|
| Explainability → Trust → Adoption | Indirect effect = .21 | [.16, .27] | < .001 |
| Trust → Reliance → Decision quality | Indirect effect = .16 | [.11, .22] | < .001 |
| Explainability → Trust → Reliance → Decision quality | Indirect effect = .09 | [.06, .13] | < .001 |
| Accuracy × Reliance → Decision quality | β = .23 | [.15, .31] | < .001 |
| Complexity × Explainability → Trust | β = .14 | [.05, .23] | .003 |
| Risk × Explainability → Verification | β = .17 | [.09, .25] | < .001 |
| Governance × Trust → Adoption | β = .12 | [.03, .21] | .008 |
| Digital readiness × Adoption → Actual usage | β = .15 | [.06, .24] | .002 |
| Explainability → recommendation acceptance | OR = 1.84 | [1.46, 2.32] | < .001 |
| Trust → recommendation acceptance | OR = 1.72 | [1.38, 2.15] | < .001 |
| Perceived risk → recommendation acceptance | OR = 0.69 | [0.56, 0.85] | < .001 |
| Explainability → corrective override | OR = 2.11 | [1.61, 2.77] | < .001 |
| Accurate-decision classification | 81.7% accuracy | ROC-AUC = .86 | < .001 |
| Classification sensitivity | 83.4% | — | — |
| Classification specificity | 78.9% | — | — |
| Multicollinearity assessment | VIF = 1.21–2.84 | Acceptable | — |
| Missing analytical values | 2.6% | Conclusions unchanged | — |
| Alternative model specifications | Adjusted R² = .471–.493 | Stable | < .001 |
| Influential-case sensitivity | Coefficient change < .03 | Conclusions unchanged | — |

### Figure 1 (p. 3) — Figure 1: AI-Assisted Project Decision Framework

AI-Assisted Project Decision Framework without printed numbers.

### Figure 2 (p. 5) — Figure 2: Explainable AI and Human Trust Infographic

Explainable AI and Human Trust Infographic without printed numbers.

### Figure 3 (p. 8) — Figure 3: AI- Assisted Managerial Framework

AI-Assisted Managerial Framework diagram without printed numbers.

### Figure 4 (p. 10) — Figure 4: Calibrated Trust in AI Framework

Calibrated Trust in AI Framework diagram without printed numbers.

### Figure 5 (p. 12) — Figure 5: AI adoption framework flowchart

AI adoption framework flowchart without printed numbers.

### Figure 6 (p. 14) — Figure 6: Human- AI Decision Performs

Diagram showing Human-AI Decision Performs without printed numbers.

### Figure 7 (p. 17) — Figure 7: AI-Assisted Decision System Diagram

AI-Assisted Decision System Diagram without printed numbers.

### Figure 8 (p. 19) — Figure 8: Four-Stage Trust Decision Cycle

Four-Stage Trust Decision Cycle diagram without printed numbers.

### Figure 9 (p. 20) — Figure 9: Tiered human–AI decision framework

Tiered human–AI decision framework without printed numbers.

### Figure 10 (p. 22) — Figure 10: Methodology of this study

Methodology diagram of the study without printed numbers.

### Figure 11 (p. 38) — Figure 11: Human–AI Decision-Making Framework

Human–AI Decision-Making Framework without printed numbers.

### Numbers stated in the text

- p. 2 ✓ “More than 30 studies across information systems, project management, engineering, behavioral decision making, operations management, and human –computer in teraction have examined these interconnected dimensions.” — Number of studies examining interconnected dimensions
- p. 24 ✓ “A total of 684 individuals were screened for eligibility, of whom 612 satisfied the inclusion criteria and received the complete study instrument.” — Sample screening and inclusion criteria
- p. 24 ✓ “Completed responses were obtained from 548 participants, representing a completion rate of 89.5% among eligible participants.” — Survey completion rate
- p. 24 ✓ “Following data-quality screening, 21 observations were excluded because of substantial missing information, duplicate submissions, failed response -quality checks, or incomplete experimental tasks.” — Excluded observations during data quality check
- p. 24 ✓ “The final analytical sample therefore contained 527 participants, corresponding to a retention rate of 96.2% of completed responses.” — Final analytical sample size and retention rate
- p. 24 ✓ “Participants were drawn from 46 organizations distributed across engineering, construc tion, information technology, manufacturing, energy, transportation, financial services, and related project -intensive sectors.” — Number of participating organizations
- p. 24 ✓ “Large organizations accounted for 41.6% of participants, medium -sized organizations represented 36.4%, and smaller organizations accounted for 22.0%.” — Organization size distribution
- p. 24 ✓ “Private organizations represented 61.7% of the sample, public organizations represented 24.1%, and mixed or other ownership structures represented 14.2%.” — Organization ownership structure
- p. 24 ✓ “Project managers and program managers constituted 31.7% of respondents, engineers and technical specialists 24.5%, project-control and risk professionals 18.8%, senior or functional managers 14.6%, and analysts or other decision -support personnel 10.4%.” — Participant role distribution
- p. 24 ✓ “Mean professional experience was 11.8 years (SD = 6.7), while median experience was 10.0 years with an interquartile range of 6.0–16.0 years.” — Participant professional experience
- p. 24 ✓ “Mean managerial experience was 7.4 years (SD = 5.2).” — Participant managerial experience
- p. 24 ✓ “Participants reported an average AI-familiarity score of 3.61 (SD = 0.79) and a digital -literacy score of 3.84 (SD = 0.71) on five -point scales, indicating moderate -to-high technological familiarity.” — Participant AI familiarity and digital literacy
- p. 25 ✓ “Approximately 72.9% h ad previously used an AI-assisted system for a project-related decision, 64.7% had received some form of AI or analytics training, and 43.6% interacted with AI -supported decision tools at least weekly.” — Prior AI usage and training
- p. 25 ✓ “The projects represented by participants had a median duration of 24 months, while 38.7% were classified as high-complexity projects and 34.9% involved high -risk managerial decisions.” — Project duration, complexity, and risk characteristics
- p. 25 ✓ “The final sample of 527 participants from 46 organizations retained 96.2% of completed responses, indicating limited loss f ollowing data-quality screening.” — Retained sample details
- p. 25 ✓ “Participants represented multiple managerial and technical roles, with project/program managers forming the largest category at 31.7%.” — Largest participant role category
- p. 25 ✓ “Professional experience averaged 11.8 years, supporting a comparatively experienced samp le.” — Average professional experience
- p. 25 ✓ “AI exposure was substantial but not universal: 72.9% had previously used AI -assisted project systems, while 43.6% reported at least weekly interaction.” — Previous AI usage and frequency
- p. 26 ✓ “Human trust averaged 3.71 (SD = 0.69), indicating moderately favorable confidence in AI competence, predictability, and reliability without evidence of uniformly high trust.” — Baseline human trust score
- p. 26 ✓ “Behavioral intention averaged 3.83 (SD = 0.71), whereas actual AI usage intensity averaged 3.42 (SD = 0.86), demonstrating an initial intent ion–behavior difference.” — Baseline intention and actual usage
- p. 26 ✓ “Recommendation acceptance averaged 3.58 (SD = 0.76), and managerial reliance averaged 3.47 (SD = 0.79).” — Recommendation acceptance and reliance scores
- p. 26 ✓ “Verification behavior remained comparatively high at 3.81 (SD = 0.74), suggesting that regular AI use frequently coexisted with active managerial scrutiny rather than unconditional acceptance.” — Baseline verification behavior score
- p. 26 ✓ “Override behavior averaged 2.63 (SD = 0.82), while perceived risk averaged 2.84 (SD = 0.77).” — Baseline override and perceived risk scores
- p. 26 ✓ “Governance maturity and organizational digital readiness recorded means of 3.69 (SD = 0.70) and 3.78 (SD = 0.66), respectively.” — Baseline governance and digital readiness scores
- p. 26 ✓ “Overall managerial decision accuracy reached 78.6%, while agreement with validated decision benchmarks reached 80.2%.” — Baseline decision accuracy and benchmark agreement
- p. 26 ✓ “Mean decision consistency was 81.4%, and mean risk-identification accuracy was 79.1%.” — Baseline decision consistency and risk identification accuracy
- p. 26 ✓ “Resource-allocation effectiveness averaged 77.8%, while the overall decision error rate was 21.4%.” — Resource allocation effectiveness and error rate
- p. 26 ✓ “Internal -consistency analysis showed strong reliability across the principal multi-item constructs, with Cronbach’s alpha ranging from .82 for perceived risk to .93 for human trust.” — Cronbach's alpha internal consistency ranges
- p. 26 ✓ “Explainability produced an alpha of .90, adoption .88, reliance .87, governance maturity .89, digital readiness .91, and managerial decision quality .92.” — Construct reliability alphas
- p. 27 ✓ “2024, 287-332 313 recorded the highest mean score at 3.92, while trust averaged 3.71 and explainability averaged 3.66” — Baseline mean score summary
- p. 27 ✓ “Verification remained high at 3.81 even though reliance averaged 3.47, supporting the pr esence of active managerial oversight.” — Verification vs reliance summary
- p. 27 ✓ “Objective decision accuracy reached 78.6%, while benchmark agreement reached 80.2%.” — Baseline accuracy summary
- p. 27 ✓ “Cronbach’s alpha values of .82 –.93 demonstrated good-to-excellent internal consistency across the measured constructs.” — Reliability summary
- p. 27 ✓ “The primary analysis identified a coherent pattern of statistically significant relationships among explainability, human trust, AI adoption, managerial reliance, and decision quality withi n the final sample of 527 participants.” — Final sample size in primary analysis
- p. 27 ✓ “Pearson correlation analysis showed that explainability was strongly and positively associated with trust (r = .64, p < .001), while transparency (r = .61, p < .001) and perceived system reliability (r = .68, p < .001) demonstrated similarly strong relationships with trust.” — Explainability, transparency, reliability correlations with trust
- p. 27 ✓ “Perceived usefulness was positively related to behavioral intention ( r = .66, p < .001), whereas trust showed significant associations with behavioral intention ( r = .62, p < .001), actual AI usage ( r = .47, p < .001), recommendation acceptance (r = .58, p < .001), and managerial reliance (r = .56, p < .001).” — Usefulness and trust correlations with outcomes
- p. 27 ✓ “Explainability was also positively related to recommendation acceptance ( r = .49, p < .001) and objective decision performance ( r = .38, p < .001).” — Explainability correlations with acceptance and performance
- p. 27 ✓ “Managerial reliance showed a moderate positive association with objective decision performance (r = .43, p < .001), while perceived risk was negatively associated with trust ( r = −.41, p < .001), adoption ( r = −.35, p < .001), and reliance ( r = −.32, p < .001).” — Reliance and perceived risk correlations
- p. 27 ✓ “Spearman coefficients produced comparable directions and magnitudes, with differences from the corresponding Pearson coefficients remaining below .04, indicating that the principal associations were not dependent on a single correlation procedure.” — Difference between Pearson and Spearman coefficients
- p. 27 ✓ “The standardized coefficient for explainability was β = .36 (p < .001), while perceived reliability produced β = .31 ( p < .001), AI familiarity β = .12 ( p = .004), and perceived risk β = −.18 (p < .001).” — Standardized coefficients for trust predictors
- p. 27 ✓ “The complete trust model explained 57.8% of the observed variance.” — Trust model explained variance
- p. 27 ✓ “A separate behavioral-intention model explained 54.6% of variance, with trust (β = .34, p < .001) and perceived usefulness (β = .38, p < .001) emerging as the strongest independent predictors.” — Behavioral intention predictors and explained variance
- p. 27 ✓ “Actual usage was more moderately explained, with trust, facilitating conditions, prior AI experience, and digital readiness jointly accounting for 38.9% of variance.” — Actual usage model explained variance
- p. 27 ✓ “Adoption significantly predicted managerial reliance (β = .41, p < .001), while trust retained an ind ependent contribution (β = .29, p < .001).” — Predictors for managerial reliance
- p. 27 ✓ “The reliance model explained 48.7% of variance.” — Reliance model explained variance
- p. 27 ✓ “Participants with higher calibrated reliance achieved an average decision accuracy of 84.1%, compared with 77.6% among moderate -reliance participants and 71.8% among low -reliance participants.” — Decision accuracy by reliance group
- p. 27 ✓ “Corresponding decision error rates were 15.9%, 22.4%, and 28.2%.” — Error rates by reliance group
- p. 27 ✓ “Higher-reliance participants also demonstrated greater decision consistency (86.7%), forecasting performance (83.5%), risk -identification accuracy (84.8%), resource -allocation effectiveness (82.6%), and validated benchmark agreement (85.3%).” — Additional decision metrics for high-reliance participants
- p. 27 ✓ “Mean decision time declined from 14.8 minutes in the low-reliance group to 11.2 minutes in the calibrated high-reliance group.” — Mean decision time by reliance level
- p. 28 ✓ “Trust significantly mediated the association between explainability and AI adoption, with a standardized indirect effect of .22 and a bootstrapped 95% confidence interval of [.17, .28].” — Trust mediation between explainability and adoption
- p. 28 ✓ “Managerial reliance similarly mediated the association between trust and objective decision quality, producing an indirect effect of .17 with a 95% confidence interval of [.12, .23].” — Reliance mediation between trust and decision quality
- p. 28 ✓ “Decision accuracy increased from 71.8% under low reliance to 84.1% under calibrated high reliance, accompanied by stronger benchmark agreement and lower error rates.” — Decision accuracy increase summary
- p. 29 ✓ “The explainable AI-assisted condition produced the strongest overal l objective performance, with mean decision accuracy of 86.4% (SD = 7.2), compared with 82.1% (SD = 8.0) for conventional AI -assisted decision making, 79.3% (SD = 8.6) for AI-only recommendations, and 73.8% (SD = 9.4) for human-only decision making.” — Mean decision accuracy across four conditions
- p. 29 ✓ “Median accuracy followed the same ordering at 87.0%, 83.0%, 80.0%, and 74.0%, respectively.” — Median decision accuracy across conditions
- p. 29 ✓ “Corresponding error rates declined from 26.2% in the human-only condition to 20.7% for AI-only, 17.9% for conventional AI -assisted, and 13.6% for explainable AI -assisted decision making.” — Error rates across conditions
- p. 29 ✓ “Decision consistency reached 89.1% in the explainable AI -assisted condition, exceeding 84.7% for conventional AI assistance, 86.3% for AI-only recommendations, and 76.4% for human-only decisions.” — Decision consistency across conditions
- p. 30 ✓ “Mean task-completion time was 14.7 minutes (SD = 3.6) for human-only decisions, 8.9 minutes (SD = 2.5) for AI-only recommendations, 11.3 minutes (SD = 2.8) for conventional AI assistance, and 10.6 minutes (SD = 2.7) for explainable AI assistance.” — Mean decision time across conditions
- p. 30 ✓ “Forecasting accuracy increased from 72.6% under human -only decision making to 78.8% under AI -only recommendations, 83.4% under conventional AI assistance, and 87.2% under explainable AI assistance.” — Forecasting accuracy across conditions
- p. 30 ✓ “Risk-identification accuracy followed the same progression, reaching 88.3% in the explainable condition.” — Risk-identification accuracy for explainable AI
- p. 30 ✓ “Resource -allocation e ffectiveness was highest under explainable AI assistance at 85.7%, compared with 81.9%, 77.2%, and 71.8% across conventional AI -assisted, AI-only, and human -only conditions, respectively.” — Resource allocation effectiveness across conditions
- p. 30 ✓ “Agreement with validated benchmarks reached 88.0% under explainable AI assistance, representing a 14.9 -percentage-point improvement over the human -only condition.” — Benchmark agreement for explainable AI
- p. 30 ✓ “Mean accuracy increased from 73.8% under human -only decisions to 86.4% with explainable AI assistance, while the error rate declined from 26.2% to 13.6%.” — Summary of accuracy and error rate improvement
- p. 30 ✓ “One-way ANOVA identified a significant overall difference in decision accuracy across the four conditions, F(3, 523) = 54.72, p < .001, partial η² = .239, representing a large practical effect.” — ANOVA for decision accuracy differences
- p. 30 ✓ “ANCOVA controlling for professional experience, AI familiarity, digital literacy, project complexity, and decision-risk level retained a significant experimental -condition effect, adjusted F(3, 518) = 47.86, p < .001, partial η² = .217.” — ANCOVA for decision accuracy adjusted effect
- p. 31 ✓ “Conventional AI assistance also significantly exceeded human -only performance (d = 0.94).” — Effect size of conventional AI assistance vs human-only
- p. 31 ✓ “Recommendation acceptance reached 68.7% in the AI-only condition, 76.9% under conventional AI assistance, and 81.8% under explainable AI assistance.” — Recommendation acceptance rates
- p. 31 ✓ “Verification occurred in 47.6%, 61.5%, and 72.4% of AI-supported decisions, respectively, demonstrating that higher acceptance under explainable AI was accompanied by greater rather than weaker scrutiny.” — Verification rates across AI conditions
- p. 31 ✓ “Recommendation modification reached 17.3% for AI -only outputs, 23.8% under conventional AI assistance, and 27.1% under explainable AI assistance.” — Modification rates across AI conditions
- p. 31 ✓ “Mean reliance intensity increased from 3.44 in the AI-only condition to 3.72 with conventional AI and 3.96 with explainable AI.” — Reliance intensity across AI conditions
- p. 31 ✓ “Override rates were 22.8%, 19.4%, and 17.6%, respectively.” — Override rates across AI conditions
- p. 31 ✓ “When AI recommendations were correct, explainable AI -assisted participants accepted 90.6% of recommendations, compared with 84.2% under conventional AI assistanc e and 76.8% under the AI-only condition.” — Acceptance of correct recommendations
- p. 31 ✓ “Unnecessary rejection of correct recommendations, representing under-reliance, consequently declined to 9.4% in the explainable condition.” — Under-reliance in explainable condition
- p. 32 ✓ “Explainable AI exceeded human -only performance by 12.6 percentage points and produced s ubstantial advantages over AI -only and conventional AI -assisted decisions.” — Accuracy advantage of explainable AI
- p. 32 ✓ “Managers with high AI familiarity recorded significantly greater trust (M = 4.02, SD = 0.57) than participants with moderate (M = 3.72, SD = 0.63) or low familiarity (M = 3.39, SD = 0.72), F(2, 524) = 31.84, p < .001, partial η² = .108.” — Trust by AI familiarity
- p. 32 ✓ “A similar pattern occurred for adoption, which increased from 3.31 among low -familiarity participants to 4.08 among highly familiar users.” — Adoption by AI familiarity
- p. 32 ✓ “Digital literacy produced significant differences in explainability perceptions and objective decision quality; participants in the high-digital-literacy category achieved mean decision accuracy of 84.8%, compared with 79.1% for the moderate group and 73.9% for the low group.” — Decision accuracy by digital literacy
- p. 32 ✓ “Participants who had completed AI or analytics training demonstrated higher trust (3.86 versus 3.44), adoption (3.91 versus 3.46), and decision accuracy (82.9% versus 74.8%) than untrained participants.” — Outcomes by AI training
- p. 33 ✓ “Highly AI-familiar participants achieved trust of 4.02 and decision accuracy of 85.2%, substantially exceeding the low-familiarity group.” — Outcomes for highly AI-familiar participants
- p. 33 ✓ “AI-trained participants exceeded untrained participants by 8.1 percentage points in decision accuracy, accompanied by a substantial standardized effect.” — Accuracy advantage for AI-trained participants
- p. 33 ✓ “Participants from organizations with high digital maturity reported mean trust of 4.03, adoption of 4.11, and decision accuracy of 85.6%, compared with trust o f 3.38, adoption of 3.29, and accuracy of 72.8% among organizations with low digital maturity.” — Outcomes by organizational digital maturity
- p. 33 ✓ “The difference in objective accuracy was statistically significant, F(2, 524) = 38.62, p < .001, partial η² = .128.” — ANOVA for accuracy by digital maturity
- p. 33 ✓ “Strong-governance organizations achieved trust of 4.06 and benchmark agreement of 86.9%, whereas weak-governance environments recorded trust of 3.34 and benchmark agreement of 72.7%.” — Trust and benchmark agreement by governance strength
- p. 33 ✓ “Decision accuracy reached 84.6% among high -complexity-project participants receiving strong explainability support compared with 75.2% among comparable participants reporting weak explanation quality.” — Decision accuracy by explainability under high complexity
- p. 33 ✓ “Verification reached 74.1% under high decision risk compared with 53.8% under low risk, while reliance declined from 3.76 to 3.41.” — Verification and reliance by decision risk
- p. 33 ✓ “Interaction analysis confirmed that project complexity significantly strengthened the association between explainability and trust (interaction β = .14, p = .003), while decision risk strengthened the association between explainability and verification behavior (β = .17, p < .001).” — Moderation effects of project complexity and decision risk
- p. 33 ✓ “High -readiness environments recorded mean trust of 3.93, adoption of 4.02, and objective decision accuracy of 84.2%, while moderate-readiness environments recorded 3.71, 3.74, and 79.5%, respectively.” — Outcomes in high and moderate-readiness environments
- p. 33 ✓ “Developing-readiness settings recorded trust of 3.46, adoption of 3.39, and decision accuracy of 74.6%.” — Outcomes in developing-readiness environments
- p. 33 ✓ “ANCOVA controlling for professional experience, industry, AI familiarity, digital literacy, organization size, and project complexity confirmed a significant readiness -group difference in decision quality, adjusted F(2, 518) = 18.94, p < .001, partial η² = .068.” — ANCOVA for readiness-group differences
- p. 34 ✓ “Decision accuracy increased from 72.8% in low -maturity organizations to 85.6% in highly mature organizations, while strong governance corresponded with greater trust, verification, and accuracy.” — Accuracy increase across maturity levels
- p. 34 ✓ “Technological readiness also differentiated performance, with high -readiness environments achieving 84.2% accuracy compared with 74.6% in developing -readiness settings.” — Accuracy by technological readiness
- p. 34 ✓ “The multivariable model for managerial decision quality was statistically significant, F(12, 514) = 42.67, p < .001, and explained 49.9% of the observed variance, with an adjusted R² of .487.” — Multivariable model significance and explained variance
- p. 35 ✓ “The overall difference in decision accuracy across human -only, AI-only, conventional AI-assisted, and explainable AI-assisted conditions produced partial η² = .239, indicating a large experimental-condition effect.” — Overall experimental-condition effect on accuracy
- p. 35 ✓ “After adjustment for professional experience, AI familiarity, digital literacy, project complexity, and decision risk, the effect remained substantia l at partial η² = .217.” — Adjusted experimental-condition effect on accuracy
- p. 35 ✓ “Explainable AI -assisted decision making exceeded human-only performance by 12.6 percentage points, with Cohen’s d = 1.50 and a 95% confidence interval for the difference of [10.1, 15.1].” — Explainable AI vs human-only performance
- p. 35 ✓ “The explainable AI advantage over AI -only recommendations was 7.1 percentage points ( d = 0.90), while its advantage over conventional AI assistance was 4.3 percentage points ( d = 0.56).” — Explainable AI advantage over AI-only and conventional AI
- p. 35 ✓ “AI training also produced a meaningful performance difference ( d = 0.79), while high versus low decision -risk conditions produced a moderate difference ( d = 0.57).” — Effect sizes for AI training and decision risk
- p. 36 ✓ “The integrated model explained 49.9% of decision -quality variance, indicating substantial explanatory capacity.” — Variance explained by the integrated model
- p. 36 ✓ “Explainable AI assistance exceeded human -only decision accuracy by 12.6 percentage points with a large standardized effect of 1.50.” — Accuracy improvement of explainable AI vs human-only
- p. 36 ✓ “For recommendation acceptance, explainability increased the odds of acceptance by 1.84 times (95% CI [1.46, 2.32], p < .001), trust by 1.72 times (95% CI [1.38, 2.15] , p < .001), and perceived usefulness by 1.59 times (95% CI [1.28, 1.98], p < .001).” — Odds ratios for recommendation acceptance
- p. 36 ✓ “Perceived risk reduced the likelihood of recommendation acceptance, with an odds ratio of 0.69 (95% CI [0.56, 0.85], p < .001).” — Effect of perceived risk on recommendation acceptance
- p. 36 ✓ “Explainability also increased the probabili ty of correctly overriding erroneous AI advice, with an odds ratio of 2.11 (95% CI [1.61, 2.77], p < .001).” — Odds ratio of correctly overriding erroneous advice
- p. 36 ✓ “The accurate -decision classification model achieved 81.7% overall classification accuracy, sensitivity of 83.4%, specificity of 78.9%, and ROC -AUC of .86, indicating strong discrimination between accurate and inaccurate managerial decisions.” — Classification model performance
- p. 36 ✓ “Explainability exerted a standardized indirect effect of .21 on adoption through trust, with a bootstrapped 95% confidence interval of [.16, .27].” — Indirect effect of explainability on adoption
- p. 36 ✓ “Trust produced an indirect effect of .16 on objective decision quality through managerial reliance, with a 95% confidence interval of [.11, .22].” — Indirect effect of trust on decision quality
- p. 36 ✓ “A sequential pathway connecting explainability, trust, reliance, and decision qual ity also remained significant, with an indirect effect of .09 and a 95% confidence interval of [.06, .13].” — Sequential indirect effect on decision quality
- p. 36 ✓ “Moderation analyses demonstrated that system accuracy significantly strengthened the relationship between reliance and decision quality (interaction β = .23, p < .001), confirming that reliance was beneficial primarily when AI recommendations were reliable.” — Moderation effect of system accuracy
- p. 36 ✓ “Project complexity strengthened the relationship between explainability and trust (β = .14, p = .003), while decision risk strengthened the relatio nship between explainability and verification (β = .17, p < .001).” — Moderation effects of complexity and risk
- p. 36 ✓ “Governance maturity moderated the trust –adoption relationship (β = .12, p = .008), and digital readiness strengthened the relationship between adoption and actual usage (β = .15, p = .002).” — Moderation effects of governance and readiness
- p. 36 ✓ “Variance inflation factors ranged from 1.21 to 2.84, indicating no problematic multicollinearity among the principal predictors.” — Multicollinearity assessment
- p. 36 ✓ “Influential-case diagnostics identified fewer than 2% of observations as potentially influential.” — Influential-case diagnostics
- p. 36 ✓ “Re-estimation after removal of these observations changed standardized coefficients by less than .03 and did not alter statistical conclusions.” — Sensitivity to influential cases
- p. 36 ✓ “Missing data represented 2.6% of eligible analytical values; complete-case and imputed-data analyses produced differences below .02 in the principal standardized effects.” — Missing data and imputation effects
- p. 36 ✓ “Alternative model specifications produced adjusted R² values between .471 and .493.” — Adjusted R² across alternative models
- p. 36 ✓ “Classification performance was strong, with 81.7% accuracy and ROC -AUC of .86.” — Classification model accuracy
- p. 37 ✓ “The final sample of 527 participants from 46 organizations showed moderate -to-high trust alongside substantial verification, indicat ing that trust did not translate into unconditional acceptance.” — Sample size and organizations in final sample
- p. 37 ✓ “Human trust averaged 3.71, verification behavior 3.81, and reliance 3.47, while behavioral intention exceeded actual usage, confirming the intention–behavior gap reported in earlier technology -adoption studies  (Meske & Bunde, 2020 ).” — Averages for trust, verification, and reliance
- p. 37 ✓ “Explainability was strongly associated with trust at r = .64, transparency at r = .61, and perceived reliability at r = .68.” — Correlations with trust
- p. 37 ✓ “Multivariable analysis further sho wed that explainability remained an independent predictor of trust at β = .36 after professional experience, digital literacy, AI familiarity, organizational characteristics, and perceived risk were controlled.” — Explainability as independent predictor of trust
- p. 38 ✓ “Decision accuracy increased from 73.8% under human-only decision making to 79.3% for AI-only recommendations, 82.1% for conventional AI assistance, and 86.4% for explainable AI assistance.” — Decision accuracy across conditions
- p. 38 ✓ “Error rates declined correspondingly from 26.2% to 13.6%, while benchmark agreement increased from 73.1% to 88.0%.” — Error rate and benchmark agreement improvements
- p. 38 ✓ “The large experimental-condition effect, partial η² = .239, and the difference of 12.6 percentage points between explainable AI and human -only conditions with Cohen’s d = 1.50 confirmed that the performance improvements were practically meaningful rather than merely statistically significant.” — Experimental condition effect size
- p. 38 ✓ “Explainable AI-assisted participants accepted 90.6% of correct recommendations but only 13.2% of erroneous recommendations, whereas inappropriate acceptance of erroneous advice reached 28.7% in the AI-only condition (Knapič et al., 2021).” — Acceptance rates of correct vs erroneous recommendations
- p. 38 ✓ “Corrective overrides under explainable AI reached 71.6%, and unnecessary rejection of correct advice declined to 9.4%.” — Corrective overrides and under-reliance
- p. 38 ✓ “Verification frequency was highest under explainable AI at 72.4%, demonstrating that greater trust and acceptance could coexist with stronger managerial scrutiny.” — Verification frequency under explainable AI
- p. 38 ✓ “The interaction between system accuracy and reliance, β = .23, confirmed that reliance improved performance primarily when recommendations were technically reliable.” — Interaction between accuracy and reliance
- p. 39 ✓ “Participants with high AI familiarity achieved decision accuracy of 85.2% compared with 73.6% among low -familiarity users, while trained participants achieved 82.9% compared with 74.8% among untrained participants (Madhav & Tyagi, 2022).” — Accuracy by AI familiarity and training
- p. 39 ✓ “High-digital-maturity organizations achieved 85.6% accuracy comp ared with 72.8% in low -maturity organizations, and strong -governance environments reached 85.9%.” — Accuracy by digital maturity and governance
- p. 39 ✓ “The integrated model explained 49.9% of the variance in managerial decision quality, with calibrated reliance emerging as the strongest predictor at β = .29.” — Variance explained by integrated model and strongest predictor
- p. 39 ✓ “Logistic models showed that explainability increased the odds of recommendation acceptance by 1.84 and the odds of correctly overriding erroneous advice by 2.11.” — Explainability odds ratios
- p. 39 ✓ “The accurat e-decision model achieved 81.7% classification accuracy and a ROC -AUC of .86.” — Classification accuracy and ROC-AUC
- p. 39 ✓ “Robustness analyses further confirmed the stability of these results because multicollinearity remained acceptable, influential observations affected coefficients minimally, miss ing-data procedures produced consistent estimates, and alternative specifications generated adjusted R² values between .471 and .493.” — Alternative specification adjusted R²
- p. 39 ✓ “Explainable AI-assisted decision making produced the highest overall performance, with decision accuracy reaching 86.4%, compared with 82.1% for conventional AI -assisted decisions, 79.3% for AI -only recommendations, and 73.8% for human -only decision making.” — Decision accuracy across conditions summary
- p. 39 ✓ “Importantly, participants in this condition accept ed 90.6% of correct AI recommendations while accepting only 13.2% of erroneous advice, indicating stronger trust calibration and reduced exposure to automation bias.” — Acceptance rates for correct and erroneous advice
- p. 39 ✓ “The integrated model explained 49.9% of the variance in managerial decision quality, with calibrated reliance emerging as the strongest independent predictor.” — Integrated model variance explained
- p. 40 ✓ “Particular attention should be directed toward calibrated reliance because the findings demonstrated that explainable AI -assisted participants achieved 86.4% decision accuracy, accepted 90.6% of correct  recommendations, and accepted only 13.2% of erroneous recommendations.” — Summary of explainable AI performance and acceptance
- p. 40 ✓ “First, although the final analytical sample included 527 participants from 46 organizations and represented multi ple managerial roles, industries, organizational sizes, ownership structures, and project environments, the sample could not fully represent every population of managers using AI -assisted project decision systems.” — Sample size and organizations limitation

## c. The estimates mapped to the estimands

### E_acc_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_expl_vs_hum_diff | main | Table 6, row Explainable AI vs. human-only | Mean difference |  | 73.8 | 9.4 |  |  |  |  | 12.6% | 12.6 | mean_difference | percentage points |  | [10.1, 15.1] |  | <.001 |  |  | p. 31 ✓ “AI vs. human-only \multicolumn{4}{c}{Mean difference = 12.6%, 95% CI [10.1, 15.1], d = 1.50” | p. 31 ✓ “Explainable AI assistance significantly outperformed human-only decision making by 12.6 percentage points (95% CI [10.1, 15.1], p < .001, Cohen’s d = 1.50)” |
| est_acc_expl_vs_hum_d | supporting | Table 6, row Explainable AI vs. human-only | Standardized difference (Cohen's d) |  | 73.8 | 9.4 |  |  |  |  | 1.50 | 1.5 | standardized_difference | SDs |  |  |  |  |  |  | p. 31 ✓ “AI vs. human-only \multicolumn{4}{c}{Mean difference = 12.6%, 95% CI [10.1, 15.1], d = 1.50” |  |

*Why est_acc_expl_vs_hum_diff is the main estimate:* Main experimental comparison table

### E_acc_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_expl_vs_ai_diff | main | Table 6, row Explainable AI vs. AI-only | Mean difference |  | 79.3 | 8.6 |  |  |  |  | 7.1% | 7.1 | mean_difference | percentage points |  | [4.8, 9.4] |  | <.001 |  |  | p. 31 ✓ “Explainable AI vs. AI-only \| Mean difference = 7.1%, 95% CI [4.8, 9.4], d = 0.90” | p. 31 ✓ “... AI-only recommendations by 7.1 percentage points (95% CI [4.8, 9.4], p < .001, d = 0.90)” |
| est_acc_expl_vs_ai_d | supporting | Table 6, row Explainable AI vs. AI-only | Standardized difference (Cohen's d) |  | 79.3 | 8.6 |  |  |  |  | 0.90 | 0.9 | standardized_difference | SDs |  |  |  |  |  |  | p. 31 ✓ “Explainable AI vs. AI-only \| Mean difference = 7.1%, 95% CI [4.8, 9.4], d = 0.90” |  |

*Why est_acc_expl_vs_ai_diff is the main estimate:* Main experimental comparison table

### E_acc_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_expl_vs_conv_diff | main | Table 6, row Explainable AI vs. AI-assisted | Mean difference |  | 82.1 | 8.0 |  |  |  |  | 4.3% | 4.3 | mean_difference | percentage points |  | [2.2, 6.4] |  | <.001 |  |  | p. 31 ✓ “AI vs. AI assisted \multicolumn{4}{c}{Mean difference = 4.3%, 95% CI [2.2, 6.4], d = 0.56” | p. 32 ✓ “... conventional AI assistance by 4.3 percentage points (95% CI [2.2, 6.4], p < .001, d = 0.56)” |
| est_acc_expl_vs_conv_d | supporting | Table 6, row Explainable AI vs. AI-assisted | Standardized difference (Cohen's d) |  | 82.1 | 8.0 |  |  |  |  | 0.56 | 0.56 | standardized_difference | SDs |  |  |  |  |  |  | p. 31 ✓ “AI vs. AI assisted \multicolumn{4}{c}{Mean difference = 4.3%, 95% CI [2.2, 6.4], d = 0.56” |  |

*Why est_acc_expl_vs_conv_diff is the main estimate:* Main experimental comparison table

### E_acc_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Mean decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_conv_vs_hum_means | main | Table 5, col AI-assisted, row Mean decision accuracy, % (SD) | Per-arm means |  | 73.8 | 9.4 |  | 82.1 | 8.0 |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Mean decision accuracy, % (SD) \| 73.8 (9.4) \| 79.3 (8.6) \| 82.1 (8.0) \| 86.4 (7.2)” |  |
| est_acc_conv_vs_hum_d | supporting | text | Standardized difference (Cohen's d) |  | 73.8 | 9.4 |  | 82.1 | 8.0 |  | 0.94 | 0.94 | standardized_difference | SDs |  |  |  |  |  |  | p. 31 ✓ “Conventional AI assistance also significantly exceeded human-only performance (d = 0.94).” |  |

*Why est_acc_conv_vs_hum_means is the main estimate:* Main experimental results table

### E_acc_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Mean decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_aionly_vs_hum_means | main | Table 5, col AI-only, row Mean decision accuracy, % (SD) | Per-arm means |  | 73.8 | 9.4 |  | 79.3 | 8.6 |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Mean decision accuracy, % (SD) \| 73.8 (9.4) \| 79.3 (8.6) \| 82.1 (8.0) \| 86.4 (7.2)” |  |

*Why est_acc_aionly_vs_hum_means is the main estimate:* Main experimental results table

### E_acc_med_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Median decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_med_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Median decision accuracy, % | Per-arm means |  | 74.0 |  |  | 87.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Median decision accuracy, % \| 74.0 \| 80.0 \| 83.0 \| 87.0” |  |

*Why est_acc_med_expl_vs_hum is the main estimate:* Main experimental results table

### E_acc_med_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Median decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_med_conv_vs_hum | main | Table 5, col AI-assisted, row Median decision accuracy, % | Per-arm means |  | 74.0 |  |  | 83.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Median decision accuracy, % \| 74.0 \| 80.0 \| 83.0 \| 87.0” |  |

*Why est_acc_med_conv_vs_hum is the main estimate:* Main experimental results table

### E_acc_med_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Median decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_med_aionly_vs_hum | main | Table 5, col AI-only, row Median decision accuracy, % | Per-arm means |  | 74.0 |  |  | 80.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Median decision accuracy, % \| 74.0 \| 80.0 \| 83.0 \| 87.0” |  |

*Why est_acc_med_aionly_vs_hum is the main estimate:* Main experimental results table

### E_err_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_err_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Decision error rate, % | Per-arm means |  | 26.2 |  |  | 13.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision error rate, % \| 26.2 \| 20.7 \| 17.9 \| 13.6” |  |

*Why est_err_expl_vs_hum is the main estimate:* Main experimental results table

### E_err_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_err_conv_vs_hum | main | Table 5, col AI-assisted, row Decision error rate, % | Per-arm means |  | 26.2 |  |  | 17.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision error rate, % \| 26.2 \| 20.7 \| 17.9 \| 13.6” |  |

*Why est_err_conv_vs_hum is the main estimate:* Main experimental results table

### E_err_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Decision error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_err_aionly_vs_hum | main | Table 5, col AI-only, row Decision error rate, % | Per-arm means |  | 26.2 |  |  | 20.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision error rate, % \| 26.2 \| 20.7 \| 17.9 \| 13.6” |  |

*Why est_err_aionly_vs_hum is the main estimate:* Main experimental results table

### E_consist_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision consistency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_consist_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Decision consistency, % | Per-arm means |  | 76.4 |  |  | 89.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision consistency, % \| 76.4 \| 86.3 \| 84.7 \| 89.1” |  |

*Why est_consist_expl_vs_hum is the main estimate:* Main experimental results table

### E_consist_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision consistency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_consist_conv_vs_hum | main | Table 5, col AI-assisted, row Decision consistency, % | Per-arm means |  | 76.4 |  |  | 84.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision consistency, % \| 76.4 \| 86.3 \| 84.7 \| 89.1” |  |

*Why est_consist_conv_vs_hum is the main estimate:* Main experimental results table

### E_consist_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Decision consistency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_consist_aionly_vs_hum | main | Table 5, col AI-only, row Decision consistency, % | Per-arm means |  | 76.4 |  |  | 86.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision consistency, % \| 76.4 \| 86.3 \| 84.7 \| 89.1” |  |

*Why est_consist_aionly_vs_hum is the main estimate:* Main experimental results table

### E_time_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Mean decision time, min (SD) | Per-arm means |  | 14.7 | 3.6 |  | 10.6 | 2.7 |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Mean decision time, min (SD) \| 14.7 (3.6) \| 8.9 (2.5) \| 11.3 (2.8) \| 10.6 (2.7)” |  |

*Why est_time_expl_vs_hum is the main estimate:* Main experimental results table

### E_time_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_conv_vs_hum | main | Table 5, col AI-assisted, row Mean decision time, min (SD) | Per-arm means |  | 14.7 | 3.6 |  | 11.3 | 2.8 |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Mean decision time, min (SD) \| 14.7 (3.6) \| 8.9 (2.5) \| 11.3 (2.8) \| 10.6 (2.7)” |  |

*Why est_time_conv_vs_hum is the main estimate:* Main experimental results table

### E_time_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Decision time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_aionly_vs_hum | main | Table 5, col AI-only, row Mean decision time, min (SD) | Per-arm means |  | 14.7 | 3.6 |  | 8.9 | 2.5 |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Mean decision time, min (SD) \| 14.7 (3.6) \| 8.9 (2.5) \| 11.3 (2.8) \| 10.6 (2.7)” |  |

*Why est_time_aionly_vs_hum is the main estimate:* Main experimental results table

### E_forc_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Forecasting accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_forc_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Forecasting accuracy, % | Per-arm means |  | 72.6 |  |  | 87.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Forecasting accuracy, % \| 72.6 \| 78.8 \| 83.4 \| 87.2” |  |

*Why est_forc_expl_vs_hum is the main estimate:* Main experimental results table

### E_forc_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Forecasting accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_forc_conv_vs_hum | main | Table 5, col AI-assisted, row Forecasting accuracy, % | Per-arm means |  | 72.6 |  |  | 83.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Forecasting accuracy, % \| 72.6 \| 78.8 \| 83.4 \| 87.2” |  |

*Why est_forc_conv_vs_hum is the main estimate:* Main experimental results table

### E_forc_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Forecasting accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_forc_aionly_vs_hum | main | Table 5, col AI-only, row Forecasting accuracy, % | Per-arm means |  | 72.6 |  |  | 78.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Forecasting accuracy, % \| 72.6 \| 78.8 \| 83.4 \| 87.2” |  |

*Why est_forc_aionly_vs_hum is the main estimate:* Main experimental results table

### E_riskacc_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Risk-identification accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_riskacc_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Risk-identification accuracy, % | Per-arm means |  | 74.1 |  |  | 88.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Risk-identification accuracy, % \| 74.1 \| 80.5 \| 84.6 \| 88.3” |  |

*Why est_riskacc_expl_vs_hum is the main estimate:* Main experimental results table

### E_riskacc_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Risk-identification accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_riskacc_conv_vs_hum | main | Table 5, col AI-assisted, row Risk-identification accuracy, % | Per-arm means |  | 74.1 |  |  | 84.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Risk-identification accuracy, % \| 74.1 \| 80.5 \| 84.6 \| 88.3” |  |

*Why est_riskacc_conv_vs_hum is the main estimate:* Main experimental results table

### E_riskacc_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Risk-identification accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_riskacc_aionly_vs_hum | main | Table 5, col AI-only, row Risk-identification accuracy, % | Per-arm means |  | 74.1 |  |  | 80.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Risk-identification accuracy, % \| 74.1 \| 80.5 \| 84.6 \| 88.3” |  |

*Why est_riskacc_aionly_vs_hum is the main estimate:* Main experimental results table

### E_res_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Resource-allocation effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_res_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Resource-allocation effectiveness, % | Per-arm means |  | 71.8 |  |  | 85.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Resource-allocation effectiveness, % \| 71.8 \| 77.2 \| 81.9 \| 85.7” |  |

*Why est_res_expl_vs_hum is the main estimate:* Main experimental results table

### E_res_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Resource-allocation effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_res_conv_vs_hum | main | Table 5, col AI-assisted, row Resource-allocation effectiveness, % | Per-arm means |  | 71.8 |  |  | 81.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Resource-allocation effectiveness, % \| 71.8 \| 77.2 \| 81.9 \| 85.7” |  |

*Why est_res_conv_vs_hum is the main estimate:* Main experimental results table

### E_res_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Resource-allocation effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_res_aionly_vs_hum | main | Table 5, col AI-only, row Resource-allocation effectiveness, % | Per-arm means |  | 71.8 |  |  | 77.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Resource-allocation effectiveness, % \| 71.8 \| 77.2 \| 81.9 \| 85.7” |  |

*Why est_res_aionly_vs_hum is the main estimate:* Main experimental results table

### E_bench_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Benchmark agreement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bench_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Benchmark agreement, % | Per-arm means |  | 73.1 |  |  | 88.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Benchmark agreement, % \| 73.1 \| 79.8 \| 83.7 \| 88.0” |  |

*Why est_bench_expl_vs_hum is the main estimate:* Main experimental results table

### E_bench_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Benchmark agreement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bench_conv_vs_hum | main | Table 5, col AI-assisted, row Benchmark agreement, % | Per-arm means |  | 73.1 |  |  | 83.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Benchmark agreement, % \| 73.1 \| 79.8 \| 83.7 \| 88.0” |  |

*Why est_bench_conv_vs_hum is the main estimate:* Main experimental results table

### E_bench_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Benchmark agreement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bench_aionly_vs_hum | main | Table 5, col AI-only, row Benchmark agreement, % | Per-arm means |  | 73.1 |  |  | 79.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Benchmark agreement, % \| 73.1 \| 79.8 \| 83.7 \| 88.0” |  |

*Why est_bench_aionly_vs_hum is the main estimate:* Main experimental results table

### E_conf_expl_vs_hum — In Standardized project decision scenarios, Explainable AI-assisted versus Human-only on Decision confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_conf_expl_vs_hum | main | Table 5, col Explainable AI-assisted, row Decision confidence, mean (1–5) | Per-arm means |  | 3.42 |  |  | 4.16 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision confidence, mean (1–5) \| 3.42 \| 3.71 \| 3.89 \| 4.16” |  |

*Why est_conf_expl_vs_hum is the main estimate:* Main experimental results table

### E_conf_conv_vs_hum — In Standardized project decision scenarios, AI-assisted (Conventional) versus Human-only on Decision confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_conf_conv_vs_hum | main | Table 5, col AI-assisted, row Decision confidence, mean (1–5) | Per-arm means |  | 3.42 |  |  | 3.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision confidence, mean (1–5) \| 3.42 \| 3.71 \| 3.89 \| 4.16” |  |

*Why est_conf_conv_vs_hum is the main estimate:* Main experimental results table

### E_conf_aionly_vs_hum — In Standardized project decision scenarios, AI-only versus Human-only on Decision confidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_conf_aionly_vs_hum | main | Table 5, col AI-only, row Decision confidence, mean (1–5) | Per-arm means |  | 3.42 |  |  | 3.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 30 ✓ “Decision confidence, mean (1–5) \| 3.42 \| 3.71 \| 3.89 \| 4.16” |  |

*Why est_conf_aionly_vs_hum is the main estimate:* Main experimental results table

### E_accpt_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Recommendation acceptance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accpt_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % | Per-arm means |  | 68.7 |  |  | 81.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation acceptance, % \| — \| 68.7 \| 76.9 \| 81.8” |  |

*Why est_accpt_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_accpt_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Recommendation acceptance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accpt_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % | Per-arm means |  | 76.9 |  |  | 81.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation acceptance, % \| — \| 68.7 \| 76.9 \| 81.8” |  |

*Why est_accpt_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_accpt_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Recommendation acceptance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accpt_conv_vs_ai | main | Table 6, col AI-assisted, row Recommendation acceptance, % | Per-arm means |  | 68.7 |  |  | 76.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation acceptance, % \| — \| 68.7 \| 76.9 \| 81.8” |  |

*Why est_accpt_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_verif_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Verification frequency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_verif_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Verification frequency, % | Per-arm means |  | 47.6 |  |  | 72.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Verification frequency, % \| — \| 47.6 \| 61.5 \| 72.4” |  |

*Why est_verif_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_verif_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Verification frequency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_verif_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Verification frequency, % | Per-arm means |  | 61.5 |  |  | 72.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Verification frequency, % \| — \| 47.6 \| 61.5 \| 72.4” |  |

*Why est_verif_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_verif_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Verification frequency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_verif_conv_vs_ai | main | Table 6, col AI-assisted, row Verification frequency, % | Per-arm means |  | 47.6 |  |  | 61.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Verification frequency, % \| — \| 47.6 \| 61.5 \| 72.4” |  |

*Why est_verif_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_modif_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Recommendation modification.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_modif_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Recommendation modification, % | Per-arm means |  | 17.3 |  |  | 27.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation modification, % \| — \| 17.3 \| 23.8 \| 27.1” |  |

*Why est_modif_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_modif_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Recommendation modification.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_modif_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Recommendation modification, % | Per-arm means |  | 23.8 |  |  | 27.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation modification, % \| — \| 17.3 \| 23.8 \| 27.1” |  |

*Why est_modif_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_modif_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Recommendation modification.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_modif_conv_vs_ai | main | Table 6, col AI-assisted, row Recommendation modification, % | Per-arm means |  | 17.3 |  |  | 23.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Recommendation modification, % \| — \| 17.3 \| 23.8 \| 27.1” |  |

*Why est_modif_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_relyint_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Reliance intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relyint_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) | Per-arm means |  | 3.44 |  |  | 3.96 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Reliance intensity (1–5) \| — \| 3.44 \| 3.72 \| 3.96” |  |

*Why est_relyint_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_relyint_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Reliance intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relyint_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) | Per-arm means |  | 3.72 |  |  | 3.96 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Reliance intensity (1–5) \| — \| 3.72 \| 3.96” |  |

*Why est_relyint_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_relyint_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Reliance intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relyint_conv_vs_ai | main | Table 6, col AI-assisted, row Reliance intensity (1–5) | Per-arm means |  | 3.44 |  |  | 3.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Reliance intensity (1–5) \| — \| 3.44 \| 3.72” |  |

*Why est_relyint_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_overr_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Overall override rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overr_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Overall override rate, % | Per-arm means |  | 22.8 |  |  | 17.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Overall override rate, % \| — \| 22.8 \| 19.4 \| 17.6” |  |

*Why est_overr_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_overr_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Overall override rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overr_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Overall override rate, % | Per-arm means |  | 19.4 |  |  | 17.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Overall override rate, % \| — \| 19.4 \| 17.6” |  |

*Why est_overr_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_overr_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Overall override rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overr_conv_vs_ai | main | Table 6, col AI-assisted, row Overall override rate, % | Per-arm means |  | 22.8 |  |  | 19.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Overall override rate, % \| — \| 22.8 \| 19.4” |  |

*Why est_overr_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_corr_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Acceptance of correct AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_corr_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % | Per-arm means |  | 76.8 |  |  | 90.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of correct AI advice, % \| — \| 76.8 \| 84.2 \| 90.6” |  |

*Why est_acc_corr_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_corr_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Acceptance of correct AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_corr_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % | Per-arm means |  | 84.2 |  |  | 90.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of correct AI advice, % \| — \| 84.2 \| 90.6” |  |

*Why est_acc_corr_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_acc_corr_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Acceptance of correct AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_corr_conv_vs_ai | main | Table 6, col AI-assisted, row Acceptance of correct AI advice, % | Per-arm means |  | 76.8 |  |  | 84.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of correct AI advice, % \| — \| 76.8 \| 84.2” |  |

*Why est_acc_corr_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_underrely_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Under-reliance on correct advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_underrely_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % | Per-arm means |  | 23.2 |  |  | 9.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Under-reliance on correct advice, % \| — \| 23.2 \| 15.8 \| 9.4” |  |

*Why est_underrely_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_underrely_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Under-reliance on correct advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_underrely_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % | Per-arm means |  | 15.8 |  |  | 9.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Under-reliance on correct advice, % \| — \| 15.8 \| 9.4” |  |

*Why est_underrely_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_underrely_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Under-reliance on correct advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_underrely_conv_vs_ai | main | Table 6, col AI-assisted, row Under-reliance on correct advice, % | Per-arm means |  | 23.2 |  |  | 15.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Under-reliance on correct advice, % \| — \| 23.2 \| 15.8” |  |

*Why est_underrely_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_err_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Acceptance of erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_err_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % | Per-arm means |  | 28.7 |  |  | 13.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of erroneous AI advice, % \| — \| 28.7 \| 21.5 \| 13.2” |  |

*Why est_acc_err_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_err_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Acceptance of erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_err_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % | Per-arm means |  | 21.5 |  |  | 13.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of erroneous AI advice, % \| — \| 21.5 \| 13.2” |  |

*Why est_acc_err_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_acc_err_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Acceptance of erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_err_conv_vs_ai | main | Table 6, col AI-assisted, row Acceptance of erroneous AI advice, % | Per-arm means |  | 28.7 |  |  | 21.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Acceptance of erroneous AI advice, % \| — \| 28.7 \| 21.5” |  |

*Why est_acc_err_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_corr_ov_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Corrective override of erroneous advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_ov_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % | Per-arm means |  | 54.8 |  |  | 71.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Corrective override of erroneous advice, % \| — \| 54.8 \| 63.7 \| 71.6” |  |

*Why est_corr_ov_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_corr_ov_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Corrective override of erroneous advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_ov_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % | Per-arm means |  | 63.7 |  |  | 71.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Corrective override of erroneous advice, % \| — \| 63.7 \| 71.6” |  |

*Why est_corr_ov_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_corr_ov_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Corrective override of erroneous advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_ov_conv_vs_ai | main | Table 6, col AI-assisted, row Corrective override of erroneous advice, % | Per-arm means |  | 54.8 |  |  | 63.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Corrective override of erroneous advice, % \| — \| 54.8 \| 63.7” |  |

*Why est_corr_ov_conv_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_aft_err_expl_vs_ai — In Standardized project decision scenarios, Explainable AI-assisted versus AI-only on Accuracy after erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_aft_err_expl_vs_ai | main | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % | Per-arm means |  | 69.4 |  |  | 84.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Accuracy after erroneous AI advice, % \| — \| 69.4 \| 76.8 \| 84.7” |  |

*Why est_acc_aft_err_expl_vs_ai is the main estimate:* Main behavioral comparison table

### E_acc_aft_err_expl_vs_conv — In Standardized project decision scenarios, Explainable AI-assisted versus AI-assisted (Conventional) on Accuracy after erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_aft_err_expl_vs_conv | main | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % | Per-arm means |  | 76.8 |  |  | 84.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Accuracy after erroneous AI advice, % \| — \| 76.8 \| 84.7” |  |

*Why est_acc_aft_err_expl_vs_conv is the main estimate:* Main behavioral comparison table

### E_acc_aft_err_conv_vs_ai — In Standardized project decision scenarios, AI-assisted (Conventional) versus AI-only on Accuracy after erroneous AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_aft_err_conv_vs_ai | main | Table 6, col AI-assisted, row Accuracy after erroneous AI advice, % | Per-arm means |  | 69.4 |  |  | 76.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 31 ✓ “Accuracy after erroneous AI advice, % \| — \| 69.4 \| 76.8” |  |

*Why est_acc_aft_err_conv_vs_ai is the main estimate:* Main behavioral comparison table

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row Human trust, column Explainability: Association between Explainability and Human trust
- Table 7, Row Low AI familiarity vs High AI familiarity: Difference in outcomes by AI familiarity
- Table 8, Row Low digital maturity vs High digital maturity: Difference in outcomes by organizational digital maturity
- Table 9, Row Calibrated reliance -> decision quality: Association between calibrated reliance and decision quality
- Table 10, Row Explainability -> recommendation acceptance: Effect of explainability on recommendation acceptance

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 22 ✓) |
| identification_strategy | "random_assignment" (p. 23 ✓) |
| experimental_design | "across_person" (p. 23 ✓) |
| unit_of_analysis | "individual" (p. 24 ✓) |
| data_source | ["experimental_data"] (p. 23 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 527 (p. 24 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Baseline Assessment" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 23 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Full sample (baseline measurement)" |
| is_baseline | true |
| control_type | "none" (p. 24 ✓) |
| sample_population | "project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel" (p. 23 ✓) |
| sample_population_type | "professionals_in_domain" (p. 23 ✓) |
| sample_expertise | "expert" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 23 ✓) |
| countries | ["online, unspecified"] (p. 33 ✓) |
| n_arm | 527 (p. 24 ✓) |
| arm_description | "Full baseline sample, reporting constructs" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Standardized project decision scenarios" |
| task_label | "analytical_problem_solving" (p. 23 ✗) |
| soc_major_group | "11" (p. 23 ✓) |
| task_structure | "closed" (p. 24 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 23 ✓) |
| sample_population | "project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel" (p. 23 ✓) |
| sample_population_type | "professionals_in_domain" (p. 23 ✓) |
| sample_expertise | "expert" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 23 ✓) |
| countries | ["online, unspecified"] (p. 33 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Human-only decisions, no AI assistance" (p. 23 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-only" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel" (p. 23 ✓) |
| sample_population_type | "professionals_in_domain" (p. 23 ✓) |
| sample_expertise | "expert" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 23 ✓) |
| countries | ["online, unspecified"] (p. 33 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "AI-only recommendations" (p. 23 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 23 ✓) |
| ai_use_required | "required" (p. 23 ✓) |
| is_agentic | false (p. 23 ✓) |
| ai_measure | "experimental_access" (p. 23 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted (Conventional)" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel" (p. 23 ✓) |
| sample_population_type | "professionals_in_domain" (p. 23 ✓) |
| sample_expertise | "expert" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 23 ✓) |
| countries | ["online, unspecified"] (p. 33 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Conventional AI-assisted condition, providing predictions or recommendations without detailed explanatory information" (p. 23 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 23 ✓) |
| ai_use_required | "required" (p. 23 ✓) |
| is_agentic | false (p. 23 ✓) |
| ai_measure | "experimental_access" (p. 23 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Explainable AI-assisted" |
| is_baseline | false |
| control_type | null (p. 23 ✗) |
| sample_population | "project managers, program managers, senior managers, engineers, project-control specialists, risk professionals, analysts, functional managers, and other personnel" (p. 23 ✓) |
| sample_population_type | "professionals_in_domain" (p. 23 ✓) |
| sample_expertise | "expert" (p. 23 ✓) |
| sample_representativeness | "non_representative_sample" (p. 23 ✓) |
| countries | ["online, unspecified"] (p. 33 ✓) |
| n_arm | null (p. 23 ✗) |
| arm_description | "Explainable AI-assisted condition, providing decision-relevant explanations such as influential variables, confidence information, visual summaries, or understandable reasoning" (p. 23 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 24 ✗) |
| ai_use_required | "required" (p. 23 ✓) |
| is_agentic | false (p. 23 ✓) |
| ai_measure | "experimental_access" (p. 23 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 99 result row(s) (33 reference-arm rows, 95 marked main). Quotes found: 237/242.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2 | C |  | Decision accuracy | full sample |  | reference | ✓ |  | 73.8 | 9.4 |  |  |  | Table 6, row Explainable AI vs. human-only |
| T2 | T3 | C | Decision accuracy | full sample |  | main | ✓ |  |  |  | 12.6% |  | <.001 | Table 6, row Explainable AI vs. human-only |
| T2 | T3 | C | Decision accuracy | full sample |  | supporting |  |  |  |  | 1.50 |  |  | Table 6, row Explainable AI vs. human-only |
| T2 | T1 |  | Decision accuracy | full sample |  | reference | ✓ |  | 79.3 | 8.6 |  |  |  | Table 6, row Explainable AI vs. AI-only |
| T2 | T3 | T1 | Decision accuracy | full sample |  | main | ✓ |  |  |  | 7.1% |  | <.001 | Table 6, row Explainable AI vs. AI-only |
| T2 | T3 | T1 | Decision accuracy | full sample |  | supporting |  |  |  |  | 0.90 |  |  | Table 6, row Explainable AI vs. AI-only |
| T2 | T2 |  | Decision accuracy | full sample |  | reference | ✓ |  | 82.1 | 8.0 |  |  |  | Table 6, row Explainable AI vs. AI-assisted |
| T2 | T3 | T2 | Decision accuracy | full sample |  | main | ✓ |  |  |  | 4.3% |  | <.001 | Table 6, row Explainable AI vs. AI-assisted |
| T2 | T3 | T2 | Decision accuracy | full sample |  | supporting |  |  |  |  | 0.56 |  |  | Table 6, row Explainable AI vs. AI-assisted |
| T2 | C |  | Mean decision accuracy | full sample |  | reference | ✓ |  | 73.8 | 9.4 |  |  |  | Table 5, col AI-assisted, row Mean decision accuracy, % (SD) |
| T2 | T2 | C | Mean decision accuracy | full sample |  | main | ✓ |  | 82.1 | 8.0 |  |  |  | Table 5, col AI-assisted, row Mean decision accuracy, % (SD) |
| T2 | T2 | C | Mean decision accuracy | full sample |  | supporting |  |  | 82.1 | 8.0 | 0.94 |  |  | text |
| T2 | T1 | C | Mean decision accuracy | full sample |  | main | ✓ |  | 79.3 | 8.6 |  |  |  | Table 5, col AI-only, row Mean decision accuracy, % (SD) |
| T2 | C |  | Median decision accuracy | full sample |  | reference | ✓ |  | 74.0 |  |  |  |  | Table 5, col Explainable AI-assisted, row Median decision accuracy, % |
| T2 | T3 | C | Median decision accuracy | full sample |  | main | ✓ |  | 87.0 |  |  |  |  | Table 5, col Explainable AI-assisted, row Median decision accuracy, % |
| T2 | T2 | C | Median decision accuracy | full sample |  | main | ✓ |  | 83.0 |  |  |  |  | Table 5, col AI-assisted, row Median decision accuracy, % |
| T2 | T1 | C | Median decision accuracy | full sample |  | main | ✓ |  | 80.0 |  |  |  |  | Table 5, col AI-only, row Median decision accuracy, % |
| T2 | C |  | Decision error rate | full sample |  | reference | ✓ |  | 26.2 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision error rate, % |
| T2 | T3 | C | Decision error rate | full sample |  | main | ✓ |  | 13.6 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision error rate, % |
| T2 | T2 | C | Decision error rate | full sample |  | main | ✓ |  | 17.9 |  |  |  |  | Table 5, col AI-assisted, row Decision error rate, % |
| T2 | T1 | C | Decision error rate | full sample |  | main | ✓ |  | 20.7 |  |  |  |  | Table 5, col AI-only, row Decision error rate, % |
| T2 | C |  | Decision consistency | full sample |  | reference | ✓ |  | 76.4 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision consistency, % |
| T2 | T3 | C | Decision consistency | full sample |  | main | ✓ |  | 89.1 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision consistency, % |
| T2 | T2 | C | Decision consistency | full sample |  | main | ✓ |  | 84.7 |  |  |  |  | Table 5, col AI-assisted, row Decision consistency, % |
| T2 | T1 | C | Decision consistency | full sample |  | main | ✓ |  | 86.3 |  |  |  |  | Table 5, col AI-only, row Decision consistency, % |
| T2 | C |  | Decision time | full sample |  | reference | ✓ |  | 14.7 | 3.6 |  |  |  | Table 5, col Explainable AI-assisted, row Mean decision time, min (SD) |
| T2 | T3 | C | Decision time | full sample |  | main | ✓ |  | 10.6 | 2.7 |  |  |  | Table 5, col Explainable AI-assisted, row Mean decision time, min (SD) |
| T2 | T2 | C | Decision time | full sample |  | main | ✓ |  | 11.3 | 2.8 |  |  |  | Table 5, col AI-assisted, row Mean decision time, min (SD) |
| T2 | T1 | C | Decision time | full sample |  | main | ✓ |  | 8.9 | 2.5 |  |  |  | Table 5, col AI-only, row Mean decision time, min (SD) |
| T2 | C |  | Forecasting accuracy | full sample |  | reference | ✓ |  | 72.6 |  |  |  |  | Table 5, col Explainable AI-assisted, row Forecasting accuracy, % |
| T2 | T3 | C | Forecasting accuracy | full sample |  | main | ✓ |  | 87.2 |  |  |  |  | Table 5, col Explainable AI-assisted, row Forecasting accuracy, % |
| T2 | T2 | C | Forecasting accuracy | full sample |  | main | ✓ |  | 83.4 |  |  |  |  | Table 5, col AI-assisted, row Forecasting accuracy, % |
| T2 | T1 | C | Forecasting accuracy | full sample |  | main | ✓ |  | 78.8 |  |  |  |  | Table 5, col AI-only, row Forecasting accuracy, % |
| T2 | C |  | Risk-identification accuracy | full sample |  | reference | ✓ |  | 74.1 |  |  |  |  | Table 5, col Explainable AI-assisted, row Risk-identification accuracy, % |
| T2 | T3 | C | Risk-identification accuracy | full sample |  | main | ✓ |  | 88.3 |  |  |  |  | Table 5, col Explainable AI-assisted, row Risk-identification accuracy, % |
| T2 | T2 | C | Risk-identification accuracy | full sample |  | main | ✓ |  | 84.6 |  |  |  |  | Table 5, col AI-assisted, row Risk-identification accuracy, % |
| T2 | T1 | C | Risk-identification accuracy | full sample |  | main | ✓ |  | 80.5 |  |  |  |  | Table 5, col AI-only, row Risk-identification accuracy, % |
| T2 | C |  | Resource-allocation effectiveness | full sample |  | reference | ✓ |  | 71.8 |  |  |  |  | Table 5, col Explainable AI-assisted, row Resource-allocation effectiveness, % |
| T2 | T3 | C | Resource-allocation effectiveness | full sample |  | main | ✓ |  | 85.7 |  |  |  |  | Table 5, col Explainable AI-assisted, row Resource-allocation effectiveness, % |
| T2 | T2 | C | Resource-allocation effectiveness | full sample |  | main | ✓ |  | 81.9 |  |  |  |  | Table 5, col AI-assisted, row Resource-allocation effectiveness, % |
| T2 | T1 | C | Resource-allocation effectiveness | full sample |  | main | ✓ |  | 77.2 |  |  |  |  | Table 5, col AI-only, row Resource-allocation effectiveness, % |
| T2 | C |  | Benchmark agreement | full sample |  | reference | ✓ |  | 73.1 |  |  |  |  | Table 5, col Explainable AI-assisted, row Benchmark agreement, % |
| T2 | T3 | C | Benchmark agreement | full sample |  | main | ✓ |  | 88.0 |  |  |  |  | Table 5, col Explainable AI-assisted, row Benchmark agreement, % |
| T2 | T2 | C | Benchmark agreement | full sample |  | main | ✓ |  | 83.7 |  |  |  |  | Table 5, col AI-assisted, row Benchmark agreement, % |
| T2 | T1 | C | Benchmark agreement | full sample |  | main | ✓ |  | 79.8 |  |  |  |  | Table 5, col AI-only, row Benchmark agreement, % |
| T2 | C |  | Decision confidence | full sample |  | reference | ✓ |  | 3.42 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision confidence, mean (1–5) |
| T2 | T3 | C | Decision confidence | full sample |  | main | ✓ |  | 4.16 |  |  |  |  | Table 5, col Explainable AI-assisted, row Decision confidence, mean (1–5) |
| T2 | T2 | C | Decision confidence | full sample |  | main | ✓ |  | 3.89 |  |  |  |  | Table 5, col AI-assisted, row Decision confidence, mean (1–5) |
| T2 | T1 | C | Decision confidence | full sample |  | main | ✓ |  | 3.71 |  |  |  |  | Table 5, col AI-only, row Decision confidence, mean (1–5) |
| T2 | T1 |  | Recommendation acceptance | full sample |  | reference | ✓ |  | 68.7 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % |
| T2 | T3 | T1 | Recommendation acceptance | full sample |  | main | ✓ |  | 81.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % |
| T2 | T2 |  | Recommendation acceptance | full sample |  | reference | ✓ |  | 76.9 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % |
| T2 | T3 | T2 | Recommendation acceptance | full sample |  | main | ✓ |  | 81.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation acceptance, % |
| T2 | T2 | T1 | Recommendation acceptance | full sample |  | main | ✓ |  | 76.9 |  |  |  |  | Table 6, col AI-assisted, row Recommendation acceptance, % |
| T2 | T1 |  | Verification frequency | full sample |  | reference | ✓ |  | 47.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Verification frequency, % |
| T2 | T3 | T1 | Verification frequency | full sample |  | main | ✓ |  | 72.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Verification frequency, % |
| T2 | T2 |  | Verification frequency | full sample |  | reference | ✓ |  | 61.5 |  |  |  |  | Table 6, col Explainable AI-assisted, row Verification frequency, % |
| T2 | T3 | T2 | Verification frequency | full sample |  | main | ✓ |  | 72.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Verification frequency, % |
| T2 | T2 | T1 | Verification frequency | full sample |  | main | ✓ |  | 61.5 |  |  |  |  | Table 6, col AI-assisted, row Verification frequency, % |
| T2 | T1 |  | Recommendation modification | full sample |  | reference | ✓ |  | 17.3 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation modification, % |
| T2 | T3 | T1 | Recommendation modification | full sample |  | main | ✓ |  | 27.1 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation modification, % |
| T2 | T2 |  | Recommendation modification | full sample |  | reference | ✓ |  | 23.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation modification, % |
| T2 | T3 | T2 | Recommendation modification | full sample |  | main | ✓ |  | 27.1 |  |  |  |  | Table 6, col Explainable AI-assisted, row Recommendation modification, % |
| T2 | T2 | T1 | Recommendation modification | full sample |  | main | ✓ |  | 23.8 |  |  |  |  | Table 6, col AI-assisted, row Recommendation modification, % |
| T2 | T1 |  | Reliance intensity | full sample |  | reference | ✓ |  | 3.44 |  |  |  |  | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) |
| T2 | T3 | T1 | Reliance intensity | full sample |  | main | ✓ |  | 3.96 |  |  |  |  | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) |
| T2 | T2 |  | Reliance intensity | full sample |  | reference | ✓ |  | 3.72 |  |  |  |  | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) |
| T2 | T3 | T2 | Reliance intensity | full sample |  | main | ✓ |  | 3.96 |  |  |  |  | Table 6, col Explainable AI-assisted, row Reliance intensity (1–5) |
| T2 | T2 | T1 | Reliance intensity | full sample |  | main | ✓ |  | 3.72 |  |  |  |  | Table 6, col AI-assisted, row Reliance intensity (1–5) |
| T2 | T1 |  | Overall override rate | full sample |  | reference | ✓ |  | 22.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Overall override rate, % |
| T2 | T3 | T1 | Overall override rate | full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Overall override rate, % |
| T2 | T2 |  | Overall override rate | full sample |  | reference | ✓ |  | 19.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Overall override rate, % |
| T2 | T3 | T2 | Overall override rate | full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Overall override rate, % |
| T2 | T2 | T1 | Overall override rate | full sample |  | main | ✓ |  | 19.4 |  |  |  |  | Table 6, col AI-assisted, row Overall override rate, % |
| T2 | T1 |  | Acceptance of correct AI advice | full sample |  | reference | ✓ |  | 76.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % |
| T2 | T3 | T1 | Acceptance of correct AI advice | full sample |  | main | ✓ |  | 90.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % |
| T2 | T2 |  | Acceptance of correct AI advice | full sample |  | reference | ✓ |  | 84.2 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % |
| T2 | T3 | T2 | Acceptance of correct AI advice | full sample |  | main | ✓ |  | 90.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of correct AI advice, % |
| T2 | T2 | T1 | Acceptance of correct AI advice | full sample |  | main | ✓ |  | 84.2 |  |  |  |  | Table 6, col AI-assisted, row Acceptance of correct AI advice, % |
| T2 | T1 |  | Under-reliance on correct advice | full sample |  | reference | ✓ |  | 23.2 |  |  |  |  | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % |
| T2 | T3 | T1 | Under-reliance on correct advice | full sample |  | main | ✓ |  | 9.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % |
| T2 | T2 |  | Under-reliance on correct advice | full sample |  | reference | ✓ |  | 15.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % |
| T2 | T3 | T2 | Under-reliance on correct advice | full sample |  | main | ✓ |  | 9.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Under-reliance on correct advice, % |
| T2 | T2 | T1 | Under-reliance on correct advice | full sample |  | main | ✓ |  | 15.8 |  |  |  |  | Table 6, col AI-assisted, row Under-reliance on correct advice, % |
| T2 | T1 |  | Acceptance of erroneous AI advice | full sample |  | reference | ✓ |  | 28.7 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % |
| T2 | T3 | T1 | Acceptance of erroneous AI advice | full sample |  | main | ✓ |  | 13.2 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % |
| T2 | T2 |  | Acceptance of erroneous AI advice | full sample |  | reference | ✓ |  | 21.5 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % |
| T2 | T3 | T2 | Acceptance of erroneous AI advice | full sample |  | main | ✓ |  | 13.2 |  |  |  |  | Table 6, col Explainable AI-assisted, row Acceptance of erroneous AI advice, % |
| T2 | T2 | T1 | Acceptance of erroneous AI advice | full sample |  | main | ✓ |  | 21.5 |  |  |  |  | Table 6, col AI-assisted, row Acceptance of erroneous AI advice, % |
| T2 | T1 |  | Corrective override of erroneous advice | full sample |  | reference | ✓ |  | 54.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % |
| T2 | T3 | T1 | Corrective override of erroneous advice | full sample |  | main | ✓ |  | 71.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % |
| T2 | T2 |  | Corrective override of erroneous advice | full sample |  | reference | ✓ |  | 63.7 |  |  |  |  | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % |
| T2 | T3 | T2 | Corrective override of erroneous advice | full sample |  | main | ✓ |  | 71.6 |  |  |  |  | Table 6, col Explainable AI-assisted, row Corrective override of erroneous advice, % |
| T2 | T2 | T1 | Corrective override of erroneous advice | full sample |  | main | ✓ |  | 63.7 |  |  |  |  | Table 6, col AI-assisted, row Corrective override of erroneous advice, % |
| T2 | T1 |  | Accuracy after erroneous AI advice | full sample |  | reference | ✓ |  | 69.4 |  |  |  |  | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % |
| T2 | T3 | T1 | Accuracy after erroneous AI advice | full sample |  | main | ✓ |  | 84.7 |  |  |  |  | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % |
| T2 | T2 |  | Accuracy after erroneous AI advice | full sample |  | reference | ✓ |  | 76.8 |  |  |  |  | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % |
| T2 | T3 | T2 | Accuracy after erroneous AI advice | full sample |  | main | ✓ |  | 84.7 |  |  |  |  | Table 6, col Explainable AI-assisted, row Accuracy after erroneous AI advice, % |
| T2 | T2 | T1 | Accuracy after erroneous AI advice | full sample |  | main | ✓ |  | 76.8 |  |  |  |  | Table 6, col AI-assisted, row Accuracy after erroneous AI advice, % |

### Checks: 17 failing, 48 warnings

- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 23): "Participants evaluated standardized project decision scenarios... Outcomes included accuracy, error rate, consistency"
- **fail** `tasks[1].arms[3].control_type` quote_not_found: quote not found in the PDF text (p. 23): "whereas explainable AI conditions additionally presented decision-relevant explanations such as influential variables, c"
- **fail** `tasks[1].arms[3].n_arm` quote_not_found: quote not found in the PDF text (p. 23): "whereas explainable AI conditions additionally presented decision-relevant explanations such as influential variables, c"
- **fail** `tasks[1].arms[3].arm_description` quote_not_found: quote not found in the PDF text (p. 23): "whereas explainable AI conditions additionally presented decision-relevant explanations such as influential variables, c"
- **fail** `tasks[1].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 24): "presented decision-relevant explanations such as influential variables, confidence information, visual summaries"
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 82.1 does not appear in its quote
- **fail** `tasks[1].results[11].stats:sd` number_not_in_quote: sd = 8.0 does not appear in its quote
- **fail** `estimates[est_accpt_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 0, column 4): est_accpt_expl_vs_ai, est_accpt_expl_vs_conv
- **fail** `estimates[est_verif_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 1, column 4): est_verif_expl_vs_ai, est_verif_expl_vs_conv
- **fail** `estimates[est_modif_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 4): est_modif_expl_vs_ai, est_modif_expl_vs_conv
- **fail** `estimates[est_relyint_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 3, column 4): est_relyint_expl_vs_ai, est_relyint_expl_vs_conv
- **fail** `estimates[est_overr_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 4, column 4): est_overr_expl_vs_ai, est_overr_expl_vs_conv
- **fail** `estimates[est_acc_corr_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 5, column 4): est_acc_corr_expl_vs_ai, est_acc_corr_expl_vs_conv
- **fail** `estimates[est_underrely_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 6, column 4): est_underrely_expl_vs_ai, est_underrely_expl_vs_conv
- **fail** `estimates[est_acc_err_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 7, column 4): est_acc_err_expl_vs_ai, est_acc_err_expl_vs_conv
- **fail** `estimates[est_corr_ov_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 8, column 4): est_corr_ov_expl_vs_ai, est_corr_ov_expl_vs_conv
- **fail** `estimates[est_acc_aft_err_expl_vs_ai]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 9, column 4): est_acc_aft_err_expl_vs_ai, est_acc_aft_err_expl_vs_conv
- **warn** `estimates[est_acc_expl_vs_hum_diff]` number_not_in_source_row: mean_ref = 73.8 is not in the cited row “Explainable AI vs. human-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_hum_diff]` number_not_in_source_row: sd_ref = 9.4 is not in the cited row “Explainable AI vs. human-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_hum_d]` number_not_in_source_row: mean_ref = 73.8 is not in the cited row “Explainable AI vs. human-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_hum_d]` number_not_in_source_row: sd_ref = 9.4 is not in the cited row “Explainable AI vs. human-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_ai_diff]` number_not_in_source_row: mean_ref = 79.3 is not in the cited row “Explainable AI vs. AI-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_ai_diff]` number_not_in_source_row: sd_ref = 8.6 is not in the cited row “Explainable AI vs. AI-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_ai_d]` number_not_in_source_row: mean_ref = 79.3 is not in the cited row “Explainable AI vs. AI-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_ai_d]` number_not_in_source_row: sd_ref = 8.6 is not in the cited row “Explainable AI vs. AI-only” nor its SE row
- **warn** `estimates[est_acc_expl_vs_conv_diff]` number_not_in_source_row: mean_ref = 82.1 is not in the cited row “Explainable AI vs. AI-assisted” nor its SE row
- **warn** `estimates[est_acc_expl_vs_conv_diff]` number_not_in_source_row: sd_ref = 8.0 is not in the cited row “Explainable AI vs. AI-assisted” nor its SE row
- **warn** `estimates[est_acc_expl_vs_conv_d]` number_not_in_source_row: mean_ref = 82.1 is not in the cited row “Explainable AI vs. AI-assisted” nor its SE row
- **warn** `estimates[est_acc_expl_vs_conv_d]` number_not_in_source_row: sd_ref = 8.0 is not in the cited row “Explainable AI vs. AI-assisted” nor its SE row
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Human-only” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Human-only” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “AI-only” of Table 6 is never cited although the panel is in use
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_under_rely
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_verify
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_corr_over
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_acc_after_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_acc_correct
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_acc_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_accept
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_acc
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_rely_int
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_modif
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O_over_rate
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_under_rely
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_verify
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_corr_over
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_acc_after_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_acc_correct
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_acc_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_accept
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_acc
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_rely_int
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_modif
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O_over_rate
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_under_rely
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_verify
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_corr_over
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_acc_after_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_acc_correct
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_acc_err
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_accept
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_rely_int
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_acc_mean
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_modif
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_over_rate

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 36 of 36
- estimands: 62 in both runs, 0 only here, 0 only in r2
- estimates: 66 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 40/40
- design cells over 0 runs and the primary: 57 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'online_rct' by 2 of 3 readings; also other (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 11 (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
