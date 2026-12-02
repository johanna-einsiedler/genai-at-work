# Split extraction, a trial — AI-generated Summaries in Prediction Markets (314cd69f95f4)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 112,998 input and 83,354 output tokens, about $1.23. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Polymarket user trading | User participation and trading behavior on Polymarket before and after the introduction of AI-generated summaries. | 6,967 existing users on Polymarket | p. 13 ✓ “We began by randomly sampling 10,000 existing users from the platform and collected their complete trading histories. We then restricted the sample to users who executed at least one trade during the observation period.” |
| T2 | Laboratory prediction task | Participants complete prediction tasks based on real-world events with or without AI-generated summaries. | 120 students | p. 24 ✓ “Each participant is asked to complete six prediction rounds based on six real-world prediction markets from Polymarket, with the first round serving as a practice round and the remaining five rounds serving as formal rounds.” |
| T3 | Market-level forecasting | Prediction accuracy and market efficiency across markets on Polymarket and Kalshi. | 2,992 prediction markets on Polymarket and Kalshi | p. 29 ✓ “The market-level dataset contains detailed information for markets on both platforms, including the market title, market category, start and end times, resolution rules, and the realized outcome.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | pre-AIGS | Platform without AI-generated summaries | Users prior to the introduction of AIGS |  |  | p. 13 ✓ “The key independent variable (treatment) in our study is whether AIGS has been introduced on the platform in a given week.” |
| T1 | T1 |  |  | post-AIGS | AI-generated news summaries of market-relevant news on the trading interface | Users after the introduction of AIGS |  |  | p. 11 ✓ “On August 12, 2024, Polymarket began integrating AI-generated news summaries directly into the trading interface” |
| C2 | T2 | yes | no_ai_concurrent | Control condition | News articles without AIGS | Students in the control group |  |  | p. 25 ✓ “Participants in the control condition view the identical news articles without AIGS.” |
| T2 | T2 |  |  | Treatment condition | AI-generated summary positioned above the news articles | Students in the treatment group |  |  | p. 25 ✓ “In the treatment condition, participants are additionally presented with an AI-generated summary positioned above the news articles.” |
| C3 | T3 | yes | no_ai_concurrent | Kalshi | Control platform without AIGS | Prediction markets on Kalshi | 1916 | p. 30 ✓ “The final sample consists of 2,992 markets, with 1,076 treated markets and 1,916 control markets.” | p. 29 ✓ “Kalshi operates comparable markets across similar categories but did not introduce a similar AIGS feature during our observation window.” |
| T3 | T3 |  |  | Polymarket | Treated platform with AIGS | Prediction markets on Polymarket | 1076 | p. 30 ✓ “The final sample consists of 2,992 markets, with 1,076 treated markets and 1,916 control markets.” | p. 29 ✓ “On August 12, 2024, Polymarket introduced AIGS” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Number of trades | log count | up | performance | output_count | productivity_time | worker | platform logs | p. 13 ✓ “Log(TradeNum)ut denotes the log-transformed number of trades executed by user u in week t, which captures the trading frequency” |
| O2 | Total trading amount | log USD | up | behaviour |  | other | worker | platform logs | p. 13 ✓ “Log(TradeAmount)ut denotes the log-transformed total trading amount (USD) of user u in week t, which captures the intensity of trading activity” |
| O3 | Number of unique markets traded | log count | up | behaviour |  | other | worker | platform logs | p. 13 ✓ “Log(MarketNum)ut denotes the log-transformed number of unique markets in which user u participates during week t, capturing the breadth of market participation.” |
| O4 | Ratio of pro-market trades | ratio | neutral | behaviour |  | other | worker | calculated from trade direction and market prices | p. 21 ✓ “when the market probability exceeds the upper threshold, trades in the YES direction are classified as pro-market trades” |
| O5 | Ratio of counter-market trades | ratio | neutral | behaviour |  | other | worker | calculated from trade direction and market prices | p. 21 ✓ “Conversely, when the market probability falls below the lower threshold, trades in the NO direction are classified as pro-market trades and trades in the YES direction as counter-market trades.” |
| O6 | Prediction accuracy | proportion | up | performance | pass_rate | productivity_quality | worker | platform logs against realized outcomes | p. 41 ✓ “we measure prediction accuracy using AccurateRatio, defined as the proportion of a user’s transactions that correctly predict the eventual market outcome during a given week.” |
| O7 | Trading profit | USD | up | performance |  | wages_earnings | worker | platform logs | p. 41 ✓ “We measure trading profit using TotalProfit, defined as the total profit or loss generated from a user’s transactions during a given week” |
| O8 | Choice to trade | binary | up | behaviour |  | other | worker | experimental system | p. 26 ✓ “a binary indicator equal to one if participants choose either “Buy YES” or “Buy NO” and zero otherwise” |
| O9 | Trading amount | USD | up | behaviour |  | other | worker | experimental system | p. 26 ✓ “They then decide whether to “Buy YES”, “Buy NO”, or “Do not trade”, and specify the amount to invest if they choose to trade.” |
| O10 | Time spent reviewing news | log time | down | performance | duration | productivity_time | worker | automatically recorded by the experimental system | p. 27 ✓ “we measure information acquisition and processing costs using the log-transformed time participants spent reviewing news articles during the information acquisition stage” |
| O11 | Shift in beliefs toward AIGS direction | probability difference | neutral | subjective |  | other | worker | self-reported | p. 27 ✓ “calculate each participant’s belief update (i.e., the difference between the second and the first reported beliefs) by retaining its original sign when the AIGS supports the YES outcome” |
| O12 | Prediction accuracy (market level) | score | down | performance | other | productivity_quality | output | transaction prices and realized outcomes | p. 31 ✓ “BrierScoreit is defined as the average squared error between the market-predicted probability and the realized outcome across trades in market i during week t” |
| O13 | Informational inefficiency | absolute deviation | down | performance |  | other | output | calculated from asset returns | p. 32 ✓ “we define market inefficiency as the absolute deviation of the variance ratio from one: MarketInefficiencyit = \|VRit - 1\|.” |
| O14 | Number of trades (market level) | log count | up | performance | output_count | productivity_time | output | platform logs | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity” |
| O15 | Trading volume (market level) | log volume | up | behaviour |  | other | output | platform logs | p. 42 ✓ “Table E.1. Market-level: Impact of AIGS on Trading Number and Volume” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 2, Table A.1, Figure 2 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades. | p. 14 ✓ “we employ a regression discontinuity in time (RDiT) design based on a temporal discontinuity in treatment” |
| E2 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 2, Table A.1, Figure 2 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount. | p. 14 ✓ “we employ a regression discontinuity in time (RDiT) design based on a temporal discontinuity in treatment” |
| E3 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 2, Table A.1, Figure 2 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded. | p. 14 ✓ “we employ a regression discontinuity in time (RDiT) design based on a temporal discontinuity in treatment” |
| E4 | T1 | T1 vs C | O1 | Donut RDiT sample |  | pre_vs_post |  | Table 3 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Donut RDiT sample. | p. 19 ✓ “exclude one week on either side of the cutoff and re-estimate the main model.” |
| E5 | T1 | T1 vs C | O2 | Donut RDiT sample |  | pre_vs_post |  | Table 3 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Donut RDiT sample. | p. 19 ✓ “exclude one week on either side of the cutoff and re-estimate the main model.” |
| E6 | T1 | T1 vs C | O3 | Donut RDiT sample |  | pre_vs_post |  | Table 3 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Donut RDiT sample. | p. 19 ✓ “exclude one week on either side of the cutoff and re-estimate the main model.” |
| E7 | T1 | T1 vs C | O1 | Augmented local linear sample |  | pre_vs_post |  | Table 4 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Augmented local linear sample. | p. 19 ✓ “estimate the RDiT specification using only these residuals within a shorter window of six weeks before and six weeks after” |
| E8 | T1 | T1 vs C | O2 | Augmented local linear sample |  | pre_vs_post |  | Table 4 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Augmented local linear sample. | p. 19 ✓ “estimate the RDiT specification using only these residuals within a shorter window of six weeks before and six weeks after” |
| E9 | T1 | T1 vs C | O3 | Augmented local linear sample |  | pre_vs_post |  | Table 4 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Augmented local linear sample. | p. 19 ✓ “estimate the RDiT specification using only these residuals within a shorter window of six weeks before and six weeks after” |
| E10 | T1 | T1 vs C | O1 | Without election-related events |  | pre_vs_post |  | Table 5 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Without election-related events. | p. 20 ✓ “after excluding all user trading activities associated with election-related events.” |
| E11 | T1 | T1 vs C | O2 | Without election-related events |  | pre_vs_post |  | Table 5 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Without election-related events. | p. 20 ✓ “after excluding all user trading activities associated with election-related events.” |
| E12 | T1 | T1 vs C | O3 | Without election-related events |  | pre_vs_post |  | Table 5 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Without election-related events. | p. 20 ✓ “after excluding all user trading activities associated with election-related events.” |
| E13 | T1 | T1 vs C | O1 | Alternative bandwidth |  | pre_vs_post |  | Table C.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Alternative bandwidth. | p. 19 ✓ “re-estimate the baseline RDiT specification using the same six-week bandwidth” |
| E14 | T1 | T1 vs C | O2 | Alternative bandwidth |  | pre_vs_post |  | Table C.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Alternative bandwidth. | p. 19 ✓ “re-estimate the baseline RDiT specification using the same six-week bandwidth” |
| E15 | T1 | T1 vs C | O3 | Alternative bandwidth |  | pre_vs_post |  | Table C.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Alternative bandwidth. | p. 19 ✓ “re-estimate the baseline RDiT specification using the same six-week bandwidth” |
| E16 | T1 | T1 vs C | O4 | thresholds of 0.7/0.3 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.7/0.3. | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3)” |
| E17 | T1 | T1 vs C | O4 | thresholds of 0.8/0.2 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.8/0.2. | p. 21 ✓ “and then examine the thresholds of 0.8/0.2 and 0.9/0.1 to ensure robustness to threshold choices.” |
| E18 | T1 | T1 vs C | O4 | thresholds of 0.9/0.1 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.9/0.1. | p. 21 ✓ “Importantly, the effects are consistently observed across all threshold specifications, including thresholds of 0.8/0.2 and 0.9/0.1, where the directional signals are expected to be clearer.” |
| E19 | T1 | T1 vs C | O5 | thresholds of 0.7/0.3 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.7/0.3. | p. 21 ✓ “We first classify trades using thresholds of 0.7/0.3 (i.e., the upper threshold of price is 0.7 while the lower threshold of price is 0.3)” |
| E20 | T1 | T1 vs C | O5 | thresholds of 0.8/0.2 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.8/0.2. | p. 21 ✓ “and then examine the thresholds of 0.8/0.2 and 0.9/0.1 to ensure robustness to threshold choices.” |
| E21 | T1 | T1 vs C | O5 | thresholds of 0.9/0.1 |  | pre_vs_post |  | Table 6 | In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.9/0.1. | p. 21 ✓ “Importantly, the effects are consistently observed across all threshold specifications, including thresholds of 0.8/0.2 and 0.9/0.1, where the directional signals are expected to be clearer.” |
| E22 | T1 | T1 vs C | O1 | Experienced Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Experienced Categories. | p. 40 ✓ “We classify a category as experienced if a user has traded in that category prior to the observation window” |
| E23 | T1 | T1 vs C | O2 | Experienced Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Experienced Categories. | p. 40 ✓ “We classify a category as experienced if a user has traded in that category prior to the observation window” |
| E24 | T1 | T1 vs C | O3 | Experienced Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Experienced Categories. | p. 40 ✓ “We classify a category as experienced if a user has traded in that category prior to the observation window” |
| E25 | T1 | T1 vs C | O1 | New Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for New Categories. | p. 40 ✓ “participation in new categories captures activity in domains where users have limited prior experience on the platform.” |
| E26 | T1 | T1 vs C | O2 | New Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for New Categories. | p. 40 ✓ “participation in new categories captures activity in domains where users have limited prior experience on the platform.” |
| E27 | T1 | T1 vs C | O3 | New Categories |  | pre_vs_post |  | Table B.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for New Categories. | p. 40 ✓ “participation in new categories captures activity in domains where users have limited prior experience on the platform.” |
| E28 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table D.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Prediction accuracy. | p. 41 ✓ “we measure prediction accuracy using AccurateRatio, defined as the proportion of a user’s transactions that correctly predict the eventual market outcome during a given week.” |
| E29 | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  | Table D.1 | In Polymarket user trading, post-AIGS versus pre-AIGS on Trading profit. | p. 41 ✓ “We measure trading profit using TotalProfit, defined as the total profit or loss generated from a user’s transactions during a given week” |
| E30 | T2 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  |  | In Laboratory prediction task, Treatment condition versus Control condition on Choice to trade. | p. 27 ✓ “The results reveal that participants exposed to AIGS are significantly more likely to trade” |
| E31 | T2 | T2 vs C2 | O9 | full sample |  | ai_vs_no_ai |  |  | In Laboratory prediction task, Treatment condition versus Control condition on Trading amount. | p. 27 ✓ “and invest larger amounts” |
| E32 | T2 | T2 vs C2 | O10 | full sample |  | ai_vs_no_ai |  |  | In Laboratory prediction task, Treatment condition versus Control condition on Time spent reviewing news. | p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs” |
| E33 | T2 | T2 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Laboratory prediction task, Treatment condition versus Control condition on Shift in beliefs toward AIGS direction. | p. 28 ✓ “participants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS” |
| E34 | T3 | T3 vs C3 | O12 | full sample |  | ai_vs_no_ai |  | Table 8, Figure F.1 | In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level). | p. 34 ✓ “a relative time model to examine whether this assumption holds” |
| E35 | T3 | T3 vs C3 | O13 | full sample |  | ai_vs_no_ai |  | Table 8, Figure F.1 | In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency. | p. 34 ✓ “a relative time model to examine whether this assumption holds” |
| E36 | T3 | T3 vs C3 | O14 | full sample |  | ai_vs_no_ai |  | Table E.1 | In Market-level forecasting, Polymarket versus Kalshi on Number of trades (market level). | p. 31 ✓ “As a supplementary analysis, we also examine market-level trading activity to assess whether the increase in user participation documented in Section 3 translates into aggregate market activity” |
| E37 | T3 | T3 vs C3 | O15 | full sample |  | ai_vs_no_ai |  | Table E.1 | In Market-level forecasting, Polymarket versus Kalshi on Trading volume (market level). | p. 42 ✓ “Table E.1. Market-level: Impact of AIGS on Trading Number and Volume” |
| E38 | T3 | T3 vs C3 | O12 | matched sample of comparable markets |  | ai_vs_no_ai |  | Table G.1 | In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level), for matched sample of comparable markets. | p. 43 ✓ “we compute the semantic similarity between market titles using the Sentence-BERT (SBERT) model and retain only market pairs with a similarity score greater than 0.7” |
| E39 | T3 | T3 vs C3 | O13 | matched sample of comparable markets |  | ai_vs_no_ai |  | Table G.1 | In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency, for matched sample of comparable markets. | p. 43 ✓ “we compute the semantic similarity between market titles using the Sentence-BERT (SBERT) model and retain only market pairs with a similarity score greater than 0.7” |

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
- p. 27 ✓ “The results reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts (β = 0.100, SE = 0.040, t = 2.471, p = 0.015) than those in the control condition.” — Treatment effect on trading likelihood and amount
- p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs (β = −0.850, SE = 0.155, t = −5.498, p < .001).” — Effect on time spent reviewing news articles
- p. 27 ✓ “In addition, lower costs are associated with greater trading amounts ( β = −0.017, SE = 0.007, t = −2.388, p = 0.017).” — Association between review time and trading amount
- p. 27 ✓ “The indirect effect of treatment on trading amount through information acquisition and processing costs is significant ( β = 0.014, 95% CI [0.002, 0.028]).” — Indirect treatment effect on trading amount
- p. 28 ✓ “The results indicate that p articipants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS than participants in the control condition (β = 5.288, SE = 2.089, t = 2.531, p = 0.013).” — Treatment effect on belief updates
- p. 31 ✓ “The final sample consists of 2,992 markets, with 1 ,076 treated markets and 1,916 control markets.” — Market-level sample sizes

