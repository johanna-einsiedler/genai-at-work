# Split extraction, a trial — AI-generated Summaries in Prediction Markets (314cd69f95f4)

Four passes run 2026-11-17 23:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 133,447 input and 90,951 output tokens, about $1.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | User participation and trading behavior on Polymarket | An observational study of existing users on Polymarket examining the impact of the platform-wide introduction of AI-generated summaries on their trading activity, participation breadth, directional trading, and prediction accuracy using a regression discontinuity in time design. | 6,967 users on Polymarket | p. 13 ✓ “The final sample consists of 6,967 users. For each user, our dataset records a unique user ID and the user’s full trading history.” |
| T2 | Laboratory experiment on prediction tasks | A controlled laboratory experiment where participants complete prediction tasks based on real-world events, randomly assigned to receive either an AI-generated summary alongside news articles or news articles alone. | 120 university students | p. 24 ✓ “We recruit 120 students (55 females, Mage = 21.82, SDage = 2.12) from a large university to participate in the laboratory experiment.” |
| T3 | Market-level prediction accuracy and efficiency | A market-level difference-in-differences analysis comparing prediction markets on Polymarket (treated with AI-generated summaries) against comparable markets on Kalshi (control platform without the AI feature) to evaluate information aggregation. | 2,992 prediction markets across Polymarket and Kalshi | p. 30 ✓ “The final sample consists of 2,992 markets, with 1,076 treated markets and 1,916 control markets.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-AIGS | No AI summaries available on the trading interface | 6,967 users with at least one trade during the observation period | 6967 | p. 13 ✓ “The final sample consists of 6,967 users.” | p. 12 ✓ “Our analyses cover an observation period from June 10 to October 20, 2024, 9 weeks before and 9 weeks after the introduction of AIGS.” |
| T1 | T1 |  |  | Post-AIGS | AI-generated summaries of market-relevant news and information directly on the trading interface | 6,967 users with at least one trade during the observation period | 6967 | p. 13 ✓ “The final sample consists of 6,967 users.” | p. 11 ✓ “On August 12, 2024, Polymarket began integrating AI-generated news summaries directly into the trading interface as shown in Figure 1” |
| C2 | T2 | yes | no_ai_concurrent | Control condition | Identical news articles without AIGS | Students randomly assigned to the control condition |  |  | p. 25 ✓ “Participants in the control condition view the identical news articles without AIGS.” |
| T2 | T2 |  |  | Treatment condition | An AI-generated summary positioned above the news articles | Students randomly assigned to the treatment condition |  |  | p. 25 ✓ “In the treatment condition, participants are additionally presented with an AI -generated summary positioned above the news articles .” |
| C3 | T3 | yes | no_ai_concurrent | Control platform (Kalshi) | No AIGS feature introduced | Prediction markets on Kalshi | 1916 | p. 30 ✓ “The final sample consists of 2,992 markets, with 1,076 treated markets and 1,916 control markets.” | p. 6 ✓ “Kalshi operates comparable markets across similar categories but did not introduce a similar AIGS feature during our observation window.” |
| T3 | T3 |  |  | Treated platform (Polymarket) | AIGS feature introduced on the platform | Prediction markets on Polymarket | 1076 | p. 30 ✓ “The final sample consists of 2,992 markets, with 1,076 treated markets and 1,916 control markets.” | p. 29 ✓ “On August 12, 2024, Polymarket introduced AIGS, whereas Kalshi did not introduce a similar feature during our observation period.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Log(TradeNum) | log-transformed count | up | behaviour |  | other | worker | system logs | p. 13 ✓ “Log(TradeNum)ut denotes the log -transformed number of trades executed by user u in week t, which captures the trading frequency” |
| O2 | Log(TradeAmount) | log-transformed USD | up | behaviour |  | other | worker | system logs | p. 13 ✓ “Log(TradeAmount)ut denotes the log -transformed total trading amount (USD) of user u in week t, which captures the intensity of trading activity” |
| O3 | Log(MarketNum) | log-transformed count | up | behaviour |  | other | worker | system logs | p. 13 ✓ “Log(MarketNum)ut denotes the log-transformed number of unique markets in which user u participates during week t, capturing the breadth of market participation.” |
| O4 | ProMktRatio (0.7/0.3) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We then calculate the ratios of pro-market and counter-market trades for each user-week observation. We first classify trades using thresholds of 0.7/0.3” |
| O5 | CounterMktRatio (0.7/0.3) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We then calculate the ratios of pro-market and counter-market trades for each user-week observation. We first classify trades using thresholds of 0.7/0.3” |
| O6 | ProMktRatio (0.8/0.2) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3) and then examine the thresholds of 0.8/0.2 and 0.9/0.1” |
| O7 | CounterMktRatio (0.8/0.2) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3) and then examine the thresholds of 0.8/0.2 and 0.9/0.1” |
| O8 | ProMktRatio (0.9/0.1) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3) and then examine the thresholds of 0.8/0.2 and 0.9/0.1” |
| O9 | CounterMktRatio (0.9/0.1) | ratio | neutral | behaviour |  | other | worker | system logs | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3) and then examine the thresholds of 0.8/0.2 and 0.9/0.1” |
| O10 | AccurateRatio | proportion | up | performance | pass_rate | productivity_quality | worker | system logs and eventual outcomes | p. 41 ✓ “Specifically, we measure prediction accuracy using AccurateRatio, defined as the proportion of a user’s transactions that correctly predict the eventual market outcome during a given week.” |
| O11 | TotalProfit | USD | up | performance | other | other | worker | system logs | p. 41 ✓ “We measure trading profit using TotalProfit, defined as the total profit or loss generated from a user’s transactions during a given week, which can take either positive or negative values.” |
| O12 | Likelihood of trading | binary indicator | up | behaviour |  | other | worker | experimental system | p. 26 ✓ “We measure market participation using two dependent variables: a binary indicator equal to one if participants choose either “Buy YES” or “Buy NO” and zero otherwise, and the amount participants invest in each prediction round.” |
| O13 | Trading amount | USD | up | behaviour |  | other | worker | experimental system | p. 26 ✓ “We measure market participation using two dependent variables: a binary indicator equal to one if participants choose either “Buy YES” or “Buy NO” and zero otherwise, and the amount participants invest in each prediction round.” |
| O14 | Information acquisition time | log-transformed seconds | down | performance | duration | productivity_time | worker | experimental system | p. 26 ✓ “The amount of time each participant spends reviewing the news information is automatically recorded by the experimental system and serves as a behavioral measure for participants’ information acquisition and processing costs” |
| O15 | Belief update | difference in probability estimates | up | subjective |  | other | worker | self-report | p. 27 ✓ “We then calculate each participant’s belief update (i.e., the difference between the second and the first reported beliefs) by retaining its original sign when the AIGS supports the YES outcome” |
| O16 | BrierScore | average squared error | down | performance | other | productivity_quality | output | system logs | p. 31 ✓ “Specifically, BrierScoreit is defined as the a verage squared error between the market-predicted probability and the realized outcome across trades in market i during week t” |
| O17 | MarketInefficiency | absolute deviation | down | performance | other | productivity_quality | output | system logs | p. 32 ✓ “we define market inefficiency as the absolute deviation of the variance ratio from one: MarketInefficiencyit = \|VRit − 1\| . A larger value indicates lower informational efficiency” |
| O18 | Log(TradeNum) | log-transformed count | up | behaviour |  | other | output | system logs | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity, and find results consistent with our user-level findings” |
| O19 | Log(TradeVolume) | log-transformed volume | up | behaviour |  | other | output | system logs | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity, and find results consistent with our user-level findings” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 2, Table 3, Table 4, Table A.1, Table C.1, Figure 2 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for full sample | p. 17 ✓ “The RDiT regression results are reported in Table 2. We find that the coefficients of AfterAIGS are positive and statistically significant across all three participation measures” |
| E2 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 2, Table 3, Table 4, Table A.1, Table C.1, Figure 2 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for full sample | p. 17 ✓ “The RDiT regression results are reported in Table 2. We find that the coefficients of AfterAIGS are positive and statistically significant across all three participation measures” |
| E3 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 2, Table 3, Table 4, Table A.1, Table C.1, Figure 2 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for full sample | p. 17 ✓ “The RDiT regression results are reported in Table 2. We find that the coefficients of AfterAIGS are positive and statistically significant across all three participation measures” |
| E4 | T1 | T1 vs C | O1 | without election-related events |  | pre_vs_post |  | Table 5 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for without election-related events | p. 20 ✓ “To address this concern, we re -estimate our main analysis after excluding all user trading activities associated with election -related events.” |
| E5 | T1 | T1 vs C | O2 | without election-related events |  | pre_vs_post |  | Table 5 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for without election-related events | p. 20 ✓ “To address this concern, we re -estimate our main analysis after excluding all user trading activities associated with election -related events.” |
| E6 | T1 | T1 vs C | O3 | without election-related events |  | pre_vs_post |  | Table 5 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for without election-related events | p. 20 ✓ “To address this concern, we re -estimate our main analysis after excluding all user trading activities associated with election -related events.” |
| E7 | T1 | T1 vs C | O1 | experienced categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for experienced categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E8 | T1 | T1 vs C | O2 | experienced categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for experienced categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E9 | T1 | T1 vs C | O3 | experienced categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for experienced categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E10 | T1 | T1 vs C | O1 | new categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for new categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E11 | T1 | T1 vs C | O2 | new categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for new categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E12 | T1 | T1 vs C | O3 | new categories |  | pre_vs_post |  | Table B.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for new categories | p. 40 ✓ “We then separately examine the effects of AIGS on participation in experienced and new categories by replacing the dependent variables in Equation (1) with the participatio n measures for the two category types.” |
| E13 | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.7/0.3), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E14 | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.7/0.3), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E15 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.8/0.2), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E16 | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.8/0.2), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E17 | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.9/0.1), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E18 | T1 | T1 vs C | O9 | full sample |  | pre_vs_post |  | Table 6 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.9/0.1), for full sample | p. 21 ✓ “We replace the dependent variables in Equation (1) with the ratio of pro -market trades (ProMktRatio) and counter-market trades (CounterMktRatio) and re-estimate the model.” |
| E19 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Table D.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on AccurateRatio, for full sample | p. 22 ✓ “The results show that the introduction of AIGS significantly improves users’ prediction accuracy but has no significant effect on their trading profits, with details reported in Online Appendix D.” |
| E20 | T1 | T1 vs C | O11 | full sample |  | pre_vs_post |  | Table D.1 | In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on TotalProfit, for full sample | p. 22 ✓ “The results show that the introduction of AIGS significantly improves users’ prediction accuracy but has no significant effect on their trading profits, with details reported in Online Appendix D.” |
| E21 | T2 | T2 vs C2 | O12 | full sample |  | ai_vs_no_ai |  |  | In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Likelihood of trading, for full sample | p. 28 ✓ “reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts” |
| E22 | T2 | T2 vs C2 | O13 | full sample |  | ai_vs_no_ai |  |  | In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Trading amount, for full sample | p. 28 ✓ “reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts” |
| E23 | T2 | T2 vs C2 | O14 | traders |  | ai_vs_no_ai |  |  | In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Information acquisition time, for traders | p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs (β = −0.850, SE = 0.155, t = −5.498, p < .001).” |
| E24 | T2 | T2 vs C2 | O15 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Belief update, for full sample | p. 28 ✓ “The results indicate that p articipants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS than participants in the control condition” |
| E25 | T3 | T3 vs C3 | O16 | full sample |  | ai_vs_no_ai |  | Table 8, Figure F.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on BrierScore, for full sample | p. 33 ✓ “The market -level analysis results are reported in Table 8. Column (1) presents the results for prediction accuracy measured by the Brier score” |
| E26 | T3 | T3 vs C3 | O17 | full sample |  | ai_vs_no_ai |  | Table 8, Figure F.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on MarketInefficiency, for full sample | p. 33 ✓ “The market -level analysis results are reported in Table 8. Column (1) presents the results for prediction accuracy measured by the Brier score” |
| E27 | T3 | T3 vs C3 | O18 | full sample |  | ai_vs_no_ai |  | Table E.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on Log(TradeNum), for full sample | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity” |
| E28 | T3 | T3 vs C3 | O19 | full sample |  | ai_vs_no_ai |  | Table E.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on Log(TradeVolume), for full sample | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity” |
| E29 | T3 | T3 vs C3 | O16 | matched sample |  | ai_vs_no_ai |  | Table G.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on BrierScore, for matched sample | p. 43 ✓ “We then re -estimate our difference -in-differences model using this matched sample. The results are reported in Table G.1.” |
| E30 | T3 | T3 vs C3 | O17 | matched sample |  | ai_vs_no_ai |  | Table G.1 | In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on MarketInefficiency, for matched sample | p. 43 ✓ “We then re -estimate our difference -in-differences model using this matched sample. The results are reported in Table G.1.” |

