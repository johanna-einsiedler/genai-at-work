# The abstract's claims — Human–AI Collaboration in Accounting: A Quantitative Analysis of Generative AI's Effects on Professional Judgement, Decision-Making, and Financial Reporting Quality (nd4b011c158b)

Two calls run 2026-12-03 16:00 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,846 input and 6,108 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (4,941 characters, ending at heading: Literature Review), 27 sentences.

9 sentences, 3 results: 3 with a number, 0 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 2 exact, 0 consistent, 1 partial, 0 none; 7/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Even though generative artificial intelligence (GenAI) is increasingly impacting accounting practice, evidence on its impact on accounting professional judgme nt, decision making and financial reporting quality is sparse and unevenly distributed. |  |  |  |  |  |  |
| A2 | method | The study uses a quantitative cross sectional survey design with archival information at the firm level to understand the effects of human -AI collaboration using GenAI on these fundamental professional outcomes. |  |  |  |  |  |  |
| A3 | method | In the context of Human –AI Teaming Theory, Cognitive Load Theory, and Task –Technology Fit, we test four hypotheses on a sample of 277 professional accountants and 1,896 firm -month observations from 79 small and m id-sized firms using ordinary least squares regression, moderated regression and structural equation modelling. | four, 277, 1,896, 79 |  |  |  |  |  |
| A4 | result | Findings show that using GenAI can significantly impact financial reporting quality, with a 12% increase in granularity of the general ledger (β = 0.912, ―p‖ <.01) and a 7.5-day decrease in close time for monthly financial reports (β = −7.52, ―p‖ <.001). | 12%, 0.912, .01, 7.5-day, −7.52, .001 |  | est_10_1, est_11_1 | partial | 12% (abstract): exact in est_10_1.text_quote; 0.912 (abstract): exact in est_10_1.effect_reported; 7.5 (abstract): exact in est_11_1.text_quote; −7.52 (abstract): exact in est_11_1.effect_reported | The values 0.912 and -7.52 are printed in est_10_1 and est_11_1, but the 12% increase is a computed quantity not printed in the record. ⚑ every stated number printed, but not called exact |
| A5 | result | However, the relationship between the quality of professional judgement and GenAI use is negatively moderated by automation bias (β = −0.34, ―p‖ < .01), meaning that the higher the automation bias, the lower the professional scepticism. | −0.34, .01 |  | est_4_1 | exact | −0.34 (abstract): exact in est_4_1.effect_reported | -0.34 is printed in est_4_1. |
| A6 | result | In addition, the positive correlation between augmentation -oriented collaboration and decision -making quality (β = 0.41, < .001) and the lack of correlation between the substitution -oriented collaboration and decision making quality (β = 0.07, ―p‖ = .484). | 0.41, .001, 0.07, .484 |  | est_5_1, est_6_1 | exact | 0.41 (abstract): exact in est_5_1.effect_reported; 0.07 (abstract): exact in est_6_1.effect_reported | 0.41 and 0.07 are printed in est_5_1 and est_6_1. (note: Sentence is grammatically incomplete.) |
| A7 | method | The main findings are substantiated with robustness checks based on propensity score matching and instrumental variable estimation. |  |  |  |  |  |  |
| A8 | implication | The results indicate that the u se of GenAI in accounting depends on the way humans and AI work together and on the human practice of professional scepticism. |  |  |  |  |  |  |
| A9 | other | Accounting implications are considered, along with education and regulatory implications. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “Findings show that using GenAI can significantly impact financial reporting quality, with a 12% increase in granularity of the general ledger (β = 0.912, ―p‖ <.01) and a 7.5-day decrease in close time for monthly financial reports (β = −7.52, ―p‖ <.001).” — The values 0.912 and -7.52 are printed in est_10_1 and est_11_1, but the 12% increase is a computed quantity not printed in the record.

## Main estimates no claim rests on

- est_1_1: In Task_1, T1 versus C1 on professional_judgement_quality. — 0.21* (Table 11, col β, row Total effect (GenAI → PJQ))
- est_2_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias. — 0.28 (text)
- est_3_1: In Task_1, T1 versus C1 on professional_judgement_quality, for high automation bias. — −0.06 (text)
- est_7_1: In Task_1, T1 versus C1 on professional_scepticism. — 0.24** (Table 11, col β, row GenAI → Scepticism)
- est_8_1: In Task_1, T1 versus C1 on augmentation_mode. — 0.45*** (Table 7, col β, row GenAI Usage → Augmentation)
- est_9_1: In Task_1, T1 versus C1 on substitution_mode. — 0.31** (Table 7, col β, row GenAI Usage → Substitution)
- est_12_1: In Task_2, T4 versus C2 on general_ledger_granularity, for higher augmentation mode vs lower augmentation mode. — 0.29** (Table 8, col Β, row GenAI × Augmentation)
- est_13_1: In Task_2, T4 versus C2 on reporting_timeliness, for higher augmentation mode vs lower augmentation mode. — −2.14† (Table 8, col β, row GenAI × Augmentation)
- est_14_1: In Task_2, T4 versus C2 on general_ledger_granularity, for higher substitution mode vs lower substitution mode. — 0.04 (Table 8, col Β, row GenAI × Substitution)
- est_15_1: In Task_2, T4 versus C2 on reporting_timeliness, for higher substitution mode vs lower substitution mode. — 0.87 (Table 8, col β, row GenAI × Substitution)
- est_16_1: In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four. — 1.14** (Table 12, col General Ledger Granularity (β), row Big Four (n = 89))
- est_17_1: In Task_2, T4 versus C2 on general_ledger_granularity, for Non-Big Four. — 0.62* (Table 12, col General Ledger Granularity (β), row Non-Big Four (n = 188))
- est_18_1: In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four vs Non-Big Four. — None (Table 12, col General Ledger Granularity (β), row Chow test F = 4.87, p = .028)
- est_19_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Big Four). — −0.28* (Table 12, col Automation Bias Moderation (β), row Big Four (n = 89))
- est_20_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Non-Big Four). — −0.37** (Table 12, col Automation Bias Moderation (β), row Non-Big Four (n = 188))
- est_21_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Experienced). — −0.19 (Table 12, col Automation Bias Moderation (β), row Experienced (≥ 10 years; n = 148))
- est_22_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced). — −0.41** (Table 12, col Automation Bias Moderation (β), row Less experienced (< 10 years; n = 129))
- est_23_1: In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced vs Experienced). — None (Table 12, col Automation Bias Moderation (β), row Chow test)
- est_24_1: In Task_1, T1 versus C1 on automation_bias. — .22** (Table 4, col 1, row 2. Automation Bias)
- est_25_1: In Task_1, T1 versus C1 on financial_reporting_quality_survey. — .34** (Table 4, col 1, row 8. Financial Reporting Quality)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_10_1 | main | In Task_2, T4 versus C2 on general_ledger_granularity. | 0.912** | A4 |
| est_11_1 | main | In Task_2, T4 versus C2 on reporting_timeliness. | −7.52*** | A4 |
| est_4_1 | main | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias. | −0.34** | A5 |
| est_5_1 | main | In Task_1, T2 versus C1 on decision_making_quality. | 0.41*** | A6 |
| est_6_1 | main | In Task_1, T3 versus C1 on decision_making_quality. | 0.07 | A6 |