## c. The estimates mapped to the estimands

### E1 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col (1), row AfterAIGS | Linear model with control variables and user fixed effects. Log-transformed outcome. |  | 0.368 |  |  |  |  | 132373 | 0.065*** | 0.065 | regression_coefficient | log points | 0.006 |  |  |  |  | user | p. 19 ✓ “0.065***” |  |
| E1_2 | robustness | Table A.1, col (1), row AfterAIGS | Polynomial Order 2 specification. |  | 0.368 |  |  |  |  | 132373 | 0.092*** | 0.092 | regression_coefficient | log points | 0.009 |  |  |  |  | user | p. 41 ✓ “0.092***” |  |
| E1_3 | robustness | Table A.1, col (2), row AfterAIGS | Polynomial Order 3 specification. |  | 0.368 |  |  |  |  | 132373 | 0.071*** | 0.071 | regression_coefficient | log points | 0.015 |  |  |  |  | user | p. 41 ✓ “0.071***” |  |

*Why E1_1 is the main estimate:* Main table reported in the text.

### E2 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, col (2), row AfterAIGS | Linear model with control variables and user fixed effects. Log-transformed outcome. |  | 0.974 |  |  |  |  | 132373 | 0.177*** | 0.177 | regression_coefficient | log points | 0.017 |  |  |  |  | user | p. 19 ✓ “0.177***” |  |
| E2_2 | robustness | Table A.1, col (3), row AfterAIGS | Polynomial Order 2 specification. |  | 0.974 |  |  |  |  | 132373 | 0.334*** | 0.334 | regression_coefficient | log points | 0.026 |  |  |  |  | user | p. 41 ✓ “0.334***” |  |
| E2_3 | robustness | Table A.1, col (4), row AfterAIGS | Polynomial Order 3 specification. |  | 0.974 |  |  |  |  | 132373 | 0.335*** | 0.335 | regression_coefficient | log points | 0.04 |  |  |  |  | user | p. 41 ✓ “0.335***” |  |