## b. The exhibits as printed

### Table 1 (p. 13) — Table 1. User-level Variable Definitions and Summary Statistics

Cells found on the page: 20/20 (table_cells).

| Variables | Definition | Mean | St.d. | Min | Max |
|---|---|---|---|---|---|
| Log(TradeNum)ut | The log-transformed number of trades by user u in week t | 0.368 | 0.792 | 0 | 6.860 |
| Log(TradeAmount)ut | The log-transformed trading amount of user u in week t | 0.974 | 2.078 | 0 | 13.55 |
| Log(MarketNum)ut | The log-transformed number of unique markets in which user u traded in week t | 0.296 | 0.613 | 0 | 5.236 |
| AfterAIGSt | A dummy variable equal to one if week t is after the introduction of AIGS on Polymarket, and zero otherwise | 0.526 | 0.499 | 0 | 1 |
| AvailMktNumt | The number of markets available for trading in week t | 1,979 | 388 | 1,471 | 2,789 |

### Table 2 (p. 18) — Table 2. Impact of AIGS on User Participation

Cells found on the page: 9/9 (table_cells).

| Dependent Variables | (1) | (2) | (3) |
|---|---|---|---|
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.065*** | 0.177*** | 0.057*** |
| AfterAIGS (SE) | (0.006) | (0.017) | (0.005) |
| Control variable | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes |
| Observations | 132,373 | 132,373 | 132,373 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table 3 (p. 19) — Table 3. Impact of AIGS on User Participation (Donut RDiT)

