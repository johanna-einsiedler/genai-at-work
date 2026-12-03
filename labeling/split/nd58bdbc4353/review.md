# Split extraction, a trial — The impact of generative AI on information processing: Evidence from the ban of ChatGPT in Italy (nd58bdbc4353)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 189,528 input and 142,003 output tokens, about $2.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Drafting analyst reports | Financial analysts write company reports, which are analyzed for AI-generated text footprints and industry information content. | 602 analysts affiliated with 54 brokerage houses | p. 2 ✓ “We investigate analysts’ company reports to explore whether the ban might have reduced their use of the tool.” |
| T2 | Issuing analyst forecasts | Financial analysts issue earnings forecasts for firms, which are evaluated for frequency and accuracy. | 155 analysts issuing forecasts for 107 firms | p. 13 ✓ “We construct the second dataset to examine analyst forecast frequency and accuracy.” |
| T3 | Stock market trading and pricing | Firms' stock market outcomes, such as reactions to earnings announcements and liquidity measures, are observed over time. | 228 Italian firms and 228 matched European firms | p. 12 ✓ “We compile a firm-level dataset comprising firm-level outcomes, such as bid–ask spreads and trading volumes.” |
| T4 | Writing equity reports in a laboratory experiment | Participants wrote short equity reports based on an earnings call transcript, which were compared against AI-polished and AI-generated versions. | 35 participants with backgrounds in accounting and finance | p. 16 ✓ “Specifically, we ask 35 participants to summarize the earnings call transcript on the 2022 results of Prada S.p.A. (PRDSY” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Domestic analysts during the ChatGPT ban | ChatGPT access blocked due to the ban | Domestic analysts |  |  | p. 8 ✓ “OpenAI quickly discontinued its service for IP addresses originating from Italy on March 31, 2023.” |
| T1 | T1 |  |  | Domestic analysts before the ChatGPT ban | ChatGPT access | Domestic analysts |  |  | p. 14 ✓ “The pre-ban period consists of three consecutive subperiods with 21 working days (January 2 to March 30)” |
| C2 | T1 | yes | other | Domestic analysts in Jan 2023 (s=-3) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “January 2023 (s = -3) omitted and used as the benchmark period.” |
| T2 | T1 |  |  | Domestic analysts in Feb 2023 (s=-2) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T3 | T1 |  |  | Domestic analysts in Mar 2023 (s=-1) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T4 | T1 |  |  | Domestic analysts in May 2023 (s=+1) | ChatGPT access restored | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T5 | T1 |  |  | Domestic analysts in Jun 2023 (s=+2) | ChatGPT access restored | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| C3 | T2 | yes | no_ai_after | Domestic analysts during the ChatGPT ban | ChatGPT access blocked due to the ban | Domestic analysts |  |  | p. 8 ✓ “OpenAI quickly discontinued its service for IP addresses originating from Italy on March 31, 2023.” |
| T6 | T2 |  |  | Domestic analysts before the ChatGPT ban | ChatGPT access | Domestic analysts |  |  | p. 14 ✓ “The pre-ban period consists of three consecutive subperiods with 21 working days (January 2 to March 30)” |
| C4 | T2 | yes | other | Domestic analysts in Jan 2023 (s=-3) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “January 2023 (s = -3) omitted and used as the benchmark period.” |
| T7 | T2 |  |  | Domestic analysts in Feb 2023 (s=-2) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T8 | T2 |  |  | Domestic analysts in Mar 2023 (s=-1) | ChatGPT access | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T9 | T2 |  |  | Domestic analysts in May 2023 (s=+1) | ChatGPT access restored | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T10 | T2 |  |  | Domestic analysts in Jun 2023 (s=+2) | ChatGPT access restored | Domestic analysts |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| C5 | T2 | yes | other_ai | Foreign analysts during the ChatGPT ban | Uninterrupted ChatGPT access | Foreign analysts |  |  | p. 4 ✓ “foreign analysts covering the same firms.” |
| T11 | T2 |  |  | Foreign analysts before the ChatGPT ban | ChatGPT access | Foreign analysts |  |  | p. 4 ✓ “foreign analysts covering the same firms.” |
| C6 | T2 | yes | other | All analysts during the ChatGPT ban | Mixed ChatGPT access | All analysts |  |  | p. 21 ✓ “the combined amount of forecasts by domestic and foreign analysts” |
| T12 | T2 |  |  | All analysts before the ChatGPT ban | ChatGPT access | All analysts |  |  | p. 21 ✓ “the combined amount of forecasts by domestic and foreign analysts” |
| C7 | T3 | yes | no_ai_after | Italian firms during the ChatGPT ban | Domestic market affected by ChatGPT ban | Italian firms |  |  | p. 8 ✓ “OpenAI quickly discontinued its service for IP addresses originating from Italy on March 31, 2023.” |
| T13 | T3 |  |  | Italian firms before the ChatGPT ban | ChatGPT available | Italian firms |  |  | p. 14 ✓ “The pre-ban period consists of three consecutive subperiods with 21 working days (January 2 to March 30)” |
| C8 | T3 | yes | other | Italian firms in Jan 2023 (s=-3) | ChatGPT available | Italian firms |  |  | p. 29 ✓ “January 2023 (s = -3) omitted and used as the benchmark period.” |
| T14 | T3 |  |  | Italian firms in Feb 2023 (s=-2) | ChatGPT available | Italian firms |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T15 | T3 |  |  | Italian firms in Mar 2023 (s=-1) | ChatGPT available | Italian firms |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T16 | T3 |  |  | Italian firms in May 2023 (s=+1) | ChatGPT access restored | Italian firms |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| T17 | T3 |  |  | Italian firms in Jun 2023 (s=+2) | ChatGPT access restored | Italian firms |  |  | p. 29 ✓ “the time period is s months away from April 2023” |
| C9 | T4 | yes | no_ai_concurrent | Human-only written reports | No AI assistance | Experiment participants | 35 | p. 15 ✓ “We ask 35 participants to summarize the earnings call transcript on the 2022 results of Prada S.p.A. (PRDSY).” | p. 15 ✓ “Starting with human-only written reports, we use ChatGPT 3.5 to generate two additional versions” |
| T18 | T4 |  |  | AI-polished reports | Human-written text refined by ChatGPT 3.5 | Experiment participants | 35 | p. 15 ✓ “We ask 35 participants to summarize the earnings call transcript on the 2022 results of Prada S.p.A. (PRDSY).” | p. 15 ✓ “AI-polished reports, where the human-written content was refined by the AI” |
| T19 | T4 |  |  | AI-only written reports | Reports entirely generated by ChatGPT 3.5 | Experiment participants | 35 | p. 15 ✓ “We ask 35 participants to summarize the earnings call transcript on the 2022 results of Prada S.p.A. (PRDSY).” | p. 15 ✓ “AI-only written reports, which was created by prompting ChatGPT 3.5 to summarize raw earnings call transcripts.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_perp | Perplexity | z-score | neutral | performance | other | other | output | Algorithm detecting language predictability | p. 15 ✓ “Perplexity indicates the procedural nature of AI text generation, noting that humans exhibit significant variation” |
| O1_burst | Burstiness | z-score | neutral | performance | other | other | output | Algorithm detecting variance in language predictability | p. 15 ✓ “Burstiness measures how much perplexity varies over the entire document” |
| O1_comp | Composite Score | z-score | neutral | performance | other | other | output | Average of perplexity and burstiness z-scores | p. 16 ✓ “we create a composite score of perplexity and burstiness (Composite Score) by averaging the scores” |
| O1_ind | Industry Information | percentage | neutral | performance | other | other | output | Percentage of industry-related words in the text | p. 23 ✓ “To identify the fraction of industry information discussed in analyst reports, we rely on the frequency of industry-related words” |
| O2_num | Number of Forecasts | count | up | performance | output_count | productivity_time | worker | Count of forecasts issued | p. 19 ✓ “the number of forecasts issued by analyst a on firm i in month t” |
| O2_dum | Forecast Dummy | dummy | up | performance | completion_share | productivity_time | worker | Indicator for issuing at least one forecast | p. 20 ✓ “a dummy variable (Forecast Dummy) to indicate whether an analyst issued at least one forecast during a month” |
| O2_acc | Absolute Forecast Error | percentage | down | performance | error_count | productivity_quality | worker | Difference between actual and forecasted EPS scaled by stock price | p. 22 ✓ “the absolute value of the difference between the actual and forecasted values of earnings per share deflated by the stock price” |
| O3_ret0 | Ret [0] | abnormal return | neutral | performance | other | other | output | Cumulative abnormal stock return | p. 26 ✓ “the cumulative abnormal return for firm i in four different time windows: one, three, five, or seven days centered around the earnings announcement dates.” |
| O3_ret1 | Ret [-1, +1] | abnormal return | neutral | performance | other | other | output | Cumulative abnormal stock return | p. 26 ✓ “the cumulative abnormal return for firm i in four different time windows: one, three, five, or seven days centered around the earnings announcement dates.” |
| O3_ret2 | Ret [-2, +2] | abnormal return | neutral | performance | other | other | output | Cumulative abnormal stock return | p. 26 ✓ “the cumulative abnormal return for firm i in four different time windows: one, three, five, or seven days centered around the earnings announcement dates.” |
| O3_ret3 | Ret [-3, +3] | abnormal return | neutral | performance | other | other | output | Cumulative abnormal stock return | p. 26 ✓ “the cumulative abnormal return for firm i in four different time windows: one, three, five, or seven days centered around the earnings announcement dates.” |
| O3_ba | Bid-Ask Spreads | ratio | down | performance | other | other | output | Monthly average of the daily bid-ask spreads | p. 27 ✓ “the raw (Column 1) and adjusted (Column 2) bid-ask spreads” |
| O3_aba | Adj. (Bid-Ask Spreads) | ratio | down | performance | other | other | output | Monthly average of the daily bid-ask spreads weighted by volume | p. 27 ✓ “the raw (Column 1) and adjusted (Column 2) bid-ask spreads” |
| O3_vol | Volatility | standard deviation | neutral | performance | other | other | output | Monthly standard deviation of daily raw return | p. 27 ✓ “total volatility of stock return, idiosyncratic volatility, and turnover.” |
| O3_idio | Idio_Vol | standard deviation | neutral | performance | other | other | output | Volatility of daily abnormal return | p. 27 ✓ “total volatility of stock return, idiosyncratic volatility, and turnover.” |
| O3_turn | Turnover | ratio | neutral | performance | other | other | output | Monthly average of ratio of traded shares to total shares | p. 27 ✓ “total volatility of stock return, idiosyncratic volatility, and turnover.” |
| O4_perp | Perplexity | score | neutral | performance | other | other | output | Algorithm detecting language predictability | p. 15 ✓ “Perplexity indicates the procedural nature of AI text generation, noting that humans exhibit significant variation” |
| O4_burst | Burstiness | score | neutral | performance | other | other | output | Algorithm detecting variance in language predictability | p. 15 ✓ “Burstiness measures how much perplexity varies over the entire document” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1_perp | full sample |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Perplexity. | p. 17 ✓ “The likelihood of domestic analysts’ reports being written by humans significantly increased during the ban across all three proxies compared to foreign analysts.” |
| E2 | T1 | T1 vs C | O1_burst | full sample |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Burstiness. | p. 17 ✓ “The likelihood of domestic analysts’ reports being written by humans significantly increased during the ban across all three proxies compared to foreign analysts.” |
| E3 | T1 | T1 vs C | O1_comp | full sample |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Composite Score. | p. 17 ✓ “The likelihood of domestic analysts’ reports being written by humans significantly increased during the ban across all three proxies compared to foreign analysts.” |
| E4 | T1 | T1 vs C | O1_perp | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Perplexity, for Tech Major vs non-Tech Major. | p. 18 ✓ “Table 2, Columns 4 to 6, present our findings. The three-way interaction between Italy Analyst, Ban, and Tech Major is significantly positive for perplexity and the aggregate measure.” |
| E5 | T1 | T1 vs C | O1_burst | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Burstiness, for Tech Major vs non-Tech Major. | p. 18 ✓ “Table 2, Columns 4 to 6, present our findings. The three-way interaction between Italy Analyst, Ban, and Tech Major is significantly positive for perplexity and the aggregate measure.” |
| E6 | T1 | T1 vs C | O1_comp | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 2 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Composite Score, for Tech Major vs non-Tech Major. | p. 18 ✓ “Table 2, Columns 4 to 6, present our findings. The three-way interaction between Italy Analyst, Ban, and Tech Major is significantly positive for perplexity and the aggregate measure.” |
| E7 | T1 | T1 vs C | O1_ind | full sample |  | ai_vs_no_ai |  | Table 7 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information. | p. 24 ✓ “Table 7, Column 1, indicates a significant increase of 8.43% (relative to the sample mean) in Industry Information for domestic analysts compared to their foreign peers during the ban.” |
| E8 | T1 | T1 vs C | O1_ind | Ex-Ante Prob (AI-Generated Text) vs others |  | ai_vs_no_ai |  | Table 7 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information, for Ex-Ante Prob (AI-Generated Text) vs others. | p. 24 ✓ “The effect is stronger for domestic analysts with higher ex-ante ChatGPT utilization in the pre-ban period or a technical degree (Columns 2 and 3).” |
| E9 | T1 | T1 vs C | O1_ind | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 7 | In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information, for Tech Major vs non-Tech Major. | p. 24 ✓ “The effect is stronger for domestic analysts with higher ex-ante ChatGPT utilization in the pre-ban period or a technical degree (Columns 2 and 3).” |
| E10 | T1 | C2 vs C | O1_perp | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Perplexity, at Jan 2023 (s=-3). | p. 29 ✓ “There is a spike in the probability of human-generated content for domestic analysts during the ban (due to the ChatGPT ban) compared to their international counterparts.” |
| E11 | T1 | T2 vs C2 | O1_perp | full sample | Feb 2023 (s=-2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Feb 2023 (s=-2). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E12 | T1 | T3 vs C2 | O1_perp | full sample | Mar 2023 (s=-1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Mar 2023 (s=-1). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E13 | T1 | T4 vs C2 | O1_perp | full sample | May 2023 (s=+1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at May 2023 (s=+1). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E14 | T1 | T5 vs C2 | O1_perp | full sample | Jun 2023 (s=+2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Jun 2023 (s=+2). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E15 | T1 | C2 vs C | O1_burst | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Burstiness, at Jan 2023 (s=-3). | p. 29 ✓ “There is a spike in the probability of human-generated content for domestic analysts during the ban (due to the ChatGPT ban) compared to their international counterparts.” |
| E16 | T1 | T2 vs C2 | O1_burst | full sample | Feb 2023 (s=-2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Feb 2023 (s=-2). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E17 | T1 | T3 vs C2 | O1_burst | full sample | Mar 2023 (s=-1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Mar 2023 (s=-1). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E18 | T1 | T4 vs C2 | O1_burst | full sample | May 2023 (s=+1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at May 2023 (s=+1). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E19 | T1 | T5 vs C2 | O1_burst | full sample | Jun 2023 (s=+2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Jun 2023 (s=+2). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E20 | T1 | C2 vs C | O1_comp | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Composite Score, at Jan 2023 (s=-3). | p. 29 ✓ “There is a spike in the probability of human-generated content for domestic analysts during the ban (due to the ChatGPT ban) compared to their international counterparts.” |
| E21 | T1 | T2 vs C2 | O1_comp | full sample | Feb 2023 (s=-2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Feb 2023 (s=-2). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E22 | T1 | T3 vs C2 | O1_comp | full sample | Mar 2023 (s=-1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Mar 2023 (s=-1). | p. 29 ✓ “We find no significant disparities in AI-generated content in the analysts’ reports in the periods leading up to the ban” |
| E23 | T1 | T4 vs C2 | O1_comp | full sample | May 2023 (s=+1) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at May 2023 (s=+1). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E24 | T1 | T5 vs C2 | O1_comp | full sample | Jun 2023 (s=+2) | other |  | Figure 1 | In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Jun 2023 (s=+2). | p. 29 ✓ “After ChatGPT was restored, the differences between domestic and foreign analysts’ AI-generated contents disappeared in the two months post-periods.” |
| E25 | T2 | T6 vs C3 | O2_num | full sample |  | ai_vs_no_ai |  | Table 3, Table 4, Table 5 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts. | p. 19 ✓ “We observe a significant decrease in the number of forecasts by domestic analysts compared to foreign analysts during the ban.” |
| E26 | T2 | T6 vs C3 | O2_num | Ex-Ante Prob (AI-Generated Text) vs others |  | ai_vs_no_ai |  | Table 4, Table 5 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Ex-Ante Prob (AI-Generated Text) vs others. | p. 20 ✓ “The decline in information intermediation during the ban was concentrated among domestic analysts with a technical degree or with a higher chance of using ChatGPT to prepare reports in the pre-ban period.” |
| E27 | T2 | T6 vs C3 | O2_num | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 4, Table 5 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Tech Major vs non-Tech Major. | p. 20 ✓ “The decline in information intermediation during the ban was concentrated among domestic analysts with a technical degree or with a higher chance of using ChatGPT to prepare reports in the pre-ban period.” |
| E28 | T2 | T12 vs C6 | O2_num | full sample |  | other |  | Table 5 | In Issuing analyst forecasts, All analysts before the ChatGPT ban versus All analysts during the ChatGPT ban on Number of Forecasts. | p. 21 ✓ “turning to the total number of forecasts by domestic and foreign analysts for Italian firms in Column 1, our evidence suggests that net information production was likely to have decreased” |
| E29 | T2 | T11 vs C5 | O2_num | full sample |  | ai_vs_ai |  | Table 5 | In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts. | p. 21 ✓ “we do not find any significant changes in information production by foreign analysts from the period before the ban to during the ban (Column 5)” |
| E30 | T2 | T11 vs C5 | O2_num | Ex-Ante Prob (AI-Generated Text) vs others |  | ai_vs_ai |  | Table 5 | In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts, for Ex-Ante Prob (AI-Generated Text) vs others. | p. 21 ✓ “there are no significant differential impacts across foreign analysts with different propensities for using ChatGPT (Columns 6 and 7).” |
| E31 | T2 | T11 vs C5 | O2_num | Tech Major vs non-Tech Major |  | ai_vs_ai |  | Table 5 | In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts, for Tech Major vs non-Tech Major. | p. 21 ✓ “there are no significant differential impacts across foreign analysts with different propensities for using ChatGPT (Columns 6 and 7).” |
| E32 | T2 | T6 vs C3 | O2_acc | full sample |  | ai_vs_no_ai |  | Table 6 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error. | p. 22 ✓ “Column 1 shows a significant increase of 0.95% (8% of the sample standard deviation) in the absolute forecast error by domestic analysts compared to their foreign peers during the ban.” |
| E33 | T2 | T6 vs C3 | O2_acc | Ex-Ante Prob (AI-Generated Text) vs others |  | ai_vs_no_ai |  | Table 6 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error, for Ex-Ante Prob (AI-Generated Text) vs others. | p. 22 ✓ “We find that the decline in forecast accuracy during the ban was more pronounced for domestic analysts with a technical degree or higher ex-ante utilization in the pre-ban period.” |
| E34 | T2 | T6 vs C3 | O2_acc | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table 6 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error, for Tech Major vs non-Tech Major. | p. 22 ✓ “We find that the decline in forecast accuracy during the ban was more pronounced for domestic analysts with a technical degree or higher ex-ante utilization in the pre-ban period.” |
| E35 | T2 | T6 vs C3 | O2_dum | full sample |  | ai_vs_no_ai |  | Table OA2, Table OA3 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy. | p. 20 ✓ “we obtain consistent results using a dummy variable (Forecast Dummy) to indicate whether an analyst issued at least one forecast during a month” |
| E36 | T2 | T6 vs C3 | O2_dum | Ex-Ante Prob (AI-Generated Text) vs others |  | ai_vs_no_ai |  | Table OA2 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Ex-Ante Prob (AI-Generated Text) vs others. | p. 20 ✓ “we obtain consistent results using a dummy variable (Forecast Dummy) to indicate whether an analyst issued at least one forecast during a month” |
| E37 | T2 | T6 vs C3 | O2_dum | Tech Major vs non-Tech Major |  | ai_vs_no_ai |  | Table OA2 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Tech Major vs non-Tech Major. | p. 20 ✓ “we obtain consistent results using a dummy variable (Forecast Dummy) to indicate whether an analyst issued at least one forecast during a month” |
| E38 | T2 | T6 vs C3 | O2_num | Low Social Connection vs others |  | ai_vs_no_ai |  | Table OA3 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Low Social Connection vs others. | p. 20 ✓ “we conduct placebo tests, as shown in Table OA3, to verify that analyst characteristics other than Tech Major did not drive our results, including the number of connections” |
| E39 | T2 | T6 vs C3 | O2_dum | Low Social Connection vs others |  | ai_vs_no_ai |  | Table OA3 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Low Social Connection vs others. | p. 20 ✓ “we conduct placebo tests, as shown in Table OA3, to verify that analyst characteristics other than Tech Major did not drive our results, including the number of connections” |
| E40 | T2 | T6 vs C3 | O2_num | Low Experience vs others |  | ai_vs_no_ai |  | Table OA3 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Low Experience vs others. | p. 20 ✓ “we conduct placebo tests, as shown in Table OA3, to verify that analyst characteristics other than Tech Major did not drive our results, including the number of connections and work experience.” |
| E41 | T2 | T6 vs C3 | O2_dum | Low Experience vs others |  | ai_vs_no_ai |  | Table OA3 | In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Low Experience vs others. | p. 20 ✓ “we conduct placebo tests, as shown in Table OA3, to verify that analyst characteristics other than Tech Major did not drive our results, including the number of connections and work experience.” |
| E42 | T2 | C4 vs C3 | O2_num | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 2 | In Issuing analyst forecasts, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Number of Forecasts, at Jan 2023 (s=-3). | p. 29 ✓ “We find that domestic analysts decreased their forecast frequency during the ban period (s = 0)” |
| E43 | T2 | T7 vs C4 | O2_num | full sample | Feb 2023 (s=-2) | other |  | Figure 2 | In Issuing analyst forecasts, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Feb 2023 (s=-2). | p. 39 ✓ “Frequency We assess the dynamic treatment effects of the ChatGPT ban on analyst forecast frequency” |
| E44 | T2 | T8 vs C4 | O2_num | full sample | Mar 2023 (s=-1) | other |  | Figure 2 | In Issuing analyst forecasts, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Mar 2023 (s=-1). | p. 39 ✓ “Frequency We assess the dynamic treatment effects of the ChatGPT ban on analyst forecast frequency” |
| E45 | T2 | T9 vs C4 | O2_num | full sample | May 2023 (s=+1) | other |  | Figure 2 | In Issuing analyst forecasts, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at May 2023 (s=+1). | p. 29 ✓ “the effect reverses in the two months after ChatGPT was restored in Italy (s = +1 to +2).” |
| E46 | T2 | T10 vs C4 | O2_num | full sample | Jun 2023 (s=+2) | other |  | Figure 2 | In Issuing analyst forecasts, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Jun 2023 (s=+2). | p. 29 ✓ “the effect reverses in the two months after ChatGPT was restored in Italy (s = +1 to +2).” |
| E47 | T3 | T13 vs C7 | O3_ret0 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [0]. | p. 26 ✓ “Table 8 shows that the market reaction to earnings announcements is stronger for domestic firms than for comparable foreign firms during the ban period compared to the pre-ban period.” |
| E48 | T3 | T13 vs C7 | O3_ret1 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-1, +1]. | p. 26 ✓ “Table 8 shows that the market reaction to earnings announcements is stronger for domestic firms than for comparable foreign firms during the ban period compared to the pre-ban period.” |
| E49 | T3 | T13 vs C7 | O3_ret2 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-2, +2]. | p. 26 ✓ “Table 8 shows that the market reaction to earnings announcements is stronger for domestic firms than for comparable foreign firms during the ban period compared to the pre-ban period.” |
| E50 | T3 | T13 vs C7 | O3_ret3 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-3, +3]. | p. 26 ✓ “Table 8 shows that the market reaction to earnings announcements is stronger for domestic firms than for comparable foreign firms during the ban period compared to the pre-ban period.” |
| E51 | T3 | T13 vs C7 | O3_ba | full sample |  | ai_vs_no_ai |  | Table 9 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Bid-Ask Spreads. | p. 27 ✓ “Table 9 shows that both the raw (Column 1) and adjusted (Column 2) bid–ask spreads increased significantly” |
| E52 | T3 | T13 vs C7 | O3_aba | full sample |  | ai_vs_no_ai |  | Table 9, Table 10 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads). | p. 27 ✓ “Table 9 shows that both the raw (Column 1) and adjusted (Column 2) bid–ask spreads increased significantly” |
| E53 | T3 | T13 vs C7 | O3_aba | High Analyst Coverage vs others |  | ai_vs_no_ai |  | Table 10 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Analyst Coverage vs others. | p. 28 ✓ “Firms with limited analyst coverage (Column 1) are more prone to information processing constraints and experience decreased liquidity during the ban.” |
| E54 | T3 | T13 vs C7 | O3_aba | High Foreign Investor vs others |  | ai_vs_no_ai |  | Table 10 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Foreign Investor vs others. | p. 28 ✓ “Firms with higher foreign ownership (Column 2) exhibit a smaller increase in information asymmetry” |
| E55 | T3 | T13 vs C7 | O3_aba | High Institutional Investor vs others |  | ai_vs_no_ai |  | Table 10 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Institutional Investor vs others. | p. 28 ✓ “firms with higher institutional ownership (High Institution, Column 3) tend to exhibit a smaller increase in bid–ask spreads.” |
| E56 | T3 | T13 vs C7 | O3_vol | full sample |  | ai_vs_no_ai |  | Table OA4 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Volatility. | p. 27 ✓ “We show in Table OA 4 similar results on total volatility of stock return, idiosyncratic volatility, and turnover.” |
| E57 | T3 | T13 vs C7 | O3_idio | full sample |  | ai_vs_no_ai |  | Table OA4 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Idio_Vol. | p. 27 ✓ “We show in Table OA 4 similar results on total volatility of stock return, idiosyncratic volatility, and turnover.” |
| E58 | T3 | T13 vs C7 | O3_turn | full sample |  | ai_vs_no_ai |  | Table OA4 | In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Turnover. | p. 27 ✓ “We show in Table OA 4 similar results on total volatility of stock return, idiosyncratic volatility, and turnover.” |
| E59 | T3 | C8 vs C7 | O3_ba | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 3 | In Stock market trading and pricing, Italian firms in Jan 2023 (s=-3) versus Italian firms during the ChatGPT ban on Bid-Ask Spreads, at Jan 2023 (s=-3). | p. 30 ✓ “There is a spike in the bid-ask spreads during the ban, consistent with greater information asymmetry among investors.” |
| E60 | T3 | T14 vs C8 | O3_ba | full sample | Feb 2023 (s=-2) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Feb 2023 (s=-2) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Feb 2023 (s=-2). | p. 29 ✓ “We find no significant disparities in bid–ask spreads (adjusted bid–ask spreads) across domestic and foreign firms during the periods leading up to the ban” |
| E61 | T3 | T15 vs C8 | O3_ba | full sample | Mar 2023 (s=-1) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Mar 2023 (s=-1) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Mar 2023 (s=-1). | p. 29 ✓ “We find no significant disparities in bid–ask spreads (adjusted bid–ask spreads) across domestic and foreign firms during the periods leading up to the ban” |
| E62 | T3 | T16 vs C8 | O3_ba | full sample | May 2023 (s=+1) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in May 2023 (s=+1) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at May 2023 (s=+1). | p. 30 ✓ “After ChatGPT is restored, the differences in bid–ask spreads between Italy and matched control firms reverse back to zero over the subsequent two months.” |
| E63 | T3 | T17 vs C8 | O3_ba | full sample | Jun 2023 (s=+2) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Jun 2023 (s=+2) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Jun 2023 (s=+2). | p. 30 ✓ “After ChatGPT is restored, the differences in bid–ask spreads between Italy and matched control firms reverse back to zero over the subsequent two months.” |
| E64 | T3 | C8 vs C7 | O3_aba | full sample | Jan 2023 (s=-3) | ai_vs_no_ai |  | Figure 3 | In Stock market trading and pricing, Italian firms in Jan 2023 (s=-3) versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), at Jan 2023 (s=-3). | p. 30 ✓ “There is a spike in the bid-ask spreads during the ban, consistent with greater information asymmetry among investors.” |
| E65 | T3 | T14 vs C8 | O3_aba | full sample | Feb 2023 (s=-2) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Feb 2023 (s=-2) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Feb 2023 (s=-2). | p. 29 ✓ “We find no significant disparities in bid–ask spreads (adjusted bid–ask spreads) across domestic and foreign firms during the periods leading up to the ban” |
| E66 | T3 | T15 vs C8 | O3_aba | full sample | Mar 2023 (s=-1) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Mar 2023 (s=-1) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Mar 2023 (s=-1). | p. 29 ✓ “We find no significant disparities in bid–ask spreads (adjusted bid–ask spreads) across domestic and foreign firms during the periods leading up to the ban” |
| E67 | T3 | T16 vs C8 | O3_aba | full sample | May 2023 (s=+1) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in May 2023 (s=+1) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at May 2023 (s=+1). | p. 30 ✓ “After ChatGPT is restored, the differences in bid–ask spreads between Italy and matched control firms reverse back to zero over the subsequent two months.” |
| E68 | T3 | T17 vs C8 | O3_aba | full sample | Jun 2023 (s=+2) | other |  | Figure 3 | In Stock market trading and pricing, Italian firms in Jun 2023 (s=+2) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Jun 2023 (s=+2). | p. 30 ✓ “After ChatGPT is restored, the differences in bid–ask spreads between Italy and matched control firms reverse back to zero over the subsequent two months.” |
| E69 | T4 | T18 vs C9 | O4_perp | full sample |  | ai_vs_no_ai |  |  | In Writing equity reports in a laboratory experiment, AI-polished reports versus Human-only written reports on Perplexity. | p. 15 ✓ “perplexity and burstiness decrease by 14.2% and 25.5%, respectively, in AI-polished reports” |
| E70 | T4 | T18 vs C9 | O4_burst | full sample |  | ai_vs_no_ai |  |  | In Writing equity reports in a laboratory experiment, AI-polished reports versus Human-only written reports on Burstiness. | p. 15 ✓ “perplexity and burstiness decrease by 14.2% and 25.5%, respectively, in AI-polished reports” |
| E71 | T4 | T19 vs C9 | O4_perp | full sample |  | ai_vs_no_ai |  |  | In Writing equity reports in a laboratory experiment, AI-only written reports versus Human-only written reports on Perplexity. | p. 15 ✓ “perplexity and burstiness decrease by ... 16.7% and 35.0% in AI-only written reports” |
| E72 | T4 | T19 vs C9 | O4_burst | full sample |  | ai_vs_no_ai |  |  | In Writing equity reports in a laboratory experiment, AI-only written reports versus Human-only written reports on Burstiness. | p. 15 ✓ “perplexity and burstiness decrease by ... 16.7% and 35.0% in AI-only written reports” |

## b. The exhibits as printed

### Table 1 (p. 40) — Summary Statistics

Cells found on the page: 60/60 (table_cells).

**Panel Analyst-Level Sample of Analyst Reports**

**Analyst-Level Sample of Analyst Reports**
| Variable | Obs. | Mean | St. Dev. | 10% | 25% | Median | 75% | 90% |
|---|---|---|---|---|---|---|---|---|
| Composite Score | 1208 | 0.049 | 0.505 ভর্তি -0.403 | -0.261 | -0.069 | 0.207 | 0.630 |  |
| Perplexity | 1208 | 0.088 | 1.009 | -0.936 | -0.545 | -0.090 | 0.496 | 1.130 |
| Burstiness | 1208 | 0.058 | 1.062 | -0.500 | -0.432 | -0.242 | 0.050 | 0.767 |
| Industry Information | 1208 | 2.338 | 1.173 | 1.366 | 1.654 | 1.989 | 2.637 | 4.021 |
| Tech Major | 1208 | 0.529 | 0.499 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 |
| Working Years | 1208 | 18.019 | 8.916 | 6.000 | 9.000 | 16.000 | 23.000 | 28.000 |
| Social Connection | 1208 | 437.815 | 126.992 | 221.500 | 447.750 | 500.000 | 500.000 | 500.000 |

**Panel Analyst-Firm-Level Sample of Analyst Forecasts**

**Analyst-Firm-Level Sample of Analyst Forecasts**
| Variable | Obs. | Mean | St. Dev. | 10% | 25% | Median | 75% | 90% |
|---|---|---|---|---|---|---|---|---|
| Number of Forecasts | 2084 | 0.327 | 0.528 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| Forecast Dummy | 2084 | 0.299 | 0.458 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| Forecast Accuracy | 362 | 0.043 | 0.119 | 0.001 | 0.002 | 0.009 | 0.031 | 0.091 |
| Tech Major | 2036 | 0.505 | 0.500 | 0.000 | 0.000 | 1.000 | 1.000 | 1.000 |
| Working Years | 2036 | 11.413 | 6.982 | 2.000 | 5.000 | 11.000 | 17.000 | 22.000 |
| Social Connection | 2036 | 419.796 | 134.317 | 197.000 | 362.000 | 500.000 | 500.000 | 500.000 |

**Panel Firm-Level Sample**

**Firm-Level Sample**
| Variable | Obs. | Mean | St. Dev. | 10% | 25% | Median | 75% | 90% |
|---|---|---|---|---|---|---|---|---|
| Volatility | 1824 | 2.169 | 1.349 | 1.085 | 1.387 | 1.844 | 2.477 | 3.439 |
| Turnover | 1814 | 19.322 | 25.014 | 2.290 | 5.074 | 11.351 | 23.625 | 41.269 |
| Bid–Ask | 1820 | 0.016 | 0.019 | 0.001 | 0.002 | 0.010 | 0.021 | 0.038 |
| Adj. (Bid–Ask) | 1810 | 0.016 | 0.020 | 0.001 | 0.002 | 0.009 | 0.020 | 0.040 |
| UE | 233 | 0.010 | 0.045 | -0.073 | -0.012 | 0.004 | 0.024 | 0.170 |
| Market Cap | 1824 | 2.019 | 4.776 | 0.019 | 0.081 | 0.315 | 1.577 | 5.305 |
| ROA | 1824 | 0.044 | 0.102 | -0.011 | 0.016 | 0.051 | 0.088 | 0.127 |

*Notes:* This table presents the summary statistics for the variables used in our main specifications. In particular, it reports the number of observations, mean s, medians, and standard deviations, as well as the 10th, 25th, 50th, 75th, and 90th percentiles for three samples: the analyst-level sample (characterizing analyst reports), the analyst-firm level sample (focusing on analyst forecasts), and the firm-level sample (analyzing capital market characteristics). See Variable Definition in the Appendix for detailed variable definitions.

### Table 2 (p. 41) — Impact of the ChatGPT Ban on the Probability of AI-Generated Content in Analyst Reports

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Perplexity | (2) Burstiness | (3) Composite Score | (4) Perplexity | (5) Burstiness | (6) Composite Score |
|---|---|---|---|---|---|---|
| Italy Analyst × Ban | 0.399** | 0.654** | 0.351*** | 0.044 | 0.397** | 0.147 |
| Italy Analyst × Ban (SE) | (0.190) | (0.283) | (0.110) | (0.203) | (0.164) | (0.091) |
| Italy Analyst × Ban × Tech Major |  |  |  | 0.611** | 0.398 | 0.337** |
| Italy Analyst × Ban × Tech Major (SE) |  |  |  | (0.278) | (0.359) | (0.141) |
| Ban × Tech Major |  |  |  | -0.078 | 0.126 | 0.016 |
| Ban × Tech Major (SE) |  |  |  | (0.084) | (0.131) | (0.053) |
| Italy Analyst × Tech Major |  |  |  | -0.009 | 0.236 | 0.075 |
| Italy Analyst × Tech Major (SE) |  |  |  | (0.148) | (0.175) | (0.071) |
| Italy Analyst | -0.288*** | -0.452* | -0.247*** | -0.280** | -0.587** | -0.289*** |
| Italy Analyst (SE) | (0.104) | (0.244) | (0.085) | (0.122) | (0.269) | (0.094) |
| Tech Major |  |  |  | -0.037 | -0.119 | -0.052 |
| Tech Major (SE) |  |  |  | (0.057) | (0.105) | (0.040) |
| Controls | Yes | Yes | Yes | Yes | Yes | Yes |
| Brokerage FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 1,208 | 1,208 | 1,208 | 1,208 | 1,208 | 1,208 |
| R2 | 0.65 | 0.17 | 0.40 | 0.66 | 0.18 | 0.41 |

*Notes:* This table reports the results of testing whether the ChatGPT ban affected the analysts’ utilization of AI in drafting analyst reports. We adop t two established metrics from the computer science literature that help with AI-generated text detection (AGTD): perplexity and burstiness. Empirically, we employ a difference-in-differences design to estimate whether the probability of using human writing increased for domestic analysts during the ban period compared to their international peers, with the following specification: Text Characteristicsa,t = β1Italy Analysta × Bant+β2Italy Analysta+Controls+αt+γn+ϵa,t, where the score of AI -generated texts is proxied by perplexity, burstiness, and a composite score of perplexity and burstiness ( Composite Score) for analyst a in month t. Higher levels of perplexity and burstiness imply a greater likelihood of human writing. Italy Analyst is a dummy variable indicating domestic analysts, and Ban is a time dummy that equals one for the ban period and zero for the pre-periods from January to March 2023. Control variables include a set of analysts’ characteristics, including work experience, social connection, and education. We a dd brokerage-house and month fixed effects. Standard errors are clustered at the analyst level.

### Table 3 (p. 42) — Impact of the ChatGPT Ban on Analyst Forecast Frequency

Cells found on the page: 13/13 (table_cells).

| VARIABLES | (1) # of Forecast | (2) # of Forecast | (3) # of Forecast |
|---|---|---|---|
| Italy Analyst × Ban | -0.125** | -0.111** | -0.111** |
| Italy Analyst × Ban (SE) | (0.054) | (0.046) | (0.046) |
| Controls | Yes | No | No |
| Firm FE | Yes | No | No |
| Month FE | Yes | No | No |
| Analyst FE | Yes | Yes | No |
| Firm-by-Month FE | No | Yes | Yes |
| Analyst-by-Firm FE | No | No | Yes |
| Observations | 2,084 | 2,084 | 2,084 |
| R2 | 0.21 | 0.44 | 0.51 |

*Notes:* This table reports the results of testing whether the ChatGPT ban affected analyst forecast frequency. Empirically, we assess the difference in the changes in forecast frequency among domestic versus foreign analysts using the following specification: Forecasti,a,t = β1Italy Analysti × Bant+ αi,t +γi,a+𝜖i,a,𝑡, where Forecasti,a,t is the forecast outcome of an analyst a covering firm i in month t, Italy Analyst is a dummy variable indicating domestic analysts, and Ban is a time dummy that equals one for the ban period and zero for the pre-periods from January to March 2023. Column 1 controls for firm-level effects, as well as firm, analyst, and month fixed effects. Column 2 (3) controls for a tighter set of fixed effects of analyst- and firm-by-month (firm by month and analyst by firm) fixed effects. Standard errors are clustered by industry.

### Table 4 (p. 43) — Cross-Sectional Tests of Analyst Forecast Frequency

Cells found on the page: 49/49 (table_cells).

| VARIABLES | (1) # of Forecast - Ex-Ante Prob (AI-Generated Text) | (2) # of Forecast - Ex-Ante Prob (AI-Generated Text) | (3) # of Forecast - Ex-Ante Prob (AI-Generated Text) | (4) # of Forecast - Tech Major | (5) # of Forecast - Tech Major | (6) # of Forecast - Tech Major |
|---|---|---|---|---|---|---|
| Italy Analyst × Ban × D | -0.203** | -0.277** | -0.277** | -0.371** | -0.437** | -0.437** |
| Italy Analyst × Ban × D (SE) | (0.090) | (0.111) | (0.111) | (0.166) | (0.190) | (0.190) |
| Italy Analyst × Ban | 0.053 | 0.120 | 0.120 | 0.092 | 0.118 | 0.118 |
| Italy Analyst × Ban (SE) | (0.075) | (0.099) | (0.099) | (0.127) | (0.123) | (0.123) |
| Ban × D | 0.006 | -0.045 | -0.045 | 0.093 | 0.168 | 0.168 |
| Ban × D (SE) | (0.095) | (0.053) | (0.053) | (0.108) | (0.145) | (0.145) |
| Controls | Yes | No | No | Yes | No | No |
| Firm FE | Yes | No | No | Yes | No | No |
| Month FE | Yes | No | No | Yes | No | No |
| Analyst FE | Yes | Yes | No | Yes | Yes | No |
| Firm-by-Month FE | No | Yes | Yes | No | Yes | Yes |
| Analyst-by-Firm FE | No | No | Yes | No | No | Yes |
| Observations | 944 | 944 | 944 | 2,036 | 2,036 | 2,036 |
| R2 | 0.24 | 0.53 | 0.59 | 0.23 | 0.45 | 0.52 |

*Notes:* This table reports the results of cross-sectional tests to determine the impact of the ChatGPT ban on analyst forecast frequency. We hypothesize that analysts who were more likely to have adopted ChatGPT in the pre-ban period would be more affected by the ban. Empirically, we employ two proxies for the likelihood of ChatGPT usage: Ex-Ante Prob (AI-Generated Text), which is a dummy variable set to one if the analyst’s reports in the pre-ban period were more likely to be written by AI (i.e., the composite score of perplexity and burstiness (Composite Score) was lower than the sample median) , and Tech Major, which indicates whether the analysts had a technical education background. We estimate different specifications with three sets of fixed effects. Columns 1 and 4 control for firm -level controls, as well as firm, analyst, and month fixed effects. Columns 2 and 5 co ntrol for analyst - and firm-by-month fixed effects. Columns 3 and 6 control for firm-by-month and analyst-by-firm fixed effects. Standard errors are clustered by industry.

### Table 5 (p. 44) — Do Foreign Analysts Take Up the Slack?

Cells found on the page: 29/29 (table_cells).

| VARIABLES | (1) # of Forecasts - All Analysts | (2) # of Forecasts - Domestic Analysts | (3) # of Forecasts - Domestic Analysts - Ex-Ante Prob (AI-Generated Text) | (4) # of Forecasts - Domestic Analysts - Tech Major | (5) # of Forecasts - Foreign Analysts | (6) # of Forecasts - Foreign Analysts - Ex-Ante Prob (AI-Generated Text) | (7) # of Forecasts - Foreign Analysts - Tech Major |
|---|---|---|---|---|---|---|---|
| Ban | -0.058 | -0.100** |  |  | 0.005 |  |  |
| Ban (SE) | (0.046) | (0.036) |  |  | (0.074) |  |  |
| Ban × D |  |  | -0.235*** | -0.276*** |  | 0.021 | 0.138 |
| Ban × D (SE) |  |  | (0.049) | (0.087) |  | (0.071) | (0.151) |
| Analyst-by-Firm FE | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Firm-by-Month FE | No | No | Yes | Yes | No | Yes | Yes |
| Observations | 2,084 | 1,252 | 628 | 1,204 | 832 | 316 | 832 |
| R2 | 0.26 | 0.24 | 0.70 | 0.62 | 0.27 | 0.65 | 0.54 |

*Notes:* This table displays the results for tests of whether foreign analysts took up the slack and compensated for domestic analysts’ reduced information production. Column 1 shows the changes in the total number of forecasts by both domestic and foreign analysts received by Italian firms from before to during the ban. Column 2 (5) shows the changes in the total number of forecasts by domestic (foreign) analysts. Columns 3 and 4 ( 6 and 7) further partition the domestic (foreign) analysts by the ex -ante probabilities of AI -generated content appearing in their reports before the ban and their educational backgrounds. Ex-Ante Prob (AI-Generated Text) is a dummy variable set to one if the analysts’ reports in the pre-ban period were more likely to be written by AI (i.e., the composite score of perplexity and burstiness (Composite Score) was lower than the sample median). Tech Major indicates whether the analysts had a technical education background. Standard errors are clustered by industry.

### Table 6 (p. 45) — Effects of ChatGPT Ban on Analyst Forecast Accuracy

Cells found on the page: 21/21 (table_cells).

| VARIABLES | (1) Absolute Forecast Error (*100) | (2) Absolute Forecast Error (*100) - Ex-Ante Prob (AI-Generated Text) | (3) Absolute Forecast Error (*100) - Tech Major |
|---|---|---|---|
| Italy Analyst × Ban | 0.946*** | 0.391 | 0.919*** |
| Italy Analyst × Ban (SE) | (0.040) | (0.224) | (0.051) |
| Italy Analyst × Ban × D |  | 0.269*** | 0.219** |
| Italy Analyst × Ban × D (SE) |  | (0.077) | (0.088) |
| Ban × D |  | -0.069** | -0.216*** |
| Ban × D (SE) |  | (0.022) | (0.033) |
| Controls | Yes | Yes | Yes |
| Analyst-by-Firm FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| Observations | 362 | 149 | 348 |
| R2 | 0.90 | 0.89 | 0.90 |

*Notes:* This table reports the effects of the ChatGPT ban on analyst forecast accuracy. Specifically, we assess how forecast accuracy changed from before to during the ban for domestic versus foreign analysts using the following specifications: Forecast Accuracyi,a,t=β1Italy Analysta × Bant + αt + γi,a+ ϵi,a,t, where Forecast Accuracyi,a,t is the absolute forecast error for analyst a covering firm i in month t, calculated as the absolute value of the difference between the actual earnings per share and the forecasted value of EPS, then deflated by the stock price two days before the announcement of the earnings forecasts . We control for a vector of lagged firm -level characteristics: book -to-market ratio, idiosyncratic volatility, market capitalization, and stock return over the last month. Italy Analyst is a dummy variable indicating domestic analysts, and Ban is a time dummy that equals one for the ban period and zero for the pre-periods (i.e., January to March). We employ two proxies for the likelihood of ChatGPT usage: Ex-Ante Prob (AI-Generated Text), which is a dummy variable set to one if the analyst’s reports in the pre -ban period were more likely to be written by AI (i.e., the composite score of perplexity and burstiness [Composite Score] was lower than the sample median), and Tech Major, which indicates whether the analysts had a technical education background. We further include analyst -by-firm and month fixed effects. Standard errors are clustered by industry.

### Table 7 (p. 46) — Effects of ChatGPT Ban on Analysts’ Processing of Industry-Related Information

Cells found on the page: 35/35 (table_cells).

| VARIABLES | (1) Industry Information | (2) Industry Information - Ex-Ante Prob (AI-Generated Text) | (3) Industry Information - Tech Major |
|---|---|---|---|
| Italy Analyst × Ban | 0.197* | -0.0002 | 0.060 |
| Italy Analyst × Ban (SE) | (0.109) | (0.080) | (0.132) |
| Italy Analyst × Ban × D |  | 0.387** | 0.441** |
| Italy Analyst × Ban × D (SE) |  | (0.181) | (0.213) |
| Italy Analyst | -0.065 | -0.034 | 0.037 |
| Italy Analyst (SE) | (0.069) | (0.075) | (0.077) |
| Ban × D |  | -0.120** | -0.440*** |
| Ban × D (SE) |  | (0.057) | (0.059) |
| Italy Analyst × D |  | -0.047 | -0.331*** |
| Italy Analyst × D (SE) |  | (0.077) | (0.090) |
| D |  | 0.012 | 0.220*** |
| D (SE) |  | (0.046) | (0.054) |
| Controls | Yes | Yes | Yes |
| Brokerage FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| Observations | 1,208 | 1,155 | 1,208 |
| R2 | 0.63 | 0.62 | 0.64 |

*Notes:* This table reports the effects of the ChatGPT ban on analysts’ processing of industry-related information. If the ChatGPT ban negatively affected the analysts’ information processing capacity, the analysts may have rationally allocated more attention to processing industry-related information as opposed to firm -specific information. Empirically, we rel y on the frequency of industry -related words in analyst reports . We first select “industry,” “macroeconomy,” and “market” as seed words. Second, we employ the word embedding model, “word2vec,” to learn all the similar words in the analyst reports . Third, we select a comprehensive industry-related word list based on the output of the word embedding model . Industry Information for all reports issued by analyst a in month t is defined as follows: Industry Informationa,t= ∑ Industry Words𝑟,𝑎,𝑡 Lengthr,a, t 𝑁𝑎,𝑡 𝑟=1 /Na,t , where Industry Wordsr,𝑎,t is the number of all industry -related words in report r issued by analyst a in month t, and Lengthr,a,t is the number of words in report r by analyst a in month t. Na,t is the number of reports issued by analyst a in month t. We multiply Industry Information by 100 to express it as a percentage. We control for a vector of analyst-level characteristics: work experience, social connection, and the highest degree obtained. We further include brokerage-house and month fixed effects. Standard errors are clustered by analyst.

### Table 8 (p. 47) — Impact of the ChatGPT Ban on Market Reaction to Earnings Announcements

Cells found on the page: 57/57 (table_cells).

| VARIABLES | (1) Ret [0] | (2) Ret [-1, +1] | (3) Ret [-2, +2] | (4) Ret [-3, +3] |
|---|---|---|---|---|
| Italy × Ban × UE | 0.829*** | 0.557* | 0.610** | 0.826*** |
| Italy × Ban × UE (SE) | (0.154) | (0.296) | (0.259) | (0.239) |
| Ban × UE | -0.668*** | -0.678*** | -0.480** | -0.536** |
| Ban × UE (SE) | (0.130) | (0.165) | (0.173) | (0.200) |
| Italy × UE | -0.369*** | -0.496*** | -0.671*** | -0.716*** |
| Italy × UE (SE) | (0.099) | (0.143) | (0.119) | (0.151) |
| Italy × Ban | 0.011 | 0.040* | 0.053** | 0.053** |
| Italy × Ban (SE) | (0.018) | (0.020) | (0.023) | (0.021) |
| UE | 0.987* | 1.61*** | 1.02** | 1.19** |
| UE (SE) | (0.529) | (0.529) | (0.468) | (0.470) |
| Italy | 0.006 | 0.019* | 0.021** | 0.017 |
| Italy (SE) | (0.007) | (0.011) | (0.009) | (0.014) |
| Controls | Yes | Yes | Yes | Yes |
| UE × Controls | Yes | Yes | Yes | Yes |
| Industry FE | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes |
| Observations | 192 | 192 | 192 | 192 |
| R2 | 0.21 | 0.27 | 0.27 | 0.32 |

*Notes:* This table reports the results of testing whether the ChatGPT ban affected the stock market’s reaction to earnings announcements. We hypothesize that if the ban reduced analysts’ production of forward-looking information before earnings announcement s, it may have increased investors’ reaction s to earnings announcements. Empirically, we estimate the following regression: Reti,t=β1Italyi× Bant × UEi,t+β2Italyi × Bant+β3Italyi × UEi,t+β4Bant × UEi,t+ β5UEi,t + β6Italyi+ β7Controls× UEi,t+Controls+αt+γj+ϵi,t, where Reti,t is the cumulative abnormal return for firm i in four different time windows: one, three, five, and seven days centered around the earnings announcement date t. Ban is a time dummy that equals one for the ban period and zero for the pre -periods. The unexpected earning s (UEi,t) are calculated as the unexpected part of the announced earnings scaled by the stock price. We include firm-level controls: Loss, Size, Market-to-Book, Leverage, Earnings Persistence, and Beta. We control for industry and month fixed effects and the interaction between the control variables and UE. We cluster the standard errors by industry.

### Table 9 (p. 48) — Impact of the ChatGPT Ban on the Bid–Ask Spreads

Cells found on the page: 9/9 (table_cells).

| VARIABLES | (1) Bid–Ask Spreads | (2) Adj. (Bid–Ask Spreads) |
|---|---|---|
| Italy × Ban | 0.028*** | 0.031*** |
| Italy × Ban (SE) | (0.002) | (0.002) |
| Controls | Yes | Yes |
| Firm FE | Yes | Yes |
| Month FE | Yes | Yes |
| Observations | 1,553 | 1,543 |
| R2 | 0.85 | 0.80 |

*Notes:* This table reports the results of testing whether the ChatGPT ban affected bid–ask spreads. We hypothesize that generative AI could help investors process and summarize unstructured information, leading to better information flow and lower information asymmetry. Empirically, we estimate the following specification: Bid–Aski,t = β1Italyi × Bant+Controls+αi+γt+ϵi,t, where Bid–Aski,t is the monthly average of the daily bid –ask spreads, which is the difference between the bid and the ask prices divided by the closing price. Adj. (Bid–Ask Spreads) is the monthly average of the daily bid –ask spread s weighted by the trading volume. We control for firm and month fixed effects. Standard errors are clustered at the industry level.

### Table 10 (p. 49) — Cross-Sectional Tests on the Bid–Ask Spreads

Cells found on the page: 25/25 (table_cells).

| VARIABLES | (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage | (2) Adj. (Bid–Ask Spreads) - High Foreign Investor | (3) Adj. (Bid–Ask Spreads) - High Institutional Investor |
|---|---|---|---|
| Italy × Ban × D | -0.016*** | -0.011*** | -0.011*** |
| Italy × Ban × D (SE) | (0.002) | (0.003) | (0.004) |
| Italy × Ban | 0.039*** | 0.036*** | 0.036*** |
| Italy × Ban (SE) | (0.002) | (0.002) | (0.003) |
| Ban × D | 0.0003 | 0.0010* | 0.0008 |
| Ban × D (SE) | (0.0005) | (0.0005) | (0.0007) |
| Controls | Yes | Yes | Yes |
| Firm FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| Observations | 1,543 | 1,467 | 1,531 |
| R2 | 0.81 | 0.81 | 0.80 |

*Notes:* This table reports the results of cross -sectional tests to determine the impact of the ChatGPT ban on the adjusted bid–ask spreads. Specifically, we conduct cross-sectional tests to shed light on the mechanisms driving the increased information asymmetry. Column 1 shows the results for Italy × Ban interacting with an indicator for high analyst coverage, which equals one for firms with higher-than-sample-median analyst coverage before the ChatGPT ban. Similarly, Column 2 (3) shows the results for firms with a higher percentage of foreign investors (institutional investors) than the sample median . We control for firm and month fixed effects. Standard errors are clustered at the industry level.

### Table OA1 (p. 54) — Covariate Balances in the Pre-Ban Period for Treated and Control Samples

Cells found on the page: 60/60 (table_cells).

**Panel Analyst-Level Sample for Analyst Reports**

**Analyst-Level Sample for Analyst Reports**
| Variable | Domestic Analyst | Foreign Analyst | Difference | t-stats |
|---|---|---|---|---|
| Composite Score | 0.186 | 0.166 | 0.019 | 0.200 |
| Perplexity | 0.574 | 0.246 | 0.328 | 1.200 |
| Burstiness | 0.110 | 0.083 | 0.028 | 0.345 |
| Industry Information | 2.146 | 2.250 | -0.104 | -1.192 |
| Tech Major | 0.538 | 0.517 | 0.022 | 0.206 |
| Working Years | 19.013 | 17.788 | 1.225 | 0.676 |
| Social Connection | 423.577 | 439.359 | -15.782 | -0.622 |

**Panel Analyst-Firm-Level Sample for Analyst Forecasts**

**Analyst-Firm-Level Sample for Analyst Forecasts**
| Variable | Domestic Analyst | Foreign Analyst | Difference | t-stats |
|---|---|---|---|---|
| Number of Forecasts | 0.359 | 0.389 | -0.030 | -0.574 |
| Forecast Dummy | 0.358 | 0.384 | -0.026 | -0.508 |
| Forecast Accuracy | 0.020 | 0.028 | -0.008 | 0.020 |
| Tech Major | 0.475 | 0.517 | -0.042 | -0.318 |
| Working Years | 13.542 | 11.250 | 2.292 | 1.383 |
| Social Connection | 383.549 | 455.306 | -71.757 | -1.896 |

**Panel Firm-Level Sample Matched by PSM**

**Firm-Level Sample Matched by PSM**
| Variable | Domestic Firm | Matched EU/UK Firm | Difference | t-stats |
|---|---|---|---|---|
| Mkt Cap | 2258.04 | 1974.96 | 283.09 | 0.73 |
| ROA | 0.04 | 0.04 | 0 | 0.94 |

*Notes:* This table presents the covariate balances for the variables used in our main specifications. It provides the results of two-sample t-tests comparing the means of the treated and control groups during the pre -ban period. We compare domestic analysts with foreign analysts who covered Italian firms in the analyst-level and analyst-firm-level samples. For the firm -level sample, we compare Italian firms with matched non -Italian firms. Each Italian firm is matched with a non -Italian firm in the same industry, with the closest market capitalization and ROA, and without replacement.

### Table OA2 (p. 55) — Effects of the ChatGPT Ban on Analyst Forecast Frequency Dummy

Cells found on the page: 21/21 (table_cells).

| VARIABLES | (1) Forecast Dummy | (2) Forecast Dummy - Ex-Ante Prob (AI-Generated Text) | (3) Forecast Dummy - Tech Major |
|---|---|---|---|
| Italy Analyst × Ban | -0.082* | 0.145* | 0.118 |
| Italy Analyst × Ban (SE) | (0.043) | (0.079) | (0.106) |
| Italy Analyst × Ban × D |  | -0.303** | -0.391** |
| Italy Analyst × Ban × D (SE) |  | (0.110) | (0.178) |
| Ban × D |  | 0.009 | 0.166 |
| Ban × D (SE) |  | (0.045) | (0.122) |
| Analyst-by-Firm FE | Yes | Yes | Yes |
| Firm-by-Month FE | Yes | Yes | Yes |
| Observations | 2,084 | 944 | 2,036 |
| R2 | 0.51 | 0.59 | 0.52 |

*Notes:* This table reports the effects of the ChatGPT Ban on analyst forecast frequency. The dependent variable is a dummy variable set to one if at least one forecast was issued by an analyst a covering firm i in month t, and zero otherwise. Italy Analyst is a dummy variable indicating domestic analysts, and Ban is a time dummy that equals one for the ban period and zero for the pre-periods (i.e., January to March). We compare the outcome s for the analysts in Italy with those in other countries covering the same Italian firm by controlling for firm -by-month fixed effects. We further include analyst -by-firm fixed effects. Standard errors are clustered by industry.

### Table OA3 (p. 56) — Placebo Tests for the Effects of the ChatGPT Ban on Analyst Forecasts

Cells found on the page: 33/33 (table_cells).

| VARIABLES | (1) # of Forecast - Low Social Connection | (2) Forecast Dummy - Low Social Connection | (3) # of Forecast - Low Experience | (4) Forecast Dummy - Low Experience |
|---|---|---|---|---|
| Italy Analyst × Ban × D | -0.033 | -0.041 | 0.025 | 0.013 |
| Italy Analyst × Ban × D (SE) | (0.166) | (0.142) | (0.136) | (0.105) |
| Italy Analyst × Ban | -0.083 | -0.052 | -0.111** | -0.073 |
| Italy Analyst × Ban (SE) | (0.097) | (0.077) | (0.050) | (0.044) |
| Ban × D | -0.022 | -0.013 | -0.023 | 0.007 |
| Ban × D (SE) | (0.154) | (0.132) | (0.096) | (0.073) |
| Analyst-by-Firm FE | Yes | Yes | Yes | Yes |
| Firm-by-Month FE | Yes | Yes | Yes | Yes |
| Observations | 2,036 | 2,036 | 2,036 | 2,036 |
| R2 | 0.52 | 0.52 | 0.52 | 0.52 |

*Notes:* This table reports the effects of the ChatGPT Ban on analyst forecast frequency. The dependent variable is a dummy variable set to one if at least one forecast was issued by an analyst a covering firm i in month t, and zero otherwise. Italy Analyst is a dummy variable indicating domestic analysts, and Ban is a time dummy that equals one for the ban period and zero for the pre-periods (i.e., January to March). Low Social Connection is a dummy variable set to one if the number of connections of an analyst on Linked In was below the sample median and zero otherwise. Low Experience is a dummy variable set to one if the career length of an analyst was below the sample median and zero otherwise. We compare the outcomes for the analysts in Italy with those in other countries covering the same Italian firm by controlling for firm -by-month fixed effects. We further include analyst -by-firm fixed effects. Standard errors are clustered by industry.

### Table OA4 (p. 57) — Effects of the ChatGPT Ban on Stock Return Volatility and Turnover

Cells found on the page: 37/37 (table_cells).

| VARIABLES | (1) Volatility | (2) Idio_Vol | (3) Turnover |
|---|---|---|---|
| Italy × Ban | -0.087 | -0.097 | -3.35** |
| Italy × Ban (SE) | (0.112) | (0.090) | (1.40) |
| Book-to-Market | -0.061*** | -0.070*** | -0.136 |
| Book-to-Market (SE) | (0.008) | (0.009) | (0.093) |
| Idio Vol | -0.049 | -0.061 | -0.614 |
| Idio Vol (SE) | (0.055) | (0.061) | (0.910) |
| Market Cap | 0.648 | 0.460 | 18.2** |
| Market Cap (SE) | (0.530) | (0.470) | (6.69) |
| Return | 0.585 | 0.359 | 11.5 |
| Return (SE) | (0.397) | (0.392) | (11.1) |
| Firm FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| Observations | 1,557 | 1,417 | 1,547 |
| R2 | 0.59 | 0.59 | 0.77 |

*Notes:* This table reports the effects of the ChatGPT Ban on stock return volatility and turnover. Volatility is a monthly measure of the standard deviation of daily raw return . Idio_Vol is the standard deviation of daily abnormal returns based on the CAPM model , and Turnover is the monthly average of the ratio of traded shares to the total shares outstanding. We control for firm and month fixed effects. Standard errors are clustered by industry.

### Figure 1 (p. 36) — Dynamic Treatment Effects of the ChatGPT Ban on AI-Generated Contents in Analyst Reports

The figure shows the dynamic treatment effects of the ChatGPT ban on analysts’ utilization of AI in drafting analyst reports across three panels for perplexity, burstiness, and a composite score.

### Figure 2 (p. 38) — Dynamic Treatment Effects of the ChatGPT Ban on Analyst Forecast Frequency

The figure shows the dynamic treatment effects of the ChatGPT ban on analyst forecast frequency.

### Figure 3 (p. 39) — Dynamic Treatment Effects of the ChatGPT Ban on Bid–Ask Spreads

The figure shows the dynamic treatment effects of the ChatGPT ban on bid–ask spreads and adjusted bid-ask spreads.

### Numbers stated in the text

- p. 4 ✓ “Our results show that during the ban, the number of forecasts by domestic analysts decreases by 21% of the sample standard deviation compared to those produced by foreign analysts, suggesting that the ban impairs the analysts’ information intermediation.” — Decrease in forecast frequency
- p. 13 ✓ “Our final sample comprises 2,090 reports authored by 677 analysts , 169 of whom were based in Italy.” — Sample size of reports and analysts
- p. 13 ✓ “After matching data on analyst reports with LinkedIn profiles, we obtain a sample of 1,208 analyst -month observations involving 602 analysts affiliated with 54 brokerage houses.” — Matched sample of analyst reports
- p. 13 ✓ “After matching the I/B/E/S forecast data with LinkedIn data on analyst characteristics, we compile a sample of 2,084 analyst-firm-month observations, involving 155 analysts issuing forecasts for 107 firms, of whom 49 were domestic analysts.” — Matched sample of analyst forecasts
- p. 13 ✓ “On average, each analyst issued 0.33 forecasts per month for Italian firms, and 30% of analysts issued at least one forecast monthly.” — Average forecast frequency
- p. 15 ✓ “had an average of 11.4 years of experience, and 50.5% held technical degrees” — Analyst experience and technical background
- p. 14 ✓ “For our firm-level analysis, we use a control sample of firms in the European Union (excluding Italy) and the United Kingdom, resulting in a sample of 228 Italian firms and 228 matched European firms.” — Firm-level sample size
- p. 14 ✓ “The median firm in our sample has a market capitalization of EUR 315 million and an ROA of 0.05.” — Median market capitalization and ROA
- p. 14 ✓ “We define the ban period as March 31 (inclusive) to April 28 (inclusive), totaling 21 working days.” — Duration of the ban period
- p. 16 ✓ “Specifically, perplexity and burstiness decrease by 14.2% and 25.5%, respectively, in AIpolished reports and by 16.7% and 35.0% in AI -only written reports , which supports the 16 Perplexity indicates the procedural nature of AI text generation, noting” — Decrease in perplexity and burstiness in AI texts
- p. 16 ✓ “Our final sample comprises 1,208 analyst-month observations, including 893 observations from the pre-ban months and 315 observations during the ban.” — Analyst-month observations breakdown
- p. 17 ✓ “Regarding economic magnitude s, perplexity, burstiness, and the aggregate measure increased by 39.5%, 61.6%, and 69.5%, respectively, of the sample standard deviation for domestic analysts.” — Increase in AGTD measures during the ban
- p. 18 ✓ “Perplexity, burstiness, and the aggregate measure increase d by 60.6%, 37.5% (although statistically insignificant), and 66.7% , respectively, of the sample standard deviation for domestic analysts majoring in technical degrees relative to their peers during the ban.” — Effect on AGTD measures for tech analysts
- p. 18 ✓ “Our firm -analyst-month-level dataset consists of 2,084 observations, with 1,563 observations from the pre -ban periods and 521 observations from the ban period.” — Firm-analyst-month sample size breakdown
- p. 19 ✓ “Regarding economic magnitudes, the number of forecasts decreased by around 0.11 (21% of the sample standard deviation) for domestic analysts relative to their foreign peers.” — Decrease in forecast frequency
- p. 22 ✓ “Column 1 shows a significant increase of 0.95% (8% of the sample standard deviation) in the absolute forecast error by domestic analysts compared to their foreign peers during the ban.” — Increase in absolute forecast error
- p. 24 ✓ “Table 7, Column 1, indicates a significant increase of 8.43% (relative to the sample mean) in Industry Information for domestic analysts compared to their foreign peers during the ban.” — Increase in industry information in reports
- p. 26 ✓ “We are unable to include firm fixed effects due to the small number of observations (192).” — Number of observations for earnings announcements
- p. 26 ✓ “With a one -standard-deviation (0.045) increase in unexpected earnings, Italian firms experience an additional positive market-adjusted return of 3.73 percentage points during the ban relative to their peers on the earnings announcement day.” — Additional market-adjusted return
- p. 26 ✓ “The additional cumulative abnormal return is 2.51, 2.75, and 3.72 percentage points for the three-day, five-day, and seven-day windows around the announcement dates, respectively.” — Cumulative abnormal returns for different windows
- p. 27 ✓ “Table 9 shows that both the raw ( Column 1) and adjusted ( Column 2) bid –ask spreads increase d significantly by about 0.03, which is about 1.5 times the sample standard deviation.” — Increase in bid-ask spreads

## c. The estimates mapped to the estimands

### E1 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Perplexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_C1 | main | Table 2, col (1) Perplexity, row Italy Analyst × Ban | Difference-in-differences with controls, brokerage and month FE |  | 0.088 |  |  |  |  | 1208 | 0.399** | 0.399 | regression_coefficient | sd_units | 0.19 |  |  |  |  | analyst | p. 42 ✓ “0.399**” | p. 17 ✓ “Regarding economic magnitude s, perplexity, burstiness, and the aggregate measure increased by 39.5%, 61.6%, and 69.5%, respectively, of the sample standard deviation for domestic analysts.” |

*Why E1_T2_C1 is the main estimate:* Column 1 of Table 2 presents the main specification for the full sample on Perplexity.

### E2 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Burstiness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T2_C2 | main | Table 2, col (2) Burstiness, row Italy Analyst × Ban | Difference-in-differences with controls, brokerage and month FE |  | 0.058 |  |  |  |  | 1208 | 0.654** | 0.654 | regression_coefficient | sd_units | 0.283 |  |  |  |  | analyst | p. 42 ✓ “0.654**” |  |

*Why E2_T2_C2 is the main estimate:* Column 2 of Table 2 presents the main specification for the full sample on Burstiness.

### E3 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Composite Score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T2_C3 | main | Table 2, col (3) Composite Score, row Italy Analyst × Ban | Difference-in-differences with controls, brokerage and month FE |  | 0.049 |  |  |  |  | 1208 | 0.351*** | 0.351 | regression_coefficient | sd_units | 0.11 |  |  |  |  | analyst | p. 42 ✓ “0.351***” |  |

*Why E3_T2_C3 is the main estimate:* Column 3 of Table 2 presents the main specification for the full sample on Composite Score.

### E4 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Perplexity, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T2_C4 | main | Table 2, col (4) Perplexity, row Italy Analyst × Ban × Tech Major | Triple difference for Tech Major subgroup, with controls and FE |  |  |  |  |  |  | 1208 | 0.611** | 0.611 | regression_coefficient | sd_units | 0.278 |  |  |  |  | analyst | p. 42 ✓ “0.611**” | p. 18 ✓ “Perplexity, burstiness, and the aggregate measure increase d by 60.6%, 37.5% (although statistically insignificant), and 66.7% , respectively, of the sample standard deviation for domestic analysts majoring in technical degrees relative to their peers during the ban.” |

*Why E4_T2_C4 is the main estimate:* Column 4 of Table 2 assesses the subgroup difference for Tech Major vs non-Tech Major.

### E5 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Burstiness, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T2_C5 | main | Table 2, col (5) Burstiness, row Italy Analyst × Ban × Tech Major | Triple difference for Tech Major subgroup, with controls and FE |  |  |  |  |  |  | 1208 | 0.398 | 0.398 | regression_coefficient | sd_units | 0.359 |  |  |  |  | analyst | p. 42 ✓ “0.398” |  |

*Why E5_T2_C5 is the main estimate:* Column 5 of Table 2 assesses the subgroup difference for Tech Major vs non-Tech Major.

### E6 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Composite Score, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T2_C6 | main | Table 2, col (6) Composite Score, row Italy Analyst × Ban × Tech Major | Triple difference for Tech Major subgroup, with controls and FE |  |  |  |  |  |  | 1208 | 0.337** | 0.337 | regression_coefficient | sd_units | 0.141 |  |  |  |  | analyst | p. 42 ✓ “0.337**” |  |

*Why E6_T2_C6 is the main estimate:* Column 6 of Table 2 assesses the subgroup difference for Tech Major vs non-Tech Major.

### E7 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T7_C1 | main | Table 7, col (1) Industry Information, row Italy Analyst × Ban | Difference-in-differences with controls, brokerage and month FE |  | 2.338 |  |  |  |  | 1208 | 0.197* | 0.197 | regression_coefficient | percentage points | 0.109 |  |  |  |  | analyst | p. 47 ✓ “0.197*” | p. 24 ✓ “Table 7, Column 1, indicates a significant increase of 8.43% (relative to the sample mean) in Industry Information for domestic analysts compared to their foreign peers during the ban.” |

*Why E7_T7_C1 is the main estimate:* Column 1 of Table 7 is the baseline specification for the full sample on Industry Information.

### E8 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information, for Ex-Ante Prob (AI-Generated Text) vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T7_C2 | main | Table 7, col (2) Industry Information - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup, with controls and FE |  |  |  |  |  |  | 1155 | 0.387** | 0.387 | regression_coefficient | percentage points | 0.181 |  |  |  |  | analyst | p. 47 ✓ “0.387**” |  |

*Why E8_T7_C2 is the main estimate:* Column 2 of Table 7 tests the subgroup difference based on Ex-Ante Prob.

### E9 — In Drafting analyst reports, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Industry Information, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T7_C3 | main | Table 7, col (3) Industry Information - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup, with controls and FE |  |  |  |  |  |  | 1208 | 0.441** | 0.441 | regression_coefficient | percentage points | 0.213 |  |  |  |  | analyst | p. 47 ✓ “0.441**” |  |

*Why E9_T7_C3 is the main estimate:* Column 3 of Table 7 tests the subgroup difference based on Tech Major.

### E10 — In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Perplexity, at Jan 2023 (s=-3).

*No estimate mapped.*

### E11 — In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Feb 2023 (s=-2).

*No estimate mapped.*

### E12 — In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Mar 2023 (s=-1).

*No estimate mapped.*

### E13 — In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at May 2023 (s=+1).

*No estimate mapped.*

### E14 — In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Perplexity, at Jun 2023 (s=+2).

*No estimate mapped.*

### E15 — In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Burstiness, at Jan 2023 (s=-3).

*No estimate mapped.*

### E16 — In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Feb 2023 (s=-2).

*No estimate mapped.*

### E17 — In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Mar 2023 (s=-1).

*No estimate mapped.*

### E18 — In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at May 2023 (s=+1).

*No estimate mapped.*

### E19 — In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Burstiness, at Jun 2023 (s=+2).

*No estimate mapped.*

### E20 — In Drafting analyst reports, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Composite Score, at Jan 2023 (s=-3).

*No estimate mapped.*

### E21 — In Drafting analyst reports, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Feb 2023 (s=-2).

*No estimate mapped.*

### E22 — In Drafting analyst reports, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Mar 2023 (s=-1).

*No estimate mapped.*

### E23 — In Drafting analyst reports, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at May 2023 (s=+1).

*No estimate mapped.*

### E24 — In Drafting analyst reports, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Composite Score, at Jun 2023 (s=+2).

*No estimate mapped.*

### E25 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_T3_C3 | main | Table 3, col (3) # of Forecast, row Italy Analyst × Ban | Difference-in-differences with firm-by-month and analyst-by-firm FE |  | 0.327 |  |  |  |  | 2084 | -0.111** | -0.111 | regression_coefficient | count | 0.046 |  |  |  |  | industry | p. 43 ✓ “-0.111**” | p. 19 ✓ “Regarding economic magnitudes, the number of forecasts decreased by around 0.11 (21% of the sample standard deviation) for domestic analysts relative to their foreign peers.” |
| E25_T3_C2 | supporting | Table 3, col (2) # of Forecast, row Italy Analyst × Ban | Difference-in-differences with analyst and firm-by-month FE |  | 0.327 |  |  |  |  | 2084 | -0.111** | -0.111 | regression_coefficient | count | 0.046 |  |  |  |  | industry | p. 43 ✓ “-0.111**” |  |
| E25_T3_C1 | robustness | Table 3, col (1) # of Forecast, row Italy Analyst × Ban | Difference-in-differences with firm, analyst, and month FE |  | 0.327 |  |  |  |  | 2084 | -0.125** | -0.125 | regression_coefficient | count | 0.054 |  |  |  |  | industry | p. 43 ✓ “-0.125**” |  |
| E25_T5_C2 | robustness | Table 5, col (2) # of Forecasts - Domestic Analysts, row Ban | Before-during difference for domestic analysts with analyst-by-firm FE |  | 0.327 |  |  |  |  | 1252 | -0.100** | -0.1 | regression_coefficient | count | 0.036 |  |  |  |  | industry | p. 45 ✓ “-0.100**” |  |

*Why E25_T3_C3 is the main estimate:* Column 3 of Table 3 includes the tightest set of fixed effects for this model.

### E26 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Ex-Ante Prob (AI-Generated Text) vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_T4_C3 | main | Table 4, col (3) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 944 | -0.277** | -0.277 | regression_coefficient | count | 0.111 |  |  |  |  | industry | p. 44 ✓ “-0.277**” |  |
| E26_T4_C1 | robustness | Table 4, col (1) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup, with firm, analyst, and month FE |  |  |  |  |  |  | 944 | -0.203** | -0.203 | regression_coefficient | count | 0.09 |  |  |  |  | industry | p. 42 ✓ “-0.203**” |  |
| E26_T4_C2 | supporting | Table 4, col (2) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup, with analyst and firm-by-month FE |  |  |  |  |  |  | 944 | -0.277** | -0.277 | regression_coefficient | count | 0.111 |  |  |  |  | industry | p. 44 ✓ “-0.277**” |  |
| E26_T5_C3 | robustness | Table 5, col (3) # of Forecasts - Domestic Analysts - Ex-Ante Prob (AI-Generated Text), row Ban × D | Before-during difference interacted with Ex-Ante Prob for domestic analysts, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 628 | -0.235*** | -0.235 | regression_coefficient | count | 0.049 |  |  |  |  | industry | p. 45 ✓ “-0.235***” |  |

*Why E26_T4_C3 is the main estimate:* Column 3 of Table 4 applies the tightest set of fixed effects for the Ex-Ante Prob subgroup interaction.

### E27 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_T4_C6 | main | Table 4, col (6) # of Forecast - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 2036 | -0.437** | -0.437 | regression_coefficient | count | 0.19 |  |  |  |  | industry | p. 44 ✓ “-0.437**” |  |
| E27_T4_C4 | robustness | Table 4, col (4) # of Forecast - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup, with firm, analyst, and month FE |  |  |  |  |  |  | 2036 | -0.371** | -0.371 | regression_coefficient | count | 0.166 |  |  |  |  | industry | p. 44 ✓ “-0.371**” |  |
| E27_T4_C5 | supporting | Table 4, col (5) # of Forecast - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup, with analyst and firm-by-month FE |  |  |  |  |  |  | 2036 | -0.437** | -0.437 | regression_coefficient | count | 0.19 |  |  |  |  | industry | p. 44 ✓ “-0.437**” |  |
| E27_T5_C4 | robustness | Table 5, col (4) # of Forecasts - Domestic Analysts - Tech Major, row Ban × D | Before-during difference interacted with Tech Major for domestic analysts, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 1204 | -0.276*** | -0.276 | regression_coefficient | count | 0.087 |  |  |  |  | industry | p. 45 ✓ “-0.276***” |  |

*Why E27_T4_C6 is the main estimate:* Column 6 of Table 4 applies the tightest set of fixed effects for the Tech Major subgroup interaction.

### E28 — In Issuing analyst forecasts, All analysts before the ChatGPT ban versus All analysts during the ChatGPT ban on Number of Forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_T5_C1 | main | Table 5, col (1) # of Forecasts - All Analysts, row Ban | Before-during difference for all analysts with analyst-by-firm FE |  | 0.327 |  |  |  |  | 2084 | -0.058 | -0.058 | regression_coefficient | count | 0.046 |  |  |  |  | industry | p. 45 ✓ “-0.058” |  |

*Why E28_T5_C1 is the main estimate:* Column 1 of Table 5 is the primary specification for the combined sample of all analysts on Number of Forecasts.

### E29 — In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_T5_C5 | main | Table 5, col (5) # of Forecasts - Foreign Analysts, row Ban | Before-during difference for foreign analysts with analyst-by-firm FE |  | 0.389 |  |  |  |  | 832 | 0.005 | 0.005 | regression_coefficient | count | 0.074 |  |  |  |  | industry | p. 45 ✓ “0.005” |  |

*Why E29_T5_C5 is the main estimate:* Column 5 of Table 5 is the primary specification for the foreign analyst sub-sample on Number of Forecasts.

### E30 — In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts, for Ex-Ante Prob (AI-Generated Text) vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_T5_C6 | main | Table 5, col (6) # of Forecasts - Foreign Analysts - Ex-Ante Prob (AI-Generated Text), row Ban × D | Before-during difference interacted with Ex-Ante Prob for foreign analysts, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 316 | 0.021 | 0.021 | regression_coefficient | count | 0.071 |  |  |  |  | industry | p. 45 ✓ “0.021” |  |

*Why E30_T5_C6 is the main estimate:* Column 6 of Table 5 provides the only estimate for the foreign analyst Ex-Ante Prob subgroup interaction.

### E31 — In Issuing analyst forecasts, Foreign analysts before the ChatGPT ban versus Foreign analysts during the ChatGPT ban on Number of Forecasts, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_T5_C7 | main | Table 5, col (7) # of Forecasts - Foreign Analysts - Tech Major, row Ban × D | Before-during difference interacted with Tech Major for foreign analysts, with firm-by-month and analyst-by-firm FE |  |  |  |  |  |  | 832 | 0.138 | 0.138 | regression_coefficient | count | 0.151 |  |  |  |  | industry | p. 45 ✓ “0.138” |  |

*Why E31_T5_C7 is the main estimate:* Column 7 of Table 5 provides the only estimate for the foreign analyst Tech Major subgroup interaction.

### E32 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_T6_C1 | main | Table 6, col (1) Absolute Forecast Error (*100), row Italy Analyst × Ban | Difference-in-differences with controls, analyst-by-firm and month FE |  | 0.043 |  |  |  |  | 362 | 0.946*** | 0.946 | regression_coefficient | percentage points | 0.04 |  |  |  |  | industry | p. 46 ✓ “0.946***” | p. 22 ✓ “Column 1 shows a significant increase of 0.95% (8% of the sample standard deviation) in the absolute forecast error by domestic analysts compared to their foreign peers during the ban.” |

*Why E32_T6_C1 is the main estimate:* Column 1 of Table 6 is the baseline specification for the full sample on Absolute Forecast Error.

### E33 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error, for Ex-Ante Prob (AI-Generated Text) vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_T6_C2 | main | Table 6, col (2) Absolute Forecast Error (*100) - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup, with controls and FE |  |  |  |  |  |  | 149 | 0.269*** | 0.269 | regression_coefficient | percentage points | 0.077 |  |  |  |  | industry | p. 46 ✓ “0.269***” |  |

*Why E33_T6_C2 is the main estimate:* Column 2 of Table 6 tests the subgroup difference based on Ex-Ante Prob.

### E34 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Absolute Forecast Error, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_T6_C3 | main | Table 6, col (3) Absolute Forecast Error (*100) - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup, with controls and FE |  |  |  |  |  |  | 348 | 0.219** | 0.219 | regression_coefficient | percentage points | 0.088 |  |  |  |  | industry | p. 46 ✓ “0.219**” |  |

*Why E34_T6_C3 is the main estimate:* Column 3 of Table 6 tests the subgroup difference based on Tech Major.

### E35 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_TOA2_C1 | robustness | Table OA2, col (1) Forecast Dummy, row Italy Analyst × Ban | Difference-in-differences on an indicator variable with analyst-by-firm and firm-by-month FE |  | 0.299 |  |  |  |  | 2084 | -0.082* | -0.082 | regression_coefficient | proportion | 0.043 |  |  |  |  | industry | p. 56 ✓ “-0.082*” |  |
| E35_TOA3_C2 | robustness | Table OA3, col (2) Forecast Dummy - Low Social Connection, row Italy Analyst × Ban | Difference-in-differences alongside Low Social Connection interaction |  | 0.299 |  |  |  |  | 2036 | -0.052 | -0.052 | regression_coefficient | proportion | 0.077 |  |  |  |  | industry | p. 57 ✓ “-0.052” |  |
| E35_TOA3_C4 | robustness | Table OA3, col (4) Forecast Dummy - Low Experience, row Italy Analyst × Ban | Difference-in-differences alongside Low Experience interaction |  | 0.299 |  |  |  |  | 2036 | -0.073 | -0.073 | regression_coefficient | proportion | 0.044 |  |  |  |  | industry | p. 57 ✓ “-0.073” |  |

### E36 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Ex-Ante Prob (AI-Generated Text) vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_TOA2_C2 | main | Table OA2, col (2) Forecast Dummy - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D | Triple difference for Ex-Ante Prob subgroup on Forecast Dummy |  |  |  |  |  |  | 944 | -0.303** | -0.303 | regression_coefficient | proportion | 0.11 |  |  |  |  | industry | p. 56 ✓ “-0.303**” |  |

*Why E36_TOA2_C2 is the main estimate:* Table OA2 checks robustness using an extensive-margin dummy instead of a continuous count of forecasts.

### E37 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Tech Major vs non-Tech Major.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_TOA2_C3 | main | Table OA2, col (3) Forecast Dummy - Tech Major, row Italy Analyst × Ban × D | Triple difference for Tech Major subgroup on Forecast Dummy |  |  |  |  |  |  | 2036 | -0.391** | -0.391 | regression_coefficient | proportion | 0.178 |  |  |  |  | industry | p. 56 ✓ “-0.391**” |  |

*Why E37_TOA2_C3 is the main estimate:* Table OA2 checks robustness using an extensive-margin dummy instead of a continuous count of forecasts.

### E38 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Low Social Connection vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_TOA3_C1 | main | Table OA3, col (1) # of Forecast - Low Social Connection, row Italy Analyst × Ban × D | Triple difference placebo test for Low Social Connection subgroup |  |  |  |  |  |  | 2036 | -0.033 | -0.033 | regression_coefficient | count | 0.166 |  |  |  |  | industry | p. 57 ✓ “-0.033” |  |

*Why E38_TOA3_C1 is the main estimate:* Table OA3 presents a placebo check using Low Social Connection.

### E39 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Low Social Connection vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_TOA3_C2 | main | Table OA3, col (2) Forecast Dummy - Low Social Connection, row Italy Analyst × Ban × D | Triple difference placebo test for Low Social Connection subgroup on Forecast Dummy |  |  |  |  |  |  | 2036 | -0.041 | -0.041 | regression_coefficient | proportion | 0.142 |  |  |  |  | industry | p. 57 ✓ “-0.041” |  |

*Why E39_TOA3_C2 is the main estimate:* Table OA3 presents a placebo check using Low Social Connection on Forecast Dummy.

### E40 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Number of Forecasts, for Low Experience vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_TOA3_C3 | main | Table OA3, col (3) # of Forecast - Low Experience, row Italy Analyst × Ban × D | Triple difference placebo test for Low Experience subgroup |  |  |  |  |  |  | 2036 | 0.025 | 0.025 | regression_coefficient | count | 0.136 |  |  |  |  | industry | p. 57 ✓ “0.025” |  |

*Why E40_TOA3_C3 is the main estimate:* Table OA3 presents a placebo check using Low Experience.

### E41 — In Issuing analyst forecasts, Domestic analysts before the ChatGPT ban versus Domestic analysts during the ChatGPT ban on Forecast Dummy, for Low Experience vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_TOA3_C4 | main | Table OA3, col (4) Forecast Dummy - Low Experience, row Italy Analyst × Ban × D | Triple difference placebo test for Low Experience subgroup on Forecast Dummy |  |  |  |  |  |  | 2036 | 0.013 | 0.013 | regression_coefficient | proportion | 0.105 |  |  |  |  | industry | p. 57 ✓ “0.013” |  |

*Why E41_TOA3_C4 is the main estimate:* Table OA3 presents a placebo check using Low Experience on Forecast Dummy.

### E42 — In Issuing analyst forecasts, Domestic analysts in Jan 2023 (s=-3) versus Domestic analysts during the ChatGPT ban on Number of Forecasts, at Jan 2023 (s=-3).

*No estimate mapped.*

### E43 — In Issuing analyst forecasts, Domestic analysts in Feb 2023 (s=-2) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Feb 2023 (s=-2).

*No estimate mapped.*

### E44 — In Issuing analyst forecasts, Domestic analysts in Mar 2023 (s=-1) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Mar 2023 (s=-1).

*No estimate mapped.*

### E45 — In Issuing analyst forecasts, Domestic analysts in May 2023 (s=+1) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at May 2023 (s=+1).

*No estimate mapped.*

### E46 — In Issuing analyst forecasts, Domestic analysts in Jun 2023 (s=+2) versus Domestic analysts in Jan 2023 (s=-3) on Number of Forecasts, at Jun 2023 (s=+2).

*No estimate mapped.*

### E47 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [0].

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_T8_C1 | main | Table 8, col (1) Ret [0], row Italy × Ban × UE | Triple difference on cumulative abnormal return, interacting Ban with Unexpected Earnings and Italy |  |  |  |  |  |  | 192 | 0.829*** | 0.829 | regression_coefficient | abnormal return | 0.154 |  |  |  |  | industry | p. 48 ✓ “0.829***” | p. 26 ✓ “With a one -standard-deviation (0.045) increase in unexpected earnings, Italian firms experience an additional positive market-adjusted return of 3.73 percentage points during the ban relative to their peers on the earnings announcement day.” |

*Why E47_T8_C1 is the main estimate:* Column 1 of Table 8 provides the primary estimate for market reaction around the 1-day window.

### E48 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-1, +1].

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_T8_C2 | main | Table 8, col (2) Ret [-1, +1], row Italy × Ban × UE | Triple difference on cumulative abnormal return for 3-day window |  |  |  |  |  |  | 192 | 0.557* | 0.557 | regression_coefficient | abnormal return | 0.296 |  |  |  |  | industry | p. 48 ✓ “0.557*” |  |

*Why E48_T8_C2 is the main estimate:* Column 2 of Table 8 is the primary specification for the 3-day window.

### E49 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-2, +2].

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_T8_C3 | main | Table 8, col (3) Ret [-2, +2], row Italy × Ban × UE | Triple difference on cumulative abnormal return for 5-day window |  |  |  |  |  |  | 192 | 0.610** | 0.61 | regression_coefficient | abnormal return | 0.259 |  |  |  |  | industry | p. 48 ✓ “0.610**” |  |

*Why E49_T8_C3 is the main estimate:* Column 3 of Table 8 is the primary specification for the 5-day window.

### E50 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Ret [-3, +3].

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_T8_C4 | main | Table 8, col (4) Ret [-3, +3], row Italy × Ban × UE | Triple difference on cumulative abnormal return for 7-day window |  |  |  |  |  |  | 192 | 0.826*** | 0.826 | regression_coefficient | abnormal return | 0.239 |  |  |  |  | industry | p. 48 ✓ “0.826***” |  |

*Why E50_T8_C4 is the main estimate:* Column 4 of Table 8 is the primary specification for the 7-day window.

### E51 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Bid-Ask Spreads.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_T9_C1 | main | Table 9, col (1) Bid–Ask Spreads, row Italy × Ban | Difference-in-differences with firm and month FE |  | 0.016 |  |  |  |  | 1553 | 0.028*** | 0.028 | regression_coefficient | ratio | 0.002 |  |  |  |  | industry | p. 49 ✓ “0.028***” | p. 27 ✓ “Table 9 shows that both the raw ( Column 1) and adjusted ( Column 2) bid –ask spreads increase d significantly by about 0.03, which is about 1.5 times the sample standard deviation.” |

*Why E51_T9_C1 is the main estimate:* Column 1 of Table 9 presents the main effect on unadjusted Bid-Ask Spreads.

### E52 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_T9_C2 | main | Table 9, col (2) Adj. (Bid–Ask Spreads), row Italy × Ban | Difference-in-differences with firm and month FE |  | 0.016 |  |  |  |  | 1543 | 0.031*** | 0.031 | regression_coefficient | ratio | 0.002 |  |  |  |  | industry | p. 49 ✓ “0.031***” |  |
| E52_T10_C1 | robustness | Table 10, col (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage, row Italy × Ban | Difference-in-differences with subgroup interaction on Adj. Bid-Ask Spreads |  | 0.016 |  |  |  |  | 1543 | 0.039*** | 0.039 | regression_coefficient | ratio | 0.002 |  |  |  |  | industry | p. 50 ✓ “0.039***” |  |
| E52_T10_C2 | robustness | Table 10, col (2) Adj. (Bid–Ask Spreads) - High Foreign Investor, row Italy × Ban | Difference-in-differences with subgroup interaction on Adj. Bid-Ask Spreads |  | 0.016 |  |  |  |  | 1467 | 0.036*** | 0.036 | regression_coefficient | ratio | 0.002 |  |  |  |  | industry | p. 50 ✓ “0.036***” |  |
| E52_T10_C3 | robustness | Table 10, col (3) Adj. (Bid–Ask Spreads) - High Institutional Investor, row Italy × Ban | Difference-in-differences with subgroup interaction on Adj. Bid-Ask Spreads |  | 0.016 |  |  |  |  | 1531 | 0.036*** | 0.036 | regression_coefficient | ratio | 0.003 |  |  |  |  | industry | p. 50 ✓ “0.036***” |  |

*Why E52_T9_C2 is the main estimate:* Column 2 of Table 9 presents the main effect on adjusted Bid-Ask Spreads.

### E53 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Analyst Coverage vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_T10_C1 | main | Table 10, col (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage, row Italy × Ban × D | Triple difference for High Analyst Coverage subgroup |  |  |  |  |  |  | 1543 | -0.016*** | -0.016 | regression_coefficient | ratio | 0.002 |  |  |  |  | industry | p. 48 ✓ “-0.016***” |  |

*Why E53_T10_C1 is the main estimate:* Column 1 of Table 10 provides the primary estimate for the interaction with High Analyst Coverage.

### E54 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Foreign Investor vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_T10_C2 | main | Table 10, col (2) Adj. (Bid–Ask Spreads) - High Foreign Investor, row Italy × Ban × D | Triple difference for High Foreign Investor subgroup |  |  |  |  |  |  | 1467 | -0.011*** | -0.011 | regression_coefficient | ratio | 0.003 |  |  |  |  | industry | p. 48 ✓ “-0.011***” |  |

*Why E54_T10_C2 is the main estimate:* Column 2 of Table 10 provides the primary estimate for the interaction with High Foreign Investor.

### E55 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), for High Institutional Investor vs others.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_T10_C3 | main | Table 10, col (3) Adj. (Bid–Ask Spreads) - High Institutional Investor, row Italy × Ban × D | Triple difference for High Institutional Investor subgroup |  |  |  |  |  |  | 1531 | -0.011*** | -0.011 | regression_coefficient | ratio | 0.004 |  |  |  |  | industry | p. 48 ✓ “-0.011***” |  |

*Why E55_T10_C3 is the main estimate:* Column 3 of Table 10 provides the primary estimate for the interaction with High Institutional Investor.

### E56 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Volatility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_TOA4_C1 | main | Table OA4, col (1) Volatility, row Italy × Ban | Difference-in-differences on Volatility with firm and month FE |  | 2.169 |  |  |  |  | 1557 | -0.087 | -0.087 | regression_coefficient | standard deviation | 0.112 |  |  |  |  | industry | p. 58 ✓ “-0.087” |  |

*Why E56_TOA4_C1 is the main estimate:* Table OA4 checks robustness on secondary market outcomes like volatility.

### E57 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Idio_Vol.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_TOA4_C2 | main | Table OA4, col (2) Idio_Vol, row Italy × Ban | Difference-in-differences on Idio_Vol with firm and month FE |  |  |  |  |  |  | 1417 | -0.097 | -0.097 | regression_coefficient | standard deviation | 0.09 |  |  |  |  | industry | p. 57 ✓ “-0.097” |  |

*Why E57_TOA4_C2 is the main estimate:* Table OA4 checks robustness on secondary market outcomes like idiosyncratic volatility.

### E58 — In Stock market trading and pricing, Italian firms before the ChatGPT ban versus Italian firms during the ChatGPT ban on Turnover.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_TOA4_C3 | main | Table OA4, col (3) Turnover, row Italy × Ban | Difference-in-differences on Turnover with firm and month FE |  | 19.322 |  |  |  |  | 1547 | -3.35** | -3.35 | regression_coefficient | ratio | 1.4 |  |  |  |  | industry | p. 58 ✓ “-3.35**” |  |

*Why E58_TOA4_C3 is the main estimate:* Table OA4 checks robustness on secondary market outcomes like turnover.

### E59 — In Stock market trading and pricing, Italian firms in Jan 2023 (s=-3) versus Italian firms during the ChatGPT ban on Bid-Ask Spreads, at Jan 2023 (s=-3).

*No estimate mapped.*

### E60 — In Stock market trading and pricing, Italian firms in Feb 2023 (s=-2) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Feb 2023 (s=-2).

*No estimate mapped.*

### E61 — In Stock market trading and pricing, Italian firms in Mar 2023 (s=-1) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Mar 2023 (s=-1).

*No estimate mapped.*

### E62 — In Stock market trading and pricing, Italian firms in May 2023 (s=+1) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at May 2023 (s=+1).

*No estimate mapped.*

### E63 — In Stock market trading and pricing, Italian firms in Jun 2023 (s=+2) versus Italian firms in Jan 2023 (s=-3) on Bid-Ask Spreads, at Jun 2023 (s=+2).

*No estimate mapped.*

### E64 — In Stock market trading and pricing, Italian firms in Jan 2023 (s=-3) versus Italian firms during the ChatGPT ban on Adj. (Bid-Ask Spreads), at Jan 2023 (s=-3).

*No estimate mapped.*

### E65 — In Stock market trading and pricing, Italian firms in Feb 2023 (s=-2) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Feb 2023 (s=-2).

*No estimate mapped.*

### E66 — In Stock market trading and pricing, Italian firms in Mar 2023 (s=-1) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Mar 2023 (s=-1).

*No estimate mapped.*

### E67 — In Stock market trading and pricing, Italian firms in May 2023 (s=+1) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at May 2023 (s=+1).

*No estimate mapped.*

### E68 — In Stock market trading and pricing, Italian firms in Jun 2023 (s=+2) versus Italian firms in Jan 2023 (s=-3) on Adj. (Bid-Ask Spreads), at Jun 2023 (s=+2).

*No estimate mapped.*

### E69 — In Writing equity reports in a laboratory experiment, AI-polished reports versus Human-only written reports on Perplexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_AppB_R1 | main | text | Raw mean difference from a laboratory experiment | 35 | 167.8 | 47.72 | 35 | 143.97 | 33.23 |  | 23.83 | 23.83 | mean_difference | score |  |  |  |  | 2.42 |  | p. 53 ✓ “23.83” | p. 53 ✓ “23.83” |

*Why E69_AppB_R1 is the main estimate:* The experiment in Appendix B validates the detection capability of the measures but is not the main paper's task.

### E70 — In Writing equity reports in a laboratory experiment, AI-polished reports versus Human-only written reports on Burstiness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_AppB_R2 | main | text | Raw mean difference from a laboratory experiment | 35 | 4284.06 | 2516.56 | 35 | 3192.66 | 2795.59 |  | 1091.40 | 1091.4 | mean_difference | score |  |  |  |  | 1.72 |  | p. 53 ✓ “1091.40” | p. 53 ✓ “1091.40” |

*Why E70_AppB_R2 is the main estimate:* The experiment in Appendix B validates the detection capability of the measures but is not the main paper's task.

### E71 — In Writing equity reports in a laboratory experiment, AI-only written reports versus Human-only written reports on Perplexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_AppB_R3 | main | text | Raw mean difference from a laboratory experiment | 35 | 167.8 | 47.72 | 35 | 139.83 | 25.2 |  | 27.97 | 27.97 | mean_difference | score |  |  |  |  | 3.07 |  | p. 53 ✓ “27.97” | p. 53 ✓ “27.97” |

*Why E71_AppB_R3 is the main estimate:* The experiment in Appendix B validates the detection capability of the measures but is not the main paper's task.

### E72 — In Writing equity reports in a laboratory experiment, AI-only written reports versus Human-only written reports on Burstiness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_AppB_R4 | main | text | Raw mean difference from a laboratory experiment | 35 | 4284.06 | 2516.56 | 35 | 2782.77 | 915.56 |  | 1501.29 | 1501.29 | mean_difference | score |  |  |  |  | 3.31 |  | p. 53 ✓ “1501.29” | p. 53 ✓ “1501.29” |

*Why E72_AppB_R4 is the main estimate:* The experiment in Appendix B validates the detection capability of the measures but is not the main paper's task.

### Estimands without a number

- E10: Figure 1 plots dynamic treatment effects for Perplexity but prints no actual numbers.
- E11: Figure 1 plots dynamic treatment effects for Perplexity but prints no actual numbers.
- E12: Figure 1 plots dynamic treatment effects for Perplexity but prints no actual numbers.
- E13: Figure 1 plots dynamic treatment effects for Perplexity but prints no actual numbers.
- E14: Figure 1 plots dynamic treatment effects for Perplexity but prints no actual numbers.
- E15: Figure 1 plots dynamic treatment effects for Burstiness but prints no actual numbers.
- E16: Figure 1 plots dynamic treatment effects for Burstiness but prints no actual numbers.
- E17: Figure 1 plots dynamic treatment effects for Burstiness but prints no actual numbers.
- E18: Figure 1 plots dynamic treatment effects for Burstiness but prints no actual numbers.
- E19: Figure 1 plots dynamic treatment effects for Burstiness but prints no actual numbers.
- E20: Figure 1 plots dynamic treatment effects for Composite Score but prints no actual numbers.
- E21: Figure 1 plots dynamic treatment effects for Composite Score but prints no actual numbers.
- E22: Figure 1 plots dynamic treatment effects for Composite Score but prints no actual numbers.
- E23: Figure 1 plots dynamic treatment effects for Composite Score but prints no actual numbers.
- E24: Figure 1 plots dynamic treatment effects for Composite Score but prints no actual numbers.
- E42: Figure 2 plots dynamic treatment effects for Forecast Frequency but prints no actual numbers.
- E43: Figure 2 plots dynamic treatment effects for Forecast Frequency but prints no actual numbers.
- E44: Figure 2 plots dynamic treatment effects for Forecast Frequency but prints no actual numbers.
- E45: Figure 2 plots dynamic treatment effects for Forecast Frequency but prints no actual numbers.
- E46: Figure 2 plots dynamic treatment effects for Forecast Frequency but prints no actual numbers.
- E59: Figure 3 plots dynamic treatment effects for Bid-Ask Spreads but prints no actual numbers.
- E60: Figure 3 plots dynamic treatment effects for Bid-Ask Spreads but prints no actual numbers.
- E61: Figure 3 plots dynamic treatment effects for Bid-Ask Spreads but prints no actual numbers.
- E62: Figure 3 plots dynamic treatment effects for Bid-Ask Spreads but prints no actual numbers.
- E63: Figure 3 plots dynamic treatment effects for Bid-Ask Spreads but prints no actual numbers.
- E64: Figure 3 plots dynamic treatment effects for Adj. Bid-Ask Spreads but prints no actual numbers.
- E65: Figure 3 plots dynamic treatment effects for Adj. Bid-Ask Spreads but prints no actual numbers.
- E66: Figure 3 plots dynamic treatment effects for Adj. Bid-Ask Spreads but prints no actual numbers.
- E67: Figure 3 plots dynamic treatment effects for Adj. Bid-Ask Spreads but prints no actual numbers.
- E68: Figure 3 plots dynamic treatment effects for Adj. Bid-Ask Spreads but prints no actual numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, row Ban × Tech Major, column (4) Perplexity: The interaction between Ban and Tech Major unconditionally, isolating neither domestic nor foreign analysts specifically
- Table 4, row Italy Analyst × Ban, column (1) # of Forecast - Ex-Ante Prob: The treatment effect on forecast frequency for the baseline group where the Ex-Ante Prob dummy is zero
- Table 4, row Ban × D, column (1) # of Forecast - Ex-Ante Prob: The temporal trend for the subgroup with D=1 outside of Italy

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 17 ✓) |
| experimental_design | "within_person" (p. 17 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data", "online_cvs", "other"] [proposed: commercial financial databases (Investext, I/B/E/S, Refinitiv)] (p. 14 ✓) |
| period_start_year | 2023 (p. 15 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 15 ✓) |
| period_end_month | 6 |
| sample_size | 602 (p. 14 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study leverages the Italian ChatGPT ban as a natural experiment to study the impact of AI on financial analysts' information processing capabilities (report writing, forecasting) and the resulting market efficiency." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Drafting analyst reports" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✗) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Analysts write company reports, which the researchers evaluate using text-based metrics (perplexity and burstiness) to detect the footprint of AI-generated content." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Domestic analysts during the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 8 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "ChatGPT access blocked due to the ban" (p. 8 ✓) |
| arm_notes | "Reference arm representing domestic analysts writing reports during the ChatGPT ban." |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Domestic analysts before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "ChatGPT access" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Domestic analysts in Jan 2023 (s=-3)" |
| is_baseline | true |
| control_type | "other" (p. 29 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Domestic analysts in Feb 2023 (s=-2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Domestic analysts in Mar 2023 (s=-1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Domestic analysts in May 2023 (s=+1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Domestic analysts in Jun 2023 (s=+2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic (i.e., Italy-based) analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Issuing analyst forecasts" |
| task_label | "analytical_problem_solving" (p. 4 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "closed" (p. 22 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Analysts issue earnings forecasts, evaluated for frequency and accuracy (absolute forecast error)." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Domestic analysts during the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 8 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "ChatGPT access blocked due to the ban" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Domestic analysts before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "ChatGPT access" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Domestic analysts in Jan 2023 (s=-3)" |
| is_baseline | true |
| control_type | "other" (p. 29 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Domestic analysts in Feb 2023 (s=-2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Domestic analysts in Mar 2023 (s=-1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Domestic analysts in May 2023 (s=+1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Domestic analysts in Jun 2023 (s=+2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "domestic analysts" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Foreign analysts during the ChatGPT ban" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "foreign analysts" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Uninterrupted ChatGPT access" (p. 4 ✓) |
| arm_notes | "Foreign analysts, who were not affected by the ban, serve as the control group." |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Foreign analysts before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "foreign analysts" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "ChatGPT access" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "All analysts during the ChatGPT ban" |
| is_baseline | true |
| control_type | "other" (p. 21 ✓) |
| sample_population | "All analysts" (p. 21 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 21 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Mixed ChatGPT access" (p. 21 ✓) |
| arm_notes | "Total analyst population." |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "All analysts before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "All analysts" (p. 21 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 21 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "ChatGPT access" (p. 21 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Stock market trading and pricing" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Programme or market result entry representing the effect of the ban on firm stock market outcomes (market reactions and bid-ask spreads) rather than human task completion." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Italian firms during the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 8 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Domestic market affected by ChatGPT ban" (p. 8 ✓) |
| arm_notes | "Market-level outcome for Italian firms." |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Italian firms before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "ChatGPT available" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Italian firms in Jan 2023 (s=-3)" |
| is_baseline | true |
| control_type | "other" (p. 29 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT available" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Italian firms in Feb 2023 (s=-2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT available" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "Italian firms in Mar 2023 (s=-1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT available" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Italian firms in May 2023 (s=+1)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "Italian firms in Jun 2023 (s=+2)" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "Italian firms" (p. 14 ✓) |
| sample_population_type | "other" [proposed: listed firms] (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT access restored" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Writing equity reports in a laboratory experiment" |
| task_label | "writing_editing" (p. 53 ✓) |
| soc_major_group | "13" (p. 53 ✓) |
| task_structure | "open_ended" (p. 53 ✓) |
| task_embodiment | "remote" (p. 53 ✓) |
| task_notes | "A supplementary lab experiment demonstrating that text metrics (perplexity and burstiness) can distinguish between human-written and AI-generated texts." |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Human-only written reports" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "Participants with backgrounds in accounting and finance" (p. 53 ✓) |
| sample_population_type | "students" (p. 53 ✓) |
| sample_expertise | "intermediate" (p. 53 ✓) |
| sample_representativeness | "non_representative_sample" (p. 53 ✓) |
| countries | ["online, unspecified"] (p. 53 ✓) |
| n_arm | 35 (p. 15 ✓) |
| arm_description | "No AI assistance" (p. 15 ✓) |
| arm_notes | "Reference arm for the lab experiment." |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "AI-polished reports" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "Participants with backgrounds in accounting and finance" (p. 53 ✓) |
| sample_population_type | "students" (p. 53 ✓) |
| sample_expertise | "intermediate" (p. 53 ✓) |
| sample_representativeness | "non_representative_sample" (p. 53 ✓) |
| countries | ["online, unspecified"] (p. 53 ✓) |
| n_arm | 35 (p. 15 ✓) |
| arm_description | "Human-written text refined by ChatGPT 3.5" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 16 ✓) |
| ai_role | "ai_review" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T19**

| field | value |
|---|---|
| arm_id | "T19" |
| arm_label | "AI-only written reports" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "AI" (p. 16 ✓) |
| sample_population_type | "ai_alone" (p. 16 ✓) |
| sample_expertise | "not_applicable" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | 35 (p. 15 ✓) |
| arm_description | "Reports entirely generated by ChatGPT 3.5" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 16 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

## The assembled record and its checks

4 task(s), 28 arm(s), 96 result row(s) (40 reference-arm rows, 80 marked main). Quotes found: 537/539.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Perplexity | full sample |  | reference | ✓ |  | 0.088 |  |  |  |  | Table 2, col (1) Perplexity, row Italy Analyst × Ban |
| T1 | T1 | C | Perplexity | full sample |  | main | ✓ |  |  |  | 0.399** | 0.19 |  | Table 2, col (1) Perplexity, row Italy Analyst × Ban |
| T1 | C |  | Burstiness | full sample |  | reference | ✓ |  | 0.058 |  |  |  |  | Table 2, col (2) Burstiness, row Italy Analyst × Ban |
| T1 | T1 | C | Burstiness | full sample |  | main | ✓ |  |  |  | 0.654** | 0.283 |  | Table 2, col (2) Burstiness, row Italy Analyst × Ban |
| T1 | C |  | Composite Score | full sample |  | reference | ✓ |  | 0.049 |  |  |  |  | Table 2, col (3) Composite Score, row Italy Analyst × Ban |
| T1 | T1 | C | Composite Score | full sample |  | main | ✓ |  |  |  | 0.351*** | 0.11 |  | Table 2, col (3) Composite Score, row Italy Analyst × Ban |
| T1 | C |  | Perplexity | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (4) Perplexity, row Italy Analyst × Ban × Tech Major |
| T1 | T1 | C | Perplexity | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.611** | 0.278 |  | Table 2, col (4) Perplexity, row Italy Analyst × Ban × Tech Major |
| T1 | C |  | Burstiness | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (5) Burstiness, row Italy Analyst × Ban × Tech Major |
| T1 | T1 | C | Burstiness | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.398 | 0.359 |  | Table 2, col (5) Burstiness, row Italy Analyst × Ban × Tech Major |
| T1 | C |  | Composite Score | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Composite Score, row Italy Analyst × Ban × Tech Major |
| T1 | T1 | C | Composite Score | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.337** | 0.141 |  | Table 2, col (6) Composite Score, row Italy Analyst × Ban × Tech Major |
| T1 | C |  | Industry Information | full sample |  | reference | ✓ |  | 2.338 |  |  |  |  | Table 7, col (1) Industry Information, row Italy Analyst × Ban |
| T1 | T1 | C | Industry Information | full sample |  | main | ✓ |  |  |  | 0.197* | 0.109 |  | Table 7, col (1) Industry Information, row Italy Analyst × Ban |
| T1 | C |  | Industry Information | Ex-Ante Prob (AI-Generated Text) vs others |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Industry Information - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T1 | T1 | C | Industry Information | Ex-Ante Prob (AI-Generated Text) vs others |  | main | ✓ |  |  |  | 0.387** | 0.181 |  | Table 7, col (2) Industry Information - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T1 | C |  | Industry Information | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Industry Information - Tech Major, row Italy Analyst × Ban × D |
| T1 | T1 | C | Industry Information | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.441** | 0.213 |  | Table 7, col (3) Industry Information - Tech Major, row Italy Analyst × Ban × D |
| T2 | C3 |  | Number of Forecasts | full sample |  | reference | ✓ |  | 0.327 |  |  |  |  | Table 3, col (3) # of Forecast, row Italy Analyst × Ban |
| T2 | T6 | C3 | Number of Forecasts | full sample |  | main | ✓ |  |  |  | -0.111** | 0.046 |  | Table 3, col (3) # of Forecast, row Italy Analyst × Ban |
| T2 | T6 | C3 | Number of Forecasts | full sample |  | supporting |  |  |  |  | -0.111** | 0.046 |  | Table 3, col (2) # of Forecast, row Italy Analyst × Ban |
| T2 | T6 | C3 | Number of Forecasts | full sample |  | robustness |  |  |  |  | -0.125** | 0.054 |  | Table 3, col (1) # of Forecast, row Italy Analyst × Ban |
| T2 | T6 | C3 | Number of Forecasts | full sample |  | robustness |  |  |  |  | -0.100** | 0.036 |  | Table 5, col (2) # of Forecasts - Domestic Analysts, row Ban |
| T2 | C3 |  | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (3) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | main | ✓ |  |  |  | -0.277** | 0.111 |  | Table 4, col (3) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | robustness |  |  |  |  | -0.203** | 0.09 |  | Table 4, col (1) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | supporting |  |  |  |  | -0.277** | 0.111 |  | Table 4, col (2) # of Forecast - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | robustness |  |  |  |  | -0.235*** | 0.049 |  | Table 5, col (3) # of Forecasts - Domestic Analysts - Ex-Ante Prob (AI-Generated Text), row Ban × D |
| T2 | C3 |  | Number of Forecasts | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (6) # of Forecast - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | -0.437** | 0.19 |  | Table 4, col (6) # of Forecast - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Tech Major vs non-Tech Major |  | robustness |  |  |  |  | -0.371** | 0.166 |  | Table 4, col (4) # of Forecast - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Tech Major vs non-Tech Major |  | supporting |  |  |  |  | -0.437** | 0.19 |  | Table 4, col (5) # of Forecast - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Tech Major vs non-Tech Major |  | robustness |  |  |  |  | -0.276*** | 0.087 |  | Table 5, col (4) # of Forecasts - Domestic Analysts - Tech Major, row Ban × D |
| T2 | C6 |  | Number of Forecasts | full sample |  | reference | ✓ |  | 0.327 |  |  |  |  | Table 5, col (1) # of Forecasts - All Analysts, row Ban |
| T2 | T12 | C6 | Number of Forecasts | full sample |  | main | ✓ |  |  |  | -0.058 | 0.046 |  | Table 5, col (1) # of Forecasts - All Analysts, row Ban |
| T2 | C5 |  | Number of Forecasts | full sample |  | reference | ✓ |  | 0.389 |  |  |  |  | Table 5, col (5) # of Forecasts - Foreign Analysts, row Ban |
| T2 | T11 | C5 | Number of Forecasts | full sample |  | main | ✓ |  |  |  | 0.005 | 0.074 |  | Table 5, col (5) # of Forecasts - Foreign Analysts, row Ban |
| T2 | C5 |  | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6) # of Forecasts - Foreign Analysts - Ex-Ante Prob (AI-Generated Text), row Ban × D |
| T2 | T11 | C5 | Number of Forecasts | Ex-Ante Prob (AI-Generated Text) vs others |  | main | ✓ |  |  |  | 0.021 | 0.071 |  | Table 5, col (6) # of Forecasts - Foreign Analysts - Ex-Ante Prob (AI-Generated Text), row Ban × D |
| T2 | C5 |  | Number of Forecasts | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (7) # of Forecasts - Foreign Analysts - Tech Major, row Ban × D |
| T2 | T11 | C5 | Number of Forecasts | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.138 | 0.151 |  | Table 5, col (7) # of Forecasts - Foreign Analysts - Tech Major, row Ban × D |
| T2 | C3 |  | Absolute Forecast Error | full sample |  | reference | ✓ |  | 0.043 |  |  |  |  | Table 6, col (1) Absolute Forecast Error (*100), row Italy Analyst × Ban |
| T2 | T6 | C3 | Absolute Forecast Error | full sample |  | main | ✓ |  |  |  | 0.946*** | 0.04 |  | Table 6, col (1) Absolute Forecast Error (*100), row Italy Analyst × Ban |
| T2 | C3 |  | Absolute Forecast Error | Ex-Ante Prob (AI-Generated Text) vs others |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Absolute Forecast Error (*100) - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Absolute Forecast Error | Ex-Ante Prob (AI-Generated Text) vs others |  | main | ✓ |  |  |  | 0.269*** | 0.077 |  | Table 6, col (2) Absolute Forecast Error (*100) - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | C3 |  | Absolute Forecast Error | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (3) Absolute Forecast Error (*100) - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Absolute Forecast Error | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | 0.219** | 0.088 |  | Table 6, col (3) Absolute Forecast Error (*100) - Tech Major, row Italy Analyst × Ban × D |
| T2 | C3 |  | Forecast Dummy | full sample |  | reference |  |  | 0.299 |  |  |  |  | Table OA2, col (1) Forecast Dummy, row Italy Analyst × Ban |
| T2 | T6 | C3 | Forecast Dummy | full sample |  | robustness |  |  |  |  | -0.082* | 0.043 |  | Table OA2, col (1) Forecast Dummy, row Italy Analyst × Ban |
| T2 | T6 | C3 | Forecast Dummy | full sample |  | robustness |  |  |  |  | -0.052 | 0.077 |  | Table OA3, col (2) Forecast Dummy - Low Social Connection, row Italy Analyst × Ban |
| T2 | T6 | C3 | Forecast Dummy | full sample |  | robustness |  |  |  |  | -0.073 | 0.044 |  | Table OA3, col (4) Forecast Dummy - Low Experience, row Italy Analyst × Ban |
| T2 | C3 |  | Forecast Dummy | Ex-Ante Prob (AI-Generated Text) vs others |  | reference | ✓ |  |  |  |  |  |  | Table OA2, col (2) Forecast Dummy - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Forecast Dummy | Ex-Ante Prob (AI-Generated Text) vs others |  | main | ✓ |  |  |  | -0.303** | 0.11 |  | Table OA2, col (2) Forecast Dummy - Ex-Ante Prob (AI-Generated Text), row Italy Analyst × Ban × D |
| T2 | C3 |  | Forecast Dummy | Tech Major vs non-Tech Major |  | reference | ✓ |  |  |  |  |  |  | Table OA2, col (3) Forecast Dummy - Tech Major, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Forecast Dummy | Tech Major vs non-Tech Major |  | main | ✓ |  |  |  | -0.391** | 0.178 |  | Table OA2, col (3) Forecast Dummy - Tech Major, row Italy Analyst × Ban × D |
| T2 | C3 |  | Number of Forecasts | Low Social Connection vs others |  | reference | ✓ |  |  |  |  |  |  | Table OA3, col (1) # of Forecast - Low Social Connection, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Low Social Connection vs others |  | main | ✓ |  |  |  | -0.033 | 0.166 |  | Table OA3, col (1) # of Forecast - Low Social Connection, row Italy Analyst × Ban × D |
| T2 | C3 |  | Forecast Dummy | Low Social Connection vs others |  | reference | ✓ |  |  |  |  |  |  | Table OA3, col (2) Forecast Dummy - Low Social Connection, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Forecast Dummy | Low Social Connection vs others |  | main | ✓ |  |  |  | -0.041 | 0.142 |  | Table OA3, col (2) Forecast Dummy - Low Social Connection, row Italy Analyst × Ban × D |
| T2 | C3 |  | Number of Forecasts | Low Experience vs others |  | reference | ✓ |  |  |  |  |  |  | Table OA3, col (3) # of Forecast - Low Experience, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Number of Forecasts | Low Experience vs others |  | main | ✓ |  |  |  | 0.025 | 0.136 |  | Table OA3, col (3) # of Forecast - Low Experience, row Italy Analyst × Ban × D |
| T2 | C3 |  | Forecast Dummy | Low Experience vs others |  | reference | ✓ |  |  |  |  |  |  | Table OA3, col (4) Forecast Dummy - Low Experience, row Italy Analyst × Ban × D |
| T2 | T6 | C3 | Forecast Dummy | Low Experience vs others |  | main | ✓ |  |  |  | 0.013 | 0.105 |  | Table OA3, col (4) Forecast Dummy - Low Experience, row Italy Analyst × Ban × D |
| T3 | C7 |  | Ret [0] | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Ret [0], row Italy × Ban × UE |
| T3 | T13 | C7 | Ret [0] | full sample |  | main | ✓ |  |  |  | 0.829*** | 0.154 |  | Table 8, col (1) Ret [0], row Italy × Ban × UE |
| T3 | C7 |  | Ret [-1, +1] | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2) Ret [-1, +1], row Italy × Ban × UE |
| T3 | T13 | C7 | Ret [-1, +1] | full sample |  | main | ✓ |  |  |  | 0.557* | 0.296 |  | Table 8, col (2) Ret [-1, +1], row Italy × Ban × UE |
| T3 | C7 |  | Ret [-2, +2] | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (3) Ret [-2, +2], row Italy × Ban × UE |
| T3 | T13 | C7 | Ret [-2, +2] | full sample |  | main | ✓ |  |  |  | 0.610** | 0.259 |  | Table 8, col (3) Ret [-2, +2], row Italy × Ban × UE |
| T3 | C7 |  | Ret [-3, +3] | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (4) Ret [-3, +3], row Italy × Ban × UE |
| T3 | T13 | C7 | Ret [-3, +3] | full sample |  | main | ✓ |  |  |  | 0.826*** | 0.239 |  | Table 8, col (4) Ret [-3, +3], row Italy × Ban × UE |
| T3 | C7 |  | Bid-Ask Spreads | full sample |  | reference | ✓ |  | 0.016 |  |  |  |  | Table 9, col (1) Bid–Ask Spreads, row Italy × Ban |
| T3 | T13 | C7 | Bid-Ask Spreads | full sample |  | main | ✓ |  |  |  | 0.028*** | 0.002 |  | Table 9, col (1) Bid–Ask Spreads, row Italy × Ban |
| T3 | C7 |  | Adj. (Bid-Ask Spreads) | full sample |  | reference | ✓ |  | 0.016 |  |  |  |  | Table 9, col (2) Adj. (Bid–Ask Spreads), row Italy × Ban |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | full sample |  | main | ✓ |  |  |  | 0.031*** | 0.002 |  | Table 9, col (2) Adj. (Bid–Ask Spreads), row Italy × Ban |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | full sample |  | robustness |  |  |  |  | 0.039*** | 0.002 |  | Table 10, col (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage, row Italy × Ban |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | full sample |  | robustness |  |  |  |  | 0.036*** | 0.002 |  | Table 10, col (2) Adj. (Bid–Ask Spreads) - High Foreign Investor, row Italy × Ban |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | full sample |  | robustness |  |  |  |  | 0.036*** | 0.003 |  | Table 10, col (3) Adj. (Bid–Ask Spreads) - High Institutional Investor, row Italy × Ban |
| T3 | C7 |  | Adj. (Bid-Ask Spreads) | High Analyst Coverage vs others |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage, row Italy × Ban × D |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | High Analyst Coverage vs others |  | main | ✓ |  |  |  | -0.016*** | 0.002 |  | Table 10, col (1) Adj. (Bid–Ask Spreads) - High Analyst Coverage, row Italy × Ban × D |
| T3 | C7 |  | Adj. (Bid-Ask Spreads) | High Foreign Investor vs others |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (2) Adj. (Bid–Ask Spreads) - High Foreign Investor, row Italy × Ban × D |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | High Foreign Investor vs others |  | main | ✓ |  |  |  | -0.011*** | 0.003 |  | Table 10, col (2) Adj. (Bid–Ask Spreads) - High Foreign Investor, row Italy × Ban × D |
| T3 | C7 |  | Adj. (Bid-Ask Spreads) | High Institutional Investor vs others |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (3) Adj. (Bid–Ask Spreads) - High Institutional Investor, row Italy × Ban × D |
| T3 | T13 | C7 | Adj. (Bid-Ask Spreads) | High Institutional Investor vs others |  | main | ✓ |  |  |  | -0.011*** | 0.004 |  | Table 10, col (3) Adj. (Bid–Ask Spreads) - High Institutional Investor, row Italy × Ban × D |
| T3 | C7 |  | Volatility | full sample |  | reference | ✓ |  | 2.169 |  |  |  |  | Table OA4, col (1) Volatility, row Italy × Ban |
| T3 | T13 | C7 | Volatility | full sample |  | main | ✓ |  |  |  | -0.087 | 0.112 |  | Table OA4, col (1) Volatility, row Italy × Ban |
| T3 | C7 |  | Idio_Vol | full sample |  | reference | ✓ |  |  |  |  |  |  | Table OA4, col (2) Idio_Vol, row Italy × Ban |
| T3 | T13 | C7 | Idio_Vol | full sample |  | main | ✓ |  |  |  | -0.097 | 0.09 |  | Table OA4, col (2) Idio_Vol, row Italy × Ban |
| T3 | C7 |  | Turnover | full sample |  | reference | ✓ |  | 19.322 |  |  |  |  | Table OA4, col (3) Turnover, row Italy × Ban |
| T3 | T13 | C7 | Turnover | full sample |  | main | ✓ |  |  |  | -3.35** | 1.4 |  | Table OA4, col (3) Turnover, row Italy × Ban |
| T4 | C9 |  | Perplexity | full sample |  | reference | ✓ | 35 | 167.8 | 47.72 |  |  |  | text |
| T4 | T18 | C9 | Perplexity | full sample |  | main | ✓ | 35 | 143.97 | 33.23 | 23.83 |  |  | text |
| T4 | C9 |  | Burstiness | full sample |  | reference | ✓ | 35 | 4284.06 | 2516.56 |  |  |  | text |
| T4 | T18 | C9 | Burstiness | full sample |  | main | ✓ | 35 | 3192.66 | 2795.59 | 1091.40 |  |  | text |
| T4 | T19 | C9 | Perplexity | full sample |  | main | ✓ | 35 | 139.83 | 25.2 | 27.97 |  |  | text |
| T4 | T19 | C9 | Burstiness | full sample |  | main | ✓ | 35 | 2782.77 | 915.56 | 1501.29 |  |  | text |

### Checks: 22 failing, 371 warnings

- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 3): "reports edited with ChatGPT (pre-ban) could differ from those composed without ChatGPT (during the ban)."
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 3): "reports edited with ChatGPT (pre-ban) could differ from those composed without ChatGPT (during the ban)."
- **fail** `study.period_start_year` number_not_in_quote: period_start_year = 2023 does not appear in its quote
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2023 does not appear in its quote
- **fail** `tasks[2].results[18].effect:se` number_not_in_quote: se = 0.003 does not appear in its quote
- **fail** `tasks[2].results[20].effect:se` number_not_in_quote: se = 0.004 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 167.8 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 47.72 does not appear in its quote
- **fail** `tasks[3].results[1].stats:mean` number_not_in_quote: mean = 143.97 does not appear in its quote
- **fail** `tasks[3].results[1].stats:sd` number_not_in_quote: sd = 33.23 does not appear in its quote
- **fail** `tasks[3].results[2].stats:mean` number_not_in_quote: mean = 4284.06 does not appear in its quote
- **fail** `tasks[3].results[2].stats:sd` number_not_in_quote: sd = 2516.56 does not appear in its quote
- **fail** `tasks[3].results[3].stats:mean` number_not_in_quote: mean = 3192.66 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 2795.59 does not appear in its quote
- **fail** `tasks[3].results[4].stats:mean` number_not_in_quote: mean = 139.83 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 25.2 does not appear in its quote
- **fail** `tasks[3].results[5].stats:mean` number_not_in_quote: mean = 2782.77 does not appear in its quote
- **fail** `tasks[3].results[5].stats:sd` number_not_in_quote: sd = 915.56 does not appear in its quote
- **fail** `tasks[3].results[1]` sign_disagrees: effect_value 23.83 has the opposite sign of mean difference -23.83
- **fail** `tasks[3].results[3]` sign_disagrees: effect_value 1091.4 has the opposite sign of mean difference -1091.4
- **fail** `tasks[3].results[4]` sign_disagrees: effect_value 27.97 has the opposite sign of mean difference -27.97
- **fail** `tasks[3].results[5]` sign_disagrees: effect_value 1501.29 has the opposite sign of mean difference -1501.29
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.283 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.278 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.359 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.141 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1155 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1208 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.213 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2084 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2084 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2084 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1252 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 944 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` n_not_in_quote: n_obs = 944 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 944 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 628 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.049 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 2036 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 2036 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.166 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 2036 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1204 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 2084 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 832 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = 0.074 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 316 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 832 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.151 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 362 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 149 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 348 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 2084 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2036 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 28 of 28; outcomes 18 of 18
- estimands: 72 in both runs, 0 only here, 0 only in r2
- estimates: 56 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 15/16, arms 216/224
- design cells over 0 runs and the primary: 242 agree, 11 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'online_cvs', 'other') by 2 of 3 readings; also ('online_cvs', 'other') (1)
- `tasks[2].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[5].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[6].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also ai_alone (1)
- `tasks[3].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[1].ai_role`: 3 readings, no majority: ai_review (1), other (1), ai_only (1)