*Why E2_1 is the main estimate:* Main table reported in the text.

### E3 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col (3), row AfterAIGS | Linear model with control variables and user fixed effects. Log-transformed outcome. |  | 0.296 |  |  |  |  | 132373 | 0.057*** | 0.057 | regression_coefficient | log points | 0.005 |  |  |  |  | user | p. 19 ✓ “0.057***” |  |
| E3_2 | robustness | Table A.1, col (5), row AfterAIGS | Polynomial Order 2 specification. |  | 0.296 |  |  |  |  | 132373 | 0.073*** | 0.073 | regression_coefficient | log points | 0.008 |  |  |  |  | user | p. 41 ✓ “0.073***” |  |
| E3_3 | robustness | Table A.1, col (6), row AfterAIGS | Polynomial Order 3 specification. |  | 0.296 |  |  |  |  | 132373 | 0.045*** | 0.045 | regression_coefficient | log points | 0.012 |  |  |  |  | user | p. 41 ✓ “0.045***” |  |

*Why E3_1 is the main estimate:* Main table reported in the text.

### E4 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Donut RDiT sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 3, col (1), row AfterAIGS | Donut RDiT excluding one week on either side of the cutoff. |  | 0.368 |  |  |  |  | 118439 | 0.064*** | 0.064 | regression_coefficient | log points | 0.008 |  |  |  |  | user | p. 20 ✓ “0.064***” |  |