Cells found on the page: 9/9 (table_cells).

| Dependent Variables | (1) | (2) | (3) |
|---|---|---|---|
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.064*** | 0.153*** | 0.062*** |
| AfterAIGS (SE) | (0.008) | (0.023) | (0.007) |
| Control variable | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes |
| Observations | 118,439 | 118,439 | 118,439 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table 4 (p. 19) — Table 4. Impact of AIGS on User Participation (Augmented Local Linear Approach)

Cells found on the page: 12/12 (table_cells).

| Dependent Variables | (1) | (2) | (3) |
|---|---|---|---|
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.099*** | 0.329*** | 0.076*** |
| AfterAIGS (SE) | (0.007) | (0.020) | (0.006) |
| Control residualized (Stage 1) | Yes | Yes | Yes |
| User fixed effects (Stage 1) | Yes | Yes | Yes |
| Observations (Stage 2) | 90,571 | 90,571 | 90,571 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table 5 (p. 20) — Table 5. Impact of AIGS on User Participation without Election-related Events

Cells found on the page: 9/9 (table_cells).

| Dependent Variables | (1) | (2) | (3) |
|---|---|---|---|
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.104*** | 0.296*** | 0.091*** |
| AfterAIGS (SE) | (0.005) | (0.014) | (0.004) |
| Control variable | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes |
| Observations | 132,373 | 132,373 | 132,373 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table 6 (p. 21) — Table 6. Impact of AIGS on User Directional Herding Behavior

Cells found on the page: 24/24 (table_cells).

| Dependent Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | ProMktRatio |  |  | CounterMktRatio |  |  |
|  | (0.7/0.3) | (0.8/0.2) | (0.9/0.1) | (0.7/0.3) | (0.8/0.2) | (0.9/0.1) |
| AfterAIGS | 0.056*** | 0.043*** | 0.033*** | -0.031*** | -0.046*** | -0.046*** |
| AfterAIGS (SE) | (0.008) | (0.007) | (0.005) | (0.009) | (0.009) | (0.008) |
| Control variable | Yes | Yes | Yes | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 31,900 | 31,900 | 31,900 | 31,900 | 31,900 | 31,900 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table 7 (p. 32) — Table 7. Market-level Variable Definitions and Summary Statistics

Cells found on the page: 20/20 (table_cells).

| Variables | Definition | Mean | St.d. | Min | Max |
|---|---|---|---|---|---|
| BrierScoreit | Average squared error between the predicted probability and the final outcome across trades in market i during week t | 0.081 | 0.165 | 0 | 0.998 |
| MarketInefficiencyit | The absolute deviation of the variance ratio (VR) from one for market i at week t | 0.451 | 0.237 | 0.002 | 2.409 |
| AfterAIGSt | A dummy variable equal to one if week t is after the introduction of AIGS on Polymarket, and zero otherwise | 0.495 | 0.500 | 0 | 1 |
| Treati | A binary indicator equal to one if market i belongs to the treatment group (i.e., markets on Polymarket), and zero otherwise | 0.457 | 0.498 | 0 | 1 |
| MarketTenureit | The proportion of the period from market i’s opening to its close that has elapsed by week t | 0.564 | 0.244 | 0.008 | 1 |

### Table 8 (p. 33) — Table 8. Impact of AIGS on Prediction Accuracy and Market Efficiency

Cells found on the page: 6/6 (table_cells).

| Dependent variables | (1) | (2) |
|---|---|---|
|  | BrierScore | MarketInefficiency |
| AfterAIGS×Treat | 0.026*** | 0.078*** |
| AfterAIGS×Treat (SE) | (0.006) | (0.009) |
| Control variable | Yes | Yes |
| Market fixed effects | Yes | Yes |
| Week fixed effects | Yes | Yes |
| Observations | 25,515 | 25,515 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the market level are shown in parentheses.

### Table A.1 (p. 40) — Table A.1. Impact of AIGS on User Participation: Quadratic and Cubic Polynomial Specifications

Cells found on the page: 24/24 (table_cells).

| Dependent Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Log(TradeNum) | Log(TradeNum) | Log(TradeAmount) | Log(TradeAmount) | Log(MarketNum) | Log(MarketNum) |
|  | Polynomial Order 2 | Polynomial Order 3 | Polynomial Order 2 | Polynomial Order 3 | Polynomial Order 2 | Polynomial Order 3 |
| AfterAIGS | 0.092*** | 0.071*** | 0.334*** | 0.335*** | 0.073*** | 0.045*** |
| AfterAIGS (SE) | (0.009) | (0.015) | (0.026) | (0.040) | (0.008) | (0.012) |
| Control Variable | Yes | Yes | Yes | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 132,373 | 132,373 | 132,373 | 132,373 | 132,373 | 132,373 |

*Notes:* Notes: *** p < 0.01, ** p < 0.05, * p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table B.1 (p. 41) — Table B.1. Impact of AIGS on User Participation in Experienced vs. New Categories

Cells found on the page: 18/18 (table_cells).

| Dependent Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Experienced Categories | Experienced Categories | Experienced Categories | New Categories | New Categories | New Categories |
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.047*** | 0.139*** | 0.042*** | 0.031*** | 0.085*** | 0.026*** |
| AfterAIGS (SE) | (0.006) | (0.015) | (0.004) | (0.004) | (0.012) | (0.003) |
| Control variable | Yes | Yes | Yes | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 132,373 | 132,373 | 132,373 | 132,373 | 132,373 | 132,373 |

*Notes:* Notes: ***p < 0.01, ** p < 0.05, * p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table C.1 (p. 41) — Table C.1. Impact of AIGS on User Participation Using Alternative Bandwidth

Cells found on the page: 9/9 (table_cells).

