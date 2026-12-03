# The abstract's claims — Can large language models help predict results from a complex behavioural science study? (nd2cccafc2d0)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,613 input and 3,472 output tokens, about $0.05. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (9,398 characters, ending at heading: 2. Results), 48 sentences.

6 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 1 exact, 1 consistent, 0 partial, 0 none; 4/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | We tested whether large language models (LLMs) can help predict results from a complex behavioural science experiment. |  |  |  |  |  |  |
| A2 | method | In study 1, we investigated the performance of the widely used LLMs GPT-3.5 and GPT-4 in forecasting the empirical findings of a large-scale experimental study of emotions, gender, and social perceptions. |  |  |  |  |  |  |
| A3 | result | We found that GPT-4, but not GPT-3.5, matched the performance of a cohort of 119 human experts, with correlations of 0.89 (GPT-4), 0.07 (GPT-3.5) and 0.87 (human experts) between aggregated forecasts and realized effect sizes. | 0.89, 0.07, 0.87 | I32 (p. 2): “The anger expression study contains a forecasting component, where effect size forecasts were elicited from a cohort of researchers ( n = 119) through an incentivized survey (see Supplement 17” I34 (p. 3): “This cohort was able to anticipate the replication results, in that forecasted and observed effect sizes were statistically significantly positively correlated (r = 0.87).” | E8, E10 | exact | 0.89 (abstract): exact in E10.mean_treat; 0.07 (abstract): exact in E8.mean_treat; 0.87 (abstract): exact in E8.mean_ref; 119 (I32): not printed; 17 (I32): not printed; 0.87 (I34): exact in E8.mean_ref | The claim's stated correlations of 0.89 (GPT-4), 0.07 (GPT-3.5), and 0.87 (human experts) match the treated and reference means in estimates E8 and E10. (note: The introduction states the baseline result for human experts, but does not report the findings regarding the LLMs.) |
| A4 | result | In study 2, providing participants from a university subject pool the opportunity to query a GPT-4 powered chatbot significantly increased the accuracy of their forecasts. |  |  | E11, E12 | consistent |  |  |
| A5 | implication | Results indicate promise for artificial intelligence (AI) to help anticipate—at scale and minimal cost—which claims about human behaviour will find empirical support and which ones will not. |  |  |  |  |  |  |
| A6 | other | Our discussion focuses on avenues for human–AI collaboration in science. |  |  |  |  |  |  |

## Main estimates no claim rests on

- E1: In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared errors of individual forecasts. — None (Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-3.5 (43 valid runs))
- E2: In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlations with observed effects of individual forecasts. — None (Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-3.5 (43 valid runs))
- E3: In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared errors of individual forecasts. — None (Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs))
- E4: In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlations with observed effects of individual forecasts. — None (Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs))
- E5: In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Average squared errors of individual forecasts. — None (Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs))
- E6: In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Correlations with observed effects of individual forecasts. — None (Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs))
- E7: In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared error of aggregated forecasts. — None (Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-3.5)
- E9: In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared error of aggregated forecasts. — None (Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-4)
- E13: In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Average squared errors of individual forecasts. — None (Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107))
- E14: In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Correlations with observed effects of individual forecasts. — None (Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107))
- E15: In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (average squared errors). — None (text)
- E16: In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (correlations). — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E8 | main | In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlation of aggregated forecasts. |  | A3 |
| E10 | main | In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlation of aggregated forecasts. |  | A3 |
| E11 | main | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Average squared err |  | A4 |
| E12 | main | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Correlations with o |  | A4 |
