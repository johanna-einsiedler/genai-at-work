# Split extraction, a trial — The Impact of Generative AI on Freelancer Job Preferences and Bidding Behaviors: Evidence from a Randomized Field Experiment (14a74f8e91de)

Four passes run 2026-11-18 00:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 277,386 input and 185,372 output tokens, about $2.78. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Upwork freelance work | Freelancers apply for hourly and fixed-price jobs on the Upwork platform and complete contracted projects. | Freelancers on Upwork in administrative support, writing, and sales and marketing who use Microsoft Word | p. 2 ✓ “we conduct a randomized field experiment on Upwork.com, a leading global online freelancing platform.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Standard platform access without assigned Microsoft 365 Copilot. | Freelancers on Upwork in selected categories. | 346 | p. 8 ✓ “we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” | p. 8 ✓ “we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” |
| T1 | T1 |  |  | Microsoft 365 Copilot | Granted access to Microsoft 365 Copilot. | Freelancers on Upwork in selected categories. | 301 | p. 8 ✓ “we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” | p. 8 ✓ “The treatment group received access to Microsoft 365 Copilot in October 2023” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Nbr_Bids | Number of bids submitted | count | neutral | performance | output_count | productivity_time | worker | Platform data | p. 13 ✓ “number of applications a freelancer submits” |
| O_Win_Prob | Share of applications that result in a hire | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 13 ✓ “the share of applications that result in a hire” |
| O_Fixed_Percent | Share of applications that are for fixed-price jobs | share | neutral | behaviour |  | task_shift | worker | Platform data | p. 13 ✓ “the share of applications that are for fixed-price jobs” |
| O_Bid_Price | Bid price for fixed-price applications | dollars | neutral | behaviour |  | other | worker | Platform data | p. 14 ✓ “analysis of the bid price and proposed completion time that freelancers submit” |
| O_Completion_Time | Proposed completion time for fixed-price applications | months | down | behaviour |  | other | worker | Platform data | p. 14 ✓ “analysis of the bid price and proposed completion time that freelancers submit” |
| O_Median_Bid | Median price bid by other freelancers on the hourly job | dollars/hour | neutral | behaviour |  | other | worker | Platform data | p. 10 ✓ “the median price bid submitted by other freelancers as a proxy for the general value of the project” |
| O_Relative_Bid | Relative bid compared to median bid | ratio | neutral | behaviour |  | other | worker | Platform data | p. 10 ✓ “measure of ‘relative bid’, calculated as the difference between the freelancer’s price bid and the median bid price” |
| O_Hourly_Rate | Hourly rate bid | dollars/hour | neutral | behaviour |  | other | worker | Platform data | p. 10 ✓ “For hourly jobs, we observe the bid hourly wage.” |
| O_Norm_Monthly_Earnings | Normalized monthly earnings | asinh(dollars) | up | labour_market |  | wages_earnings | worker | Platform data | p. 11 ✓ “instead of taking logs, we use the inverse hyperbolic sine” |
| O_Overall_Rating_Share | Share of completed jobs that received a client rating | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 11 ✓ “share of completed jobs that received a client rating” |
| O_Hourly_Rating_Share | Share of hourly jobs that received a client rating | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 17 ✓ “share of contracts that received public ratings especially on hourly contracts” |
| O_Num_Fixed_Proposals | Number of fixed-price proposals | count | neutral | performance | output_count | productivity_time | worker | Platform data | p. 31 ✓ “Number of fixed-price proposals” |
| O_Fixed_Hiring_Success | Fixed-price-job hiring success rate | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 31 ✓ “Fixed-price-job hiring success rate” |
| O_Hourly_Hiring_Success | Hourly-job hiring success rate | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 31 ✓ “Hourly-job hiring success rate” |
| O_Num_New_Jobs | Number of new jobs | count | up | performance | output_count | productivity_time | worker | Platform data | p. 31 ✓ “Number of new jobs” |
| O_Num_New_Fixed_Jobs | Number of new fixed-price jobs | count | up | performance | output_count | productivity_time | worker | Platform data | p. 31 ✓ “Number of new fixed-price jobs” |
| O_Num_New_Hourly_Jobs | Number of new hourly jobs | count | up | performance | output_count | productivity_time | worker | Platform data | p. 31 ✓ “Number of new hourly jobs” |
| O_Monthly_Earnings | Monthly earnings | dollars | up | labour_market |  | wages_earnings | worker | Platform data | p. 31 ✓ “Monthly earnings” |
| O_Fixed_Job_Earnings | Fixed-price job earnings | dollars | up | labour_market |  | wages_earnings | worker | Platform data | p. 31 ✓ “Fixed-price job earnings” |
| O_Norm_Fixed_Job_Earnings | Normalized fixed-price job earnings | asinh(dollars) | up | labour_market |  | wages_earnings | worker | Platform data | p. 31 ✓ “Normalized fixed-price job earnings” |
| O_Norm_Hourly_Job_Earnings | Normalized hourly-job earnings | asinh(dollars) | up | labour_market |  | wages_earnings | worker | Platform data | p. 31 ✓ “Normalized hourly-job earnings” |
| O_Median_Completion_Time_Fixed | Median completion time for fixed-price jobs | months | down | performance | duration | productivity_time | worker | Platform data | p. 31 ✓ “Median completion time for fixed-price jobs” |
| O_Relative_Fixed_Completion_Time_Bid | Relative fixed-price job completion time bid | ratio | neutral | behaviour |  | other | worker | Platform data | p. 31 ✓ “Relative fixed-price job completion time bid” |
| O_Overall_Ratings | Overall ratings | score | up | performance | rating | productivity_quality | worker | Platform data | p. 32 ✓ “Overall ratings” |
| O_Fixed_Job_Ratings | Fixed-price job ratings | score | up | performance | rating | productivity_quality | worker | Platform data | p. 32 ✓ “Fixed-price job ratings” |
| O_Share_Fixed_Price_Ratings | Share of fixed-price ratings | share | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 32 ✓ “Share of fixed-price ratings” |
| O_Hourly_Job_Rating | Hourly-job rating | score | up | performance | rating | productivity_quality | worker | Platform data | p. 32 ✓ “Hourly-job rating” |
| O_Log_Nbr_Bids | log Nbr Bids | log count | neutral | performance | output_count | productivity_time | worker | Platform data | p. 32 ✓ “log Nbr Bids” |
| O_Log_Fixed_Bid_Price | log Fixed Bid Price | log dollars | neutral | behaviour |  | other | worker | Platform data | p. 32 ✓ “log Fixed Bid Price” |
| O_Log_Hourly_Bid_Price | log Hourly Bid Price | log dollars/hour | neutral | behaviour |  | other | worker | Platform data | p. 32 ✓ “log Hourly Bid Price” |
| O_If_Rating | Likelihood of having a feedback in a month | probability | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 32 ✓ “The dependent variable measure the average likelihood of having a feedback in a month.” |
| O_If_Hourly_Rating | Likelihood of having an hourly feedback in a month | probability | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 32 ✓ “If Hourly Rating All (4) \| If Hourly Rating Top 25% (5)” |
| O_If_Fixed_Rating | Likelihood of having a fixed feedback in a month | probability | up | performance | pass_rate | productivity_quality | worker | Platform data | p. 32 ✓ “If Fixed Rating All (7) \| If Fixed Rating Top 25% (8)” |
| O_Copilot_Usage | Copilot usage | indicator | neutral | behaviour |  | adoption_usage | worker | Survey | p. 12 ✓ “comparison on usage between the treated and control groups” |
| O_Other_AI_Usage | Usage frequency of other generative AI tools | scale | neutral | behaviour |  | adoption_usage | worker | Survey | p. 12 ✓ “treated freelancers reported using other generative AI tools less frequently than those in the control group” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_Nbr_Bids_All | T1 | T1 vs C | O_Nbr_Bids | All |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Nbr_Bids, for All | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Nbr_Bids_Top25 | T1 | T1 vs C | O_Nbr_Bids | Top 25% Earners |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Nbr_Bids, for Top 25% Earners | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Nbr_Bids_Bot75 | T1 | T1 vs C | O_Nbr_Bids | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Nbr_Bids, for Bottom 75% Earners | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Win_Prob_All | T1 | T1 vs C | O_Win_Prob | All |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Win_Prob, for All | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Win_Prob_Top25 | T1 | T1 vs C | O_Win_Prob | Top 25% Earners |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Win_Prob, for Top 25% Earners | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Win_Prob_Bot75 | T1 | T1 vs C | O_Win_Prob | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on O_Win_Prob, for Bottom 75% Earners | p. 14 ✓ “Table 1 Effects on Applications” |
| E_Fixed_Percent_All | T1 | T1 vs C | O_Fixed_Percent | All |  | ai_vs_no_ai |  | Table 1, Table A4 | In T1, T1 versus C on O_Fixed_Percent, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Fixed_Percent_Top25 | T1 | T1 vs C | O_Fixed_Percent | Top 25% Earners |  | ai_vs_no_ai |  | Table 1, Table A4 | In T1, T1 versus C on O_Fixed_Percent, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Fixed_Percent_Bot75 | T1 | T1 vs C | O_Fixed_Percent | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1, Table A4 | In T1, T1 versus C on O_Fixed_Percent, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Bid_Price_All | T1 | T1 vs C | O_Bid_Price | All |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O_Bid_Price, for All | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications” |
| E_Bid_Price_Top25 | T1 | T1 vs C | O_Bid_Price | Top 25% Earners |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O_Bid_Price, for Top 25% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications” |
| E_Bid_Price_Bot75 | T1 | T1 vs C | O_Bid_Price | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O_Bid_Price, for Bottom 75% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications” |
| E_Completion_Time_All | T1 | T1 vs C | O_Completion_Time | All |  | ai_vs_no_ai |  | Table 2, Table A4 | In T1, T1 versus C on O_Completion_Time, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Completion_Time_Top25 | T1 | T1 vs C | O_Completion_Time | Top 25% Earners |  | ai_vs_no_ai |  | Table 2, Table A4 | In T1, T1 versus C on O_Completion_Time, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Completion_Time_Bot75 | T1 | T1 vs C | O_Completion_Time | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 2, Table A4 | In T1, T1 versus C on O_Completion_Time, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Median_Bid_All | T1 | T1 vs C | O_Median_Bid | All |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Median_Bid, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Median_Bid_Top25 | T1 | T1 vs C | O_Median_Bid | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Median_Bid, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Median_Bid_Bot75 | T1 | T1 vs C | O_Median_Bid | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Median_Bid, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Relative_Bid_All | T1 | T1 vs C | O_Relative_Bid | All |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Relative_Bid, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Relative_Bid_Top25 | T1 | T1 vs C | O_Relative_Bid | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Relative_Bid, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Relative_Bid_Bot75 | T1 | T1 vs C | O_Relative_Bid | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Relative_Bid, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Hourly_Rate_All | T1 | T1 vs C | O_Hourly_Rate | All |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Hourly_Rate, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Hourly_Rate_Top25 | T1 | T1 vs C | O_Hourly_Rate | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Hourly_Rate, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Hourly_Rate_Bot75 | T1 | T1 vs C | O_Hourly_Rate | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In T1, T1 versus C on O_Hourly_Rate, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Norm_Monthly_Earnings_All | T1 | T1 vs C | O_Norm_Monthly_Earnings | All |  | ai_vs_no_ai |  | Table 4, Table A5 | In T1, T1 versus C on O_Norm_Monthly_Earnings, for All | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Monthly_Earnings_Top25 | T1 | T1 vs C | O_Norm_Monthly_Earnings | Top 25% Earners |  | ai_vs_no_ai |  | Table 4, Table A5 | In T1, T1 versus C on O_Norm_Monthly_Earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Monthly_Earnings_Bot75 | T1 | T1 vs C | O_Norm_Monthly_Earnings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4, Table A5 | In T1, T1 versus C on O_Norm_Monthly_Earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Overall_Rating_Share_All | T1 | T1 vs C | O_Overall_Rating_Share | All |  | ai_vs_no_ai |  | Table 4, Table A4 | In T1, T1 versus C on O_Overall_Rating_Share, for All | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Overall_Rating_Share_Top25 | T1 | T1 vs C | O_Overall_Rating_Share | Top 25% Earners |  | ai_vs_no_ai |  | Table 4, Table A4 | In T1, T1 versus C on O_Overall_Rating_Share, for Top 25% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Overall_Rating_Share_Bot75 | T1 | T1 vs C | O_Overall_Rating_Share | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4, Table A4 | In T1, T1 versus C on O_Overall_Rating_Share, for Bottom 75% Earners | p. 30 ✓ “Table A4 Difference-in-Difference Model on Panel” |
| E_Hourly_Rating_Share_All | T1 | T1 vs C | O_Hourly_Rating_Share | All |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O_Hourly_Rating_Share, for All | p. 18 ✓ “Table 4 Effects on Earnings and Ratings” |
| E_Hourly_Rating_Share_Top25 | T1 | T1 vs C | O_Hourly_Rating_Share | Top 25% Earners |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O_Hourly_Rating_Share, for Top 25% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings” |
| E_Hourly_Rating_Share_Bot75 | T1 | T1 vs C | O_Hourly_Rating_Share | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O_Hourly_Rating_Share, for Bottom 75% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings” |
| E_Num_Fixed_Proposals_All | T1 | T1 vs C | O_Num_Fixed_Proposals | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_Fixed_Proposals, for All | p. 31 ✓ “Table A5 Null results” |
| E_Num_Fixed_Proposals_Top25 | T1 | T1 vs C | O_Num_Fixed_Proposals | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_Fixed_Proposals, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_Fixed_Proposals_Bot75 | T1 | T1 vs C | O_Num_Fixed_Proposals | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_Fixed_Proposals, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Hiring_Success_All | T1 | T1 vs C | O_Fixed_Hiring_Success | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Hiring_Success, for All | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Hiring_Success_Top25 | T1 | T1 vs C | O_Fixed_Hiring_Success | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Hiring_Success, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Hiring_Success_Bot75 | T1 | T1 vs C | O_Fixed_Hiring_Success | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Hiring_Success, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Hourly_Hiring_Success_All | T1 | T1 vs C | O_Hourly_Hiring_Success | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Hourly_Hiring_Success, for All | p. 31 ✓ “Table A5 Null results” |
| E_Hourly_Hiring_Success_Top25 | T1 | T1 vs C | O_Hourly_Hiring_Success | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Hourly_Hiring_Success, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Hourly_Hiring_Success_Bot75 | T1 | T1 vs C | O_Hourly_Hiring_Success | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Hourly_Hiring_Success, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Jobs_All | T1 | T1 vs C | O_Num_New_Jobs | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Jobs, for All | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Jobs_Top25 | T1 | T1 vs C | O_Num_New_Jobs | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Jobs_Bot75 | T1 | T1 vs C | O_Num_New_Jobs | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Fixed_Jobs_All | T1 | T1 vs C | O_Num_New_Fixed_Jobs | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Fixed_Jobs, for All | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Fixed_Jobs_Top25 | T1 | T1 vs C | O_Num_New_Fixed_Jobs | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Fixed_Jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Fixed_Jobs_Bot75 | T1 | T1 vs C | O_Num_New_Fixed_Jobs | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Fixed_Jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Hourly_Jobs_All | T1 | T1 vs C | O_Num_New_Hourly_Jobs | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Hourly_Jobs, for All | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Hourly_Jobs_Top25 | T1 | T1 vs C | O_Num_New_Hourly_Jobs | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Hourly_Jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Num_New_Hourly_Jobs_Bot75 | T1 | T1 vs C | O_Num_New_Hourly_Jobs | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Num_New_Hourly_Jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Monthly_Earnings_All | T1 | T1 vs C | O_Monthly_Earnings | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Monthly_Earnings, for All | p. 31 ✓ “Table A5 Null results” |
| E_Monthly_Earnings_Top25 | T1 | T1 vs C | O_Monthly_Earnings | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Monthly_Earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Monthly_Earnings_Bot75 | T1 | T1 vs C | O_Monthly_Earnings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Monthly_Earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Job_Earnings_All | T1 | T1 vs C | O_Fixed_Job_Earnings | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Job_Earnings, for All | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Job_Earnings_Top25 | T1 | T1 vs C | O_Fixed_Job_Earnings | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Job_Earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Fixed_Job_Earnings_Bot75 | T1 | T1 vs C | O_Fixed_Job_Earnings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Fixed_Job_Earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Fixed_Job_Earnings_All | T1 | T1 vs C | O_Norm_Fixed_Job_Earnings | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for All | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Fixed_Job_Earnings_Top25 | T1 | T1 vs C | O_Norm_Fixed_Job_Earnings | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Fixed_Job_Earnings_Bot75 | T1 | T1 vs C | O_Norm_Fixed_Job_Earnings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Hourly_Job_Earnings_All | T1 | T1 vs C | O_Norm_Hourly_Job_Earnings | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for All | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Hourly_Job_Earnings_Top25 | T1 | T1 vs C | O_Norm_Hourly_Job_Earnings | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Norm_Hourly_Job_Earnings_Bot75 | T1 | T1 vs C | O_Norm_Hourly_Job_Earnings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Median_Completion_Time_Fixed_All | T1 | T1 vs C | O_Median_Completion_Time_Fixed | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Median_Completion_Time_Fixed, for All | p. 31 ✓ “Table A5 Null results” |
| E_Median_Completion_Time_Fixed_Top25 | T1 | T1 vs C | O_Median_Completion_Time_Fixed | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Median_Completion_Time_Fixed, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Median_Completion_Time_Fixed_Bot75 | T1 | T1 vs C | O_Median_Completion_Time_Fixed | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Median_Completion_Time_Fixed, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Relative_Fixed_Completion_Time_Bid_All | T1 | T1 vs C | O_Relative_Fixed_Completion_Time_Bid | All |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for All | p. 31 ✓ “Table A5 Null results” |
| E_Relative_Fixed_Completion_Time_Bid_Top25 | T1 | T1 vs C | O_Relative_Fixed_Completion_Time_Bid | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for Top 25% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Relative_Fixed_Completion_Time_Bid_Bot75 | T1 | T1 vs C | O_Relative_Fixed_Completion_Time_Bid | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results” |
| E_Overall_Ratings_All | T1 | T1 vs C | O_Overall_Ratings | All |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Overall_Ratings, for All | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Overall_Ratings_Top25 | T1 | T1 vs C | O_Overall_Ratings | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Overall_Ratings, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Overall_Ratings_Bot75 | T1 | T1 vs C | O_Overall_Ratings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Overall_Ratings, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Fixed_Job_Ratings_All | T1 | T1 vs C | O_Fixed_Job_Ratings | All |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Fixed_Job_Ratings, for All | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Fixed_Job_Ratings_Top25 | T1 | T1 vs C | O_Fixed_Job_Ratings | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Fixed_Job_Ratings, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Fixed_Job_Ratings_Bot75 | T1 | T1 vs C | O_Fixed_Job_Ratings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Fixed_Job_Ratings, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Share_Fixed_Price_Ratings_All | T1 | T1 vs C | O_Share_Fixed_Price_Ratings | All |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for All | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Share_Fixed_Price_Ratings_Top25 | T1 | T1 vs C | O_Share_Fixed_Price_Ratings | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Share_Fixed_Price_Ratings_Bot75 | T1 | T1 vs C | O_Share_Fixed_Price_Ratings | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Hourly_Job_Rating_All | T1 | T1 vs C | O_Hourly_Job_Rating | All |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Hourly_Job_Rating, for All | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Hourly_Job_Rating_Top25 | T1 | T1 vs C | O_Hourly_Job_Rating | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Hourly_Job_Rating, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Hourly_Job_Rating_Bot75 | T1 | T1 vs C | O_Hourly_Job_Rating | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In T1, T1 versus C on O_Hourly_Job_Rating, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings” |
| E_Log_Nbr_Bids_All | T1 | T1 vs C | O_Log_Nbr_Bids | All |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Nbr_Bids, for All | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Nbr_Bids_Top25 | T1 | T1 vs C | O_Log_Nbr_Bids | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Nbr_Bids, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Nbr_Bids_Bot75 | T1 | T1 vs C | O_Log_Nbr_Bids | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Nbr_Bids, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Fixed_Bid_Price_All | T1 | T1 vs C | O_Log_Fixed_Bid_Price | All |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Fixed_Bid_Price, for All | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Fixed_Bid_Price_Top25 | T1 | T1 vs C | O_Log_Fixed_Bid_Price | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Fixed_Bid_Price, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Fixed_Bid_Price_Bot75 | T1 | T1 vs C | O_Log_Fixed_Bid_Price | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Fixed_Bid_Price, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Hourly_Bid_Price_All | T1 | T1 vs C | O_Log_Hourly_Bid_Price | All |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Hourly_Bid_Price, for All | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Hourly_Bid_Price_Top25 | T1 | T1 vs C | O_Log_Hourly_Bid_Price | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Hourly_Bid_Price, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_Log_Hourly_Bid_Price_Bot75 | T1 | T1 vs C | O_Log_Hourly_Bid_Price | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In T1, T1 versus C on O_Log_Hourly_Bid_Price, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures” |
| E_If_Rating_All | T1 | T1 vs C | O_If_Rating | All |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Rating, for All | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Rating_Top25 | T1 | T1 vs C | O_If_Rating | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Rating, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Rating_Bot75 | T1 | T1 vs C | O_If_Rating | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Rating, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Hourly_Rating_All | T1 | T1 vs C | O_If_Hourly_Rating | All |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Hourly_Rating, for All | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Hourly_Rating_Top25 | T1 | T1 vs C | O_If_Hourly_Rating | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Hourly_Rating, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Hourly_Rating_Bot75 | T1 | T1 vs C | O_If_Hourly_Rating | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Hourly_Rating, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Fixed_Rating_All | T1 | T1 vs C | O_If_Fixed_Rating | All |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Fixed_Rating, for All | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Fixed_Rating_Top25 | T1 | T1 vs C | O_If_Fixed_Rating | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Fixed_Rating, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_If_Fixed_Rating_Bot75 | T1 | T1 vs C | O_If_Fixed_Rating | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In T1, T1 versus C on O_If_Fixed_Rating, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings” |
| E_Copilot_Usage_All | T1 | T1 vs C | O_Copilot_Usage | All |  | ai_vs_no_ai |  | Figure A2 | In T1, T1 versus C on O_Copilot_Usage, for All | p. 12 ✓ “comparison on usage between the treated and control groups” |
| E_Other_AI_Usage_All | T1 | T1 vs C | O_Other_AI_Usage | All |  | ai_vs_no_ai |  | Figure A3 | In T1, T1 versus C on O_Other_AI_Usage, for All | p. 12 ✓ “treated freelancers reported using other generative AI tools less frequently than those in the control group” |
| E_A3_Hourly_PreEarnings | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Earnings |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Earnings | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreEarnings | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Earnings |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Earnings | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreEarnings | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Earnings |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Earnings | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreExpertise | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Expertise Level |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Expertise Level | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreExpertise | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Expertise Level |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Expertise Level | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreExpertise | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Expertise Level |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Expertise Level | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreFixedJobPct | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Fixed Job Percent |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Fixed Job Percent | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreFixedJobPct | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Fixed Job Percent |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Fixed Job Percent | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreFixedJobPct | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Fixed Job Percent |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Fixed Job Percent | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreWordFreq | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Word Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Word Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreWordFreq | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Word Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Word Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreWordFreq | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Word Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Word Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreAIProf | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre AI Proficiency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre AI Proficiency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreAIProf | T1 | T1 vs C | O_Relative_Bid | interaction with Pre AI Proficiency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre AI Proficiency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreAIProf | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre AI Proficiency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre AI Proficiency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreAIFreq | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre AI Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre AI Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreAIFreq | T1 | T1 vs C | O_Relative_Bid | interaction with Pre AI Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre AI Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreAIFreq | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre AI Frequency |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre AI Frequency | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreUpworkMembership | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Upwork Membership |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Upwork Membership | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreUpworkMembership | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Upwork Membership |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Upwork Membership | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreUpworkMembership | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Upwork Membership |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Upwork Membership | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreProfileHourlyRate | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Profile Hourly Rate |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Profile Hourly Rate | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreProfileHourlyRate | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Profile Hourly Rate |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Profile Hourly Rate | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreProfileHourlyRate | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Profile Hourly Rate |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Profile Hourly Rate | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreTenure | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Tenure |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Tenure | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreTenure | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Tenure |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Tenure | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreTenure | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Tenure |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Tenure | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreNbrJobs | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Nbr Jobs |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Nbr Jobs | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreNbrJobs | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Nbr Jobs |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Nbr Jobs | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreNbrJobs | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Nbr Jobs |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Nbr Jobs | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreHourlyAvgDuration | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Hourly Average Duration |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Hourly Average Duration | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreHourlyAvgDuration | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Hourly Average Duration |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Hourly Average Duration | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreHourlyAvgDuration | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Hourly Average Duration |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Hourly Average Duration | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Hourly_PreWinProb | T1 | T1 vs C | O_Hourly_Rate | interaction with Pre Win Prob |  | interaction |  | Table A3 | In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Win Prob | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_Relative_PreWinProb | T1 | T1 vs C | O_Relative_Bid | interaction with Pre Win Prob |  | interaction |  | Table A3 | In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Win Prob | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |
| E_A3_RatingShare_PreWinProb | T1 | T1 vs C | O_Overall_Rating_Share | interaction with Pre Win Prob |  | interaction |  | Table A3 | In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Win Prob | p. 28 ✓ “Table A3 Linear Projection of Causal Forest Estimates” |