| Dependent Variables | (1) | (2) | (3) |
|---|---|---|---|
|  | Log(TradeNum) | Log(TradeAmount) | Log(MarketNum) |
| AfterAIGS | 0.092*** | 0.305*** | 0.072*** |
| AfterAIGS (SE) | (0.007) | (0.020) | (0.006) |
| Control variable | Yes | Yes | Yes |
| User fixed effects | Yes | Yes | Yes |
| Observations | 90,571 | 90,571 | 90,571 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table D.1 (p. 42) — Table D.1. Impact of AIGS on User Prediction Accuracy and Profit

Cells found on the page: 6/6 (table_cells).

| Dependent Variables | (1) | (2) |
|---|---|---|
|  | AccurateRatio | TotalProfit |
| AfterAIGS | 0.049*** | -27.51 |
| AfterAIGS (SE) | (0.009) | (26.00) |
| Control variable | Yes | Yes |
| User fixed effects | Yes | Yes |
| Observations | 31,900 | 132,373 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the user level are shown in parentheses.

### Table E.1 (p. 42) — Table E.1. Market-level: Impact of AIGS on Trading Number and Volume

Cells found on the page: 6/6 (table_cells).

| Dependent variables | (1) | (2) |
|---|---|---|
|  | Log(TradeNum) | Log(TradeVolume) |
| AfterAIGS×Treat | 0.408*** | 0.495*** |
| AfterAIGS×Treat (SE) | (0.056) | (0.125) |
| Control variable | Yes | Yes |
| Market fixed effects | Yes | Yes |
| Week fixed effects | Yes | Yes |
| Observations | 35,427 | 35,427 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the market level are shown in parentheses.

### Table G.1 (p. 43) — Table G.1. Impact of AIGS on Prediction Accuracy and Market Efficiency Using a Matched Sample

Cells found on the page: 6/6 (table_cells).

| Dependent variables | (1) | (2) |
|---|---|---|
|  | BrierScore | MarketInefficiency |
| AfterAIGS×Treat | 0.056** | 0.075*** |
| AfterAIGS×Treat (SE) | (0.023) | (0.027) |
| Control variable | Yes | Yes |
| Market fixed effects | Yes | Yes |
| Week fixed effects | Yes | Yes |
| Observations | 2,761 | 2,761 |

*Notes:* Notes: ***p < 0.01, **p < 0.05, *p < 0.1. Robust standard errors clustered at the market level are shown in parentheses.

### Figure 1 (p. 12) — Figure 1. Trading Interface of a Prediction Market on Polymarket1

Interface screenshot showing an example market.

### Figure 2 (p. 17) — Figure 2. Model-Free Evidence

Line graphs displaying descriptive patterns of user participation over time.

### Figure 3 (p. 24) — Figure 3. Conceptual Framework

Flowchart representing the hypothesized effects of AIGS on user behavior.

### Figure 4 (p. 28) — Figure 4. Distribution of Participants’ Beliefs in the Direction Suggested by AIGS

Density curves depicting the distribution of belief updating among participants.

### Figure 5 (p. 30) — Figure 5. Trading Interface of a Prediction Market on Kalshi

Interface screenshot showing the comparable control platform.

### Figure F.1 (p. 42) — Figure F.1. Impact of AIGS on Prediction Accuracy and Market Inefficiency over Time

Event study plots representing the treatment effect on outcomes over time relative to the AIGS introduction.

### Numbers stated in the text

- p. 12 ✓ “Our analyses cover an observation period from June 10 to October 20, 2024, 9 weeks before and 9 weeks after the introduction of AIGS.” — Sample period and observation window
- p. 13 ✓ “We began by randomly sampling 10,000 existing users from the platform and collected their complete trading histories.” — Initial user sample size
- p. 13 ✓ “We then restricted the sample to users who executed at least one trade during the observation period. The final sample consists of 6,967 users.” — Final user sample size
- p. 19 ✓ “Specifically, we exclude one week on either side of the cutoff and re-estimate the main model.” — Donut RDiT excluded window length
- p. 19 ✓ “In the second step, we estimate the RDiT specification using only these residuals within a shorter window of six weeks before and six weeks after the introduction of AIGS.” — Shorter window for augmented local linear approach
- p. 24 ✓ “We recruit 120 students (55 females, Mage = 21.82, SDage = 2.12) from a large university to participate in the laboratory experiment.” — Laboratory experiment sample demographics
- p. 24 ✓ “Each participant is asked to complete six prediction rounds based on six real-world prediction markets from Polymarket, with the first round serving as a practice round and the remaining five rounds serving as formal rounds.” — Number of experimental prediction rounds
- p. 24 ✓ “Each formal round provides participants with a separate trading budget of $1.” — Participant budget per round
- p. 25 ✓ “At this stage, participants are presented with ten news articles related to the event.” — Number of news articles provided
- p. 28 ✓ “reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts (β = 0.100, SE = 0.040, t = 2.471, p = 0.015) than those in the control condition” — Treatment effect on trading likelihood and amount
- p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs (β = −0.850, SE = 0.155, t = −5.498, p < .001).” — Effect on time spent reviewing news articles
- p. 27 ✓ “In addition, lower costs are associated with greater trading amounts ( β = −0.017, SE = 0.007, t = −2.388, p = 0.017).” — Association between review time and trading amount
- p. 27 ✓ “The indirect effect of treatment on trading amount through information acquisition and processing costs is significant ( β = 0.014, 95% CI [0.002, 0.028]).” — Indirect treatment effect on trading amount
- p. 28 ✓ “The results indicate that p articipants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS than participants in the control condition (β = 5.288, SE = 2.089, t = 2.531, p = 0.013).” — Treatment effect on belief updates
- p. 31 ✓ “The final sample consists of 2,992 markets, with 1 ,076 treated markets and 1,916 control markets.” — Market-level sample sizes

## c. The estimates mapped to the estimands

### E1 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 2, col (1), row AfterAIGS | Baseline RDiT with controls |  |  |  |  |  |  | 132373 | 0.065*** | 0.065 | regression_coefficient |  | 0.006 |  |  | < 0.01 |  | user level | p. 18 ✓ “AfterAIGS \| 0.065*** \| 0.177*** \| 0.057***” |  |
| est_E1_donut | robustness | Table 3, col (1), row AfterAIGS | Donut RDiT excluding one week around the cutoff |  |  |  |  |  |  | 118439 | 0.064*** | 0.064 | regression_coefficient |  | 0.008 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.064*** \| 0.153*** \| 0.062***” |  |
| est_E1_aug | robustness | Table 4, col (1), row AfterAIGS | Augmented Local Linear Approach |  |  |  |  |  |  | 90571 | 0.099*** | 0.099 | regression_coefficient |  | 0.007 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.099*** \| 0.329*** \| 0.076***” |  |
| est_E1_poly2 | robustness | Table A.1, col (1), row AfterAIGS | Quadratic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.092*** | 0.092 | regression_coefficient |  | 0.009 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E1_poly3 | robustness | Table A.1, col (2), row AfterAIGS | Cubic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.071*** | 0.071 | regression_coefficient |  | 0.015 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E1_bw | robustness | Table C.1, col (1), row AfterAIGS | Alternative Bandwidth (6 weeks) |  |  |  |  |  |  | 90571 | 0.092*** | 0.092 | regression_coefficient |  | 0.007 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.305*** \| 0.072***” |  |

