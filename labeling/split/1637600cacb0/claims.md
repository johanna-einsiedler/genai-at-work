# The abstract's claims — Impact of LLM assistance on physician decision-making: a multi-country randomized controlled trial (1637600cacb0)

Two calls run 2026-11-30 23:23 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,751 input and 7,730 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (5,063 characters, ending at heading: 2 Results), 25 sentences.

10 sentences, 4 results: 1 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 2 consistent, 1 partial, 0 none; 3/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Disparities in the quality of healthcare persist globally, with poor-quality care contributing significantly to preventable mortality, particularly in low- and middle-income countries. |  |  |  |  |  |  |
| A2 | background | While digital technologies, including generative artificial intelligence (AI), hold promise for improving clinical decision-making, their global effectiveness and potential to mitigate cross-country variation remain underexplored. |  |  |  |  |  |  |
| A3 | method | We conducted a parallel-group randomized controlled trial across three economically diverse countries—Indonesia, Kenya, and the Netherlands—to evaluate the impact of large language model (LLM) access on physician performance using standardized clinical vignettes. | three |  |  |  |  |  |
| A4 | method | Physicians (N=249) were randomly assigned to either a control group or an intervention group with access to GPT-4o. | 249 |  |  |  |  |  |
| A5 | result | Results showed that LLM access significantly improved clinical performance, with the largest effect in Kenya (18%, 95% CI: 12.7 to 23.2, p <0.001), followed by Indonesia (10.7%, 95% CI: 5.7 to 15.7, p <0.001) and the Netherlands (7.2%, 95% CI: 3.7 to 10.7, p <0.001). | 18%, 10.7%, 7.2% |  | E1_main, E2_main, E3_main | exact | 18% (abstract): exact in E1_main.text_quote; 10.7% (abstract): exact in E1_main.effect_reported; 7.2% (abstract): exact in E1_main.text_quote | 18% in E2_main, 10.7% in E1_main, and 7.2% in E3_main |
| A6 | result | Notably, LLM access reduced cross-country performance disparities, particularly between Kenya and the Netherlands. |  |  | E6_main, E7_main, E8_main | consistent |  |  |
| A7 | result | However, distributional effects varied, with increased score dispersion in Indonesia and reduced variation in Kenya. |  |  | E12_levels, E13_levels, E15_levels, E16_levels | consistent |  |  |
| A8 | result | Higher LLM usage was associated with greater performance gains, though some physicians without access outperformed those with access, suggesting that effective use depends on individual engagement. |  |  | E9_main, E10_main, E11_main | partial |  | The record shows greater performance gains with higher LLM usage, but lacks estimates directly showing physicians without access outperforming those with access. |
| A9 | implication | Our findings demonstrate that LLMs can enhance clinical performance across diverse settings while potentially narrowing global inequalities in care quality. |  |  |  |  |  |  |
| A10 | implication | Further research should explore mechanisms of effective LLM integration and long-term impacts on real-world clinical practice. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “Higher LLM usage was associated with greater performance gains, though some physicians without access outperformed those with access, suggesting that effective use depends on individual engagement.” — The record shows greater performance gains with higher LLM usage, but lacks estimates directly showing physicians without access outperforming those with access.

## Main estimates no claim rests on

- E4_main: In T1, T1 versus C1 on O1, for internal medicine — 10.6% (text)
- E5_main: In T1, T1 versus C1 on O1, for non-internal medicine — 20.5% (text)
- E14_levels: In T1, T1 versus C1 on O2, for Netherlands — None (text)
- E17_levels: In T1, T1 versus C1 on O3, for Netherlands — None (Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD))
- E18_levels: In T1, T1 versus C1 on O4, for Indonesia — None (Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max))
- E19_levels: In T1, T1 versus C1 on O4, for Kenya — None (Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max))
- E20_levels: In T1, T1 versus C1 on O4, for Netherlands — None (Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In T1, T1 versus C1 on O1, for Indonesia | 10.7(5.7-15.7), p<0.001 | A5 |
| E2_main | main | In T1, T1 versus C1 on O1, for Kenya | 18(12.7-23.2), p<0.001 | A5 |
| E3_main | main | In T1, T1 versus C1 on O1, for Netherlands | 7.2(3.7-10.7), p<0.001 | A5 |
| E6_main | main | In T1, T1 versus C1 on O1, for Indonesia vs Kenya | 7.3(0.1-14.5),p=0.05 | A6 |
| E7_main | main | In T1, T1 versus C1 on O1, for Indonesia vs Netherlands | -3.5(-9.6-2.5),p=0.25 | A6 |
| E8_main | main | In T1, T1 versus C1 on O1, for Kenya vs Netherlands | -10.8(-17- -4.6),p <0.001 | A6 |
| E12_levels | main | In T1, T1 versus C1 on O2, for Indonesia |  | A7 |
| E13_levels | main | In T1, T1 versus C1 on O2, for Kenya |  | A7 |
| E15_levels | main | In T1, T1 versus C1 on O3, for Indonesia |  | A7 |
| E16_levels | main | In T1, T1 versus C1 on O3, for Kenya |  | A7 |
| E9_main | main | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Indonesia | 16.1(9.6-22.5), p<0.001 | A8 |
| E10_main | main | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Kenya | 8.4(1.1-15.6), p0.03 | A8 |
| E11_main | main | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Netherlands | 7.5(1.6-13.3), p0.01 | A8 |
