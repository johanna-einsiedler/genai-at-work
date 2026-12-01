# The abstract's claims — AI-generated Summaries in Prediction Markets (314cd69f95f4)

Two calls run 2026-11-30 23:24 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,412 input and 8,675 output tokens, about $0.13. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–8 (14,367 characters, ending at heading: 2. Related Literature), 78 sentences.

11 sentences, 4 results: 0 with a number, 4 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 1 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Prediction markets rely on diverse participants’ informational inputs to aggregate dispersed information into accurate collective forecasts. |  |  |  |  |  |  |
| A2 | background | To reduce barriers to market participation, leading prediction market platforms have recently begun integrating AI -generated summaries (AIGS) that synthesize contextual information and market-relevant news. |  |  |  |  |  |  |
| A3 | background | Because information is critical to the functioning of prediction markets, the emergence of AIGS as a new channel for delivering market-relevant information may reshape both how users access and process information and how markets aggregate dispersed information. |  |  |  |  |  |  |
| A4 | background | Yet, despite the growing adoption of AIGS, little is known about its broader implications for prediction markets. |  |  |  |  |  |  |
| A5 | method | To address this gap , we leverage Polymarket’s introduction of AIGS to examine its impact on individual trading behavior and market forecasting performance. |  |  |  |  |  |  |
| A6 | result | We find that AIGS significantly increases individual participation and makes users more likely to trade in the direction suggested by AIGS . |  | I31 (p. 5): “Our results show that the introduction of AIGS significantly increases user participation across all three dimensions, including trade frequency, total trading amount, and the breadth of markets in which users participate.” I36 (p. 5): “Specifically, we examine whether AIGS influences the direction of users’ trades and find that , after the introduction of AIGS, users become more likely to trade in the direction indicated by AIGS and less likely to trade against it.” | E1_1, E2_1, E3_1, E16_1, E17_1, E18_1, E19_1, E20_1, E21_1 | consistent | three (I31): not printed |  |
| A7 | result | These behavioral changes characterize what we refer to as the AI herding effect : exposure to AI -generated summaries increases individuals’ tendency to rely on them when forming judgments and making decisions. |  | I38 (p. 5): “To account for both the increase in participation and the observed directional trading behavior, we propose the AI herding effect, whereby exposure to AI -generated summaries increases individual s’ tendency to rely on them when forming judgments and making decisions, rather than relying on their own independent assessments .” |  | none |  | a qualitative statement defining and characterizing the observed behavioral changes as the 'AI herding effect' rather than an independent empirical estimate |
| A8 | result | Our laboratory experiment provides further evidence for this effect and sheds light on its underlying mechanism, showing that AIGS increases trading participation by reducing information acquisition and processing costs while shifting participants’ beliefs toward the direction conveyed by the AIGS. |  | I44 (p. 6): “The experimental results show that the presence of AIGS increases both participants’ likelihood of trading and the amount they invest , consistent with our main findings .” I45 (p. 6): “We then directly measur e participants’ information acquisition and processing costs using the time they spend reviewing market-relevant news and find that they mediate the impact of AIGS on trading participation.” I46 (p. 6): “In addition, we find that the presence of AIGS leads participants to update their beliefs toward the direction conveyed by the AIGS.” I47 (p. 6): “These findings suggest that AIGS not only increases participation by reducing information acquisition and processing costs but also shapes individual beliefs toward AI-provided information, providing further support for the proposed AI herding effect.” | E30_1, E31_1, E32_1, E33_1 | partial |  | the record contains the estimates for the changes in trading participation, time spent reviewing news, and beliefs, but lacks the formal mediation estimate demonstrating that information costs mediate the impact on participation |
| A9 | result | At the market level, we find that AIGS reduces prediction accuracy and market efficiency . |  | I64 (p. 7): “Our results show that AIGS significantly reduces both prediction accuracy and market efficiency, suggesting that after the introduction of AIGS, market prices become less accurate in forecasting realized outcomes and deviate further from efficient price dynamics .” | E34_1, E35_1, E38_1, E39_1 | consistent |  |  |
| A10 | implication | Taken together, these findings suggest that the introduction of AIGS presents a double-edged sword: while it makes prediction markets more accessible, it may unexpectedly harm the core function of prediction markets by undermining collective information aggregation. |  |  |  |  |  |  |
| A11 | other | These findings contribute to the emerging literature on generative AI and collective intelligence by revealing how AI -generated information can affect information aggregation on digital platforms. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (none): “These behavioral changes characterize what we refer to as the AI herding effect : exposure to AI -generated summaries increases individuals’ tendency to rely on them when forming judgments and making decisions.” — a qualitative statement defining and characterizing the observed behavioral changes as the 'AI herding effect' rather than an independent empirical estimate
- **A8** (partial): “Our laboratory experiment provides further evidence for this effect and sheds light on its underlying mechanism, showing that AIGS increases trading participation by reducing information acquisition and processing costs while shifting participants’ beliefs toward the direction conveyed by the AIGS.” — the record contains the estimates for the changes in trading participation, time spent reviewing news, and beliefs, but lacks the formal mediation estimate demonstrating that information costs mediate the impact on participation