*Why est_E1_main is the main estimate:* First column of the main text table presenting the baseline RDiT specification.

### E2 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 2, col (2), row AfterAIGS | Baseline RDiT with controls |  |  |  |  |  |  | 132373 | 0.177*** | 0.177 | regression_coefficient |  | 0.017 |  |  | < 0.01 |  | user level | p. 18 ✓ “AfterAIGS \| 0.065*** \| 0.177*** \| 0.057***” |  |
| est_E2_donut | robustness | Table 3, col (2), row AfterAIGS | Donut RDiT excluding one week around the cutoff |  |  |  |  |  |  | 118439 | 0.153*** | 0.153 | regression_coefficient |  | 0.023 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.064*** \| 0.153*** \| 0.062***” |  |
| est_E2_aug | robustness | Table 4, col (2), row AfterAIGS | Augmented Local Linear Approach |  |  |  |  |  |  | 90571 | 0.329*** | 0.329 | regression_coefficient |  | 0.02 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.099*** \| 0.329*** \| 0.076***” |  |
| est_E2_poly2 | robustness | Table A.1, col (3), row AfterAIGS | Quadratic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.334*** | 0.334 | regression_coefficient |  | 0.026 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E2_poly3 | robustness | Table A.1, col (4), row AfterAIGS | Cubic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.335*** | 0.335 | regression_coefficient |  | 0.04 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E2_bw | robustness | Table C.1, col (2), row AfterAIGS | Alternative Bandwidth (6 weeks) |  |  |  |  |  |  | 90571 | 0.305*** | 0.305 | regression_coefficient |  | 0.02 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.305*** \| 0.072***” |  |

*Why est_E2_main is the main estimate:* Main specification reporting Log(TradeAmount) outcome.

### E3 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 2, col (3), row AfterAIGS | Baseline RDiT with controls |  |  |  |  |  |  | 132373 | 0.057*** | 0.057 | regression_coefficient |  | 0.005 |  |  | < 0.01 |  | user level | p. 18 ✓ “AfterAIGS \| 0.065*** \| 0.177*** \| 0.057***” |  |
| est_E3_donut | robustness | Table 3, col (3), row AfterAIGS | Donut RDiT excluding one week around the cutoff |  |  |  |  |  |  | 118439 | 0.062*** | 0.062 | regression_coefficient |  | 0.007 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.064*** \| 0.153*** \| 0.062***” |  |
| est_E3_aug | robustness | Table 4, col (3), row AfterAIGS | Augmented Local Linear Approach |  |  |  |  |  |  | 90571 | 0.076*** | 0.076 | regression_coefficient |  | 0.006 |  |  | < 0.01 |  | user level | p. 19 ✓ “AfterAIGS \| 0.099*** \| 0.329*** \| 0.076***” |  |
| est_E3_poly2 | robustness | Table A.1, col (5), row AfterAIGS | Quadratic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.073*** | 0.073 | regression_coefficient |  | 0.008 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E3_poly3 | robustness | Table A.1, col (6), row AfterAIGS | Cubic Polynomial Specification |  |  |  |  |  |  | 132373 | 0.045*** | 0.045 | regression_coefficient |  | 0.012 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.071*** \| 0.334*** \| 0.335*** \| 0.073*** \| 0.045***” |  |
| est_E3_bw | robustness | Table C.1, col (3), row AfterAIGS | Alternative Bandwidth (6 weeks) |  |  |  |  |  |  | 90571 | 0.072*** | 0.072 | regression_coefficient |  | 0.006 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.092*** \| 0.305*** \| 0.072***” |  |

*Why est_E3_main is the main estimate:* Main specification reporting Log(MarketNum) outcome.

### E4 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for without election-related events

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 5, col (1), row AfterAIGS | RDiT without election-related events |  |  |  |  |  |  | 132373 | 0.104*** | 0.104 | regression_coefficient |  | 0.005 |  |  | < 0.01 |  | user level | p. 20 ✓ “AfterAIGS \| 0.104*** \| 0.296*** \| 0.091***” |  |

*Why est_E4 is the main estimate:* Robustness check excluding election-related events.

### E5 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for without election-related events

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 5, col (2), row AfterAIGS | RDiT without election-related events |  |  |  |  |  |  | 132373 | 0.296*** | 0.296 | regression_coefficient |  | 0.014 |  |  | < 0.01 |  | user level | p. 20 ✓ “AfterAIGS \| 0.104*** \| 0.296*** \| 0.091***” |  |

*Why est_E5 is the main estimate:* Robustness check excluding election-related events.

### E6 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for without election-related events

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 5, col (3), row AfterAIGS | RDiT without election-related events |  |  |  |  |  |  | 132373 | 0.091*** | 0.091 | regression_coefficient |  | 0.004 |  |  | < 0.01 |  | user level | p. 20 ✓ “AfterAIGS \| 0.104*** \| 0.296*** \| 0.091***” |  |

*Why est_E6 is the main estimate:* Robustness check excluding election-related events.

### E7 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for experienced categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table B.1, col (1), row AfterAIGS | RDiT for experienced categories |  |  |  |  |  |  | 132373 | 0.047*** | 0.047 | regression_coefficient |  | 0.006 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E7 is the main estimate:* Subgroup analysis in appendix for experienced categories.

### E8 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for experienced categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table B.1, col (2), row AfterAIGS | RDiT for experienced categories |  |  |  |  |  |  | 132373 | 0.139*** | 0.139 | regression_coefficient |  | 0.015 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E8 is the main estimate:* Subgroup analysis in appendix for experienced categories.

### E9 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for experienced categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table B.1, col (3), row AfterAIGS | RDiT for experienced categories |  |  |  |  |  |  | 132373 | 0.042*** | 0.042 | regression_coefficient |  | 0.004 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E9 is the main estimate:* Subgroup analysis in appendix for experienced categories.

### E10 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeNum), for new categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table B.1, col (4), row AfterAIGS | RDiT for new categories |  |  |  |  |  |  | 132373 | 0.031*** | 0.031 | regression_coefficient |  | 0.004 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E10 is the main estimate:* Subgroup analysis in appendix for new categories.

### E11 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(TradeAmount), for new categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table B.1, col (5), row AfterAIGS | RDiT for new categories |  |  |  |  |  |  | 132373 | 0.085*** | 0.085 | regression_coefficient |  | 0.012 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E11 is the main estimate:* Subgroup analysis in appendix for new categories.

