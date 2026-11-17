# The abstract's claims — Does a general-purpose large language model improve physicians’ clinical reasoning? (a3204a47fc83)

Two calls run 2026-11-17 13:00 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,291 input and 5,577 output tokens, about $0.08. The abstract as printed in the PDF (p. 4, anchored); the introduction pp. 4–8 (2,853 characters, ending at heading: Table 1. Baseline Characteristics   11), 23 sentences.

12 sentences, 6 results: 1 with a number, 5 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 3 consistent, 1 partial, 1 none; 3/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | This paper investigates whether access to a general-purpose large language model (LLM) improves physicians’ clinical reasoning across diverse healthcare contexts, as well as the possible implications of using an LLM in healthcare settings. |  |  |  |  |  |  |
| A2 | result | Using a randomized controlled trial with 249 physicians in Indonesia, Kenya, and the Netherlands, the study finds that LLM access enhances performance on standardized clinical vignettes in all three countries. |  |  | E1_main, E14_main, E30_main | consistent |  |  (note: Mixes method and finding. Sample size and country count are excluded from numbers as per instructions.) |
| A3 | result | The magnitude of improvement varies, with the largest gains observed in Kenya (+18%), followed by Indonesia (+10.7%) and the Netherlands (+7.2%). | +18%, +10.7%, +7.2% |  | E1_main, E14_main, E30_main | exact | 18% (abstract): exact in E1_main.text_quote; 10.7% (abstract): exact in E1_main.effect_reported; 7.2% (abstract): exact in E1_main.text_quote | 18% in E14_main, 10.7% in E1_main, and 7.2% in E30_main (note: The provided introduction text consists entirely of author affiliations and table of contents, so no findings are restated in prose.) |
| A4 | result | The results, however, reveal substantial heterogeneity. |  |  | E7_main, E23_main, E36_main, E41_main, E42_main, E43_main | consistent |  |  |
| A5 | result | Performance distributions overlap, and some physicians with LLM access perform worse than those without, indicating that access alone does not guarantee improvement. |  |  | E5_main, E6_main, E21_main, E22_main, E34_main, E35_main | partial |  | The record includes dispersion metrics (such as Min-Max and Inter-quartile ranges) that reflect overlapping distributions, but it does not explicitly estimate the proportion of treated physicians who performed worse than control physicians. |
| A6 | result | Higher usage is associated with better outcomes, and less specialized physicians appear to benefit more, implying that LLMs may help reduce skill gaps. |  |  | E2_main, E15_main, E18_main, E19_main, E31_main | consistent |  |  (note: Mixes a finding with its interpretation.) |
| A7 | implication | Importantly, the findings emphasize that LLMs function as complements rather than substitutes for clinical expertise. |  |  |  |  |  |  |
| A8 | result | However, the study identifies important risks, including automation bias, hallucinations, and context misalignment, underscoring the importance of careful integration, training, and governance. |  |  |  | none |  | The record contains outcomes related to vignette scores and survey responses on AI perceptions, but no estimates measuring automation bias, hallucinations, or context misalignment. (note: Identifies empirical risks in the study, mixing a finding with its implication.) |
| A9 | implication | The paper concludes that while LLMs can enhance clinical reasoning, their effectiveness depends critically on how they are implemented within healthcare systems. |  |  |  |  |  |  |
| A10 | implication | The paper recommends that policymakers prioritize structured integration of LLMs as decision-support tools, combined with targeted training, local validation, and safeguards against automation bias rather than relying on access alone. |  |  |  |  |  |  |
| A11 | implication | It also emphasizes the need for investment in infrastructure, continuous monitoring, clear liability frameworks, and inclusive governance to ensure equitable, safe, and context-appropriate deployment. |  |  |  |  |  |  |
| A12 | implication | It argues for the importance of social dialogue in managing the process. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Performance distributions overlap, and some physicians with LLM access perform worse than those without, indicating that access alone does not guarantee improvement.” — The record includes dispersion metrics (such as Min-Max and Inter-quartile ranges) that reflect overlapping distributions, but it does not explicitly estimate the proportion of treated physicians who performed worse than control physicians.
- **A8** (none): “However, the study identifies important risks, including automation bias, hallucinations, and context misalignment, underscoring the importance of careful integration, training, and governance.” — The record contains outcomes related to vignette scores and survey responses on AI perceptions, but no estimates measuring automation bias, hallucinations, or context misalignment.

## Main estimates no claim rests on

- E4_main: In Clinical vignettes (Indonesia), Indonesia Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians — None (text)
- E13_main: In Clinical vignettes (Indonesia), Indonesia Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample — None (text)
- E17_main: In Clinical vignettes (Kenya), Kenya Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians — None (text)
- E29_main: In Clinical vignettes (Kenya), Kenya Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample — None (text)
- E33_main: In Clinical vignettes (Netherlands), Netherlands Control versus LLM Alone (Zero-shot) on Percent correct score per vignette, for Highest scoring physicians — None (text)
- E40_main: In Clinical vignettes (Netherlands), Netherlands Intervention versus No Comparison on Percentage of steps per vignette for which the participant made use of the LLM, for Full sample — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Percent correct score per vignette | 10.7% | A2, A3 |
| E14_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Full s | 18% | A2, A3 |
| E30_main | main | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Percent correct score per vi | 7.2% | A2, A3 |
| E7_main | main | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Standard deviation of scores, for  |  | A4 |
| E23_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Standard deviation of scores, for Full sample |  | A4 |
| E36_main | main | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Standard deviation of scores |  | A4 |
| E41_main | main | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vig | 7.3% | A4 |
| E42_main | main | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vig | -3.5% | A4 |
| E43_main | main | In Clinical vignettes (Pooled cross-country), Pooled Intervention versus Pooled Control on Percent correct score per vig | -10.8% | A4 |
| E5_main | main | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Inter-quartile Range (IQR) of scor |  | A5 |
| E6_main | main | In Clinical vignettes (Indonesia), Indonesia Intervention versus Indonesia Control on Difference between the lowest and  |  | A5 |
| E21_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Inter-quartile Range (IQR) of scores, for Full |  | A5 |
| E22_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Difference between the lowest and highest scor |  | A5 |
| E34_main | main | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Inter-quartile Range (IQR) o |  | A5 |
| E35_main | main | In Clinical vignettes (Netherlands), Netherlands Intervention versus Netherlands Control on Difference between the lowes |  | A5 |
| E2_main | main | In Clinical vignettes (Indonesia), High Usage (Indonesia) versus Low Usage (Indonesia) on Percent correct score per vign | 16.1% | A6 |
| E15_main | main | In Clinical vignettes (Kenya), High Usage (Kenya) versus Low Usage (Kenya) on Percent correct score per vignette, for Fu | 8.4% | A6 |
| E18_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Intern | 10.7 | A6 |
| E19_main | main | In Clinical vignettes (Kenya), Kenya Intervention versus Kenya Control on Percent correct score per vignette, for Other  | 20.4 | A6 |
| E31_main | main | In Clinical vignettes (Netherlands), High Usage (Netherlands) versus Low Usage (Netherlands) on Percent correct score pe | 7.5% | A6 |