*Why E4_1 is the main estimate:* Main estimate for the Donut RDiT sample.

### E5 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Donut RDiT sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 3, col (2), row AfterAIGS | Donut RDiT excluding one week on either side of the cutoff. |  | 0.974 |  |  |  |  | 118439 | 0.153*** | 0.153 | regression_coefficient | log points | 0.023 |  |  |  |  | user | p. 20 ✓ “0.153***” |  |

*Why E5_1 is the main estimate:* Main estimate for the Donut RDiT sample.

### E6 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Donut RDiT sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 3, col (3), row AfterAIGS | Donut RDiT excluding one week on either side of the cutoff. |  | 0.296 |  |  |  |  | 118439 | 0.062*** | 0.062 | regression_coefficient | log points | 0.007 |  |  |  |  | user | p. 20 ✓ “0.062***” |  |

*Why E6_1 is the main estimate:* Main estimate for the Donut RDiT sample.

### E7 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Augmented local linear sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 4, col (1), row AfterAIGS | Augmented Local Linear Approach on residuals. |  | 0.368 |  |  |  |  | 90571 | 0.099*** | 0.099 | regression_coefficient | log points | 0.007 |  |  |  |  | user | p. 21 ✓ “0.099***” |  |

*Why E7_1 is the main estimate:* Main estimate for the augmented local linear approach.

### E8 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Augmented local linear sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 4, col (2), row AfterAIGS | Augmented Local Linear Approach on residuals. |  | 0.974 |  |  |  |  | 90571 | 0.329*** | 0.329 | regression_coefficient | log points | 0.02 |  |  |  |  | user | p. 21 ✓ “0.329***” |  |

*Why E8_1 is the main estimate:* Main estimate for the augmented local linear approach.

### E9 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Augmented local linear sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 4, col (3), row AfterAIGS | Augmented Local Linear Approach on residuals. |  | 0.296 |  |  |  |  | 90571 | 0.076*** | 0.076 | regression_coefficient | log points | 0.006 |  |  |  |  | user | p. 21 ✓ “0.076***” |  |

*Why E9_1 is the main estimate:* Main estimate for the augmented local linear approach.

### E10 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Without election-related events.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 5, col (1), row AfterAIGS | Linear model excluding election-related events. |  | 0.368 |  |  |  |  | 132373 | 0.104*** | 0.104 | regression_coefficient | log points | 0.005 |  |  |  |  | user | p. 21 ✓ “0.104***” |  |

*Why E10_1 is the main estimate:* Main estimate excluding election-related events.

### E11 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Without election-related events.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 5, col (2), row AfterAIGS | Linear model excluding election-related events. |  | 0.974 |  |  |  |  | 132373 | 0.296*** | 0.296 | regression_coefficient | log points | 0.014 |  |  |  |  | user | p. 21 ✓ “0.296***” |  |

*Why E11_1 is the main estimate:* Main estimate excluding election-related events.

### E12 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Without election-related events.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 5, col (3), row AfterAIGS | Linear model excluding election-related events. |  | 0.296 |  |  |  |  | 132373 | 0.091*** | 0.091 | regression_coefficient | log points | 0.004 |  |  |  |  | user | p. 21 ✓ “0.091***” |  |

*Why E12_1 is the main estimate:* Main estimate excluding election-related events.

### E13 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Alternative bandwidth.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table C.1, col (1), row AfterAIGS | Linear model with a narrower bandwidth of six weeks. |  | 0.368 |  |  |  |  | 90571 | 0.092*** | 0.092 | regression_coefficient | log points | 0.007 |  |  |  |  | user | p. 41 ✓ “0.092***” |  |

*Why E13_1 is the main estimate:* Main estimate for alternative bandwidth.

### E14 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Alternative bandwidth.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table C.1, col (2), row AfterAIGS | Linear model with a narrower bandwidth of six weeks. |  | 0.974 |  |  |  |  | 90571 | 0.305*** | 0.305 | regression_coefficient | log points | 0.02 |  |  |  |  | user | p. 42 ✓ “0.305***” |  |

*Why E14_1 is the main estimate:* Main estimate for alternative bandwidth.

### E15 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Alternative bandwidth.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table C.1, col (3), row AfterAIGS | Linear model with a narrower bandwidth of six weeks. |  | 0.296 |  |  |  |  | 90571 | 0.072*** | 0.072 | regression_coefficient | log points | 0.006 |  |  |  |  | user | p. 42 ✓ “0.072***” |  |

*Why E15_1 is the main estimate:* Main estimate for alternative bandwidth.

### E16 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.7/0.3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 6, col (1), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | 0.056*** | 0.056 | regression_coefficient | proportion | 0.008 |  |  |  |  | user | p. 22 ✓ “0.056***” |  |