### E12 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on Log(MarketNum), for new categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table B.1, col (6), row AfterAIGS | RDiT for new categories |  |  |  |  |  |  | 132373 | 0.026*** | 0.026 | regression_coefficient |  | 0.003 |  |  | < 0.01 |  | user level | p. 41 ✓ “AfterAIGS \| 0.047*** \| 0.139*** \| 0.042*** \| 0.031*** \| 0.085*** \| 0.026***” |  |

*Why est_E12 is the main estimate:* Subgroup analysis in appendix for new categories.

### E13 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.7/0.3), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 6, col (1), row AfterAIGS | RDiT for directional herding using threshold 0.7/0.3 |  |  |  |  |  |  | 31900 | 0.056*** | 0.056 | regression_coefficient |  | 0.008 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E13 is the main estimate:* Main specification in the text to report directional herding on ProMktRatio.

### E14 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.7/0.3), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 6, col (4), row AfterAIGS | RDiT for directional herding using threshold 0.7/0.3 |  |  |  |  |  |  | 31900 | -0.031*** | -0.031 | regression_coefficient |  | 0.009 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E14 is the main estimate:* Main specification in the text to report directional herding on CounterMktRatio.

### E15 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.8/0.2), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 6, col (2), row AfterAIGS | RDiT for directional herding using threshold 0.8/0.2 |  |  |  |  |  |  | 31900 | 0.043*** | 0.043 | regression_coefficient |  | 0.007 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E15 is the main estimate:* Alternative threshold for directional herding presented alongside the main specification.

### E16 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.8/0.2), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 6, col (5), row AfterAIGS | RDiT for directional herding using threshold 0.8/0.2 |  |  |  |  |  |  | 31900 | -0.046*** | -0.046 | regression_coefficient |  | 0.009 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E16 is the main estimate:* Alternative threshold for directional herding presented alongside the main specification.

### E17 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on ProMktRatio (0.9/0.1), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 6, col (3), row AfterAIGS | RDiT for directional herding using threshold 0.9/0.1 |  |  |  |  |  |  | 31900 | 0.033*** | 0.033 | regression_coefficient |  | 0.005 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E17 is the main estimate:* Alternative threshold for directional herding presented alongside the main specification.

### E18 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on CounterMktRatio (0.9/0.1), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 6, col (6), row AfterAIGS | RDiT for directional herding using threshold 0.9/0.1 |  |  |  |  |  |  | 31900 | -0.046*** | -0.046 | regression_coefficient |  | 0.008 |  |  | < 0.01 |  | user level | p. 21 ✓ “AfterAIGS \| 0.056*** \| 0.043*** \| 0.033*** \| -0.031*** \| -0.046*** \| -0.046***” |  |

*Why est_E18 is the main estimate:* Alternative threshold for directional herding presented alongside the main specification.

### E19 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on AccurateRatio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table D.1, col (1), row AfterAIGS | RDiT on user prediction accuracy |  |  |  |  |  |  | 31900 | 0.049*** | 0.049 | regression_coefficient |  | 0.009 |  |  | < 0.01 |  | user level | p. 42 ✓ “AfterAIGS \| 0.049*** \| -27.51” |  |

*Why est_E19 is the main estimate:* Additional analysis in appendix addressing user trading performance.

### E20 — In User participation and trading behavior on Polymarket, Post-AIGS versus Pre-AIGS on TotalProfit, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table D.1, col (2), row AfterAIGS | RDiT on user total profit |  |  |  |  |  |  | 132373 | -27.51 | -27.51 | regression_coefficient |  | 26.0 |  |  |  |  | user level | p. 42 ✓ “AfterAIGS \| 0.049*** \| -27.51” |  |

*Why est_E20 is the main estimate:* Additional analysis in appendix addressing user trading performance.

### E21 — In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Likelihood of trading, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | Experimental OLS controlling for round fixed effects |  |  |  |  |  |  |  | 0.077 | 0.077 | regression_coefficient |  | 0.037 |  | 0.041 |  | t = 2.062 | participant level | p. 28 ✓ “reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041)” |  |

*Why est_E21 is the main estimate:* Main finding from the laboratory experiment on participation likelihood.

### E22 — In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Trading amount, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Experimental OLS controlling for round fixed effects |  |  |  |  |  |  |  | 0.100 | 0.1 | regression_coefficient |  | 0.04 |  | 0.015 |  | t = 2.471 | participant level | p. 28 ✓ “and invest larger amounts (β = 0.100, SE = 0.040, t = 2.471, p = 0.015) than those in the control condition” |  |

*Why est_E22 is the main estimate:* Main finding from the laboratory experiment on trading amount.

### E23 — In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Information acquisition time, for traders

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | text | Experimental OLS controlling for round fixed effects |  |  |  |  |  |  |  | -0.850 | -0.85 | regression_coefficient |  | 0.155 |  |  | < .001 | t = -5.498 | participant level | p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs (β = −0.850, SE = 0.155, t = −5.498, p < .001).” |  |

*Why est_E23 is the main estimate:* Main finding from the laboratory experiment on information processing costs.

### E24 — In Laboratory experiment on prediction tasks, Treatment condition versus Control condition on Belief update, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | text | Experimental OLS controlling for round fixed effects |  |  |  |  |  |  |  | 5.288 | 5.288 | regression_coefficient |  | 2.089 |  | 0.013 |  | t = 2.531 | participant level | p. 28 ✓ “The results indicate that p articipants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS than participants in the control condition (β = 5.288, SE = 2.089, t = 2.531, p = 0.013).” |  |

*Why est_E24 is the main estimate:* Main finding from the laboratory experiment on belief updating.

### E25 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on BrierScore, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 8, col (1), row AfterAIGS×Treat | Difference-in-differences with controls and fixed effects |  |  |  |  |  |  | 25515 | 0.026*** | 0.026 | regression_coefficient |  | 0.006 |  |  | < 0.01 |  | market level | p. 33 ✓ “AfterAIGS×Treat \| 0.026*** \| 0.078***” |  |

*Why est_E25 is the main estimate:* First column of the main text table for market-level DiD analysis.

### E26 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on MarketInefficiency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table 8, col (2), row AfterAIGS×Treat | Difference-in-differences with controls and fixed effects |  |  |  |  |  |  | 25515 | 0.078*** | 0.078 | regression_coefficient |  | 0.009 |  |  | < 0.01 |  | market level | p. 33 ✓ “AfterAIGS×Treat \| 0.026*** \| 0.078***” |  |

*Why est_E26 is the main estimate:* Second column of the main text table for market-level DiD analysis.

### E27 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on Log(TradeNum), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table E.1, col (1), row AfterAIGS×Treat | Difference-in-differences on market trading number |  |  |  |  |  |  | 35427 | 0.408*** | 0.408 | regression_coefficient |  | 0.056 |  |  | < 0.01 |  | market level | p. 42 ✓ “AfterAIGS×Treat \| 0.408*** \| 0.495***” |  |