## Main estimates no claim rests on

- E4_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Donut RDiT sample. — 0.064*** (Table 3, col (1), row AfterAIGS)
- E5_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Donut RDiT sample. — 0.153*** (Table 3, col (2), row AfterAIGS)
- E6_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Donut RDiT sample. — 0.062*** (Table 3, col (3), row AfterAIGS)
- E7_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Augmented local linear sample. — 0.099*** (Table 4, col (1), row AfterAIGS)
- E8_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Augmented local linear sample. — 0.329*** (Table 4, col (2), row AfterAIGS)
- E9_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Augmented local linear sample. — 0.076*** (Table 4, col (3), row AfterAIGS)
- E10_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Without election-related events. — 0.104*** (Table 5, col (1), row AfterAIGS)
- E11_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Without election-related events. — 0.296*** (Table 5, col (2), row AfterAIGS)
- E12_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Without election-related events. — 0.091*** (Table 5, col (3), row AfterAIGS)
- E13_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Alternative bandwidth. — 0.092*** (Table C.1, col (1), row AfterAIGS)
- E14_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Alternative bandwidth. — 0.305*** (Table C.1, col (2), row AfterAIGS)
- E15_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Alternative bandwidth. — 0.072*** (Table C.1, col (3), row AfterAIGS)
- E22_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Experienced Categories. — 0.047*** (Table B.1, col (1), row AfterAIGS)
- E23_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Experienced Categories. — 0.139*** (Table B.1, col (2), row AfterAIGS)
- E24_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Experienced Categories. — 0.042*** (Table B.1, col (3), row AfterAIGS)
- E25_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for New Categories. — 0.031*** (Table B.1, col (4), row AfterAIGS)
- E26_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for New Categories. — 0.085*** (Table B.1, col (5), row AfterAIGS)
- E27_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for New Categories. — 0.026*** (Table B.1, col (6), row AfterAIGS)
- E28_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Prediction accuracy. — 0.049*** (Table D.1, col (1), row AfterAIGS)
- E29_1: In Polymarket user trading, post-AIGS versus pre-AIGS on Trading profit. — -27.51 (Table D.1, col (2), row AfterAIGS)
- E36_1: In Market-level forecasting, Polymarket versus Kalshi on Number of trades (market level). — 0.408*** (Table E.1, col (1), row AfterAIGS×Treat)
- E37_1: In Market-level forecasting, Polymarket versus Kalshi on Trading volume (market level). — 0.495*** (Table E.1, col (2), row AfterAIGS×Treat)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades. | 0.065*** | A6 |
| E2_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount. | 0.177*** | A6 |
| E3_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded. | 0.057*** | A6 |
| E16_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.7/0.3. | 0.056*** | A6 |
| E17_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.8/0.2. | 0.043*** | A6 |
| E18_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.9/0.1. | 0.033*** | A6 |
| E19_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.7/0.3. | -0.031*** | A6 |
| E20_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.8/0.2. | -0.046*** | A6 |
| E21_1 | main | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.9/0.1. | -0.046*** | A6 |
| E30_1 | main | In Laboratory prediction task, Treatment condition versus Control condition on Choice to trade. | 0.077 | A8 |
| E31_1 | main | In Laboratory prediction task, Treatment condition versus Control condition on Trading amount. | 0.100 | A8 |
| E32_1 | main | In Laboratory prediction task, Treatment condition versus Control condition on Time spent reviewing news. | -0.850 | A8 |
| E33_1 | main | In Laboratory prediction task, Treatment condition versus Control condition on Shift in beliefs toward AIGS direction. | 5.288 | A8 |
| E34_1 | main | In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level). | 0.026*** | A9 |
| E35_1 | main | In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency. | 0.078*** | A9 |
| E38_1 | main | In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level), for matched sample of compa | 0.056** | A9 |
| E39_1 | main | In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency, for matched sample of comparable ma | 0.075*** | A9 |