*Why E16_1 is the main estimate:* Main table for threshold 0.7/0.3.

### E17 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.8/0.2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 6, col (2), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | 0.043*** | 0.043 | regression_coefficient | proportion | 0.007 |  |  |  |  | user | p. 22 ✓ “0.043***” |  |

*Why E17_1 is the main estimate:* Main table for threshold 0.8/0.2.

### E18 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of pro-market trades, for thresholds of 0.9/0.1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 6, col (3), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | 0.033*** | 0.033 | regression_coefficient | proportion | 0.005 |  |  |  |  | user | p. 22 ✓ “0.033***” |  |

*Why E18_1 is the main estimate:* Main table for threshold 0.9/0.1.

### E19 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.7/0.3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 6, col (4), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | -0.031*** | -0.031 | regression_coefficient | proportion | 0.009 |  |  |  |  | user | p. 22 ✓ “-0.031***” |  |

*Why E19_1 is the main estimate:* Main table for threshold 0.7/0.3.

### E20 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.8/0.2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 6, col (5), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | -0.046*** | -0.046 | regression_coefficient | proportion | 0.009 |  |  |  |  | user | p. 22 ✓ “-0.046***” |  |

*Why E20_1 is the main estimate:* Main table for threshold 0.8/0.2.

### E21 — In Polymarket user trading, post-AIGS versus pre-AIGS on Ratio of counter-market trades, for thresholds of 0.9/0.1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 6, col (6), row AfterAIGS | Linear model on the ratio of trades. |  |  |  |  |  |  | 31900 | -0.046*** | -0.046 | regression_coefficient | proportion | 0.008 |  |  |  |  | user | p. 22 ✓ “-0.046***” |  |

*Why E21_1 is the main estimate:* Main table for threshold 0.9/0.1.

### E22 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for Experienced Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table B.1, col (1), row AfterAIGS | Linear model for participation in experienced categories. |  | 0.368 |  |  |  |  | 132373 | 0.047*** | 0.047 | regression_coefficient | log points | 0.006 |  |  |  |  | user | p. 42 ✓ “0.047***” |  |

*Why E22_1 is the main estimate:* Main estimate for experienced categories.

### E23 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for Experienced Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table B.1, col (2), row AfterAIGS | Linear model for participation in experienced categories. |  | 0.974 |  |  |  |  | 132373 | 0.139*** | 0.139 | regression_coefficient | log points | 0.015 |  |  |  |  | user | p. 42 ✓ “0.139***” |  |

*Why E23_1 is the main estimate:* Main estimate for experienced categories.

### E24 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for Experienced Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table B.1, col (3), row AfterAIGS | Linear model for participation in experienced categories. |  | 0.296 |  |  |  |  | 132373 | 0.042*** | 0.042 | regression_coefficient | log points | 0.004 |  |  |  |  | user | p. 42 ✓ “0.042***” |  |

*Why E24_1 is the main estimate:* Main estimate for experienced categories.

### E25 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of trades, for New Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table B.1, col (4), row AfterAIGS | Linear model for participation in new categories. |  | 0.368 |  |  |  |  | 132373 | 0.031*** | 0.031 | regression_coefficient | log points | 0.004 |  |  |  |  | user | p. 42 ✓ “0.031***” |  |

*Why E25_1 is the main estimate:* Main estimate for new categories.

### E26 — In Polymarket user trading, post-AIGS versus pre-AIGS on Total trading amount, for New Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table B.1, col (5), row AfterAIGS | Linear model for participation in new categories. |  | 0.974 |  |  |  |  | 132373 | 0.085*** | 0.085 | regression_coefficient | log points | 0.012 |  |  |  |  | user | p. 42 ✓ “0.085***” |  |

*Why E26_1 is the main estimate:* Main estimate for new categories.

### E27 — In Polymarket user trading, post-AIGS versus pre-AIGS on Number of unique markets traded, for New Categories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table B.1, col (6), row AfterAIGS | Linear model for participation in new categories. |  | 0.296 |  |  |  |  | 132373 | 0.026*** | 0.026 | regression_coefficient | log points | 0.003 |  |  |  |  | user | p. 41 ✓ “0.026***” |  |

*Why E27_1 is the main estimate:* Main estimate for new categories.

### E28 — In Polymarket user trading, post-AIGS versus pre-AIGS on Prediction accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table D.1, col (1), row AfterAIGS | Linear model on prediction accuracy ratio. |  |  |  |  |  |  | 31900 | 0.049*** | 0.049 | regression_coefficient | proportion | 0.009 |  |  |  |  | user | p. 43 ✓ “0.049***” |  |

*Why E28_1 is the main estimate:* Main estimate from the appendix table.

### E29 — In Polymarket user trading, post-AIGS versus pre-AIGS on Trading profit.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table D.1, col (2), row AfterAIGS | Linear model on total profit. |  |  |  |  |  |  | 132373 | -27.51 | -27.51 | regression_coefficient | USD | 26.0 |  |  |  |  | user | p. 43 ✓ “-27.51” |  |

*Why E29_1 is the main estimate:* Main estimate from the appendix table.

### E30 — In Laboratory prediction task, Treatment condition versus Control condition on Choice to trade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Linear regression model with round fixed effects. |  |  |  |  |  |  |  | 0.077 | 0.077 | regression_coefficient | probability | 0.037 |  | 0.041 |  | t = 2.062 | participant | p. 27 ✓ “The results reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts (β = 0.100, SE = 0.040, t = 2.471, p = 0.015) than those in the control condition.” |  |

*Why E30_1 is the main estimate:* Main estimate from the text.

### E31 — In Laboratory prediction task, Treatment condition versus Control condition on Trading amount.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | text | Linear regression model with round fixed effects. |  |  |  |  |  |  |  | 0.100 | 0.1 | regression_coefficient | USD | 0.04 |  | 0.015 |  | t = 2.471 | participant | p. 27 ✓ “The results reveal that participants exposed to AIGS are significantly more likely to trade ( β = 0.077, SE = 0.037, t = 2.062, p = 0.041) and invest larger amounts (β = 0.100, SE = 0.040, t = 2.471, p = 0.015) than those in the control condition.” |  |