*Why est_E27 is the main estimate:* Appendix table assessing market-level participation.

### E28 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on Log(TradeVolume), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table E.1, col (2), row AfterAIGS×Treat | Difference-in-differences on market trading volume |  |  |  |  |  |  | 35427 | 0.495*** | 0.495 | regression_coefficient |  | 0.125 |  |  | < 0.01 |  | market level | p. 42 ✓ “AfterAIGS×Treat \| 0.408*** \| 0.495***” |  |

*Why est_E28 is the main estimate:* Appendix table assessing market-level participation.

### E29 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on BrierScore, for matched sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table G.1, col (1), row AfterAIGS×Treat | Difference-in-differences on matched sample |  |  |  |  |  |  | 2761 | 0.056** | 0.056 | regression_coefficient |  | 0.023 |  |  | < 0.05 |  | market level | p. 43 ✓ “AfterAIGS×Treat \| 0.056** \| 0.075***” |  |

*Why est_E29 is the main estimate:* Appendix table assessing market performance using a matched sample.

### E30 — In Market-level prediction accuracy and efficiency, Treated platform (Polymarket) versus Control platform (Kalshi) on MarketInefficiency, for matched sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table G.1, col (2), row AfterAIGS×Treat | Difference-in-differences on matched sample |  |  |  |  |  |  | 2761 | 0.075*** | 0.075 | regression_coefficient |  | 0.027 |  |  | < 0.01 |  | market level | p. 43 ✓ “AfterAIGS×Treat \| 0.056** \| 0.075***” |  |