## b. The exhibits as printed

### Table 1 (p. 14) — Table 1 Effects on Applications

Cells found on the page: 46/46 (table_cells).

| Dependent Variable: | Nbr Bids All (1) | Nbr Bids Top 25% (2) | Nbr Bids Bottom 75% (3) | Win Prob All (4) | Win Prob Top 25% (5) | Win Prob Bottom 75% (6) | Fixed Percent All (7) | Fixed Percent Top 25% (8) | Fixed Percent Bottom 75% (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treatment | 0.229 | -0.041 | 0.496 | 0.009 | -0.012 | 0.017 | 0.009 | 0.047 ∗ | -0.005 |
| Treatment (SE) | (0.955) | (2.902) | (0.825) | (0.010) | (0.016) | (0.012) | (0.019) | (0.027) | (0.024) |
| Post Control Mean | 8.822 | 19.179 | 5.501 | 0.062 | 0.078 | 0.056 | 0.381 | 0.282 | 0.417 |
| Observations | 647 | 162 | 485 | 570 | 154 | 416 | 570 | 154 | 416 |
| R2 | 0.888 | 0.926 | 0.596 | 0.107 | 0.138 | 0.105 | 0.322 | 0.424 | 0.268 |

*Notes:* Notes: Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Table 2 (p. 15) — Table 2 Effects on Fixed-Price Applications

Cells found on the page: 31/31 (table_cells).

| Dependent Variable: | Bid Price All (1) | Bid Price Top 25% (2) | Bid Price Bottom 75% (3) | Completion Time All (4) | Completion Time Top 25% (5) | Completion Time Bottom 75% (6) |
|---|---|---|---|---|---|---|
| Treatment | 77.752 | 569.520 | -109.063 | -0.181 | -0.598 ∗∗ | -0.033 |
| Treatment (SE) | (306.019) | (814.539) | (294.239) | (0.163) | (0.274) | (0.198) |
| Observations | 515 | 140 | 375 | 503 | 137 | 366 |
| R2 | 0.014 | 0.024 | 0.007 | 0.164 | 0.239 | 0.171 |
| Post Control Mean | 1057.59 | 1457.729 | 912.085 | 2.658 | 2.99 | 2.539 |

*Notes:* Notes: Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Table 3 (p. 15) — Table 3 Effects on Hourly-Job Applications

Cells found on the page: 46/46 (table_cells).

| Dependent Variable: | Median Bid All (1) | Median Bid Top 25% (2) | Median Bid Bottom 75% (3) | Relative Bid All (4) | Relative Bid Top 25% (5) | Relative Bid Bottom 75% (6) | Hourly Rate All (7) | Hourly Rate Top 25% (8) | Hourly Rate Bottom 75% (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treatment | -0.168 | -3.494 ∗ | 1.127 | -1.170 | 4.108 ∗∗ | -3.545∗∗ | -1.557 | 0.734 | -2.480 ∗ |
| Treatment (SE) | (0.956) | (1.785) | (1.131) | (1.281) | (2.025) | (1.567) | (1.189) | (2.037) | (1.444) |
| Observations | 482 | 148 | 334 | 482 | 148 | 334 | 541 | 151 | 390 |
| R2 | 0.659 | 0.717 | 0.565 | 0.417 | 0.682 | 0.211 | 0.784 | 0.889 | 0.624 |
| Post Control Mean | 31.31 | 46.861 | 25.479 | 26.996 | 35.348 | 23.39 | 4.553 | 8.847 | 2.698 |

*Notes:* Notes: Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Table 4 (p. 18) — Table 4 Effects on Earnings and Ratings

Cells found on the page: 46/46 (table_cells).

| Dependent Variable: | Norm Monthly Earnings All (1) | Norm Monthly Earnings Top 25% (2) | Norm Monthly Earnings Bottom 75% (3) | Overall Rating Share All (4) | Overall Rating Share Top 25% (5) | Overall Rating Share Bottom 75% (6) | Hourly Rating Share All (7) | Hourly Rating Share Top 25% (8) | Hourly Rating Share Bottom 75% (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treatment | 0.066 | 0.163 | 0.056 | 0.056 ∗ | 0.068 | 0.058 | 0.095 ∗∗ | 0.148∗∗ | 0.064 |
| Treatment (SE) | (0.141) | (0.288) | (0.162) | (0.031) | (0.045) | (0.042) | (0.041) | (0.058) | (0.057) |
| Observations | 647 | 162 | 485 | 424 | 141 | 283 | 313 | 127 | 186 |
| R2 | 0.550 | 0.149 | 0.395 | 0.059 | 0.156 | 0.045 | 0.081 | 0.116 | 0.074 |
| Post Control Mean | 2.292 | 4.995 | 1.425 | 0.338 | 0.290 | 0.368 | 0.338 | 0.290 | 0.368 |

*Notes:* Notes: Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Table A1 (p. 26) — Table A1 Variable Description

Cells found on the page: 1/1 (table_cells).

| Variable | Description |
|---|---|
| Earnings | Average monthly earnings from all jobs by freelancer. |
| Fixed Job Earnings | Average monthly earnings from fixed-price jobs. |
| Hourly Job Earnings | Average monthly earnings from hourly jobs. |
| Nbr Jobs | Average number of new contracts per month. |
| Nbr Fixed Jobs | Average number of fixed-price jobs per month. |
| Nbr Hourly Jobs | Average number of hourly jobs per month. |
| Fixed Job Percent | Share of fixed-price jobs among new contracts. |
| Fixed-job Average Duration | Average duration of fixed-price jobs of a freelancer. |
| Hourly-job Average Duration | Average duration of hourly jobs . |
| Rating Score | Average public rating score received by freelancer from clients. |
| Rating Share | Share of contracts that received a rating. |
| Applications |  |
| Nbr Bids | Average number of applications per month. |
| Nbr Fixed Bids | Average number of fixed-price applications per month. |
| Nbr Hourly Bids | Average number of hourly job bids per month. |
| Nbr Bids per Category | Number of different job categories a freelancer bids for. |
| Fixed Bids Percent | Share of fixed-price application among all applications. |
| Hourly Average Duration Bid | Project length bid by freelancer for an hourly job. |
| Fixed Completion Time Bid | Project length bid by freelancer for a fixed-price job. |
| Hourly Rate Bid | Average proposed hourly rate. |
| Bid Amount Fixed | Freelancer bidding price for a fixed-price job. |
| Expertise Level | Average level of expertise requested by clients. |
| Win Prob | Probability of winning a contract from an application. |
| Other |  |
| Word Frequency | Number of times freelancer uses M365 Word in their work per week. |
| AI Proficiency | Proficiency level of using generative AI tools for a freelancer. |
| AI Frequency | Frequency level of using generative AI tools in their work. |
| I(Upwork Membership) | Freelancer’s Upwork job search product membership. |
| Profile Hourly Rate | Hourly rate a freelancer set on their profile. |
| Tenure | Length of time a freelancer has worked on Upwork. |

### Table A2 (p. 27) — Table A2 Balance Table

Cells found on the page: 60/60 (table_cells).

| Variable | Treatment Mean | Control Mean | P-Value |
|---|---|---|---|
| Signed Contracts |  |  |  |
| Earnings | 111.252 | 110.074 | 0.961 |
| Fixed Job Earnings | 29.083 | 34.121 | 0.638 |
| Hourly Job Earnings | 77.924 | 72.831 | 0.771 |
| Nbr Jobs | 1.163 | 1.166 | 0.983 |
| Nbr Fixed Jobs | 0.654 | 0.689 | 0.780 |
| Nbr Hourly Jobs | 0.508 | 0.478 | 0.671 |
| Fixed Job Percent | 0.515 | 0.517 | 0.957 |
| Rating Score | 4.837 | 4.847 | 0.736 |
| Rating | 81.705 | 79.563 | 0.519 |
| Applications |  |  |  |
| Nbr Bids | 13.985 | 11.473 | 0.476 |
| Nbr Fixed Bids | 4.476 | 4.020 | 0.636 |
| Nbr Hourly Bids | 9.509 | 7.453 | 0.435 |
| Nbr Bids per Category | 2.512 | 2.574 | 0.511 |
| Fixed Bids Percent | 0.412 | 0.412 | 0.969 |
| Hourly Average Duration Bid | 2.076 | 2.096 | 0.657 |
| Fixed Completion Time Bid | 1.795 | 1.756 | 0.350 |
| Hourly Rate Bid | 29.900 | 28.725 | 0.585 |
| Bid Amount Fixed | 1132.376 | 1229.690 | 0.798 |
| Expertise Level | 2.052 | 2.049 | 0.933 |
| Win Prob | 0.083 | 0.085 | 0.789 |
| Other |  |  |  |
| Word Frequency | 4.518 | 4.509 | 0.864 |
| AI Proficiency | 3.953 | 3.939 | 0.876 |
| AI Frequency | 3.478 | 3.486 | 0.942 |
| I(Upwork Membership) | 0.332 | 0.289 | 0.237 |
| Profile Hourly Rate | 39.996 | 46.134 | 0.196 |
| Tenure | 32.030 | 28.780 | 0.215 |

### Table A3 (p. 28) — Table A3 Linear Projection of Causal Forest Estimates

Cells found on the page: 60/60 (table_cells).

| Variable | Hourly bid | Relative bid | Rating Share |
|---|---|---|---|
| Pre Earnings | -0.010∗∗∗ | 0.026∗ | 0.001∗∗ |
| Pre Earnings (SE) | (0.003) | (0.012) | (0.000) |
| Pre Expertise Level | -2.712 | -9.226 ∗ | -0.324 |
| Pre Expertise Level (SE) | (5.285) | (4.523) | (0.320) |
| Pre Fixed Job Percent | -4.445 | -8.084 | 0.333 |
| Pre Fixed Job Percent (SE) | (5.759) | (7.103) | (0.378) |
| Pre Word Frequency | -0.831 | -1.438 | 0.138 |
| Pre Word Frequency (SE) | (2.081) | (1.850) | (0.106) |
| Pre AI Proficiency | 1.180 | -0.437 | -0.059 |
| Pre AI Proficiency (SE) | (1.425) | (1.274) | (0.073) |
| Pre AI Frequency | 0.409 | -0.627 | 0.085 |
| Pre AI Frequency (SE) | (1.118) | (1.329) | (0.076) |
| Pre Upwork Membership | -5.142 | -2.232 | 0.113 |
| Pre Upwork Membership (SE) | (3.012) | (2.763) | (0.157) |
| Pre Profile Hourly Rate | 0.012 | -0.011 | -0.001 |
| Pre Profile Hourly Rate (SE) | (0.013) | (0.050) | (0.002) |
| Pre Tenure | 0.036 | 0.007 | 0.000 |
| Pre Tenure (SE) | (0.054) | (0.050) | (0.003) |
| Pre Nbr Jobs | 0.750∗ | -0.677 | -0.019 |
| Pre Nbr Jobs (SE) | (0.342) | (0.583) | (0.027) |
| Pre Hourly Average Duration | 1.039 | -2.238 | -0.129 |
| Pre Hourly Average Duration (SE) | (3.416) | (2.985) | (0.189) |
| Pre Win Prob | -9.200 | 24.337 | 1.407 |
| Pre Win Prob (SE) | (14.457) | (15.237) | (1.020) |

*Notes:* *p<0.1; **p<0.05; ***p<0.01

### Table A4 (p. 30) — Table A4 Difference-in-Difference Model on Panel

Cells found on the page: 36/36 (table_cells).

| Dependent Variable | All | Top 25% Earners | Bottom 75% Earners |
|---|---|---|---|
| Rating share | 0.098** | 0.137** | 0.056 |
| Rating share (SE) | (0.044) | (0.054) | (0.069) |
| Fixed Bids Percent | 0.022 | 0.041* | 0.013 |
| Fixed Bids Percent (SE) | (0.017) | (0.022) | (0.022) |
| Proposed completion time | -0.051 | -0.173** | 0.013 |
| Proposed completion time (SE) | (0.049) | (0.074) | (0.063) |
| Hourly rate bid | -1.197 | 1.121 | -2.453* |
| Hourly rate bid (SE) | (1.102) | (1.999) | (1.294) |
| Median hourly rate of applied job post | -0.96 | -2.51* | 0.152 |
| Median hourly rate of applied job post (SE) | (0.797) | (1.334) | (0.973) |
| Relative Hourly Bid | -0.309 | 3.045 | -2.556* |
| Relative Hourly Bid (SE) | (1.212) | (2.073) | (1.413) |

### Table A5 (p. 31) — Table A5 Null results

Cells found on the page: 60/60 (table_cells).

| Dependent Variable | All | Top 25% Earners | Bottom 75% Earners |
|---|---|---|---|
| Number of fixed-price proposals | 0.205 | -0.059 | 0.317 |
| Number of fixed-price proposals (SE) | (0.296) | (0.829) | (0.278) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.819 | 0.897 | 0.305 |
| Fixed-price-job hiring success rate | -0.003 | -0.005 | -0.001 |
| Fixed-price-job hiring success rate (SE) | (0.014) | (0.025) | (0.017) |
| Observations | 515 | 140 | 375 |
| R-squared | 0.095 | 0.091 | 0.103 |
| Hourly-job hiring success rate | 0.007 | -0.008 | 0.013 |
| Hourly-job hiring success rate (SE) | (0.011) | (0.015) | (0.014) |
| Observations | 541 | 151 | 390 |
| R-squared | 0.028 | 0.077 | 0.027 |
| Number of new jobs | 0.026 | 0.130 | 0.008 |
| Number of new jobs (SE) | (0.118) | (0.329) | (0.114) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.501 | 0.608 | 0.172 |
| Number of new fixed-price jobs | -0.023 | 0.017 | -0.018 |
| Number of new fixed-price jobs (SE) | (0.074) | (0.206) | (0.071) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.463 | 0.598 | 0.135 |
| Number of new hourly jobs | 0.039 | 0.055 | 0.039 |
| Number of new hourly jobs (SE) | (0.058) | (0.161) | (0.055) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.539 | 0.649 | 0.195 |
| Monthly earnings | -9.625 | -104.430 | 4.870 |
| Monthly earnings (SE) | (33.250) | (117.845) | (9.492) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.670 | 0.682 | 0.904 |
| Fixed-price job earnings | -10.316 | -40.043 | -0.308 |
| Fixed-price job earnings (SE) | (26.703) | (105.854) | (2.272) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.453 | 0.472 | 0.119 |
| Normalized monthly earnings | 0.066 | 0.163 | 0.056 |
| Normalized monthly earnings (SE) | (0.141) | (0.288) | (0.162) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.550 | 0.149 | 0.395 |
| Normalized fixed-price job earnings | 0.087 | -0.071 | 0.134 |
| Normalized fixed-price job earnings (SE) | (0.110) | (0.269) | (0.115) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.505 | 0.544 | 0.345 |
| Normalized hourly-job earnings | -0.009 | -0.008 | 0.007 |
| Normalized hourly-job earnings (SE) | (0.149) | (0.318) | (0.167) |
| Observations | 647 | 162 | 485 |
| R-squared | 0.519 | 0.234 | 0.332 |
| Median completion time for fixed-price jobs | -0.001 | 0.076 | -0.032 |
| Median completion time for fixed-price jobs (SE) | (0.048) | (0.080) | (0.060) |
| Observations | 444 | 132 | 312 |
| R-squared | 0.087 | 0.102 | 0.095 |
| Relative fixed-price job completion time bid | -0.021 | -0.163 | 0.040 |
| Relative fixed-price job completion time bid (SE) | (0.063) | (0.107) | (0.079) |
| Observations | 434 | 129 | 305 |
| R-squared | 0.074 | 0.092 | 0.071 |

### Table A6 (p. 32) — Table A6 Null Results on Ratings

Cells found on the page: 48/48 (table_cells).

| Dependent Variable | All | Top 25% Earners | Bottom 75% Earners |
|---|---|---|---|
| Overall ratings | -0.003 | -0.115 | 0.058 |
| Overall ratings (SE) | (0.062) | (0.110) | (0.075) |
| Observations | 287 | 107 | 180 |
| R-squared | 0.092 | 0.054 | 0.164 |
| Fixed-price job ratings | 0.052 | 0.033 | -0.063 |
| Fixed-price job ratings (SE) | (0.366) | (0.483) | (0.517) |
| Observations | 199 | 72 | 127 |
| R-squared | 0.102 | 0.098 | 0.128 |
| Share of fixed-price ratings | 0.037 | -0.013 | 0.061 |
| Share of fixed-price ratings (SE) | (0.040) | (0.059) | (0.053) |
| Observations | 324 | 110 | 214 |
| R-squared | 0.078 | 0.099 | 0.077 |
| Hourly-job rating | 0.213 | -0.377 | 0.760 |
| Hourly-job rating (SE) | (0.369) | (0.417) | (0.654) |
| Observations | 158 | 80 | 78 |
| R-squared | 0.169 | 0.193 | 0.181 |

### Table A7 (p. 32) — Table A7 Effects on Logged Measures

Cells found on the page: 46/46 (table_cells).

| Dependent Variable: | log Nbr Bids All (1) | log Nbr Bids Top 25% (2) | log Nbr Bids Bottom 75% (3) | log Fixed Bid Price All (4) | log Fixed Bid Price Top 25% (5) | log Fixed Bid Price Bottom 75% (6) | log Hourly Bid Price All (7) | log Hourly Bid Price Top 25% (8) | log Hourly Bid Price Bottom 75% (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treatment | 0.041 | 0.010 | 0.054 | -0.033 | -0.095 | -0.022 | -0.023 | -0.004 | -0.030 |
| Treatment (SE) | (0.058) | (0.103) | (0.068) | (0.124) | (0.215) | (0.148) | (0.027) | (0.032) | (0.035) |
| Observations | 647 | 162 | 485 | 515 | 140 | 375 | 541 | 151 | 390 |
| R2 | 0.598 | 0.749 | 0.451 | 0.226 | 0.258 | 0.163 | 0.856 | 0.938 | 0.793 |
| Post Control Mean | 1.419 | 2.137 | 1.189 | 5.603 | 6.357 | 5.329 | 3.118 | 3.595 | 2.939 |

*Notes:* Notes: Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Table A8 (p. 32) — Table A8 Effects on Earnings and Ratings

Cells found on the page: 46/46 (table_cells).

| Dependent Variable: | If Rating All (1) | If Rating Top 25% (2) | If Rating Bottom 75% (3) | If Hourly Rating All (4) | If Hourly Rating Top 25% (5) | If Hourly Rating Bottom 75% (6) | If Fixed Rating All (7) | If Fixed Rating Top 25% (8) | If Fixed Rating Bottom 75% (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treatment | 0.019 | 0.062 | 0.008 | 0.020 | 0.069 ∗∗ | 0.007 | 0.013 | 0.022 | 0.012 |
| Treatment (SE) | (0.019) | (0.043) | (0.020) | (0.014) | (0.034) | (0.015) | (0.015) | (0.037) | (0.016) |
| Observations | 647 | 162 | 485 | 647 | 162 | 485 | 647 | 162 | 485 |
| R2 | 0.350 | 0.421 | 0.198 | 0.332 | 0.459 | 0.125 | 0.348 | 0.470 | 0.188 |
| Post Control Mean | 0.197 | 0.35 | 0.148 | 0.105 | 0.198 | 0.075 | 0.134 | 0.245 | 0.098 |

*Notes:* Notes: The dependent variable measure the average likelihood of having a feedback in a month. Estimates for controls including pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency are not shown. Robust standard errors in parentheses. *p<0.1; **p<0.05; ***p<0.01.

### Figure 1 (p. 9) — Figure 1 Generative AI Tool Interface

The figure illustrates the Copilot interface.

### Figure 2 (p. 19) — Figure 2 Productivity Measures

Figure (a) shows responses to time saved, Figure (b) shows responses to project capacity.

### Figure A1 (p. 25) — Figure A1 Upwork Job Bidding

Illustrates the interfaces used for submitting bids.

### Figure A2 (p. 28) — Figure A2 MS365 Copilot Usage

Describes the usage frequency of the generative AI tool and Copilot usage.

### Figure A3 (p. 29) — Figure A3 Usage Frequency of Other generative AI Tools after the Experiment

Usage frequency of other generative AI tools.

### Figure A4 (p. 29) — Figure A4 Post-experiment Comparisons on Main Metrics

Summary distributions of key post-treatment metrics.

### Numbers stated in the text

- p. 8 ✓ “Following sample selection, we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” — Sample sizes for treatment and control.
- p. 8 ✓ “The treatment group received access to Microsoft 365 Copilot in October 2023, which they were told would remain active for at least 6 months.” — Duration of Copilot access for treatment group.
- p. 10 ✓ “In this study, freelancer behavior metrics were obtained from Upwork’s database from October 2022 to March 2024, spanning one year before and six months after the treatment date.” — Data span relative to treatment date.
- p. 11 ✓ “The completion rate for the post experiment survey was 43.52% in the treatment group and 45.95% in the control group, reducing concerns about differential non-response bias.” — Survey completion rates.
- p. 11 ✓ “For the treated users who completed our post-experiment survey, 78.7% opted to use Copilot at least once after the treatment date.” — Share of treated respondents who used Copilot.
- p. 11 ✓ “Assuming those who used Copilot were weakly more likely to respond to the survey, overall take-up rate is between 43.52% · 78.7% = 34.25% in the treated group 10 and 78.7%.” — Bounding of the overall take-up rate in the treated group.
- p. 12 ✓ “In the control group, 20% of users said they had used Microsoft Copilot.” — Self-reported use of Copilot in the control group.
- p. 14 ✓ “Turning to completion time, we find that top-earning freelancers (Column 5) with Copilot access submitted bids with expected durations that are 0.598 months shorter on average ( p < 0.05).” — Effect of treatment on proposed completion time for fixed-price jobs among top earners.
- p. 16 ✓ “For lower earners, we see suggestive evidence of a decrease in the hourly rate (β = -2.48, p < 0.1), though the effect on the log-transformed rate is not statistically significant.” — Effect on hourly rate for lower earners.
- p. 18 ✓ “In the post-experiment survey, 16% of treated freelancers reported an improvement in their self-rated work quality (0% reported a decrease in quality), and 7.6% observed an enhancement in client ratings (0.8% reported a decrease).” — Self-reported improvements in work quality and client ratings by treated freelancers.
- p. 18 ✓ “In the post-experiment survey, 91% of treated respondents reported time savings due to the use of Copilot as shown in Figure 2a.” — Self-reported time savings due to Copilot among treated freelancers.
- p. 18 ✓ “Furthermore, over 30% of freelancers indicated that they were able to complete more projects after using Copilot as illustrated in 2b.” — Self-reported increase in project capacity among treated freelancers.

## c. The estimates mapped to the estimands

### E_Nbr_Bids_All — In T1, T1 versus C on O_Nbr_Bids, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Nbr_Bids_All | main | Table 1, col Nbr Bids All (1), row Treatment | Linear regression with pre-treatment controls |  | 8.822 |  |  |  |  | 647 | 0.229 | 0.229 | regression_coefficient |  | 0.955 |  |  |  |  |  | p. 14 ✗ “0.229” |  |

*Why est_E_Nbr_Bids_All is the main estimate:* Main text table reporting preferred specification.

### E_Nbr_Bids_Top25 — In T1, T1 versus C on O_Nbr_Bids, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Nbr_Bids_Top25 | main | Table 1, col Nbr Bids Top 25% (2), row Treatment | Linear regression with pre-treatment controls |  | 19.179 |  |  |  |  | 162 | -0.041 | -0.041 | regression_coefficient |  | 2.902 |  |  |  |  |  | p. 14 ✗ “-0.041” |  |

*Why est_E_Nbr_Bids_Top25 is the main estimate:* Main text table reporting preferred specification.

### E_Nbr_Bids_Bot75 — In T1, T1 versus C on O_Nbr_Bids, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Nbr_Bids_Bot75 | main | Table 1, col Nbr Bids Bottom 75% (3), row Treatment | Linear regression with pre-treatment controls |  | 5.501 |  |  |  |  | 485 | 0.496 | 0.496 | regression_coefficient |  | 0.825 |  |  |  |  |  | p. 14 ✗ “0.496” |  |

*Why est_E_Nbr_Bids_Bot75 is the main estimate:* Main text table reporting preferred specification.

### E_Win_Prob_All — In T1, T1 versus C on O_Win_Prob, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Win_Prob_All | main | Table 1, col Win Prob All (4), row Treatment | Linear regression with pre-treatment controls |  | 0.062 |  |  |  |  | 570 | 0.009 | 0.009 | regression_coefficient |  | 0.01 |  |  |  |  |  | p. 14 ✗ “0.009” |  |

*Why est_E_Win_Prob_All is the main estimate:* Main text table reporting preferred specification.

### E_Win_Prob_Top25 — In T1, T1 versus C on O_Win_Prob, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Win_Prob_Top25 | main | Table 1, col Win Prob Top 25% (5), row Treatment | Linear regression with pre-treatment controls |  | 0.078 |  |  |  |  | 154 | -0.012 | -0.012 | regression_coefficient |  | 0.016 |  |  |  |  |  | p. 14 ✗ “-0.012” |  |

*Why est_E_Win_Prob_Top25 is the main estimate:* Main text table reporting preferred specification.

### E_Win_Prob_Bot75 — In T1, T1 versus C on O_Win_Prob, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Win_Prob_Bot75 | main | Table 1, col Win Prob Bottom 75% (6), row Treatment | Linear regression with pre-treatment controls |  | 0.056 |  |  |  |  | 416 | 0.017 | 0.017 | regression_coefficient |  | 0.012 |  |  |  |  |  | p. 14 ✗ “0.017” |  |

*Why est_E_Win_Prob_Bot75 is the main estimate:* Main text table reporting preferred specification.

### E_Fixed_Percent_All — In T1, T1 versus C on O_Fixed_Percent, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Percent_All_main | main | Table 1, col Fixed Percent All (7), row Treatment | Linear regression with pre-treatment controls |  | 0.381 |  |  |  |  | 570 | 0.009 | 0.009 | regression_coefficient |  | 0.019 |  |  |  |  |  | p. 14 ✗ “0.009” |  |
| est_E_Fixed_Percent_All_rob | robustness | Table A4, col All, row Fixed Bids Percent | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.022 | 0.022 | difference_in_differences |  | 0.017 |  |  |  |  | freelancer | p. 30 ✗ “0.022” |  |

*Why est_E_Fixed_Percent_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Fixed_Percent_Top25 — In T1, T1 versus C on O_Fixed_Percent, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Percent_Top25_main | main | Table 1, col Fixed Percent Top 25% (8), row Treatment | Linear regression with pre-treatment controls |  | 0.282 |  |  |  |  | 154 | 0.047 * | 0.047 | regression_coefficient |  | 0.027 |  |  | * |  |  | p. 14 ✗ “0.047 ∗” | p. 18 ✓ “increased the share of their bids on fixed-price contracts by 4.7 percentage points (p < 0.1)” |
| est_E_Fixed_Percent_Top25_rob | robustness | Table A4, col Top 25% Earners, row Fixed Bids Percent | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.041* | 0.041 | difference_in_differences |  | 0.022 |  |  | * |  | freelancer | p. 30 ✗ “0.041*” |  |

*Why est_E_Fixed_Percent_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Fixed_Percent_Bot75 — In T1, T1 versus C on O_Fixed_Percent, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Percent_Bot75_main | main | Table 1, col Fixed Percent Bottom 75% (9), row Treatment | Linear regression with pre-treatment controls |  | 0.417 |  |  |  |  | 416 | -0.005 | -0.005 | regression_coefficient |  | 0.024 |  |  |  |  |  | p. 14 ✗ “-0.005” |  |
| est_E_Fixed_Percent_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Fixed Bids Percent | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.013 | 0.013 | difference_in_differences |  | 0.022 |  |  |  |  | freelancer | p. 30 ✗ “0.013” |  |

*Why est_E_Fixed_Percent_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Bid_Price_All — In T1, T1 versus C on O_Bid_Price, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Bid_Price_All | main | Table 2, col Bid Price All (1), row Treatment | Linear regression with pre-treatment controls |  | 1057.59 |  |  |  |  | 515 | 77.752 | 77.752 | regression_coefficient |  | 306.019 |  |  |  |  |  | p. 15 ✗ “77.752” |  |

*Why est_E_Bid_Price_All is the main estimate:* Main text table reporting preferred specification.

### E_Bid_Price_Top25 — In T1, T1 versus C on O_Bid_Price, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Bid_Price_Top25 | main | Table 2, col Bid Price Top 25% (2), row Treatment | Linear regression with pre-treatment controls |  | 1457.729 |  |  |  |  | 140 | 569.520 | 569.52 | regression_coefficient |  | 814.539 |  |  |  |  |  | p. 15 ✗ “569.520” |  |

*Why est_E_Bid_Price_Top25 is the main estimate:* Main text table reporting preferred specification.

### E_Bid_Price_Bot75 — In T1, T1 versus C on O_Bid_Price, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Bid_Price_Bot75 | main | Table 2, col Bid Price Bottom 75% (3), row Treatment | Linear regression with pre-treatment controls |  | 912.085 |  |  |  |  | 375 | -109.063 | -109.063 | regression_coefficient |  | 294.239 |  |  |  |  |  | p. 15 ✗ “-109.063” |  |

*Why est_E_Bid_Price_Bot75 is the main estimate:* Main text table reporting preferred specification.

### E_Completion_Time_All — In T1, T1 versus C on O_Completion_Time, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Completion_Time_All_main | main | Table 2, col Completion Time All (4), row Treatment | Linear regression with pre-treatment controls |  | 2.658 |  |  |  |  | 503 | -0.181 | -0.181 | regression_coefficient |  | 0.163 |  |  |  |  |  | p. 15 ✗ “-0.181” |  |
| est_E_Completion_Time_All_rob | robustness | Table A4, col All, row Proposed completion time | Difference-in-differences on panel |  |  |  |  |  |  |  | -0.051 | -0.051 | difference_in_differences |  | 0.049 |  |  |  |  | freelancer | p. 30 ✗ “-0.051” |  |

*Why est_E_Completion_Time_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Completion_Time_Top25 — In T1, T1 versus C on O_Completion_Time, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Completion_Time_Top25_main | main | Table 2, col Completion Time Top 25% (5), row Treatment | Linear regression with pre-treatment controls |  | 2.99 |  |  |  |  | 137 | -0.598 ∗∗ | -0.598 | regression_coefficient |  | 0.274 |  |  | ** |  |  | p. 15 ✗ “-0.598 ∗∗” | p. 14 ✓ “Turning to completion time, we find that top-earning freelancers (Column 5) with Copilot access submitted bids with expected durations that are 0.598 months shorter on average ( p < 0.05).” |
| est_E_Completion_Time_Top25_rob | robustness | Table A4, col Top 25% Earners, row Proposed completion time | Difference-in-differences on panel |  |  |  |  |  |  |  | -0.173** | -0.173 | difference_in_differences |  | 0.074 |  |  | ** |  | freelancer | p. 30 ✗ “-0.173**” |  |

*Why est_E_Completion_Time_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Completion_Time_Bot75 — In T1, T1 versus C on O_Completion_Time, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Completion_Time_Bot75_main | main | Table 2, col Completion Time Bottom 75% (6), row Treatment | Linear regression with pre-treatment controls |  | 2.539 |  |  |  |  | 366 | -0.033 | -0.033 | regression_coefficient |  | 0.198 |  |  |  |  |  | p. 15 ✗ “-0.033” |  |
| est_E_Completion_Time_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Proposed completion time | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.013 | 0.013 | difference_in_differences |  | 0.063 |  |  |  |  | freelancer | p. 30 ✗ “0.013” |  |

*Why est_E_Completion_Time_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Median_Bid_All — In T1, T1 versus C on O_Median_Bid, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Median_Bid_All_main | main | Table 3, col Median Bid All (1), row Treatment | Linear regression with pre-treatment controls |  | 31.31 |  |  |  |  | 482 | -0.168 | -0.168 | regression_coefficient |  | 0.956 |  |  |  |  |  | p. 15 ✗ “-0.168” |  |
| est_E_Median_Bid_All_rob | robustness | Table A4, col All, row Median hourly rate of applied job post | Difference-in-differences on panel |  |  |  |  |  |  |  | -0.96 | -0.96 | difference_in_differences |  | 0.797 |  |  |  |  | freelancer | p. 30 ✗ “-0.96” |  |

*Why est_E_Median_Bid_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Median_Bid_Top25 — In T1, T1 versus C on O_Median_Bid, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Median_Bid_Top25_main | main | Table 3, col Median Bid Top 25% (2), row Treatment | Linear regression with pre-treatment controls |  | 46.861 |  |  |  |  | 148 | -3.494 ∗ | -3.494 | regression_coefficient |  | 1.785 |  |  | * |  |  | p. 15 ✗ “-3.494 ∗” |  |
| est_E_Median_Bid_Top25_rob | robustness | Table A4, col Top 25% Earners, row Median hourly rate of applied job post | Difference-in-differences on panel |  |  |  |  |  |  |  | -2.51* | -2.51 | difference_in_differences |  | 1.334 |  |  | * |  | freelancer | p. 30 ✗ “-2.51*” |  |

*Why est_E_Median_Bid_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Median_Bid_Bot75 — In T1, T1 versus C on O_Median_Bid, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Median_Bid_Bot75_main | main | Table 3, col Median Bid Bottom 75% (3), row Treatment | Linear regression with pre-treatment controls |  | 25.479 |  |  |  |  | 334 | 1.127 | 1.127 | regression_coefficient |  | 1.131 |  |  |  |  |  | p. 15 ✗ “1.127” |  |
| est_E_Median_Bid_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Median hourly rate of applied job post | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.152 | 0.152 | difference_in_differences |  | 0.973 |  |  |  |  | freelancer | p. 30 ✗ “0.152” |  |

*Why est_E_Median_Bid_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Relative_Bid_All — In T1, T1 versus C on O_Relative_Bid, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Relative_Bid_All_main | main | Table 3, col Relative Bid All (4), row Treatment | Linear regression with pre-treatment controls |  | 26.996 |  |  |  |  | 482 | -1.170 | -1.17 | regression_coefficient |  | 1.281 |  |  |  |  |  | p. 15 ✗ “-1.170” |  |
| est_E_Relative_Bid_All_rob | robustness | Table A4, col All, row Relative Hourly Bid | Difference-in-differences on panel |  |  |  |  |  |  |  | -0.309 | -0.309 | difference_in_differences |  | 1.212 |  |  |  |  | freelancer | p. 30 ✗ “-0.309” |  |

*Why est_E_Relative_Bid_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Relative_Bid_Top25 — In T1, T1 versus C on O_Relative_Bid, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Relative_Bid_Top25_main | main | Table 3, col Relative Bid Top 25% (5), row Treatment | Linear regression with pre-treatment controls |  | 35.348 |  |  |  |  | 148 | 4.108 ∗∗ | 4.108 | regression_coefficient |  | 2.025 |  |  | ** |  |  | p. 15 ✗ “4.108 ∗∗” |  |
| est_E_Relative_Bid_Top25_rob | robustness | Table A4, col Top 25% Earners, row Relative Hourly Bid | Difference-in-differences on panel |  |  |  |  |  |  |  | 3.045 | 3.045 | difference_in_differences |  | 2.073 |  |  |  |  | freelancer | p. 30 ✗ “3.045” |  |

*Why est_E_Relative_Bid_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Relative_Bid_Bot75 — In T1, T1 versus C on O_Relative_Bid, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Relative_Bid_Bot75_main | main | Table 3, col Relative Bid Bottom 75% (6), row Treatment | Linear regression with pre-treatment controls |  | 23.39 |  |  |  |  | 334 | -3.545∗∗ | -3.545 | regression_coefficient |  | 1.567 |  |  | ** |  |  | p. 15 ✗ “-3.545∗∗” |  |
| est_E_Relative_Bid_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Relative Hourly Bid | Difference-in-differences on panel |  |  |  |  |  |  |  | -2.556* | -2.556 | difference_in_differences |  | 1.413 |  |  | * |  | freelancer | p. 30 ✗ “-2.556*” |  |

*Why est_E_Relative_Bid_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rate_All — In T1, T1 versus C on O_Hourly_Rate, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rate_All_main | main | Table 3, col Hourly Rate All (7), row Treatment | Linear regression with pre-treatment controls |  | 4.553 |  |  |  |  | 541 | -1.557 | -1.557 | regression_coefficient |  | 1.189 |  |  |  |  |  | p. 15 ✗ “-1.557” |  |
| est_E_Hourly_Rate_All_rob | robustness | Table A4, col All, row Hourly rate bid | Difference-in-differences on panel |  |  |  |  |  |  |  | -1.197 | -1.197 | difference_in_differences |  | 1.102 |  |  |  |  | freelancer | p. 30 ✗ “-1.197” |  |

*Why est_E_Hourly_Rate_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rate_Top25 — In T1, T1 versus C on O_Hourly_Rate, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rate_Top25_main | main | Table 3, col Hourly Rate Top 25% (8), row Treatment | Linear regression with pre-treatment controls |  | 8.847 |  |  |  |  | 151 | 0.734 | 0.734 | regression_coefficient |  | 2.037 |  |  |  |  |  | p. 15 ✗ “0.734” |  |
| est_E_Hourly_Rate_Top25_rob | robustness | Table A4, col Top 25% Earners, row Hourly rate bid | Difference-in-differences on panel |  |  |  |  |  |  |  | 1.121 | 1.121 | difference_in_differences |  | 1.999 |  |  |  |  | freelancer | p. 30 ✗ “1.121” |  |

*Why est_E_Hourly_Rate_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rate_Bot75 — In T1, T1 versus C on O_Hourly_Rate, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rate_Bot75_main | main | Table 3, col Hourly Rate Bottom 75% (9), row Treatment | Linear regression with pre-treatment controls |  | 2.698 |  |  |  |  | 390 | -2.480 ∗ | -2.48 | regression_coefficient |  | 1.444 |  |  | * |  |  | p. 15 ✗ “-2.480 ∗” | p. 16 ✓ “For lower earners, we see suggestive evidence of a decrease in the hourly rate (β = -2.48, p < 0.1), though the effect on the log-transformed rate is not statistically significant.” |
| est_E_Hourly_Rate_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Hourly rate bid | Difference-in-differences on panel |  |  |  |  |  |  |  | -2.453* | -2.453 | difference_in_differences |  | 1.294 |  |  | * |  | freelancer | p. 30 ✗ “-2.453*” |  |

*Why est_E_Hourly_Rate_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Norm_Monthly_Earnings_All — In T1, T1 versus C on O_Norm_Monthly_Earnings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Norm_Monthly_Earnings_All | main | Table 4, col Norm Monthly Earnings All (1), row Treatment | Linear regression with pre-treatment controls |  | 2.292 |  |  |  |  | 647 | 0.066 | 0.066 | regression_coefficient |  | 0.141 |  |  |  |  |  | p. 18 ✗ “0.066” |  |

*Why est_E_Norm_Monthly_Earnings_All is the main estimate:* Main text table reporting preferred specification.

### E_Norm_Monthly_Earnings_Top25 — In T1, T1 versus C on O_Norm_Monthly_Earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Norm_Monthly_Earnings_Top25 | main | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment | Linear regression with pre-treatment controls |  | 4.995 |  |  |  |  | 162 | 0.163 | 0.163 | regression_coefficient |  | 0.288 |  |  |  |  |  | p. 18 ✗ “0.163” |  |

*Why est_E_Norm_Monthly_Earnings_Top25 is the main estimate:* Main text table reporting preferred specification.

### E_Norm_Monthly_Earnings_Bot75 — In T1, T1 versus C on O_Norm_Monthly_Earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Norm_Monthly_Earnings_Bot75 | main | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment | Linear regression with pre-treatment controls |  | 1.425 |  |  |  |  | 485 | 0.056 | 0.056 | regression_coefficient |  | 0.162 |  |  |  |  |  | p. 18 ✗ “0.056” |  |

*Why est_E_Norm_Monthly_Earnings_Bot75 is the main estimate:* Main text table reporting preferred specification.

### E_Overall_Rating_Share_All — In T1, T1 versus C on O_Overall_Rating_Share, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Overall_Rating_Share_All_main | main | Table 4, col Overall Rating Share All (4), row Treatment | Linear regression with pre-treatment controls |  | 0.338 |  |  |  |  | 424 | 0.056 ∗ | 0.056 | regression_coefficient |  | 0.031 |  |  | * |  |  | p. 18 ✗ “0.056 ∗” |  |
| est_E_Overall_Rating_Share_All_rob | robustness | Table A4, col All, row Rating share | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.098** | 0.098 | difference_in_differences |  | 0.044 |  |  | ** |  | freelancer | p. 30 ✗ “0.098**” |  |

*Why est_E_Overall_Rating_Share_All_main is the main estimate:* Main text table reporting preferred specification.

### E_Overall_Rating_Share_Top25 — In T1, T1 versus C on O_Overall_Rating_Share, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Overall_Rating_Share_Top25_main | main | Table 4, col Overall Rating Share Top 25% (5), row Treatment | Linear regression with pre-treatment controls |  | 0.29 |  |  |  |  | 141 | 0.068 | 0.068 | regression_coefficient |  | 0.045 |  |  |  |  |  | p. 18 ✗ “0.068” |  |
| est_E_Overall_Rating_Share_Top25_rob | robustness | Table A4, col Top 25% Earners, row Rating share | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.137** | 0.137 | difference_in_differences |  | 0.054 |  |  | ** |  | freelancer | p. 30 ✗ “0.137**” |  |

*Why est_E_Overall_Rating_Share_Top25_main is the main estimate:* Main text table reporting preferred specification.

### E_Overall_Rating_Share_Bot75 — In T1, T1 versus C on O_Overall_Rating_Share, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Overall_Rating_Share_Bot75_main | main | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment | Linear regression with pre-treatment controls |  | 0.368 |  |  |  |  | 283 | 0.058 | 0.058 | regression_coefficient |  | 0.042 |  |  |  |  |  | p. 18 ✗ “0.058” |  |
| est_E_Overall_Rating_Share_Bot75_rob | robustness | Table A4, col Bottom 75% Earners, row Rating share | Difference-in-differences on panel |  |  |  |  |  |  |  | 0.056 | 0.056 | difference_in_differences |  | 0.069 |  |  |  |  | freelancer | p. 30 ✗ “0.056” |  |

*Why est_E_Overall_Rating_Share_Bot75_main is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rating_Share_All — In T1, T1 versus C on O_Hourly_Rating_Share, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rating_Share_All | main | Table 4, col Hourly Rating Share All (7), row Treatment | Linear regression with pre-treatment controls |  | 0.338 |  |  |  |  | 313 | 0.095 ∗∗ | 0.095 | regression_coefficient |  | 0.041 |  |  | ** |  |  | p. 18 ✗ “0.095 ∗∗” |  |

*Why est_E_Hourly_Rating_Share_All is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rating_Share_Top25 — In T1, T1 versus C on O_Hourly_Rating_Share, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rating_Share_Top25 | main | Table 4, col Hourly Rating Share Top 25% (8), row Treatment | Linear regression with pre-treatment controls |  | 0.29 |  |  |  |  | 127 | 0.148∗∗ | 0.148 | regression_coefficient |  | 0.058 |  |  | ** |  |  | p. 18 ✗ “0.148∗∗” |  |

*Why est_E_Hourly_Rating_Share_Top25 is the main estimate:* Main text table reporting preferred specification.

### E_Hourly_Rating_Share_Bot75 — In T1, T1 versus C on O_Hourly_Rating_Share, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Rating_Share_Bot75 | main | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment | Linear regression with pre-treatment controls |  | 0.368 |  |  |  |  | 186 | 0.064 | 0.064 | regression_coefficient |  | 0.057 |  |  |  |  |  | p. 18 ✗ “0.064” |  |

*Why est_E_Hourly_Rating_Share_Bot75 is the main estimate:* Main text table reporting preferred specification.

### E_Num_Fixed_Proposals_All — In T1, T1 versus C on O_Num_Fixed_Proposals, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Num_Fixed_Proposals_All | main | Table A5, col All, row Number of fixed-price proposals | Linear regression with pre-treatment controls |  |  |  |  |  |  | 647 | 0.205 | 0.205 | regression_coefficient |  | 0.296 |  |  |  |  |  | p. 31 ✗ “0.205” |  |

*Why est_E_Num_Fixed_Proposals_All is the main estimate:* Only estimate of this estimand provided.

### E_Num_Fixed_Proposals_Top25 — In T1, T1 versus C on O_Num_Fixed_Proposals, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Num_Fixed_Proposals_Top25 | main | Table A5, col Top 25% Earners, row Number of fixed-price proposals | Linear regression with pre-treatment controls |  |  |  |  |  |  | 162 | -0.059 | -0.059 | regression_coefficient |  | 0.829 |  |  |  |  |  | p. 31 ✗ “-0.059” |  |

*Why est_E_Num_Fixed_Proposals_Top25 is the main estimate:* Only estimate of this estimand provided.

### E_Num_Fixed_Proposals_Bot75 — In T1, T1 versus C on O_Num_Fixed_Proposals, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Num_Fixed_Proposals_Bot75 | main | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals | Linear regression with pre-treatment controls |  |  |  |  |  |  | 485 | 0.317 | 0.317 | regression_coefficient |  | 0.278 |  |  |  |  |  | p. 31 ✗ “0.317” |  |

*Why est_E_Num_Fixed_Proposals_Bot75 is the main estimate:* Only estimate of this estimand provided.

### E_Fixed_Hiring_Success_All — In T1, T1 versus C on O_Fixed_Hiring_Success, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Hiring_Success_All | main | Table A5, col All, row Fixed-price-job hiring success rate | Linear regression with pre-treatment controls |  |  |  |  |  |  | 515 | -0.003 | -0.003 | regression_coefficient |  | 0.014 |  |  |  |  |  | p. 31 ✗ “-0.003” |  |

*Why est_E_Fixed_Hiring_Success_All is the main estimate:* Only estimate of this estimand provided.

### E_Fixed_Hiring_Success_Top25 — In T1, T1 versus C on O_Fixed_Hiring_Success, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Hiring_Success_Top25 | main | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate | Linear regression with pre-treatment controls |  |  |  |  |  |  | 140 | -0.005 | -0.005 | regression_coefficient |  | 0.025 |  |  |  |  |  | p. 31 ✗ “-0.005” |  |

*Why est_E_Fixed_Hiring_Success_Top25 is the main estimate:* Only estimate of this estimand provided.

### E_Fixed_Hiring_Success_Bot75 — In T1, T1 versus C on O_Fixed_Hiring_Success, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Fixed_Hiring_Success_Bot75 | main | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate | Linear regression with pre-treatment controls |  |  |  |  |  |  | 375 | -0.001 | -0.001 | regression_coefficient |  | 0.017 |  |  |  |  |  | p. 31 ✗ “-0.001” |  |

*Why est_E_Fixed_Hiring_Success_Bot75 is the main estimate:* Only estimate of this estimand provided.

### E_Hourly_Hiring_Success_All — In T1, T1 versus C on O_Hourly_Hiring_Success, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_Hourly_Hiring_Success_All | main | Table A5, col All, row Hourly-job hiring success rate | Linear regression with pre-treatment controls |  |  |  |  |  |  | 541 | 0.007 | 0.007 | regression_coefficient |  | 0.011 |  |  |  |  |  | p. 31 ✗ “0.007” |  |

*Why est_E_Hourly_Hiring_Success_All is the main estimate:* Only estimate of this estimand provided.

### E_Hourly_Hiring_Success_Top25 — In T1, T1 versus C on O_Hourly_Hiring_Success, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_hourly_hiring_success_top25 | main | Table A5, col Top 25% Earners, row Hourly-job hiring success rate | Main ITT specification with controls |  |  |  |  |  |  | 151 | -0.008 | -0.008 | regression_coefficient | share | 0.015 |  |  |  |  |  | p. 31 ✓ “\| Hourly-job hiring success rate \| 0.007 \| -0.008 \| 0.013 \|” |  |

*Why est_hourly_hiring_success_top25 is the main estimate:* Reported in appendix Table A5.

### E_Hourly_Hiring_Success_Bot75 — In T1, T1 versus C on O_Hourly_Hiring_Success, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_hourly_hiring_success_bot75 | main | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate | Main ITT specification with controls |  |  |  |  |  |  | 390 | 0.013 | 0.013 | regression_coefficient | share | 0.014 |  |  |  |  |  | p. 31 ✓ “\| Hourly-job hiring success rate \| 0.007 \| -0.008 \| 0.013 \|” |  |

*Why est_hourly_hiring_success_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Jobs_All — In T1, T1 versus C on O_Num_New_Jobs, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_jobs_all | main | Table A5, col All, row Number of new jobs | Main ITT specification with controls |  |  |  |  |  |  | 647 | 0.026 | 0.026 | regression_coefficient | count | 0.118 |  |  |  |  |  | p. 31 ✓ “\| Number of new jobs \| 0.026 \| 0.130 \| 0.008 \|” |  |

*Why est_num_new_jobs_all is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Jobs_Top25 — In T1, T1 versus C on O_Num_New_Jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_jobs_top25 | main | Table A5, col Top 25% Earners, row Number of new jobs | Main ITT specification with controls |  |  |  |  |  |  | 162 | 0.130 | 0.13 | regression_coefficient | count | 0.329 |  |  |  |  |  | p. 31 ✓ “\| Number of new jobs \| 0.026 \| 0.130 \| 0.008 \|” |  |

*Why est_num_new_jobs_top25 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Jobs_Bot75 — In T1, T1 versus C on O_Num_New_Jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_jobs_bot75 | main | Table A5, col Bottom 75% Earners, row Number of new jobs | Main ITT specification with controls |  |  |  |  |  |  | 485 | 0.008 | 0.008 | regression_coefficient | count | 0.114 |  |  |  |  |  | p. 31 ✓ “\| Number of new jobs \| 0.026 \| 0.130 \| 0.008 \|” |  |

*Why est_num_new_jobs_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Fixed_Jobs_All — In T1, T1 versus C on O_Num_New_Fixed_Jobs, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_fixed_jobs_all | main | Table A5, col All, row Number of new fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 647 | -0.023 | -0.023 | regression_coefficient | count | 0.074 |  |  |  |  |  | p. 31 ✓ “\| Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018 \|” |  |

*Why est_num_new_fixed_jobs_all is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Fixed_Jobs_Top25 — In T1, T1 versus C on O_Num_New_Fixed_Jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_fixed_jobs_top25 | main | Table A5, col Top 25% Earners, row Number of new fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 162 | 0.017 | 0.017 | regression_coefficient | count | 0.206 |  |  |  |  |  | p. 31 ✓ “\| Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018 \|” |  |

*Why est_num_new_fixed_jobs_top25 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Fixed_Jobs_Bot75 — In T1, T1 versus C on O_Num_New_Fixed_Jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_fixed_jobs_bot75 | main | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 485 | -0.018 | -0.018 | regression_coefficient | count | 0.071 |  |  |  |  |  | p. 31 ✓ “\| Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018 \|” |  |

*Why est_num_new_fixed_jobs_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Hourly_Jobs_All — In T1, T1 versus C on O_Num_New_Hourly_Jobs, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_hourly_jobs_all | main | Table A5, col All, row Number of new hourly jobs | Main ITT specification with controls |  |  |  |  |  |  | 647 | 0.039 | 0.039 | regression_coefficient | count | 0.058 |  |  |  |  |  | p. 31 ✓ “\| Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039 \|” |  |

*Why est_num_new_hourly_jobs_all is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Hourly_Jobs_Top25 — In T1, T1 versus C on O_Num_New_Hourly_Jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_hourly_jobs_top25 | main | Table A5, col Top 25% Earners, row Number of new hourly jobs | Main ITT specification with controls |  |  |  |  |  |  | 162 | 0.055 | 0.055 | regression_coefficient | count | 0.161 |  |  |  |  |  | p. 31 ✓ “\| Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039 \|” |  |

*Why est_num_new_hourly_jobs_top25 is the main estimate:* Reported in appendix Table A5.

### E_Num_New_Hourly_Jobs_Bot75 — In T1, T1 versus C on O_Num_New_Hourly_Jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_num_new_hourly_jobs_bot75 | main | Table A5, col Bottom 75% Earners, row Number of new hourly jobs | Main ITT specification with controls |  |  |  |  |  |  | 485 | 0.039 | 0.039 | regression_coefficient | count | 0.055 |  |  |  |  |  | p. 31 ✓ “\| Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039 \|” |  |

*Why est_num_new_hourly_jobs_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Monthly_Earnings_All — In T1, T1 versus C on O_Monthly_Earnings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_monthly_earnings_all | main | Table A5, col All, row Monthly earnings | Main ITT specification with controls |  |  |  |  |  |  | 647 | -9.625 | -9.625 | regression_coefficient | dollars | 33.25 |  |  |  |  |  | p. 31 ✓ “\| Monthly earnings \| -9.625 \| -104.430 \| 4.870 \|” |  |

*Why est_monthly_earnings_all is the main estimate:* Reported in appendix Table A5.

### E_Monthly_Earnings_Top25 — In T1, T1 versus C on O_Monthly_Earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_monthly_earnings_top25 | main | Table A5, col Top 25% Earners, row Monthly earnings | Main ITT specification with controls |  |  |  |  |  |  | 162 | -104.430 | -104.43 | regression_coefficient | dollars | 117.845 |  |  |  |  |  | p. 31 ✓ “\| Monthly earnings \| -9.625 \| -104.430 \| 4.870 \|” |  |

*Why est_monthly_earnings_top25 is the main estimate:* Reported in appendix Table A5.

### E_Monthly_Earnings_Bot75 — In T1, T1 versus C on O_Monthly_Earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_monthly_earnings_bot75 | main | Table A5, col Bottom 75% Earners, row Monthly earnings | Main ITT specification with controls |  |  |  |  |  |  | 485 | 4.870 | 4.87 | regression_coefficient | dollars | 9.492 |  |  |  |  |  | p. 31 ✓ “\| Monthly earnings \| -9.625 \| -104.430 \| 4.870 \|” |  |

*Why est_monthly_earnings_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Fixed_Job_Earnings_All — In T1, T1 versus C on O_Fixed_Job_Earnings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_earnings_all | main | Table A5, col All, row Fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 647 | -10.316 | -10.316 | regression_coefficient | dollars | 26.703 |  |  |  |  |  | p. 31 ✓ “\| Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308 \|” |  |

*Why est_fixed_job_earnings_all is the main estimate:* Reported in appendix Table A5.

### E_Fixed_Job_Earnings_Top25 — In T1, T1 versus C on O_Fixed_Job_Earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_earnings_top25 | main | Table A5, col Top 25% Earners, row Fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 162 | -40.043 | -40.043 | regression_coefficient | dollars | 105.854 |  |  |  |  |  | p. 31 ✓ “\| Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308 \|” |  |

*Why est_fixed_job_earnings_top25 is the main estimate:* Reported in appendix Table A5.

### E_Fixed_Job_Earnings_Bot75 — In T1, T1 versus C on O_Fixed_Job_Earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_earnings_bot75 | main | Table A5, col Bottom 75% Earners, row Fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 485 | -0.308 | -0.308 | regression_coefficient | dollars | 2.272 |  |  |  |  |  | p. 31 ✓ “\| Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308 \|” |  |

*Why est_fixed_job_earnings_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Norm_Fixed_Job_Earnings_All — In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_fixed_job_earnings_all | main | Table A5, col All, row Normalized fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 647 | 0.087 | 0.087 | regression_coefficient | asinh(dollars) | 0.11 |  |  |  |  |  | p. 31 ✓ “\| Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134 \|” |  |

*Why est_norm_fixed_job_earnings_all is the main estimate:* Reported in appendix Table A5.

### E_Norm_Fixed_Job_Earnings_Top25 — In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_fixed_job_earnings_top25 | main | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 162 | -0.071 | -0.071 | regression_coefficient | asinh(dollars) | 0.269 |  |  |  |  |  | p. 31 ✓ “\| Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134 \|” |  |

*Why est_norm_fixed_job_earnings_top25 is the main estimate:* Reported in appendix Table A5.

### E_Norm_Fixed_Job_Earnings_Bot75 — In T1, T1 versus C on O_Norm_Fixed_Job_Earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_fixed_job_earnings_bot75 | main | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings | Main ITT specification with controls |  |  |  |  |  |  | 485 | 0.134 | 0.134 | regression_coefficient | asinh(dollars) | 0.115 |  |  |  |  |  | p. 31 ✓ “\| Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134 \|” |  |

*Why est_norm_fixed_job_earnings_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Norm_Hourly_Job_Earnings_All — In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_hourly_job_earnings_all | main | Table A5, col All, row Normalized hourly-job earnings | Main ITT specification with controls |  |  |  |  |  |  | 647 | -0.009 | -0.009 | regression_coefficient | asinh(dollars) | 0.149 |  |  |  |  |  | p. 31 ✓ “\| Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007 \|” |  |

*Why est_norm_hourly_job_earnings_all is the main estimate:* Reported in appendix Table A5.

### E_Norm_Hourly_Job_Earnings_Top25 — In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_hourly_job_earnings_top25 | main | Table A5, col Top 25% Earners, row Normalized hourly-job earnings | Main ITT specification with controls |  |  |  |  |  |  | 162 | -0.008 | -0.008 | regression_coefficient | asinh(dollars) | 0.318 |  |  |  |  |  | p. 31 ✓ “\| Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007 \|” |  |

*Why est_norm_hourly_job_earnings_top25 is the main estimate:* Reported in appendix Table A5.

### E_Norm_Hourly_Job_Earnings_Bot75 — In T1, T1 versus C on O_Norm_Hourly_Job_Earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_norm_hourly_job_earnings_bot75 | main | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings | Main ITT specification with controls |  |  |  |  |  |  | 485 | 0.007 | 0.007 | regression_coefficient | asinh(dollars) | 0.167 |  |  |  |  |  | p. 31 ✓ “\| Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007 \|” |  |

*Why est_norm_hourly_job_earnings_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Median_Completion_Time_Fixed_All — In T1, T1 versus C on O_Median_Completion_Time_Fixed, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_median_completion_time_fixed_all | main | Table A5, col All, row Median completion time for fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 444 | -0.001 | -0.001 | regression_coefficient | months | 0.048 |  |  |  |  |  | p. 31 ✓ “\| Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032 \|” |  |

*Why est_median_completion_time_fixed_all is the main estimate:* Reported in appendix Table A5.

### E_Median_Completion_Time_Fixed_Top25 — In T1, T1 versus C on O_Median_Completion_Time_Fixed, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_median_completion_time_fixed_top25 | main | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 132 | 0.076 | 0.076 | regression_coefficient | months | 0.08 |  |  |  |  |  | p. 31 ✓ “\| Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032 \|” |  |

*Why est_median_completion_time_fixed_top25 is the main estimate:* Reported in appendix Table A5.

### E_Median_Completion_Time_Fixed_Bot75 — In T1, T1 versus C on O_Median_Completion_Time_Fixed, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_median_completion_time_fixed_bot75 | main | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs | Main ITT specification with controls |  |  |  |  |  |  | 312 | -0.032 | -0.032 | regression_coefficient | months | 0.06 |  |  |  |  |  | p. 31 ✓ “\| Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032 \|” |  |

*Why est_median_completion_time_fixed_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Relative_Fixed_Completion_Time_Bid_All — In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relative_fixed_completion_time_bid_all | main | Table A5, col All, row Relative fixed-price job completion time bid | Main ITT specification with controls |  |  |  |  |  |  | 434 | -0.021 | -0.021 | regression_coefficient | ratio | 0.063 |  |  |  |  |  | p. 31 ✓ “\| Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040 \|” |  |

*Why est_relative_fixed_completion_time_bid_all is the main estimate:* Reported in appendix Table A5.

### E_Relative_Fixed_Completion_Time_Bid_Top25 — In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relative_fixed_completion_time_bid_top25 | main | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid | Main ITT specification with controls |  |  |  |  |  |  | 129 | -0.163 | -0.163 | regression_coefficient | ratio | 0.107 |  |  |  |  |  | p. 31 ✓ “\| Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040 \|” |  |

*Why est_relative_fixed_completion_time_bid_top25 is the main estimate:* Reported in appendix Table A5.

### E_Relative_Fixed_Completion_Time_Bid_Bot75 — In T1, T1 versus C on O_Relative_Fixed_Completion_Time_Bid, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relative_fixed_completion_time_bid_bot75 | main | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid | Main ITT specification with controls |  |  |  |  |  |  | 305 | 0.040 | 0.04 | regression_coefficient | ratio | 0.079 |  |  |  |  |  | p. 31 ✓ “\| Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040 \|” |  |

*Why est_relative_fixed_completion_time_bid_bot75 is the main estimate:* Reported in appendix Table A5.

### E_Overall_Ratings_All — In T1, T1 versus C on O_Overall_Ratings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overall_ratings_all | main | Table A6, col All, row Overall ratings | Main ITT specification with controls |  |  |  |  |  |  | 287 | -0.003 | -0.003 | regression_coefficient | score | 0.062 |  |  |  |  |  | p. 32 ✓ “\| Overall ratings \| -0.003 \| -0.115 \| 0.058 \|” |  |

*Why est_overall_ratings_all is the main estimate:* Reported in appendix Table A6.

### E_Overall_Ratings_Top25 — In T1, T1 versus C on O_Overall_Ratings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overall_ratings_top25 | main | Table A6, col Top 25% Earners, row Overall ratings | Main ITT specification with controls |  |  |  |  |  |  | 107 | -0.115 | -0.115 | regression_coefficient | score | 0.11 |  |  |  |  |  | p. 32 ✓ “\| Overall ratings \| -0.003 \| -0.115 \| 0.058 \|” |  |

*Why est_overall_ratings_top25 is the main estimate:* Reported in appendix Table A6.

### E_Overall_Ratings_Bot75 — In T1, T1 versus C on O_Overall_Ratings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overall_ratings_bot75 | main | Table A6, col Bottom 75% Earners, row Overall ratings | Main ITT specification with controls |  |  |  |  |  |  | 180 | 0.058 | 0.058 | regression_coefficient | score | 0.075 |  |  |  |  |  | p. 32 ✓ “\| Overall ratings \| -0.003 \| -0.115 \| 0.058 \|” |  |

*Why est_overall_ratings_bot75 is the main estimate:* Reported in appendix Table A6.

### E_Fixed_Job_Ratings_All — In T1, T1 versus C on O_Fixed_Job_Ratings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_ratings_all | main | Table A6, col All, row Fixed-price job ratings | Main ITT specification with controls |  |  |  |  |  |  | 199 | 0.052 | 0.052 | regression_coefficient | score | 0.366 |  |  |  |  |  | p. 32 ✓ “\| Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063 \|” |  |

*Why est_fixed_job_ratings_all is the main estimate:* Reported in appendix Table A6.

### E_Fixed_Job_Ratings_Top25 — In T1, T1 versus C on O_Fixed_Job_Ratings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_ratings_top25 | main | Table A6, col Top 25% Earners, row Fixed-price job ratings | Main ITT specification with controls |  |  |  |  |  |  | 72 | 0.033 | 0.033 | regression_coefficient | score | 0.483 |  |  |  |  |  | p. 32 ✓ “\| Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063 \|” |  |

*Why est_fixed_job_ratings_top25 is the main estimate:* Reported in appendix Table A6.

### E_Fixed_Job_Ratings_Bot75 — In T1, T1 versus C on O_Fixed_Job_Ratings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fixed_job_ratings_bot75 | main | Table A6, col Bottom 75% Earners, row Fixed-price job ratings | Main ITT specification with controls |  |  |  |  |  |  | 127 | -0.063 | -0.063 | regression_coefficient | score | 0.517 |  |  |  |  |  | p. 32 ✓ “\| Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063 \|” |  |

*Why est_fixed_job_ratings_bot75 is the main estimate:* Reported in appendix Table A6.

### E_Share_Fixed_Price_Ratings_All — In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_share_fixed_price_ratings_all | main | Table A6, col All, row Share of fixed-price ratings | Main ITT specification with controls |  |  |  |  |  |  | 324 | 0.037 | 0.037 | regression_coefficient | share | 0.04 |  |  |  |  |  | p. 32 ✓ “\| Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061 \|” |  |

*Why est_share_fixed_price_ratings_all is the main estimate:* Reported in appendix Table A6.

### E_Share_Fixed_Price_Ratings_Top25 — In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_share_fixed_price_ratings_top25 | main | Table A6, col Top 25% Earners, row Share of fixed-price ratings | Main ITT specification with controls |  |  |  |  |  |  | 110 | -0.013 | -0.013 | regression_coefficient | share | 0.059 |  |  |  |  |  | p. 32 ✓ “\| Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061 \|” |  |

*Why est_share_fixed_price_ratings_top25 is the main estimate:* Reported in appendix Table A6.

### E_Share_Fixed_Price_Ratings_Bot75 — In T1, T1 versus C on O_Share_Fixed_Price_Ratings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_share_fixed_price_ratings_bot75 | main | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings | Main ITT specification with controls |  |  |  |  |  |  | 214 | 0.061 | 0.061 | regression_coefficient | share | 0.053 |  |  |  |  |  | p. 32 ✓ “\| Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061 \|” |  |

*Why est_share_fixed_price_ratings_bot75 is the main estimate:* Reported in appendix Table A6.

### E_Hourly_Job_Rating_All — In T1, T1 versus C on O_Hourly_Job_Rating, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_hourly_job_rating_all | main | Table A6, col All, row Hourly-job rating | Main ITT specification with controls |  |  |  |  |  |  | 158 | 0.213 | 0.213 | regression_coefficient | score | 0.369 |  |  |  |  |  | p. 32 ✓ “\| Hourly-job rating \| 0.213 \| -0.377 \| 0.760 \|” |  |

*Why est_hourly_job_rating_all is the main estimate:* Reported in appendix Table A6.

### E_Hourly_Job_Rating_Top25 — In T1, T1 versus C on O_Hourly_Job_Rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_hourly_job_rating_top25 | main | Table A6, col Top 25% Earners, row Hourly-job rating | Main ITT specification with controls |  |  |  |  |  |  | 80 | -0.377 | -0.377 | regression_coefficient | score | 0.417 |  |  |  |  |  | p. 32 ✓ “\| Hourly-job rating \| 0.213 \| -0.377 \| 0.760 \|” |  |

*Why est_hourly_job_rating_top25 is the main estimate:* Reported in appendix Table A6.

### E_Hourly_Job_Rating_Bot75 — In T1, T1 versus C on O_Hourly_Job_Rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A6_Hourly_Bot75 | main | Table A6, col Bottom 75% Earners, row Hourly-job rating | OLS with controls |  |  |  |  |  |  | 78 | 0.760 | 0.76 | regression_coefficient |  | 0.654 |  |  |  |  |  | p. 32 ✓ “Hourly-job rating 0.213 -0.377 0.760 (0.369) (0.417) (0.654” |  |

*Why est_A6_Hourly_Bot75 is the main estimate:* Appendix table.

### E_Log_Nbr_Bids_All — In T1, T1 versus C on O_Log_Nbr_Bids, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_NbrBids_All | main | Table A7, col log Nbr Bids All (1), row Treatment | OLS with controls |  | 1.419 |  |  |  |  | 647 | 0.041 | 0.041 | regression_coefficient | log points | 0.058 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.041 \| 0.010 \| 0.054” |  |

*Why est_A7_NbrBids_All is the main estimate:* Appendix table.

### E_Log_Nbr_Bids_Top25 — In T1, T1 versus C on O_Log_Nbr_Bids, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_NbrBids_Top25 | main | Table A7, col log Nbr Bids Top 25% (2), row Treatment | OLS with controls |  | 2.137 |  |  |  |  | 162 | 0.010 | 0.01 | regression_coefficient | log points | 0.103 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.041 \| 0.010 \| 0.054” |  |

*Why est_A7_NbrBids_Top25 is the main estimate:* Appendix table.

### E_Log_Nbr_Bids_Bot75 — In T1, T1 versus C on O_Log_Nbr_Bids, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_NbrBids_Bot75 | main | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment | OLS with controls |  | 1.189 |  |  |  |  | 485 | 0.054 | 0.054 | regression_coefficient | log points | 0.068 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.041 \| 0.010 \| 0.054” |  |

*Why est_A7_NbrBids_Bot75 is the main estimate:* Appendix table.

### E_Log_Fixed_Bid_Price_All — In T1, T1 versus C on O_Log_Fixed_Bid_Price, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_FixedBid_All | main | Table A7, col log Fixed Bid Price All (4), row Treatment | OLS with controls |  | 5.603 |  |  |  |  | 515 | -0.033 | -0.033 | regression_coefficient | log points | 0.124 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.033 \| -0.095 \| -0.022” |  |

*Why est_A7_FixedBid_All is the main estimate:* Appendix table.

### E_Log_Fixed_Bid_Price_Top25 — In T1, T1 versus C on O_Log_Fixed_Bid_Price, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_FixedBid_Top25 | main | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment | OLS with controls |  | 6.357 |  |  |  |  | 140 | -0.095 | -0.095 | regression_coefficient | log points | 0.215 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.033 \| -0.095 \| -0.022” |  |

*Why est_A7_FixedBid_Top25 is the main estimate:* Appendix table.

### E_Log_Fixed_Bid_Price_Bot75 — In T1, T1 versus C on O_Log_Fixed_Bid_Price, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_FixedBid_Bot75 | main | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment | OLS with controls |  | 5.329 |  |  |  |  | 375 | -0.022 | -0.022 | regression_coefficient | log points | 0.148 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.033 \| -0.095 \| -0.022” |  |

*Why est_A7_FixedBid_Bot75 is the main estimate:* Appendix table.

### E_Log_Hourly_Bid_Price_All — In T1, T1 versus C on O_Log_Hourly_Bid_Price, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_HourlyBid_All | main | Table A7, col log Hourly Bid Price All (7), row Treatment | OLS with controls |  | 3.118 |  |  |  |  | 541 | -0.023 | -0.023 | regression_coefficient | log points | 0.027 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.023 \| -0.004 \| -0.030” |  |

*Why est_A7_HourlyBid_All is the main estimate:* Appendix table.

### E_Log_Hourly_Bid_Price_Top25 — In T1, T1 versus C on O_Log_Hourly_Bid_Price, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_HourlyBid_Top25 | main | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment | OLS with controls |  | 3.595 |  |  |  |  | 151 | -0.004 | -0.004 | regression_coefficient | log points | 0.032 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.023 \| -0.004 \| -0.030” |  |

*Why est_A7_HourlyBid_Top25 is the main estimate:* Appendix table.

### E_Log_Hourly_Bid_Price_Bot75 — In T1, T1 versus C on O_Log_Hourly_Bid_Price, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A7_HourlyBid_Bot75 | main | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment | OLS with controls |  | 2.939 |  |  |  |  | 390 | -0.030 | -0.03 | regression_coefficient | log points | 0.035 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| -0.023 \| -0.004 \| -0.030” |  |

*Why est_A7_HourlyBid_Bot75 is the main estimate:* Appendix table.

### E_If_Rating_All — In T1, T1 versus C on O_If_Rating, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfRating_All | main | Table A8, col If Rating All (1), row Treatment | OLS with controls |  | 0.197 |  |  |  |  | 647 | 0.019 | 0.019 | regression_coefficient |  | 0.019 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.019 \| 0.062 \| 0.008” |  |

*Why est_A8_IfRating_All is the main estimate:* Appendix table.

### E_If_Rating_Top25 — In T1, T1 versus C on O_If_Rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfRating_Top25 | main | Table A8, col If Rating Top 25% (2), row Treatment | OLS with controls |  | 0.35 |  |  |  |  | 162 | 0.062 | 0.062 | regression_coefficient |  | 0.043 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.019 \| 0.062 \| 0.008” |  |

*Why est_A8_IfRating_Top25 is the main estimate:* Appendix table.

### E_If_Rating_Bot75 — In T1, T1 versus C on O_If_Rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfRating_Bot75 | main | Table A8, col If Rating Bottom 75% (3), row Treatment | OLS with controls |  | 0.148 |  |  |  |  | 485 | 0.008 | 0.008 | regression_coefficient |  | 0.02 |  |  |  |  |  | p. 32 ✓ “Treatment \| 0.019 \| 0.062 \| 0.008” |  |

*Why est_A8_IfRating_Bot75 is the main estimate:* Appendix table.

### E_If_Hourly_Rating_All — In T1, T1 versus C on O_If_Hourly_Rating, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfHourlyRating_All | main | Table A8, col If Hourly Rating All (4), row Treatment | OLS with controls |  | 0.105 |  |  |  |  | 647 | 0.020 | 0.02 | regression_coefficient |  | 0.014 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| 0.020 \| 0.069 ∗∗ \| 0.007” |  |

*Why est_A8_IfHourlyRating_All is the main estimate:* Appendix table.

### E_If_Hourly_Rating_Top25 — In T1, T1 versus C on O_If_Hourly_Rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfHourlyRating_Top25 | main | Table A8, col If Hourly Rating Top 25% (5), row Treatment | OLS with controls |  | 0.198 |  |  |  |  | 162 | 0.069 ∗∗ | 0.069 | regression_coefficient |  | 0.034 |  |  | ** |  |  | p. 32 ✓ “Treatment \| ... \| 0.020 \| 0.069 ∗∗ \| 0.007” |  |

*Why est_A8_IfHourlyRating_Top25 is the main estimate:* Appendix table.

### E_If_Hourly_Rating_Bot75 — In T1, T1 versus C on O_If_Hourly_Rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfHourlyRating_Bot75 | main | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment | OLS with controls |  | 0.075 |  |  |  |  | 485 | 0.007 | 0.007 | regression_coefficient |  | 0.015 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| 0.020 \| 0.069 ∗∗ \| 0.007” |  |

*Why est_A8_IfHourlyRating_Bot75 is the main estimate:* Appendix table.

### E_If_Fixed_Rating_All — In T1, T1 versus C on O_If_Fixed_Rating, for All

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfFixedRating_All | main | Table A8, col If Fixed Rating All (7), row Treatment | OLS with controls |  | 0.134 |  |  |  |  | 647 | 0.013 | 0.013 | regression_coefficient |  | 0.015 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| 0.013 \| 0.022 \| 0.012” |  |

*Why est_A8_IfFixedRating_All is the main estimate:* Appendix table.

### E_If_Fixed_Rating_Top25 — In T1, T1 versus C on O_If_Fixed_Rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfFixedRating_Top25 | main | Table A8, col If Fixed Rating Top 25% (8), row Treatment | OLS with controls |  | 0.245 |  |  |  |  | 162 | 0.022 | 0.022 | regression_coefficient |  | 0.037 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| 0.013 \| 0.022 \| 0.012” |  |

*Why est_A8_IfFixedRating_Top25 is the main estimate:* Appendix table.

### E_If_Fixed_Rating_Bot75 — In T1, T1 versus C on O_If_Fixed_Rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A8_IfFixedRating_Bot75 | main | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment | OLS with controls |  | 0.098 |  |  |  |  | 485 | 0.012 | 0.012 | regression_coefficient |  | 0.016 |  |  |  |  |  | p. 32 ✓ “Treatment \| ... \| 0.013 \| 0.022 \| 0.012” |  |

*Why est_A8_IfFixedRating_Bot75 is the main estimate:* Appendix table.

### E_Copilot_Usage_All — In T1, T1 versus C on O_Copilot_Usage, for All

*No estimate mapped.*

### E_Other_AI_Usage_All — In T1, T1 versus C on O_Other_AI_Usage, for All

*No estimate mapped.*

### E_A3_Hourly_PreEarnings — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Earnings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreEarnings | main | Table A3, col Hourly bid, row Pre Earnings | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.010∗∗∗ | -0.01 | interaction |  | 0.003 |  |  | *** |  |  | p. 28 ✓ “Pre Earnings \| -0.010∗∗∗ \| 0.026∗ \| 0.001∗∗” |  |

*Why est_A3_Hourly_PreEarnings is the main estimate:* Appendix table.

### E_A3_Relative_PreEarnings — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Earnings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreEarnings | main | Table A3, col Relative bid, row Pre Earnings | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.026∗ | 0.026 | interaction |  | 0.012 |  |  | * |  |  | p. 28 ✓ “Pre Earnings \| -0.010∗∗∗ \| 0.026∗ \| 0.001∗∗” |  |

*Why est_A3_Relative_PreEarnings is the main estimate:* Appendix table.

### E_A3_RatingShare_PreEarnings — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Earnings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreEarnings | main | Table A3, col Rating Share, row Pre Earnings | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.001∗∗ | 0.001 | interaction |  | 0.0 |  |  | ** |  |  | p. 28 ✓ “Pre Earnings \| -0.010∗∗∗ \| 0.026∗ \| 0.001∗∗” |  |

*Why est_A3_RatingShare_PreEarnings is the main estimate:* Appendix table.

### E_A3_Hourly_PreExpertise — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Expertise Level

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreExpertise | main | Table A3, col Hourly bid, row Pre Expertise Level | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -2.712 | -2.712 | interaction |  | 5.285 |  |  |  |  |  | p. 28 ✓ “Pre Expertise Level \| -2.712 \| -9.226 ∗ \| -0.324” |  |

*Why est_A3_Hourly_PreExpertise is the main estimate:* Appendix table.

### E_A3_Relative_PreExpertise — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Expertise Level

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreExpertise | main | Table A3, col Relative bid, row Pre Expertise Level | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -9.226 ∗ | -9.226 | interaction |  | 4.523 |  |  | * |  |  | p. 28 ✓ “Pre Expertise Level \| -2.712 \| -9.226 ∗ \| -0.324” |  |

*Why est_A3_Relative_PreExpertise is the main estimate:* Appendix table.

### E_A3_RatingShare_PreExpertise — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Expertise Level

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreExpertise | main | Table A3, col Rating Share, row Pre Expertise Level | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.324 | -0.324 | interaction |  | 0.32 |  |  |  |  |  | p. 28 ✓ “Pre Expertise Level \| -2.712 \| -9.226 ∗ \| -0.324” |  |

*Why est_A3_RatingShare_PreExpertise is the main estimate:* Appendix table.

### E_A3_Hourly_PreFixedJobPct — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Fixed Job Percent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreFixedJobPct | main | Table A3, col Hourly bid, row Pre Fixed Job Percent | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -4.445 | -4.445 | interaction |  | 5.759 |  |  |  |  |  | p. 28 ✓ “Pre Fixed Job Percent \| -4.445 \| -8.084 \| 0.333” |  |

*Why est_A3_Hourly_PreFixedJobPct is the main estimate:* Appendix table.

### E_A3_Relative_PreFixedJobPct — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Fixed Job Percent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreFixedJobPct | main | Table A3, col Relative bid, row Pre Fixed Job Percent | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -8.084 | -8.084 | interaction |  | 7.103 |  |  |  |  |  | p. 28 ✓ “Pre Fixed Job Percent \| -4.445 \| -8.084 \| 0.333” |  |

*Why est_A3_Relative_PreFixedJobPct is the main estimate:* Appendix table.

### E_A3_RatingShare_PreFixedJobPct — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Fixed Job Percent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreFixedJobPct | main | Table A3, col Rating Share, row Pre Fixed Job Percent | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.333 | 0.333 | interaction |  | 0.378 |  |  |  |  |  | p. 28 ✓ “Pre Fixed Job Percent \| -4.445 \| -8.084 \| 0.333” |  |

*Why est_A3_RatingShare_PreFixedJobPct is the main estimate:* Appendix table.

### E_A3_Hourly_PreWordFreq — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Word Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreWordFreq | main | Table A3, col Hourly bid, row Pre Word Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.831 | -0.831 | interaction |  | 2.081 |  |  |  |  |  | p. 28 ✓ “Pre Word Frequency \| -0.831 \| -1.438 \| 0.138” |  |

*Why est_A3_Hourly_PreWordFreq is the main estimate:* Appendix table.

### E_A3_Relative_PreWordFreq — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Word Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreWordFreq | main | Table A3, col Relative bid, row Pre Word Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -1.438 | -1.438 | interaction |  | 1.85 |  |  |  |  |  | p. 28 ✓ “Pre Word Frequency \| -0.831 \| -1.438 \| 0.138” |  |

*Why est_A3_Relative_PreWordFreq is the main estimate:* Appendix table.

### E_A3_RatingShare_PreWordFreq — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Word Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreWordFreq | main | Table A3, col Rating Share, row Pre Word Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.138 | 0.138 | interaction |  | 0.106 |  |  |  |  |  | p. 28 ✓ “Pre Word Frequency \| -0.831 \| -1.438 \| 0.138” |  |

*Why est_A3_RatingShare_PreWordFreq is the main estimate:* Appendix table.

### E_A3_Hourly_PreAIProf — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre AI Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreAIProf | main | Table A3, col Hourly bid, row Pre AI Proficiency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 1.180 | 1.18 | interaction |  | 1.425 |  |  |  |  |  | p. 28 ✓ “Pre AI Proficiency \| 1.180 \| -0.437 \| -0.059” |  |

*Why est_A3_Hourly_PreAIProf is the main estimate:* Appendix table.

### E_A3_Relative_PreAIProf — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre AI Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreAIProf | main | Table A3, col Relative bid, row Pre AI Proficiency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.437 | -0.437 | interaction |  | 1.274 |  |  |  |  |  | p. 28 ✓ “Pre AI Proficiency \| 1.180 \| -0.437 \| -0.059” |  |

*Why est_A3_Relative_PreAIProf is the main estimate:* Appendix table.

### E_A3_RatingShare_PreAIProf — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre AI Proficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreAIProf | main | Table A3, col Rating Share, row Pre AI Proficiency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.059 | -0.059 | interaction |  | 0.073 |  |  |  |  |  | p. 28 ✓ “Pre AI Proficiency \| 1.180 \| -0.437 \| -0.059” |  |

*Why est_A3_RatingShare_PreAIProf is the main estimate:* Appendix table.

### E_A3_Hourly_PreAIFreq — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre AI Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreAIFreq | main | Table A3, col Hourly bid, row Pre AI Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.409 | 0.409 | interaction |  | 1.118 |  |  |  |  |  | p. 28 ✓ “Pre AI Frequency \| 0.409 \| -0.627 \| 0.085” |  |

*Why est_A3_Hourly_PreAIFreq is the main estimate:* Appendix table.

### E_A3_Relative_PreAIFreq — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre AI Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreAIFreq | main | Table A3, col Relative bid, row Pre AI Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -0.627 | -0.627 | interaction |  | 1.329 |  |  |  |  |  | p. 28 ✓ “Pre AI Frequency \| 0.409 \| -0.627 \| 0.085” |  |

*Why est_A3_Relative_PreAIFreq is the main estimate:* Appendix table.

### E_A3_RatingShare_PreAIFreq — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre AI Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreAIFreq | main | Table A3, col Rating Share, row Pre AI Frequency | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | 0.085 | 0.085 | interaction |  | 0.076 |  |  |  |  |  | p. 28 ✓ “Pre AI Frequency \| 0.409 \| -0.627 \| 0.085” |  |

*Why est_A3_RatingShare_PreAIFreq is the main estimate:* Appendix table.

### E_A3_Hourly_PreUpworkMembership — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Upwork Membership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreUpworkMembership | main | Table A3, col Hourly bid, row Pre Upwork Membership | Linear projection of Causal Forest estimates |  |  |  |  |  |  |  | -5.142 | -5.142 | interaction |  | 3.012 |  |  |  |  |  | p. 28 ✓ “Pre Upwork Membership \| -5.142 \| -2.232 \| 0.113” |  |

*Why est_A3_Hourly_PreUpworkMembership is the main estimate:* Appendix table.

### E_A3_Relative_PreUpworkMembership — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Upwork Membership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreUpworkMembership | main | Table A3, col Relative bid, row Pre Upwork Membership | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -2.232 | -2.232 | interaction |  | 2.763 |  |  |  |  |  | p. 28 ✓ “Pre Upwork Membership \| -5.142 \| -2.232 \| 0.113” |  |

*Why est_A3_Relative_PreUpworkMembership is the main estimate:* Appendix table.

### E_A3_RatingShare_PreUpworkMembership — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Upwork Membership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreUpworkMembership | main | Table A3, col Rating Share, row Pre Upwork Membership | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.113 | 0.113 | interaction |  | 0.157 |  |  |  |  |  | p. 28 ✓ “Pre Upwork Membership \| -5.142 \| -2.232 \| 0.113” |  |

*Why est_A3_RatingShare_PreUpworkMembership is the main estimate:* Appendix table.

### E_A3_Hourly_PreProfileHourlyRate — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Profile Hourly Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreProfileHourlyRate | main | Table A3, col Hourly bid, row Pre Profile Hourly Rate | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.012 | 0.012 | interaction |  | 0.013 |  |  |  |  |  | p. 28 ✓ “Pre Profile Hourly Rate \| 0.012 \| -0.011 \| -0.001” |  |

*Why est_A3_Hourly_PreProfileHourlyRate is the main estimate:* Appendix table.

### E_A3_Relative_PreProfileHourlyRate — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Profile Hourly Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreProfileHourlyRate | main | Table A3, col Relative bid, row Pre Profile Hourly Rate | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -0.011 | -0.011 | interaction |  | 0.05 |  |  |  |  |  | p. 28 ✓ “Pre Profile Hourly Rate \| 0.012 \| -0.011 \| -0.001” |  |

*Why est_A3_Relative_PreProfileHourlyRate is the main estimate:* Appendix table.

### E_A3_RatingShare_PreProfileHourlyRate — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Profile Hourly Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreProfileHourlyRate | main | Table A3, col Rating Share, row Pre Profile Hourly Rate | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -0.001 | -0.001 | interaction |  | 0.002 |  |  |  |  |  | p. 28 ✓ “Pre Profile Hourly Rate \| 0.012 \| -0.011 \| -0.001” |  |

*Why est_A3_RatingShare_PreProfileHourlyRate is the main estimate:* Appendix table.

### E_A3_Hourly_PreTenure — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Tenure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreTenure | main | Table A3, col Hourly bid, row Pre Tenure | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.036 | 0.036 | interaction |  | 0.054 |  |  |  |  |  | p. 28 ✓ “Pre Tenure \| 0.036 \| 0.007 \| 0.000” |  |

*Why est_A3_Hourly_PreTenure is the main estimate:* Appendix table.

### E_A3_Relative_PreTenure — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Tenure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreTenure | main | Table A3, col Relative bid, row Pre Tenure | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.007 | 0.007 | interaction |  | 0.05 |  |  |  |  |  | p. 28 ✓ “Pre Tenure \| 0.036 \| 0.007 \| 0.000” |  |

*Why est_A3_Relative_PreTenure is the main estimate:* Appendix table.

### E_A3_RatingShare_PreTenure — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Tenure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreTenure | main | Table A3, col Rating Share, row Pre Tenure | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.000 | 0 | interaction |  | 0.003 |  |  |  |  |  | p. 28 ✓ “Pre Tenure \| 0.036 \| 0.007 \| 0.000” |  |

*Why est_A3_RatingShare_PreTenure is the main estimate:* Appendix table.

### E_A3_Hourly_PreNbrJobs — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Nbr Jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreNbrJobs | main | Table A3, col Hourly bid, row Pre Nbr Jobs | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 0.750* | 0.75 | interaction |  | 0.342 |  |  |  |  |  | p. 28 ✓ “Pre Nbr Jobs \| 0.750* \| -0.677 \| -0.019” |  |

*Why est_A3_Hourly_PreNbrJobs is the main estimate:* Appendix table.

### E_A3_Relative_PreNbrJobs — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Nbr Jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreNbrJobs | main | Table A3, col Relative bid, row Pre Nbr Jobs | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -0.677 | -0.677 | interaction |  | 0.583 |  |  |  |  |  | p. 28 ✓ “Pre Nbr Jobs \| 0.750* \| -0.677 \| -0.019” |  |

*Why est_A3_Relative_PreNbrJobs is the main estimate:* Appendix table.

### E_A3_RatingShare_PreNbrJobs — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Nbr Jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreNbrJobs | main | Table A3, col Rating Share, row Pre Nbr Jobs | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -0.019 | -0.019 | interaction |  | 0.027 |  |  |  |  |  | p. 28 ✓ “Pre Nbr Jobs \| 0.750* \| -0.677 \| -0.019” |  |

*Why est_A3_RatingShare_PreNbrJobs is the main estimate:* Appendix table.

### E_A3_Hourly_PreHourlyAvgDuration — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Hourly Average Duration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreHourlyAvgDuration | main | Table A3, col Hourly bid, row Pre Hourly Average Duration | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 1.039 | 1.039 | interaction |  | 3.416 |  |  |  |  |  | p. 28 ✓ “Pre Hourly Average Duration \| 1.039 \| -2.238 \| -0.129” |  |

*Why est_A3_Hourly_PreHourlyAvgDuration is the main estimate:* Appendix table.

### E_A3_Relative_PreHourlyAvgDuration — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Hourly Average Duration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreHourlyAvgDuration | main | Table A3, col Relative bid, row Pre Hourly Average Duration | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -2.238 | -2.238 | interaction |  | 2.985 |  |  |  |  |  | p. 28 ✓ “Pre Hourly Average Duration \| 1.039 \| -2.238 \| -0.129” |  |

*Why est_A3_Relative_PreHourlyAvgDuration is the main estimate:* Appendix table.

### E_A3_RatingShare_PreHourlyAvgDuration — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Hourly Average Duration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreHourlyAvgDuration | main | Table A3, col Rating Share, row Pre Hourly Average Duration | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -0.129 | -0.129 | interaction |  | 0.189 |  |  |  |  |  | p. 28 ✓ “Pre Hourly Average Duration \| 1.039 \| -2.238 \| -0.129” |  |

*Why est_A3_RatingShare_PreHourlyAvgDuration is the main estimate:* Appendix table.

### E_A3_Hourly_PreWinProb — In T1, T1 versus C on O_Hourly_Rate, for interaction with Pre Win Prob

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Hourly_PreWinProb | main | Table A3, col Hourly bid, row Pre Win Prob | Linear projection of causal forest estimates |  |  |  |  |  |  |  | -9.200 | -9.2 | interaction |  | 14.457 |  |  |  |  |  | p. 28 ✓ “Pre Win Prob \| -9.200 \| 24.337 \| 1.407” |  |

*Why est_A3_Hourly_PreWinProb is the main estimate:* Appendix table.

### E_A3_Relative_PreWinProb — In T1, T1 versus C on O_Relative_Bid, for interaction with Pre Win Prob

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_Relative_PreWinProb | main | Table A3, col Relative bid, row Pre Win Prob | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 24.337 | 24.337 | interaction |  | 15.237 |  |  |  |  |  | p. 28 ✓ “Pre Win Prob \| -9.200 \| 24.337 \| 1.407” |  |

*Why est_A3_Relative_PreWinProb is the main estimate:* Appendix table.

### E_A3_RatingShare_PreWinProb — In T1, T1 versus C on O_Overall_Rating_Share, for interaction with Pre Win Prob

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_A3_RatingShare_PreWinProb | main | Table A3, col Rating Share, row Pre Win Prob | Linear projection of causal forest estimates |  |  |  |  |  |  |  | 1.407 | 1.407 | interaction |  | 1.02 |  |  |  |  |  | p. 28 ✓ “Pre Win Prob \| -9.200 \| 24.337 \| 1.407” |  |

*Why est_A3_RatingShare_PreWinProb is the main estimate:* Appendix table.

### Estimands without a number

- E_Copilot_Usage_All: Figure A2 prints no numbers for the treatment effect, only a visual comparison.
- E_Other_AI_Usage_All: Figure A3 prints no numbers for the treatment effect, only a visual comparison.

*Pass c was asked in 4 request(s) of 40, 40, 40, 17 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data", "online_freelancing_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 10 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 10 ✓) |
| period_end_month | 3 |
| sample_size | 647 (p. 8 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 6 ✗) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Upwork freelance work" |
| task_label | "writing" (p. 8 ✓) |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Tasks consist of real freelance jobs obtained on Upwork in specific categories." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "freelancers in administrative support, writing, and sales and marketing" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 346 (p. 8 ✓) |
| arm_description | "Standard platform access without assigned Microsoft 365 Copilot." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Microsoft 365 Copilot" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "freelancers in administrative support, writing, and sales and marketing" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 301 (p. 8 ✓) |
| arm_description | "Granted access to Microsoft 365 Copilot." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 288 result row(s) (135 reference-arm rows, 270 marked main). Quotes found: 479/483.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of bids submitted | All |  | reference | ✓ |  | 8.822 |  |  |  |  | Table 1, col Nbr Bids All (1), row Treatment |
| T1 | T1 | C | Number of bids submitted | All |  | main | ✓ |  |  |  | 0.229 | 0.955 |  | Table 1, col Nbr Bids All (1), row Treatment |
| T1 | C |  | Number of bids submitted | Top 25% Earners |  | reference | ✓ |  | 19.179 |  |  |  |  | Table 1, col Nbr Bids Top 25% (2), row Treatment |
| T1 | T1 | C | Number of bids submitted | Top 25% Earners |  | main | ✓ |  |  |  | -0.041 | 2.902 |  | Table 1, col Nbr Bids Top 25% (2), row Treatment |
| T1 | C |  | Number of bids submitted | Bottom 75% Earners |  | reference | ✓ |  | 5.501 |  |  |  |  | Table 1, col Nbr Bids Bottom 75% (3), row Treatment |
| T1 | T1 | C | Number of bids submitted | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.496 | 0.825 |  | Table 1, col Nbr Bids Bottom 75% (3), row Treatment |
| T1 | C |  | Share of applications that result in a hire | All |  | reference | ✓ |  | 0.062 |  |  |  |  | Table 1, col Win Prob All (4), row Treatment |
| T1 | T1 | C | Share of applications that result in a hire | All |  | main | ✓ |  |  |  | 0.009 | 0.01 |  | Table 1, col Win Prob All (4), row Treatment |
| T1 | C |  | Share of applications that result in a hire | Top 25% Earners |  | reference | ✓ |  | 0.078 |  |  |  |  | Table 1, col Win Prob Top 25% (5), row Treatment |
| T1 | T1 | C | Share of applications that result in a hire | Top 25% Earners |  | main | ✓ |  |  |  | -0.012 | 0.016 |  | Table 1, col Win Prob Top 25% (5), row Treatment |
| T1 | C |  | Share of applications that result in a hire | Bottom 75% Earners |  | reference | ✓ |  | 0.056 |  |  |  |  | Table 1, col Win Prob Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of applications that result in a hire | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.017 | 0.012 |  | Table 1, col Win Prob Bottom 75% (6), row Treatment |
| T1 | C |  | Share of applications that are for fixed-price jobs | All |  | reference | ✓ |  | 0.381 |  |  |  |  | Table 1, col Fixed Percent All (7), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | All |  | main | ✓ |  |  |  | 0.009 | 0.019 |  | Table 1, col Fixed Percent All (7), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | All |  | robustness |  |  |  |  | 0.022 | 0.017 |  | Table A4, col All, row Fixed Bids Percent |
| T1 | C |  | Share of applications that are for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  | 0.282 |  |  |  |  | Table 1, col Fixed Percent Top 25% (8), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.047 * | 0.027 | * | Table 1, col Fixed Percent Top 25% (8), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | Top 25% Earners |  | robustness |  |  |  |  | 0.041* | 0.022 | * | Table A4, col Top 25% Earners, row Fixed Bids Percent |
| T1 | C |  | Share of applications that are for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  | 0.417 |  |  |  |  | Table 1, col Fixed Percent Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.005 | 0.024 |  | Table 1, col Fixed Percent Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of applications that are for fixed-price jobs | Bottom 75% Earners |  | robustness |  |  |  |  | 0.013 | 0.022 |  | Table A4, col Bottom 75% Earners, row Fixed Bids Percent |
| T1 | C |  | Bid price for fixed-price applications | All |  | reference | ✓ |  | 1057.59 |  |  |  |  | Table 2, col Bid Price All (1), row Treatment |
| T1 | T1 | C | Bid price for fixed-price applications | All |  | main | ✓ |  |  |  | 77.752 | 306.019 |  | Table 2, col Bid Price All (1), row Treatment |
| T1 | C |  | Bid price for fixed-price applications | Top 25% Earners |  | reference | ✓ |  | 1457.729 |  |  |  |  | Table 2, col Bid Price Top 25% (2), row Treatment |
| T1 | T1 | C | Bid price for fixed-price applications | Top 25% Earners |  | main | ✓ |  |  |  | 569.520 | 814.539 |  | Table 2, col Bid Price Top 25% (2), row Treatment |
| T1 | C |  | Bid price for fixed-price applications | Bottom 75% Earners |  | reference | ✓ |  | 912.085 |  |  |  |  | Table 2, col Bid Price Bottom 75% (3), row Treatment |
| T1 | T1 | C | Bid price for fixed-price applications | Bottom 75% Earners |  | main | ✓ |  |  |  | -109.063 | 294.239 |  | Table 2, col Bid Price Bottom 75% (3), row Treatment |
| T1 | C |  | Proposed completion time for fixed-price applications | All |  | reference | ✓ |  | 2.658 |  |  |  |  | Table 2, col Completion Time All (4), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | All |  | main | ✓ |  |  |  | -0.181 | 0.163 |  | Table 2, col Completion Time All (4), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | All |  | robustness |  |  |  |  | -0.051 | 0.049 |  | Table A4, col All, row Proposed completion time |
| T1 | C |  | Proposed completion time for fixed-price applications | Top 25% Earners |  | reference | ✓ |  | 2.99 |  |  |  |  | Table 2, col Completion Time Top 25% (5), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | Top 25% Earners |  | main | ✓ |  |  |  | -0.598 ∗∗ | 0.274 | ** | Table 2, col Completion Time Top 25% (5), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | Top 25% Earners |  | robustness |  |  |  |  | -0.173** | 0.074 | ** | Table A4, col Top 25% Earners, row Proposed completion time |
| T1 | C |  | Proposed completion time for fixed-price applications | Bottom 75% Earners |  | reference | ✓ |  | 2.539 |  |  |  |  | Table 2, col Completion Time Bottom 75% (6), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.033 | 0.198 |  | Table 2, col Completion Time Bottom 75% (6), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price applications | Bottom 75% Earners |  | robustness |  |  |  |  | 0.013 | 0.063 |  | Table A4, col Bottom 75% Earners, row Proposed completion time |
| T1 | C |  | Median price bid by other freelancers on the hourly job | All |  | reference | ✓ |  | 31.31 |  |  |  |  | Table 3, col Median Bid All (1), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | All |  | main | ✓ |  |  |  | -0.168 | 0.956 |  | Table 3, col Median Bid All (1), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | All |  | robustness |  |  |  |  | -0.96 | 0.797 |  | Table A4, col All, row Median hourly rate of applied job post |
| T1 | C |  | Median price bid by other freelancers on the hourly job | Top 25% Earners |  | reference | ✓ |  | 46.861 |  |  |  |  | Table 3, col Median Bid Top 25% (2), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | Top 25% Earners |  | main | ✓ |  |  |  | -3.494 ∗ | 1.785 | * | Table 3, col Median Bid Top 25% (2), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | Top 25% Earners |  | robustness |  |  |  |  | -2.51* | 1.334 | * | Table A4, col Top 25% Earners, row Median hourly rate of applied job post |
| T1 | C |  | Median price bid by other freelancers on the hourly job | Bottom 75% Earners |  | reference | ✓ |  | 25.479 |  |  |  |  | Table 3, col Median Bid Bottom 75% (3), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | Bottom 75% Earners |  | main | ✓ |  |  |  | 1.127 | 1.131 |  | Table 3, col Median Bid Bottom 75% (3), row Treatment |
| T1 | T1 | C | Median price bid by other freelancers on the hourly job | Bottom 75% Earners |  | robustness |  |  |  |  | 0.152 | 0.973 |  | Table A4, col Bottom 75% Earners, row Median hourly rate of applied job post |
| T1 | C |  | Relative bid compared to median bid | All |  | reference | ✓ |  | 26.996 |  |  |  |  | Table 3, col Relative Bid All (4), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | All |  | main | ✓ |  |  |  | -1.170 | 1.281 |  | Table 3, col Relative Bid All (4), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | All |  | robustness |  |  |  |  | -0.309 | 1.212 |  | Table A4, col All, row Relative Hourly Bid |
| T1 | C |  | Relative bid compared to median bid | Top 25% Earners |  | reference | ✓ |  | 35.348 |  |  |  |  | Table 3, col Relative Bid Top 25% (5), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | Top 25% Earners |  | main | ✓ |  |  |  | 4.108 ∗∗ | 2.025 | ** | Table 3, col Relative Bid Top 25% (5), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | Top 25% Earners |  | robustness |  |  |  |  | 3.045 | 2.073 |  | Table A4, col Top 25% Earners, row Relative Hourly Bid |
| T1 | C |  | Relative bid compared to median bid | Bottom 75% Earners |  | reference | ✓ |  | 23.39 |  |  |  |  | Table 3, col Relative Bid Bottom 75% (6), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | Bottom 75% Earners |  | main | ✓ |  |  |  | -3.545∗∗ | 1.567 | ** | Table 3, col Relative Bid Bottom 75% (6), row Treatment |
| T1 | T1 | C | Relative bid compared to median bid | Bottom 75% Earners |  | robustness |  |  |  |  | -2.556* | 1.413 | * | Table A4, col Bottom 75% Earners, row Relative Hourly Bid |
| T1 | C |  | Hourly rate bid | All |  | reference | ✓ |  | 4.553 |  |  |  |  | Table 3, col Hourly Rate All (7), row Treatment |
| T1 | T1 | C | Hourly rate bid | All |  | main | ✓ |  |  |  | -1.557 | 1.189 |  | Table 3, col Hourly Rate All (7), row Treatment |
| T1 | T1 | C | Hourly rate bid | All |  | robustness |  |  |  |  | -1.197 | 1.102 |  | Table A4, col All, row Hourly rate bid |
| T1 | C |  | Hourly rate bid | Top 25% Earners |  | reference | ✓ |  | 8.847 |  |  |  |  | Table 3, col Hourly Rate Top 25% (8), row Treatment |
| T1 | T1 | C | Hourly rate bid | Top 25% Earners |  | main | ✓ |  |  |  | 0.734 | 2.037 |  | Table 3, col Hourly Rate Top 25% (8), row Treatment |
| T1 | T1 | C | Hourly rate bid | Top 25% Earners |  | robustness |  |  |  |  | 1.121 | 1.999 |  | Table A4, col Top 25% Earners, row Hourly rate bid |
| T1 | C |  | Hourly rate bid | Bottom 75% Earners |  | reference | ✓ |  | 2.698 |  |  |  |  | Table 3, col Hourly Rate Bottom 75% (9), row Treatment |
| T1 | T1 | C | Hourly rate bid | Bottom 75% Earners |  | main | ✓ |  |  |  | -2.480 ∗ | 1.444 | * | Table 3, col Hourly Rate Bottom 75% (9), row Treatment |
| T1 | T1 | C | Hourly rate bid | Bottom 75% Earners |  | robustness |  |  |  |  | -2.453* | 1.294 | * | Table A4, col Bottom 75% Earners, row Hourly rate bid |
| T1 | C |  | Normalized monthly earnings | All |  | reference | ✓ |  | 2.292 |  |  |  |  | Table 4, col Norm Monthly Earnings All (1), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | All |  | main | ✓ |  |  |  | 0.066 | 0.141 |  | Table 4, col Norm Monthly Earnings All (1), row Treatment |
| T1 | C |  | Normalized monthly earnings | Top 25% Earners |  | reference | ✓ |  | 4.995 |  |  |  |  | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Top 25% Earners |  | main | ✓ |  |  |  | 0.163 | 0.288 |  | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment |
| T1 | C |  | Normalized monthly earnings | Bottom 75% Earners |  | reference | ✓ |  | 1.425 |  |  |  |  | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.056 | 0.162 |  | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment |
| T1 | C |  | Share of completed jobs that received a client rating | All |  | reference | ✓ |  | 0.338 |  |  |  |  | Table 4, col Overall Rating Share All (4), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | All |  | main | ✓ |  |  |  | 0.056 ∗ | 0.031 | * | Table 4, col Overall Rating Share All (4), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | All |  | robustness |  |  |  |  | 0.098** | 0.044 | ** | Table A4, col All, row Rating share |
| T1 | C |  | Share of completed jobs that received a client rating | Top 25% Earners |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 4, col Overall Rating Share Top 25% (5), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | Top 25% Earners |  | main | ✓ |  |  |  | 0.068 | 0.045 |  | Table 4, col Overall Rating Share Top 25% (5), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | Top 25% Earners |  | robustness |  |  |  |  | 0.137** | 0.054 | ** | Table A4, col Top 25% Earners, row Rating share |
| T1 | C |  | Share of completed jobs that received a client rating | Bottom 75% Earners |  | reference | ✓ |  | 0.368 |  |  |  |  | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.058 | 0.042 |  | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of completed jobs that received a client rating | Bottom 75% Earners |  | robustness |  |  |  |  | 0.056 | 0.069 |  | Table A4, col Bottom 75% Earners, row Rating share |
| T1 | C |  | Share of hourly jobs that received a client rating | All |  | reference | ✓ |  | 0.338 |  |  |  |  | Table 4, col Hourly Rating Share All (7), row Treatment |
| T1 | T1 | C | Share of hourly jobs that received a client rating | All |  | main | ✓ |  |  |  | 0.095 ∗∗ | 0.041 | ** | Table 4, col Hourly Rating Share All (7), row Treatment |
| T1 | C |  | Share of hourly jobs that received a client rating | Top 25% Earners |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 4, col Hourly Rating Share Top 25% (8), row Treatment |
| T1 | T1 | C | Share of hourly jobs that received a client rating | Top 25% Earners |  | main | ✓ |  |  |  | 0.148∗∗ | 0.058 | ** | Table 4, col Hourly Rating Share Top 25% (8), row Treatment |
| T1 | C |  | Share of hourly jobs that received a client rating | Bottom 75% Earners |  | reference | ✓ |  | 0.368 |  |  |  |  | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of hourly jobs that received a client rating | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.064 | 0.057 |  | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment |
| T1 | C |  | Number of fixed-price proposals | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | All |  | main | ✓ |  |  |  | 0.205 | 0.296 |  | Table A5, col All, row Number of fixed-price proposals |
| T1 | C |  | Number of fixed-price proposals | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | Top 25% Earners |  | main | ✓ |  |  |  | -0.059 | 0.829 |  | Table A5, col Top 25% Earners, row Number of fixed-price proposals |
| T1 | C |  | Number of fixed-price proposals | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.317 | 0.278 |  | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals |
| T1 | C |  | Fixed-price-job hiring success rate | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | All |  | main | ✓ |  |  |  | -0.003 | 0.014 |  | Table A5, col All, row Fixed-price-job hiring success rate |
| T1 | C |  | Fixed-price-job hiring success rate | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | Top 25% Earners |  | main | ✓ |  |  |  | -0.005 | 0.025 |  | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate |
| T1 | C |  | Fixed-price-job hiring success rate | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.001 | 0.017 |  | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | All |  | main | ✓ |  |  |  | 0.007 | 0.011 |  | Table A5, col All, row Hourly-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | Top 25% Earners |  | main | ✓ |  |  |  | -0.008 | 0.015 |  | Table A5, col Top 25% Earners, row Hourly-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.013 | 0.014 |  | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate |
| T1 | C |  | Number of new jobs | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Number of new jobs |
| T1 | T1 | C | Number of new jobs | All |  | main | ✓ |  |  |  | 0.026 | 0.118 |  | Table A5, col All, row Number of new jobs |
| T1 | C |  | Number of new jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new jobs |
| T1 | T1 | C | Number of new jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.130 | 0.329 |  | Table A5, col Top 25% Earners, row Number of new jobs |
| T1 | C |  | Number of new jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new jobs |
| T1 | T1 | C | Number of new jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.008 | 0.114 |  | Table A5, col Bottom 75% Earners, row Number of new jobs |
| T1 | C |  | Number of new fixed-price jobs | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | All |  | main | ✓ |  |  |  | -0.023 | 0.074 |  | Table A5, col All, row Number of new fixed-price jobs |
| T1 | C |  | Number of new fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.017 | 0.206 |  | Table A5, col Top 25% Earners, row Number of new fixed-price jobs |
| T1 | C |  | Number of new fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.018 | 0.071 |  | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs |
| T1 | C |  | Number of new hourly jobs | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | All |  | main | ✓ |  |  |  | 0.039 | 0.058 |  | Table A5, col All, row Number of new hourly jobs |
| T1 | C |  | Number of new hourly jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.055 | 0.161 |  | Table A5, col Top 25% Earners, row Number of new hourly jobs |
| T1 | C |  | Number of new hourly jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.039 | 0.055 |  | Table A5, col Bottom 75% Earners, row Number of new hourly jobs |
| T1 | C |  | Monthly earnings | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | All |  | main | ✓ |  |  |  | -9.625 | 33.25 |  | Table A5, col All, row Monthly earnings |
| T1 | C |  | Monthly earnings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | Top 25% Earners |  | main | ✓ |  |  |  | -104.430 | 117.845 |  | Table A5, col Top 25% Earners, row Monthly earnings |
| T1 | C |  | Monthly earnings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 4.870 | 9.492 |  | Table A5, col Bottom 75% Earners, row Monthly earnings |
| T1 | C |  | Fixed-price job earnings | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Fixed-price job earnings |
| T1 | T1 | C | Fixed-price job earnings | All |  | main | ✓ |  |  |  | -10.316 | 26.703 |  | Table A5, col All, row Fixed-price job earnings |
| T1 | C |  | Fixed-price job earnings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Fixed-price job earnings |
| T1 | T1 | C | Fixed-price job earnings | Top 25% Earners |  | main | ✓ |  |  |  | -40.043 | 105.854 |  | Table A5, col Top 25% Earners, row Fixed-price job earnings |
| T1 | C |  | Fixed-price job earnings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Fixed-price job earnings |
| T1 | T1 | C | Fixed-price job earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.308 | 2.272 |  | Table A5, col Bottom 75% Earners, row Fixed-price job earnings |
| T1 | C |  | Normalized fixed-price job earnings | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized fixed-price job earnings | All |  | main | ✓ |  |  |  | 0.087 | 0.11 |  | Table A5, col All, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized fixed-price job earnings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized fixed-price job earnings | Top 25% Earners |  | main | ✓ |  |  |  | -0.071 | 0.269 |  | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized fixed-price job earnings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized fixed-price job earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.134 | 0.115 |  | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized hourly-job earnings | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized hourly-job earnings | All |  | main | ✓ |  |  |  | -0.009 | 0.149 |  | Table A5, col All, row Normalized hourly-job earnings |
| T1 | C |  | Normalized hourly-job earnings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized hourly-job earnings | Top 25% Earners |  | main | ✓ |  |  |  | -0.008 | 0.318 |  | Table A5, col Top 25% Earners, row Normalized hourly-job earnings |
| T1 | C |  | Normalized hourly-job earnings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized hourly-job earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.007 | 0.167 |  | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings |
| T1 | C |  | Median completion time for fixed-price jobs | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | All |  | main | ✓ |  |  |  | -0.001 | 0.048 |  | Table A5, col All, row Median completion time for fixed-price jobs |
| T1 | C |  | Median completion time for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.076 | 0.08 |  | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs |
| T1 | C |  | Median completion time for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.032 | 0.06 |  | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs |
| T1 | C |  | Relative fixed-price job completion time bid | All |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative fixed-price job completion time bid | All |  | main | ✓ |  |  |  | -0.021 | 0.063 |  | Table A5, col All, row Relative fixed-price job completion time bid |
| T1 | C |  | Relative fixed-price job completion time bid | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative fixed-price job completion time bid | Top 25% Earners |  | main | ✓ |  |  |  | -0.163 | 0.107 |  | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid |
| T1 | C |  | Relative fixed-price job completion time bid | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative fixed-price job completion time bid | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.040 | 0.079 |  | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid |
| T1 | C |  | Overall ratings | All |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Overall ratings |
| T1 | T1 | C | Overall ratings | All |  | main | ✓ |  |  |  | -0.003 | 0.062 |  | Table A6, col All, row Overall ratings |
| T1 | C |  | Overall ratings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Overall ratings |
| T1 | T1 | C | Overall ratings | Top 25% Earners |  | main | ✓ |  |  |  | -0.115 | 0.11 |  | Table A6, col Top 25% Earners, row Overall ratings |
| T1 | C |  | Overall ratings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Overall ratings |
| T1 | T1 | C | Overall ratings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.058 | 0.075 |  | Table A6, col Bottom 75% Earners, row Overall ratings |
| T1 | C |  | Fixed-price job ratings | All |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Fixed-price job ratings |
| T1 | T1 | C | Fixed-price job ratings | All |  | main | ✓ |  |  |  | 0.052 | 0.366 |  | Table A6, col All, row Fixed-price job ratings |
| T1 | C |  | Fixed-price job ratings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Fixed-price job ratings |
| T1 | T1 | C | Fixed-price job ratings | Top 25% Earners |  | main | ✓ |  |  |  | 0.033 | 0.483 |  | Table A6, col Top 25% Earners, row Fixed-price job ratings |
| T1 | C |  | Fixed-price job ratings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Fixed-price job ratings |
| T1 | T1 | C | Fixed-price job ratings | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.063 | 0.517 |  | Table A6, col Bottom 75% Earners, row Fixed-price job ratings |
| T1 | C |  | Share of fixed-price ratings | All |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price ratings | All |  | main | ✓ |  |  |  | 0.037 | 0.04 |  | Table A6, col All, row Share of fixed-price ratings |
| T1 | C |  | Share of fixed-price ratings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price ratings | Top 25% Earners |  | main | ✓ |  |  |  | -0.013 | 0.059 |  | Table A6, col Top 25% Earners, row Share of fixed-price ratings |
| T1 | C |  | Share of fixed-price ratings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price ratings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.061 | 0.053 |  | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings |
| T1 | C |  | Hourly-job rating | All |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Hourly-job rating |
| T1 | T1 | C | Hourly-job rating | All |  | main | ✓ |  |  |  | 0.213 | 0.369 |  | Table A6, col All, row Hourly-job rating |
| T1 | C |  | Hourly-job rating | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Hourly-job rating |
| T1 | T1 | C | Hourly-job rating | Top 25% Earners |  | main | ✓ |  |  |  | -0.377 | 0.417 |  | Table A6, col Top 25% Earners, row Hourly-job rating |
| T1 | C |  | Hourly-job rating | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Hourly-job rating |
| T1 | T1 | C | Hourly-job rating | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.760 | 0.654 |  | Table A6, col Bottom 75% Earners, row Hourly-job rating |
| T1 | C |  | log Nbr Bids | All |  | reference | ✓ |  | 1.419 |  |  |  |  | Table A7, col log Nbr Bids All (1), row Treatment |
| T1 | T1 | C | log Nbr Bids | All |  | main | ✓ |  |  |  | 0.041 | 0.058 |  | Table A7, col log Nbr Bids All (1), row Treatment |
| T1 | C |  | log Nbr Bids | Top 25% Earners |  | reference | ✓ |  | 2.137 |  |  |  |  | Table A7, col log Nbr Bids Top 25% (2), row Treatment |
| T1 | T1 | C | log Nbr Bids | Top 25% Earners |  | main | ✓ |  |  |  | 0.010 | 0.103 |  | Table A7, col log Nbr Bids Top 25% (2), row Treatment |
| T1 | C |  | log Nbr Bids | Bottom 75% Earners |  | reference | ✓ |  | 1.189 |  |  |  |  | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment |
| T1 | T1 | C | log Nbr Bids | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.054 | 0.068 |  | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment |
| T1 | C |  | log Fixed Bid Price | All |  | reference | ✓ |  | 5.603 |  |  |  |  | Table A7, col log Fixed Bid Price All (4), row Treatment |
| T1 | T1 | C | log Fixed Bid Price | All |  | main | ✓ |  |  |  | -0.033 | 0.124 |  | Table A7, col log Fixed Bid Price All (4), row Treatment |
| T1 | C |  | log Fixed Bid Price | Top 25% Earners |  | reference | ✓ |  | 6.357 |  |  |  |  | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment |
| T1 | T1 | C | log Fixed Bid Price | Top 25% Earners |  | main | ✓ |  |  |  | -0.095 | 0.215 |  | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment |
| T1 | C |  | log Fixed Bid Price | Bottom 75% Earners |  | reference | ✓ |  | 5.329 |  |  |  |  | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment |
| T1 | T1 | C | log Fixed Bid Price | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.022 | 0.148 |  | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment |
| T1 | C |  | log Hourly Bid Price | All |  | reference | ✓ |  | 3.118 |  |  |  |  | Table A7, col log Hourly Bid Price All (7), row Treatment |
| T1 | T1 | C | log Hourly Bid Price | All |  | main | ✓ |  |  |  | -0.023 | 0.027 |  | Table A7, col log Hourly Bid Price All (7), row Treatment |
| T1 | C |  | log Hourly Bid Price | Top 25% Earners |  | reference | ✓ |  | 3.595 |  |  |  |  | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment |
| T1 | T1 | C | log Hourly Bid Price | Top 25% Earners |  | main | ✓ |  |  |  | -0.004 | 0.032 |  | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment |
| T1 | C |  | log Hourly Bid Price | Bottom 75% Earners |  | reference | ✓ |  | 2.939 |  |  |  |  | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment |
| T1 | T1 | C | log Hourly Bid Price | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.030 | 0.035 |  | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment |
| T1 | C |  | Likelihood of having a feedback in a month | All |  | reference | ✓ |  | 0.197 |  |  |  |  | Table A8, col If Rating All (1), row Treatment |
| T1 | T1 | C | Likelihood of having a feedback in a month | All |  | main | ✓ |  |  |  | 0.019 | 0.019 |  | Table A8, col If Rating All (1), row Treatment |
| T1 | C |  | Likelihood of having a feedback in a month | Top 25% Earners |  | reference | ✓ |  | 0.35 |  |  |  |  | Table A8, col If Rating Top 25% (2), row Treatment |
| T1 | T1 | C | Likelihood of having a feedback in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.062 | 0.043 |  | Table A8, col If Rating Top 25% (2), row Treatment |
| T1 | C |  | Likelihood of having a feedback in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.148 |  |  |  |  | Table A8, col If Rating Bottom 75% (3), row Treatment |
| T1 | T1 | C | Likelihood of having a feedback in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.008 | 0.02 |  | Table A8, col If Rating Bottom 75% (3), row Treatment |
| T1 | C |  | Likelihood of having an hourly feedback in a month | All |  | reference | ✓ |  | 0.105 |  |  |  |  | Table A8, col If Hourly Rating All (4), row Treatment |
| T1 | T1 | C | Likelihood of having an hourly feedback in a month | All |  | main | ✓ |  |  |  | 0.020 | 0.014 |  | Table A8, col If Hourly Rating All (4), row Treatment |
| T1 | C |  | Likelihood of having an hourly feedback in a month | Top 25% Earners |  | reference | ✓ |  | 0.198 |  |  |  |  | Table A8, col If Hourly Rating Top 25% (5), row Treatment |
| T1 | T1 | C | Likelihood of having an hourly feedback in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.069 ∗∗ | 0.034 | ** | Table A8, col If Hourly Rating Top 25% (5), row Treatment |
| T1 | C |  | Likelihood of having an hourly feedback in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.075 |  |  |  |  | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment |
| T1 | T1 | C | Likelihood of having an hourly feedback in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.007 | 0.015 |  | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment |
| T1 | C |  | Likelihood of having a fixed feedback in a month | All |  | reference | ✓ |  | 0.134 |  |  |  |  | Table A8, col If Fixed Rating All (7), row Treatment |
| T1 | T1 | C | Likelihood of having a fixed feedback in a month | All |  | main | ✓ |  |  |  | 0.013 | 0.015 |  | Table A8, col If Fixed Rating All (7), row Treatment |
| T1 | C |  | Likelihood of having a fixed feedback in a month | Top 25% Earners |  | reference | ✓ |  | 0.245 |  |  |  |  | Table A8, col If Fixed Rating Top 25% (8), row Treatment |
| T1 | T1 | C | Likelihood of having a fixed feedback in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.022 | 0.037 |  | Table A8, col If Fixed Rating Top 25% (8), row Treatment |
| T1 | C |  | Likelihood of having a fixed feedback in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.098 |  |  |  |  | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment |
| T1 | T1 | C | Likelihood of having a fixed feedback in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.012 | 0.016 |  | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment |
| T1 | C |  | Hourly rate bid | interaction with Pre Earnings |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Earnings |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Earnings |  | main | ✓ |  |  |  | -0.010∗∗∗ | 0.003 | *** | Table A3, col Hourly bid, row Pre Earnings |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Earnings |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Earnings |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Earnings |  | main | ✓ |  |  |  | 0.026∗ | 0.012 | * | Table A3, col Relative bid, row Pre Earnings |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Earnings |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Earnings |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Earnings |  | main | ✓ |  |  |  | 0.001∗∗ | 0.0 | ** | Table A3, col Rating Share, row Pre Earnings |
| T1 | C |  | Hourly rate bid | interaction with Pre Expertise Level |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Expertise Level |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Expertise Level |  | main | ✓ |  |  |  | -2.712 | 5.285 |  | Table A3, col Hourly bid, row Pre Expertise Level |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Expertise Level |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Expertise Level |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Expertise Level |  | main | ✓ |  |  |  | -9.226 ∗ | 4.523 | * | Table A3, col Relative bid, row Pre Expertise Level |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Expertise Level |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Expertise Level |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Expertise Level |  | main | ✓ |  |  |  | -0.324 | 0.32 |  | Table A3, col Rating Share, row Pre Expertise Level |
| T1 | C |  | Hourly rate bid | interaction with Pre Fixed Job Percent |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Fixed Job Percent |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Fixed Job Percent |  | main | ✓ |  |  |  | -4.445 | 5.759 |  | Table A3, col Hourly bid, row Pre Fixed Job Percent |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Fixed Job Percent |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Fixed Job Percent |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Fixed Job Percent |  | main | ✓ |  |  |  | -8.084 | 7.103 |  | Table A3, col Relative bid, row Pre Fixed Job Percent |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Fixed Job Percent |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Fixed Job Percent |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Fixed Job Percent |  | main | ✓ |  |  |  | 0.333 | 0.378 |  | Table A3, col Rating Share, row Pre Fixed Job Percent |
| T1 | C |  | Hourly rate bid | interaction with Pre Word Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Word Frequency |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Word Frequency |  | main | ✓ |  |  |  | -0.831 | 2.081 |  | Table A3, col Hourly bid, row Pre Word Frequency |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Word Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Word Frequency |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Word Frequency |  | main | ✓ |  |  |  | -1.438 | 1.85 |  | Table A3, col Relative bid, row Pre Word Frequency |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Word Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Word Frequency |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Word Frequency |  | main | ✓ |  |  |  | 0.138 | 0.106 |  | Table A3, col Rating Share, row Pre Word Frequency |
| T1 | C |  | Hourly rate bid | interaction with Pre AI Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre AI Proficiency |
| T1 | T1 | C | Hourly rate bid | interaction with Pre AI Proficiency |  | main | ✓ |  |  |  | 1.180 | 1.425 |  | Table A3, col Hourly bid, row Pre AI Proficiency |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre AI Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre AI Proficiency |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre AI Proficiency |  | main | ✓ |  |  |  | -0.437 | 1.274 |  | Table A3, col Relative bid, row Pre AI Proficiency |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre AI Proficiency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre AI Proficiency |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre AI Proficiency |  | main | ✓ |  |  |  | -0.059 | 0.073 |  | Table A3, col Rating Share, row Pre AI Proficiency |
| T1 | C |  | Hourly rate bid | interaction with Pre AI Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre AI Frequency |
| T1 | T1 | C | Hourly rate bid | interaction with Pre AI Frequency |  | main | ✓ |  |  |  | 0.409 | 1.118 |  | Table A3, col Hourly bid, row Pre AI Frequency |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre AI Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre AI Frequency |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre AI Frequency |  | main | ✓ |  |  |  | -0.627 | 1.329 |  | Table A3, col Relative bid, row Pre AI Frequency |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre AI Frequency |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre AI Frequency |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre AI Frequency |  | main | ✓ |  |  |  | 0.085 | 0.076 |  | Table A3, col Rating Share, row Pre AI Frequency |
| T1 | C |  | Hourly rate bid | interaction with Pre Upwork Membership |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Upwork Membership |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Upwork Membership |  | main | ✓ |  |  |  | -5.142 | 3.012 |  | Table A3, col Hourly bid, row Pre Upwork Membership |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Upwork Membership |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Upwork Membership |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Upwork Membership |  | main | ✓ |  |  |  | -2.232 | 2.763 |  | Table A3, col Relative bid, row Pre Upwork Membership |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Upwork Membership |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Upwork Membership |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Upwork Membership |  | main | ✓ |  |  |  | 0.113 | 0.157 |  | Table A3, col Rating Share, row Pre Upwork Membership |
| T1 | C |  | Hourly rate bid | interaction with Pre Profile Hourly Rate |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Profile Hourly Rate |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Profile Hourly Rate |  | main | ✓ |  |  |  | 0.012 | 0.013 |  | Table A3, col Hourly bid, row Pre Profile Hourly Rate |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Profile Hourly Rate |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Profile Hourly Rate |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Profile Hourly Rate |  | main | ✓ |  |  |  | -0.011 | 0.05 |  | Table A3, col Relative bid, row Pre Profile Hourly Rate |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Profile Hourly Rate |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Profile Hourly Rate |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Profile Hourly Rate |  | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table A3, col Rating Share, row Pre Profile Hourly Rate |
| T1 | C |  | Hourly rate bid | interaction with Pre Tenure |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Tenure |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Tenure |  | main | ✓ |  |  |  | 0.036 | 0.054 |  | Table A3, col Hourly bid, row Pre Tenure |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Tenure |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Tenure |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Tenure |  | main | ✓ |  |  |  | 0.007 | 0.05 |  | Table A3, col Relative bid, row Pre Tenure |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Tenure |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Tenure |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Tenure |  | main | ✓ |  |  |  | 0.000 | 0.003 |  | Table A3, col Rating Share, row Pre Tenure |
| T1 | C |  | Hourly rate bid | interaction with Pre Nbr Jobs |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Nbr Jobs |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Nbr Jobs |  | main | ✓ |  |  |  | 0.750* | 0.342 |  | Table A3, col Hourly bid, row Pre Nbr Jobs |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Nbr Jobs |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Nbr Jobs |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Nbr Jobs |  | main | ✓ |  |  |  | -0.677 | 0.583 |  | Table A3, col Relative bid, row Pre Nbr Jobs |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Nbr Jobs |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Nbr Jobs |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Nbr Jobs |  | main | ✓ |  |  |  | -0.019 | 0.027 |  | Table A3, col Rating Share, row Pre Nbr Jobs |
| T1 | C |  | Hourly rate bid | interaction with Pre Hourly Average Duration |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Hourly Average Duration |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Hourly Average Duration |  | main | ✓ |  |  |  | 1.039 | 3.416 |  | Table A3, col Hourly bid, row Pre Hourly Average Duration |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Hourly Average Duration |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Hourly Average Duration |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Hourly Average Duration |  | main | ✓ |  |  |  | -2.238 | 2.985 |  | Table A3, col Relative bid, row Pre Hourly Average Duration |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Hourly Average Duration |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Hourly Average Duration |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Hourly Average Duration |  | main | ✓ |  |  |  | -0.129 | 0.189 |  | Table A3, col Rating Share, row Pre Hourly Average Duration |
| T1 | C |  | Hourly rate bid | interaction with Pre Win Prob |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Hourly bid, row Pre Win Prob |
| T1 | T1 | C | Hourly rate bid | interaction with Pre Win Prob |  | main | ✓ |  |  |  | -9.200 | 14.457 |  | Table A3, col Hourly bid, row Pre Win Prob |
| T1 | C |  | Relative bid compared to median bid | interaction with Pre Win Prob |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Relative bid, row Pre Win Prob |
| T1 | T1 | C | Relative bid compared to median bid | interaction with Pre Win Prob |  | main | ✓ |  |  |  | 24.337 | 15.237 |  | Table A3, col Relative bid, row Pre Win Prob |
| T1 | C |  | Share of completed jobs that received a client rating | interaction with Pre Win Prob |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Rating Share, row Pre Win Prob |
| T1 | T1 | C | Share of completed jobs that received a client rating | interaction with Pre Win Prob |  | main | ✓ |  |  |  | 1.407 | 1.02 |  | Table A3, col Rating Share, row Pre Win Prob |

### Checks: 55 failing, 323 warnings

- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 6): "For hourly contracts, freelancers are compensated based on an hourly rate... For fixed-price contracts, freelancers are "
- **fail** `tasks[0].results[15].stats` quote_not_found: quote not found in the PDF text (p. 14): "0.047 ∗ | increased the share of their bids on fixed-price contracts by 4.7 percentage points (p < 0.1)"
- **fail** `tasks[0].results[16].stats` quote_not_found: quote not found in the PDF text (p. 14): "0.047 ∗ | increased the share of their bids on fixed-price contracts by 4.7 percentage points (p < 0.1)"
- **fail** `tasks[0].results[16].effect` quote_not_found: quote not found in the PDF text (p. 14): "0.047 ∗ | increased the share of their bids on fixed-price contracts by 4.7 percentage points (p < 0.1)"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 8.822 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 19.179 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 5.501 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 0.062 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.078 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.381 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.282 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.417 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 1057.59 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 1457.729 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 912.085 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 2.658 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 2.99 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 2.539 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 31.31 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 46.861 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 25.479 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 26.996 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 35.348 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 23.39 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 4.553 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 8.847 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 2.698 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 2.292 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 4.995 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 1.425 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 0.338 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 0.29 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 0.368 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 0.338 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.29 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 0.368 does not appear in its quote
- **fail** `tasks[0].results[180].stats:mean` number_not_in_quote: mean = 1.419 does not appear in its quote
- **fail** `tasks[0].results[182].stats:mean` number_not_in_quote: mean = 2.137 does not appear in its quote
- **fail** `tasks[0].results[184].stats:mean` number_not_in_quote: mean = 1.189 does not appear in its quote
- **fail** `tasks[0].results[186].stats:mean` number_not_in_quote: mean = 5.603 does not appear in its quote
- **fail** `tasks[0].results[188].stats:mean` number_not_in_quote: mean = 6.357 does not appear in its quote
- **fail** `tasks[0].results[190].stats:mean` number_not_in_quote: mean = 5.329 does not appear in its quote
- **fail** `tasks[0].results[192].stats:mean` number_not_in_quote: mean = 3.118 does not appear in its quote
- **fail** `tasks[0].results[194].stats:mean` number_not_in_quote: mean = 3.595 does not appear in its quote
- **fail** `tasks[0].results[196].stats:mean` number_not_in_quote: mean = 2.939 does not appear in its quote
- **fail** `tasks[0].results[198].stats:mean` number_not_in_quote: mean = 0.197 does not appear in its quote
- **fail** `tasks[0].results[200].stats:mean` number_not_in_quote: mean = 0.35 does not appear in its quote
- **fail** `tasks[0].results[202].stats:mean` number_not_in_quote: mean = 0.148 does not appear in its quote
- **fail** `tasks[0].results[204].stats:mean` number_not_in_quote: mean = 0.105 does not appear in its quote
- **fail** `tasks[0].results[206].stats:mean` number_not_in_quote: mean = 0.198 does not appear in its quote
- **fail** `tasks[0].results[208].stats:mean` number_not_in_quote: mean = 0.075 does not appear in its quote
- **fail** `tasks[0].results[210].stats:mean` number_not_in_quote: mean = 0.134 does not appear in its quote
- **fail** `tasks[0].results[212].stats:mean` number_not_in_quote: mean = 0.245 does not appear in its quote
- **fail** `tasks[0].results[214].stats:mean` number_not_in_quote: mean = 0.098 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 647 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.955 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 2.902 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 485 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.825 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 570 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 154 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 416 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 570 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 154 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 416 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 515 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 306.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 140 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 814.539 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 375 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 294.239 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 503 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.163 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.049 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.274 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.074 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 366 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.198 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 482 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.956 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.797 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 1.785 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 1.334 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 334 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 1.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.973 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 482 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 1.281 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 1.212 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 2.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 2.073 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 334 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 1.567 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 1.413 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 541 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 1.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 1.102 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 151 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 2.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 1.999 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 35 of 35
- estimands: 137 in both runs, 0 only here, 0 only in r2
- estimates: 153 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 30 agree, 2 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.data_source`: 3 readings, no majority: ('experimental_data', 'online_freelancing_data') (1), ('experimental_data', 'online_freelancing_data', 'worker_household_survey') (1), ('online_freelancing_data', 'worker_household_survey') (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality',) (1), ('productivity',) (1), ('inequality', 'productivity') (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 43 (1)