*Why E31_1 is the main estimate:* Main estimate from the text.

### E32 — In Laboratory prediction task, Treatment condition versus Control condition on Time spent reviewing news.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | text | Linear regression model with round fixed effects. |  |  |  |  |  |  |  | -0.850 | -0.85 | regression_coefficient | log points | 0.155 |  |  | < .001 | t = -5.498 | participant | p. 27 ✓ “The results reveal a significant negative effect on information acquisition and processing costs (β = −0.850, SE = 0.155, t = −5.498, p < .001).” |  |

*Why E32_1 is the main estimate:* Main estimate from the text.

### E33 — In Laboratory prediction task, Treatment condition versus Control condition on Shift in beliefs toward AIGS direction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | text | Linear regression model on belief update. |  |  |  |  |  |  |  | 5.288 | 5.288 | regression_coefficient | points | 2.089 |  | 0.013 |  | t = 2.531 | participant | p. 28 ✓ “The results indicate that p articipants exposed to AIGS update their beliefs significantly more toward the direction conveyed by the AIGS than participants in the control condition (β = 5.288, SE = 2.089, t = 2.531, p = 0.013).” |  |

*Why E33_1 is the main estimate:* Main estimate from the text.

### E34 — In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 8, col (1), row AfterAIGS×Treat | Difference-in-differences model with market and week fixed effects. |  | 0.081 |  |  |  |  | 25515 | 0.026*** | 0.026 | difference_in_differences | points | 0.006 |  |  |  |  | market | p. 34 ✓ “0.026***” |  |

*Why E34_1 is the main estimate:* Main table for this estimand.

### E35 — In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 8, col (2), row AfterAIGS×Treat | Difference-in-differences model with market and week fixed effects. |  | 0.451 |  |  |  |  | 25515 | 0.078*** | 0.078 | difference_in_differences | points | 0.009 |  |  |  |  | market | p. 34 ✓ “0.078***” |  |

*Why E35_1 is the main estimate:* Main table for this estimand.

### E36 — In Market-level forecasting, Polymarket versus Kalshi on Number of trades (market level).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table E.1, col (1), row AfterAIGS×Treat | Difference-in-differences model with market and week fixed effects. |  |  |  |  |  |  | 35427 | 0.408*** | 0.408 | difference_in_differences | log points | 0.056 |  |  |  |  | market | p. 43 ✓ “0.408***” |  |

*Why E36_1 is the main estimate:* Main estimate from the appendix table.

### E37 — In Market-level forecasting, Polymarket versus Kalshi on Trading volume (market level).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table E.1, col (2), row AfterAIGS×Treat | Difference-in-differences model with market and week fixed effects. |  |  |  |  |  |  | 35427 | 0.495*** | 0.495 | difference_in_differences | log points | 0.125 |  |  |  |  | market | p. 43 ✓ “0.495***” |  |

*Why E37_1 is the main estimate:* Main estimate from the appendix table.

### E38 — In Market-level forecasting, Polymarket versus Kalshi on Prediction accuracy (market level), for matched sample of comparable markets.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table G.1, col (1), row AfterAIGS×Treat | Difference-in-differences model using matched sample. |  | 0.081 |  |  |  |  | 2761 | 0.056** | 0.056 | difference_in_differences | points | 0.023 |  |  |  |  | market | p. 43 ✓ “0.056**” |  |

*Why E38_1 is the main estimate:* Main estimate for the matched sample.

### E39 — In Market-level forecasting, Polymarket versus Kalshi on Informational inefficiency, for matched sample of comparable markets.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table G.1, col (2), row AfterAIGS×Treat | Difference-in-differences model using matched sample. |  | 0.451 |  |  |  |  | 2761 | 0.075*** | 0.075 | difference_in_differences | points | 0.027 |  |  |  |  | market | p. 44 ✓ “0.075***” |  |

*Why E39_1 is the main estimate:* Main estimate for the matched sample.

### Effect estimates in the exhibits that belong to no estimand