*Why est_E30 is the main estimate:* Appendix table assessing market performance using a matched sample.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 27: Association between information acquisition time and trading amount
- text, p. 27: Indirect effect of AIGS on trading amount through information acquisition and processing costs

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 5 ✓) |
| identification_strategy | "regression_discontinuity" (p. 5 ✓) |
| experimental_design | "within_person" (p. 13 ✗) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["online_platform_data", "experimental_data"] (p. 12 ✓) |
| period_start_year | 2024 (p. 13 ✓) |
| period_start_month | 6 |
| period_end_year | 2024 (p. 13 ✓) |
| period_end_month | 10 |
| sample_size | 6967 (p. 14 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 26 ✓) |
| focus_topic | "other" [proposed: information_aggregation] (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "trading in prediction markets" |
| task_label | "forecasting" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-AIGS" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "existing users who had joined the platform prior to the beginning of the observation period" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 12 ✓) |
| n_arm | 6967 (p. 13 ✓) |
| arm_description | "No AI summaries available on the trading interface" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-AIGS" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "existing users who had joined the platform prior to the beginning of the observation period" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 12 ✓) |
| n_arm | 6967 (p. 13 ✓) |
| arm_description | "AI-generated summaries of market-relevant news and information directly on the trading interface" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 12 ✓) |
| ai_role | "other" [proposed: ai_summary] (p. 12 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "laboratory prediction tasks based on real-world events" |
| task_label | "forecasting" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 25 ✓) |
| task_structure | "closed" (p. 27 ✓) |
| task_embodiment | "remote" (p. 26 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 25 ✓) |
| sample_population | "students" (p. 25 ✓) |
| sample_population_type | "students" (p. 25 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["online, unspecified"] (p. 25 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Identical news articles without AIGS" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment condition" |
| is_baseline | false |
| control_type | null (p. 25 ✓) |
| sample_population | "students" (p. 25 ✓) |
| sample_population_type | "students" (p. 25 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["online, unspecified"] (p. 25 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "An AI-generated summary positioned above the news articles" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 26 ✓) |
| ai_role | "other" [proposed: ai_summary] (p. 26 ✓) |
| is_agentic | false (p. 26 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "market-level information aggregation" |
| task_label | "forecasting" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 30 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control platform (Kalshi)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "traders" (p. 29 ✓) |
| sample_population_type | "general_population" (p. 29 ✓) |
| sample_expertise | "novice" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 29 ✓) |
| countries | ["online, unspecified"] (p. 29 ✓) |
| n_arm | 1916 (p. 30 ✓) |
| arm_description | "No AIGS feature introduced" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treated platform (Polymarket)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "traders" (p. 29 ✓) |
| sample_population_type | "general_population" (p. 29 ✓) |
| sample_expertise | "novice" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 29 ✓) |
| countries | ["online, unspecified"] (p. 29 ✓) |
| n_arm | 1076 (p. 30 ✓) |
| arm_description | "AIGS feature introduced on the platform" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 11 ✓) |
| ai_role | "other" [proposed: ai_summary] (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 29 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 75 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 214/216.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Log(TradeNum) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | main | ✓ |  |  |  | 0.065*** | 0.006 | < 0.01 | Table 2, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | robustness |  |  |  |  | 0.064*** | 0.008 | < 0.01 | Table 3, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | robustness |  |  |  |  | 0.099*** | 0.007 | < 0.01 | Table 4, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | robustness |  |  |  |  | 0.092*** | 0.009 | < 0.01 | Table A.1, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | robustness |  |  |  |  | 0.071*** | 0.015 | < 0.01 | Table A.1, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | full sample |  | robustness |  |  |  |  | 0.092*** | 0.007 | < 0.01 | Table C.1, col (1), row AfterAIGS |
| T1 | C |  | Log(TradeAmount) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.017 | < 0.01 | Table 2, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | robustness |  |  |  |  | 0.153*** | 0.023 | < 0.01 | Table 3, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | robustness |  |  |  |  | 0.329*** | 0.02 | < 0.01 | Table 4, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | robustness |  |  |  |  | 0.334*** | 0.026 | < 0.01 | Table A.1, col (3), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | robustness |  |  |  |  | 0.335*** | 0.04 | < 0.01 | Table A.1, col (4), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | full sample |  | robustness |  |  |  |  | 0.305*** | 0.02 | < 0.01 | Table C.1, col (2), row AfterAIGS |
| T1 | C |  | Log(MarketNum) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | main | ✓ |  |  |  | 0.057*** | 0.005 | < 0.01 | Table 2, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | robustness |  |  |  |  | 0.062*** | 0.007 | < 0.01 | Table 3, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | robustness |  |  |  |  | 0.076*** | 0.006 | < 0.01 | Table 4, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | robustness |  |  |  |  | 0.073*** | 0.008 | < 0.01 | Table A.1, col (5), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | robustness |  |  |  |  | 0.045*** | 0.012 | < 0.01 | Table A.1, col (6), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | full sample |  | robustness |  |  |  |  | 0.072*** | 0.006 | < 0.01 | Table C.1, col (3), row AfterAIGS |
| T1 | C |  | Log(TradeNum) | without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | without election-related events |  | main | ✓ |  |  |  | 0.104*** | 0.005 | < 0.01 | Table 5, col (1), row AfterAIGS |
| T1 | C |  | Log(TradeAmount) | without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | without election-related events |  | main | ✓ |  |  |  | 0.296*** | 0.014 | < 0.01 | Table 5, col (2), row AfterAIGS |
| T1 | C |  | Log(MarketNum) | without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | without election-related events |  | main | ✓ |  |  |  | 0.091*** | 0.004 | < 0.01 | Table 5, col (3), row AfterAIGS |
| T1 | C |  | Log(TradeNum) | experienced categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (1), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | experienced categories |  | main | ✓ |  |  |  | 0.047*** | 0.006 | < 0.01 | Table B.1, col (1), row AfterAIGS |
| T1 | C |  | Log(TradeAmount) | experienced categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (2), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | experienced categories |  | main | ✓ |  |  |  | 0.139*** | 0.015 | < 0.01 | Table B.1, col (2), row AfterAIGS |
| T1 | C |  | Log(MarketNum) | experienced categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (3), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | experienced categories |  | main | ✓ |  |  |  | 0.042*** | 0.004 | < 0.01 | Table B.1, col (3), row AfterAIGS |
| T1 | C |  | Log(TradeNum) | new categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (4), row AfterAIGS |
| T1 | T1 | C | Log(TradeNum) | new categories |  | main | ✓ |  |  |  | 0.031*** | 0.004 | < 0.01 | Table B.1, col (4), row AfterAIGS |
| T1 | C |  | Log(TradeAmount) | new categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (5), row AfterAIGS |
| T1 | T1 | C | Log(TradeAmount) | new categories |  | main | ✓ |  |  |  | 0.085*** | 0.012 | < 0.01 | Table B.1, col (5), row AfterAIGS |
| T1 | C |  | Log(MarketNum) | new categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (6), row AfterAIGS |
| T1 | T1 | C | Log(MarketNum) | new categories |  | main | ✓ |  |  |  | 0.026*** | 0.003 | < 0.01 | Table B.1, col (6), row AfterAIGS |
| T1 | C |  | ProMktRatio (0.7/0.3) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row AfterAIGS |
| T1 | T1 | C | ProMktRatio (0.7/0.3) | full sample |  | main | ✓ |  |  |  | 0.056*** | 0.008 | < 0.01 | Table 6, col (1), row AfterAIGS |
| T1 | C |  | CounterMktRatio (0.7/0.3) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4), row AfterAIGS |
| T1 | T1 | C | CounterMktRatio (0.7/0.3) | full sample |  | main | ✓ |  |  |  | -0.031*** | 0.009 | < 0.01 | Table 6, col (4), row AfterAIGS |
| T1 | C |  | ProMktRatio (0.8/0.2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row AfterAIGS |
| T1 | T1 | C | ProMktRatio (0.8/0.2) | full sample |  | main | ✓ |  |  |  | 0.043*** | 0.007 | < 0.01 | Table 6, col (2), row AfterAIGS |
| T1 | C |  | CounterMktRatio (0.8/0.2) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (5), row AfterAIGS |
| T1 | T1 | C | CounterMktRatio (0.8/0.2) | full sample |  | main | ✓ |  |  |  | -0.046*** | 0.009 | < 0.01 | Table 6, col (5), row AfterAIGS |
| T1 | C |  | ProMktRatio (0.9/0.1) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (3), row AfterAIGS |
| T1 | T1 | C | ProMktRatio (0.9/0.1) | full sample |  | main | ✓ |  |  |  | 0.033*** | 0.005 | < 0.01 | Table 6, col (3), row AfterAIGS |
| T1 | C |  | CounterMktRatio (0.9/0.1) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (6), row AfterAIGS |
| T1 | T1 | C | CounterMktRatio (0.9/0.1) | full sample |  | main | ✓ |  |  |  | -0.046*** | 0.008 | < 0.01 | Table 6, col (6), row AfterAIGS |
| T1 | C |  | AccurateRatio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D.1, col (1), row AfterAIGS |
| T1 | T1 | C | AccurateRatio | full sample |  | main | ✓ |  |  |  | 0.049*** | 0.009 | < 0.01 | Table D.1, col (1), row AfterAIGS |
| T1 | C |  | TotalProfit | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D.1, col (2), row AfterAIGS |
| T1 | T1 | C | TotalProfit | full sample |  | main | ✓ |  |  |  | -27.51 | 26.0 |  | Table D.1, col (2), row AfterAIGS |
| T2 | C2 |  | Likelihood of trading | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Likelihood of trading | full sample |  | main | ✓ |  |  |  | 0.077 | 0.037 | 0.041 | text |
| T2 | C2 |  | Trading amount | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Trading amount | full sample |  | main | ✓ |  |  |  | 0.100 | 0.04 | 0.015 | text |
| T2 | C2 |  | Information acquisition time | traders |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Information acquisition time | traders |  | main | ✓ |  |  |  | -0.850 | 0.155 | < .001 | text |
| T2 | C2 |  | Belief update | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Belief update | full sample |  | main | ✓ |  |  |  | 5.288 | 2.089 | 0.013 | text |
| T3 | C3 |  | BrierScore | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | BrierScore | full sample |  | main | ✓ |  |  |  | 0.026*** | 0.006 | < 0.01 | Table 8, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | MarketInefficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | MarketInefficiency | full sample |  | main | ✓ |  |  |  | 0.078*** | 0.009 | < 0.01 | Table 8, col (2), row AfterAIGS×Treat |
| T3 | C3 |  | Log(TradeNum) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | Log(TradeNum) | full sample |  | main | ✓ |  |  |  | 0.408*** | 0.056 | < 0.01 | Table E.1, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | Log(TradeVolume) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | Log(TradeVolume) | full sample |  | main | ✓ |  |  |  | 0.495*** | 0.125 | < 0.01 | Table E.1, col (2), row AfterAIGS×Treat |
| T3 | C3 |  | BrierScore | matched sample |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | BrierScore | matched sample |  | main | ✓ |  |  |  | 0.056** | 0.023 | < 0.05 | Table G.1, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | MarketInefficiency | matched sample |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | MarketInefficiency | matched sample |  | main | ✓ |  |  |  | 0.075*** | 0.027 | < 0.01 | Table G.1, col (2), row AfterAIGS×Treat |

### Checks: 2 failing, 83 warnings

- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 13): "we focus on existing users who had joined the platform prior to the beginning of the observation period, which enables u"
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 12): "The objective is to accurately predict the binary outcome of real-world future events. The route involves independently "
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 90571 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 90571 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 90571 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 31900 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` n_not_in_quote: n_obs = 31900 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` n_not_in_quote: n_obs = 31900 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 19 of 19
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 45 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 44/48
- design cells over 0 runs and the primary: 66 agree, 8 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also () (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[2].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[2].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[2].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