- text, page 27: Association between lower information acquisition costs and greater trading amounts.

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
| preregistered | "not_stated" (p. 2 ✓) |
| preregistration_id | null (p. 2 ✓) |
| also_reported_in | null (p. 2 ✓) |
| incentivized | "yes" (p. 27 ✓) |
| focus_topic | "other" [proposed: information aggregation] (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes a natural experiment using platform data (RDiT), a lab RCT, and a market-level DID analysis. The study variables are coded for the main natural experiment on Polymarket user participation (T1)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "trading contracts on a prediction market" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Main analysis uses user-level trading data on a real-world platform in a regression discontinuity in time design." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "pre-AIGS" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "existing users who had joined the platform prior to the beginning of the observation period" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Platform without AI-generated summaries" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 15 ✓) |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null (p. 15 ✓) |
| is_agentic | null (p. 15 ✓) |
| ai_measure | null (p. 15 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "post-AIGS" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "existing users who had joined the platform prior to the beginning of the observation period" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "AI-generated news summaries of market-relevant news on the trading interface" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 12 ✓) |
| ai_role | "ai_prepares_inputs" (p. 9 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "adoption" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "completing prediction tasks based on real-world events" |
| task_label | "evaluating_classifying" (p. 26 ✓) |
| soc_major_group | "not_applicable" (p. 25 ✓) |
| task_structure | "closed" (p. 27 ✓) |
| task_embodiment | "remote" (p. 26 ✓) |
| task_notes | "Randomized lab experiment conducted to validate mechanisms." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 25 ✓) |
| sample_population | "students from a large university" (p. 25 ✓) |
| sample_population_type | "students" (p. 25 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["unspecified"] (p. 25 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "News articles without AIGS" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null (p. 26 ✓) |
| ai_role | "none" (p. 26 ✓) |
| ai_use_required | null (p. 26 ✓) |
| is_agentic | null (p. 26 ✓) |
| ai_measure | null (p. 26 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment condition" |
| is_baseline | false |
| control_type | null (p. 25 ✓) |
| sample_population | "students from a large university" (p. 25 ✓) |
| sample_population_type | "students" (p. 25 ✓) |
| sample_expertise | "novice" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["unspecified"] (p. 25 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "AI-generated summary positioned above the news articles" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 26 ✓) |
| ai_role | "ai_prepares_inputs" (p. 26 ✓) |
| ai_use_required | "optional" (p. 27 ✓) |
| is_agentic | false (p. 26 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "trading contracts on prediction markets across Polymarket and Kalshi" |
| task_label | null (p. 31 ✓) |
| soc_major_group | "not_applicable" (p. 30 ✓) |
| task_structure | "closed" (p. 31 ✓) |
| task_embodiment | "remote" (p. 30 ✓) |
| task_notes | "Market-level analysis comparing Polymarket and Kalshi on market performance outcomes." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Kalshi" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 29 ✓) |
| sample_population | "prediction markets on Kalshi" (p. 31 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | 1916 (p. 30 ✓) |
| arm_description | "Control platform without AIGS" (p. 29 ✓) |
| arm_notes | null |
| ai_model | null (p. 30 ✓) |
| ai_role | "none" (p. 30 ✓) |
| ai_use_required | null (p. 30 ✓) |
| is_agentic | null (p. 30 ✓) |
| ai_measure | null (p. 30 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Polymarket" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "prediction markets on Polymarket" (p. 31 ✓) |
| sample_population_type | "general_population" (p. 30 ✓) |
| sample_expertise | "novice" (p. 30 ✓) |
| sample_representativeness | "non_representative_sample" (p. 31 ✓) |
| countries | ["online, unspecified"] (p. 30 ✓) |
| n_arm | 1076 (p. 30 ✓) |
| arm_description | "Treated platform with AIGS" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "Perplexity" (p. 12 ✓) |
| ai_role | "ai_prepares_inputs" (p. 9 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "adoption" (p. 30 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 84 result row(s) (39 reference-arm rows, 78 marked main). Quotes found: 246/247.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of trades | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | full sample |  | main | ✓ |  |  |  | 0.065*** | 0.006 |  | Table 2, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | full sample |  | robustness |  |  |  |  | 0.092*** | 0.009 |  | Table A.1, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | full sample |  | robustness |  |  |  |  | 0.071*** | 0.015 |  | Table A.1, col (2), row AfterAIGS |
| T1 | C |  | Total trading amount | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.017 |  | Table 2, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | full sample |  | robustness |  |  |  |  | 0.334*** | 0.026 |  | Table A.1, col (3), row AfterAIGS |
| T1 | T1 | C | Total trading amount | full sample |  | robustness |  |  |  |  | 0.335*** | 0.04 |  | Table A.1, col (4), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | full sample |  | main | ✓ |  |  |  | 0.057*** | 0.005 |  | Table 2, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | full sample |  | robustness |  |  |  |  | 0.073*** | 0.008 |  | Table A.1, col (5), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | full sample |  | robustness |  |  |  |  | 0.045*** | 0.012 |  | Table A.1, col (6), row AfterAIGS |
| T1 | C |  | Number of trades | Donut RDiT sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | Donut RDiT sample |  | main | ✓ |  |  |  | 0.064*** | 0.008 |  | Table 3, col (1), row AfterAIGS |
| T1 | C |  | Total trading amount | Donut RDiT sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | Donut RDiT sample |  | main | ✓ |  |  |  | 0.153*** | 0.023 |  | Table 3, col (2), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | Donut RDiT sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | Donut RDiT sample |  | main | ✓ |  |  |  | 0.062*** | 0.007 |  | Table 3, col (3), row AfterAIGS |
| T1 | C |  | Number of trades | Augmented local linear sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | Augmented local linear sample |  | main | ✓ |  |  |  | 0.099*** | 0.007 |  | Table 4, col (1), row AfterAIGS |
| T1 | C |  | Total trading amount | Augmented local linear sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | Augmented local linear sample |  | main | ✓ |  |  |  | 0.329*** | 0.02 |  | Table 4, col (2), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | Augmented local linear sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | Augmented local linear sample |  | main | ✓ |  |  |  | 0.076*** | 0.006 |  | Table 4, col (3), row AfterAIGS |
| T1 | C |  | Number of trades | Without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | Without election-related events |  | main | ✓ |  |  |  | 0.104*** | 0.005 |  | Table 5, col (1), row AfterAIGS |
| T1 | C |  | Total trading amount | Without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | Without election-related events |  | main | ✓ |  |  |  | 0.296*** | 0.014 |  | Table 5, col (2), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | Without election-related events |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | Without election-related events |  | main | ✓ |  |  |  | 0.091*** | 0.004 |  | Table 5, col (3), row AfterAIGS |
| T1 | C |  | Number of trades | Alternative bandwidth |  | reference | ✓ |  |  |  |  |  |  | Table C.1, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | Alternative bandwidth |  | main | ✓ |  |  |  | 0.092*** | 0.007 |  | Table C.1, col (1), row AfterAIGS |
| T1 | C |  | Total trading amount | Alternative bandwidth |  | reference | ✓ |  |  |  |  |  |  | Table C.1, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | Alternative bandwidth |  | main | ✓ |  |  |  | 0.305*** | 0.02 |  | Table C.1, col (2), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | Alternative bandwidth |  | reference | ✓ |  |  |  |  |  |  | Table C.1, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | Alternative bandwidth |  | main | ✓ |  |  |  | 0.072*** | 0.006 |  | Table C.1, col (3), row AfterAIGS |
| T1 | C |  | Ratio of pro-market trades | thresholds of 0.7/0.3 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row AfterAIGS |
| T1 | T1 | C | Ratio of pro-market trades | thresholds of 0.7/0.3 |  | main | ✓ |  |  |  | 0.056*** | 0.008 |  | Table 6, col (1), row AfterAIGS |
| T1 | C |  | Ratio of pro-market trades | thresholds of 0.8/0.2 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row AfterAIGS |
| T1 | T1 | C | Ratio of pro-market trades | thresholds of 0.8/0.2 |  | main | ✓ |  |  |  | 0.043*** | 0.007 |  | Table 6, col (2), row AfterAIGS |
| T1 | C |  | Ratio of pro-market trades | thresholds of 0.9/0.1 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (3), row AfterAIGS |
| T1 | T1 | C | Ratio of pro-market trades | thresholds of 0.9/0.1 |  | main | ✓ |  |  |  | 0.033*** | 0.005 |  | Table 6, col (3), row AfterAIGS |
| T1 | C |  | Ratio of counter-market trades | thresholds of 0.7/0.3 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4), row AfterAIGS |
| T1 | T1 | C | Ratio of counter-market trades | thresholds of 0.7/0.3 |  | main | ✓ |  |  |  | -0.031*** | 0.009 |  | Table 6, col (4), row AfterAIGS |
| T1 | C |  | Ratio of counter-market trades | thresholds of 0.8/0.2 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (5), row AfterAIGS |
| T1 | T1 | C | Ratio of counter-market trades | thresholds of 0.8/0.2 |  | main | ✓ |  |  |  | -0.046*** | 0.009 |  | Table 6, col (5), row AfterAIGS |
| T1 | C |  | Ratio of counter-market trades | thresholds of 0.9/0.1 |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (6), row AfterAIGS |
| T1 | T1 | C | Ratio of counter-market trades | thresholds of 0.9/0.1 |  | main | ✓ |  |  |  | -0.046*** | 0.008 |  | Table 6, col (6), row AfterAIGS |
| T1 | C |  | Number of trades | Experienced Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (1), row AfterAIGS |
| T1 | T1 | C | Number of trades | Experienced Categories |  | main | ✓ |  |  |  | 0.047*** | 0.006 |  | Table B.1, col (1), row AfterAIGS |
| T1 | C |  | Total trading amount | Experienced Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (2), row AfterAIGS |
| T1 | T1 | C | Total trading amount | Experienced Categories |  | main | ✓ |  |  |  | 0.139*** | 0.015 |  | Table B.1, col (2), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | Experienced Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (3), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | Experienced Categories |  | main | ✓ |  |  |  | 0.042*** | 0.004 |  | Table B.1, col (3), row AfterAIGS |
| T1 | C |  | Number of trades | New Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (4), row AfterAIGS |
| T1 | T1 | C | Number of trades | New Categories |  | main | ✓ |  |  |  | 0.031*** | 0.004 |  | Table B.1, col (4), row AfterAIGS |
| T1 | C |  | Total trading amount | New Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (5), row AfterAIGS |
| T1 | T1 | C | Total trading amount | New Categories |  | main | ✓ |  |  |  | 0.085*** | 0.012 |  | Table B.1, col (5), row AfterAIGS |
| T1 | C |  | Number of unique markets traded | New Categories |  | reference | ✓ |  |  |  |  |  |  | Table B.1, col (6), row AfterAIGS |
| T1 | T1 | C | Number of unique markets traded | New Categories |  | main | ✓ |  |  |  | 0.026*** | 0.003 |  | Table B.1, col (6), row AfterAIGS |
| T1 | C |  | Prediction accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D.1, col (1), row AfterAIGS |
| T1 | T1 | C | Prediction accuracy | full sample |  | main | ✓ |  |  |  | 0.049*** | 0.009 |  | Table D.1, col (1), row AfterAIGS |
| T1 | C |  | Trading profit | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D.1, col (2), row AfterAIGS |
| T1 | T1 | C | Trading profit | full sample |  | main | ✓ |  |  |  | -27.51 | 26.0 |  | Table D.1, col (2), row AfterAIGS |
| T2 | C2 |  | Choice to trade | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Choice to trade | full sample |  | main | ✓ |  |  |  | 0.077 | 0.037 | 0.041 | text |
| T2 | C2 |  | Trading amount | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Trading amount | full sample |  | main | ✓ |  |  |  | 0.100 | 0.04 | 0.015 | text |
| T2 | C2 |  | Time spent reviewing news | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Time spent reviewing news | full sample |  | main | ✓ |  |  |  | -0.850 | 0.155 | < .001 | text |
| T2 | C2 |  | Shift in beliefs toward AIGS direction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Shift in beliefs toward AIGS direction | full sample |  | main | ✓ |  |  |  | 5.288 | 2.089 | 0.013 | text |
| T3 | C3 |  | Prediction accuracy (market level) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | Prediction accuracy (market level) | full sample |  | main | ✓ |  |  |  | 0.026*** | 0.006 |  | Table 8, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | Informational inefficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | Informational inefficiency | full sample |  | main | ✓ |  |  |  | 0.078*** | 0.009 |  | Table 8, col (2), row AfterAIGS×Treat |
| T3 | C3 |  | Number of trades (market level) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | Number of trades (market level) | full sample |  | main | ✓ |  |  |  | 0.408*** | 0.056 |  | Table E.1, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | Trading volume (market level) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | Trading volume (market level) | full sample |  | main | ✓ |  |  |  | 0.495*** | 0.125 |  | Table E.1, col (2), row AfterAIGS×Treat |
| T3 | C3 |  | Prediction accuracy (market level) | matched sample of comparable markets |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (1), row AfterAIGS×Treat |
| T3 | T3 | C3 | Prediction accuracy (market level) | matched sample of comparable markets |  | main | ✓ |  |  |  | 0.056** | 0.023 |  | Table G.1, col (1), row AfterAIGS×Treat |
| T3 | C3 |  | Informational inefficiency | matched sample of comparable markets |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (2), row AfterAIGS×Treat |
| T3 | T3 | C3 | Informational inefficiency | matched sample of comparable markets |  | main | ✓ |  |  |  | 0.075*** | 0.027 |  | Table G.1, col (2), row AfterAIGS×Treat |

### Checks: 1 failing, 155 warnings

- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 13): "we focus on existing users who had joined the platform prior to the beginning of the observation period, which enables u"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 118439 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 90571 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 31900 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 132373 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 15 of 15
- estimands: 39 in both runs, 0 only here, 0 only in r2
- estimates: 45 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 48/48
- design cells over 0 runs and the primary: 72 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'natural_experiment' by 2 of 3 readings; also regression_discontinuity (1)
- `tasks[2].task_label`: 'evaluating_classifying' by 2 of 3 readings; also None (1)
