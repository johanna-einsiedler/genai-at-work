# Split extraction, a trial — The Impact of Generative AI on Freelancer Job Preferences and Bidding Behaviors: Evidence from a Randomized Field Experiment (14a74f8e91de)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 204,904 input and 156,947 output tokens, about $2.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Upwork freelancing | Freelancers applying for and completing jobs on Upwork.com over a 6-month post-treatment period. | Freelancers on Upwork in administrative support, writing, and sales and marketing | p. 2 ✓ “we compile a dataset on job applications (including prices bid) and contracted projects from Upwork’s telemetry database.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No access to Microsoft 365 Copilot provided by the researchers. | Freelancers in the control group | 346 | p. 8 ✓ “we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” | p. 8 ✗ “We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on their usage of other AI tools” |
| T1 | T1 |  |  | M365 Copilot | Access to Microsoft 365 Copilot licenses valid for 6 months. | Freelancers in the treatment group | 301 | p. 8 ✓ “we randomly assigned 301 of the 647 freelancers to the treatment group and the remaining 346 to the control group.” | p. 8 ✓ “The treatment group received access to Microsoft 365 Copilot in October 2023, which they were told would remain active for at least 6 months.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Number of bids submitted | count | up | behaviour |  | other | worker | Platform telemetry database | p. 13 ✓ “we do not find an effect, either overall or by pre-experiment earnings, on the total number of applications a freelancer submits” |
| O2 | Share of applications resulting in a hire | share | up | labour_market |  | employment_hiring | worker | Platform telemetry database | p. 13 ✓ “The effect on the success rate of their applications is unclear.” |
| O3 | Share of applications for fixed-price jobs | share | neutral | behaviour |  | task_shift | worker | Platform telemetry database | p. 13 ✓ “treated freelancers who were previously in the top 25% of earners increased the share of their bids on 11 Results using log-transformed” |
| O4 | Bid price for fixed-price jobs | USD | neutral | behaviour |  | wages_earnings | worker | Platform telemetry database | p. 14 ✓ “For applications to fixed jobs, Table 2 shows the analysis of the bid price and proposed completion time that freelancers submit.” |
| O5 | Proposed completion time for fixed-price jobs | months | down | behaviour |  | other | worker | Platform telemetry database | p. 14 ✓ “-earning freelancers (Column 5) with Copilot access submitted bids with expected durations that are 0.598 months shorter on average” |
| O6 | Median hourly rate bid by other freelancers on the same job | USD | neutral | behaviour |  | other | worker | Platform telemetry database | p. 15 ✓ “Column (1) shows no change overall in the median of hourly rate by other freelancers applying to a job.” |
| O7 | Normalized difference between own bid and median bid | ratio | neutral | behaviour |  | wages_earnings | worker | Platform telemetry database | p. 10 ✓ “calculated as the difference between the freelancer’s price bid and the median bid price by all freelancers on the job, normalized by the median bid.” |
| O8 | Hourly rate bid on hourly jobs | USD | neutral | behaviour |  | wages_earnings | worker | Platform telemetry database | p. 10 ✓ “For hourly jobs, we observe the bid hourly wage. For all jobs, we also observe the median price bid” |
| O9 | Normalized monthly earnings | asinh(USD) | up | labour_market |  | wages_earnings | worker | Platform telemetry database | p. 11 ✓ “we use the inverse hyperbolic sine (asinh) transformation that’s defined at zero and negative values and behaves like a log” |
| O10 | Share of completed jobs with a client rating | share | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 11 ✓ “we look at both the average client rating a freelancer receives and the share of completed jobs that received a client rating.” |
| O11 | Share of hourly jobs with a client rating | share | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 17 ✓ “Treated high-earners receive significantly more ratings on hourly jobs, as shown in Column (8), supporting our hypothesis” |
| O12 | Number of fixed-price proposals | count | up | behaviour |  | other | worker | Platform telemetry database | p. 31 ✓ “Table A5 Null results ... Number of fixed-price proposals; Number of fixed-price proposals (SE); Observations” |
| O13 | Fixed-price-job hiring success rate | share | up | labour_market |  | employment_hiring | worker | Platform telemetry database | p. 31 ✗ “Fixed-price-job hiring success rate; Fixed-price-job hiring success rate (SE); Observations; R-squared; Hourly-job hiring success rate” |
| O14 | Hourly-job hiring success rate | share | up | labour_market |  | employment_hiring | worker | Platform telemetry database | p. 31 ✗ “Hourly-job hiring success rate; Hourly-job hiring success rate (SE); Observations; R-squared; Number of new jobs” |
| O15 | Number of new contracts | count | up | performance | output_count | productivity_time | worker | Platform telemetry database | p. 31 ✗ “Number of new jobs; Number of new jobs (SE); Observations; R-squared; Number of new fixed-price jobs” |
| O16 | Number of new fixed-price jobs | count | up | performance | output_count | productivity_time | worker | Platform telemetry database | p. 31 ✗ “Number of new fixed-price jobs; Number of new fixed-price jobs (SE); Observations; R-squared; Number of new hourly jobs” |
| O17 | Number of new hourly jobs | count | up | performance | output_count | productivity_time | worker | Platform telemetry database | p. 31 ✗ “Number of new hourly jobs; Number of new hourly jobs (SE); Observations; R-squared; Monthly earnings” |
| O18 | Monthly earnings | USD | up | labour_market |  | wages_earnings | worker | Platform telemetry database | p. 31 ✗ “Monthly earnings; Monthly earnings (SE); Observations; R-squared; Fixed-price job earnings; Fixed-price job earnings (SE);” |
| O19 | Earnings from fixed-price jobs | USD | up | labour_market |  | wages_earnings | worker | Platform telemetry database | p. 31 ✗ “Fixed-price job earnings; Fixed-price job earnings (SE); Observations; R-squared; Normalized monthly earnings” |
| O20 | Normalized earnings from fixed-price jobs | asinh(USD) | up | labour_market |  | wages_earnings | worker | Platform telemetry database | p. 31 ✗ “Normalized fixed-price job earnings; Normalized fixed-price job earnings (SE); Observations; R-squared” |
| O21 | Normalized earnings from hourly jobs | asinh(USD) | up | labour_market |  | wages_earnings | worker | Platform telemetry database | p. 31 ✗ “Normalized hourly-job earnings; Normalized hourly-job earnings (SE); Observations; R-squared; Median completion time” |
| O22 | Median completion time for fixed-price jobs | months | down | behaviour |  | other | worker | Platform telemetry database | p. 31 ✗ “Median completion time for fixed-price jobs; Median completion time for fixed-price jobs (SE); Observations” |
| O23 | Relative proposed completion time for fixed-price jobs | ratio | down | behaviour |  | other | worker | Platform telemetry database | p. 31 ✗ “Relative fixed-price job completion time bid; Relative fixed-price job completion time bid (SE); Observations” |
| O24 | Average client rating score | score | up | performance | rating | productivity_quality | output | Platform telemetry database | p. 32 ✓ “Table A6 Null Results on Ratings ... Overall ratings; Overall ratings (SE); Observations; R-squared” |
| O25 | Client ratings on fixed-price jobs | score | up | performance | rating | productivity_quality | output | Platform telemetry database | p. 32 ✗ “Fixed-price job ratings; Fixed-price job ratings (SE); Observations; R-squared; Share of fixed-price ratings” |
| O26 | Share of fixed-price contracts rated | share | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 32 ✗ “Share of fixed-price ratings; Share of fixed-price ratings (SE); Observations; R-squared; Hourly-job rating” |
| O27 | Client ratings on hourly jobs | score | up | performance | rating | productivity_quality | output | Platform telemetry database | p. 32 ✗ “Share of fixed-price ratings (SE); Observations; R-squared; Hourly-job rating; Hourly-job rating (SE); Observations;” |
| O28 | Log of number of bids | log(count) | up | behaviour |  | other | worker | Platform telemetry database | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log” |
| O29 | Log of bid price for fixed-price jobs | log(USD) | neutral | behaviour |  | wages_earnings | worker | Platform telemetry database | p. 32 ✓ “log Fixed Bid Price All (4) \| log Fixed Bid Price Top 25% (5)” |
| O30 | Log of bid hourly rate | log(USD) | neutral | behaviour |  | wages_earnings | worker | Platform telemetry database | p. 32 ✓ “log Hourly Bid Price All (7) \| log Hourly Bid Price Top 25% (8)” |
| O31 | Average likelihood of having any feedback in a month | probability | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 32 ✓ “Table A8 Effects on Earnings and Ratings ... If Rating All (1) \| If Rating Top” |
| O32 | Average likelihood of having feedback on an hourly job in a month | probability | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 32 ✓ “If Hourly Rating All (4) \| If Hourly Rating Top 25% (5) \| If Hourly Rating Bottom 75%” |
| O33 | Average likelihood of having feedback on a fixed-price job in a month | probability | up | performance | pass_rate | productivity_quality | output | Platform telemetry database | p. 32 ✓ “If Fixed Rating All (7) \| If Fixed Rating Top 25% (8) \| If Fixed Rating Bottom 75%” |
| O34 | Usage frequency of other generative AI tools | frequency | neutral | behaviour |  | adoption_usage | worker | Post-experiment survey | p. 12 ✓ “treated freelancers reported using other generative AI tools less frequently than those in the control group as shown in Appendix Figure A3” |
| O35 | Copilot usage | share | up | behaviour |  | adoption_usage | worker | Post-experiment survey | p. 12 ✓ “a Randomized Field Experiment of Copilot usage frequency within the treated group as well as a comparison on usage between the treated and control groups” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted | p. 14 ✓ “Table 1 Effects on Applications Dependent Variable: Nbr Bids” |
| E2 | T1 | T1 vs C | O1 | Top 25% Earners |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted, for Top 25% Earners | p. 14 ✓ “Table 1 Effects on Applications Dependent Variable: Nbr Bids Win Prob Fixed Percent” |
| E3 | T1 | T1 vs C | O1 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted, for Bottom 75% Earners | p. 14 ✓ “Table 1 Effects on Applications columns: Dependent Variable: \| Nbr Bids Bottom 75% (3)” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire | p. 14 ✓ “Table 1 Effects on Applications Dependent Variable: Nbr Bids Win Prob” |
| E5 | T1 | T1 vs C | O2 | Top 25% Earners |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire, for Top 25% Earners | p. 14 ✓ “Table 1 Effects on Applications Dependent Variable: Nbr Bids Win Prob Fixed Percent” |
| E6 | T1 | T1 vs C | O2 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1 | In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire, for Bottom 75% Earners | p. 14 ✓ “Table 1 Effects on Applications columns: Dependent Variable: \| Win Prob Bottom 75% (6)” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs | p. 14 ✓ “Table 1 Effects on Applications Dependent Variable: Nbr Bids Win Prob Fixed Percent All” |
| E8 | T1 | T1 vs C | O3 | Top 25% Earners |  | ai_vs_no_ai |  | Table 1, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs, for Top 25% Earners | p. 14 ✓ “Table 1 Effects on Applications columns: Dependent Variable: \| Fixed Percent Top 25% (8)” |
| E9 | T1 | T1 vs C | O3 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 1, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs, for Bottom 75% Earners | p. 14 ✓ “Table 1 Effects on Applications columns: Dependent Variable: \| Fixed Percent Bottom 75% (9)” |
| E10 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion Time All” |
| E11 | T1 | T1 vs C | O4 | Top 25% Earners |  | ai_vs_no_ai |  | Table 2 | In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs, for Top 25% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion” |
| E12 | T1 | T1 vs C | O4 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 2 | In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs, for Bottom 75% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion Time All Top” |
| E13 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion Time All” |
| E14 | T1 | T1 vs C | O5 | Top 25% Earners |  | ai_vs_no_ai |  | Table 2, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs, for Top 25% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion Time All Top 25” |
| E15 | T1 | T1 vs C | O5 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 2, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs, for Bottom 75% Earners | p. 15 ✓ “Table 2 Effects on Fixed-Price Applications Dependent Variable: Bid Price Completion Time All Top 25% Bottom” |
| E16 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly” |
| E17 | T1 | T1 vs C | O6 | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job, for Top 25% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly” |
| E18 | T1 | T1 vs C | O6 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job, for Bottom 75% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly Rate” |
| E19 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly” |
| E20 | T1 | T1 vs C | O7 | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid, for Top 25% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly Rate” |
| E21 | T1 | T1 vs C | O7 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid, for Bottom 75% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications Dependent Variable: Median Bid Relative Bid Hourly Rate” |
| E22 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications columns: Dependent Variable: \| Hourly Rate All (7)” |
| E23 | T1 | T1 vs C | O8 | Top 25% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs, for Top 25% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications columns: Dependent Variable: \| Hourly Rate Top 25% (8)” |
| E24 | T1 | T1 vs C | O8 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 3, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs, for Bottom 75% Earners | p. 15 ✓ “Table 3 Effects on Hourly-Job Applications columns: Dependent Variable: \| Hourly Rate Bottom 75% (9)” |
| E25 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 4, Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings | p. 18 ✓ “Table 4 Effects on Earnings and Ratings Dependent Variable: Norm Monthly Earnings Overall” |
| E26 | T1 | T1 vs C | O9 | Top 25% Earners |  | ai_vs_no_ai |  | Table 4, Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings, for Top 25% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings Dependent Variable: Norm Monthly Earnings Overall Rating” |
| E27 | T1 | T1 vs C | O9 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4, Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings, for Bottom 75% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings Dependent Variable: Norm Monthly Earnings Overall Rating” |
| E28 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 4, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating | p. 18 ✓ “Table 4 Effects on Earnings and Ratings columns: Dependent Variable: \| Overall Rating Share All (4)” |
| E29 | T1 | T1 vs C | O10 | Top 25% Earners |  | ai_vs_no_ai |  | Table 4, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating, for Top 25% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings Dependent Variable: Norm Monthly Earnings Overall Rating Share” |
| E30 | T1 | T1 vs C | O10 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4, Table A4 | In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating, for Bottom 75% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings columns: Dependent Variable: \| Overall Rating Share Bottom 75% (6)” |
| E31 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 4 | In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating | p. 18 ✓ “Table 4 Effects on Earnings and Ratings columns: Dependent Variable: \| Hourly Rating Share All (7)” |
| E32 | T1 | T1 vs C | O11 | Top 25% Earners |  | ai_vs_no_ai |  | Table 4 | In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating, for Top 25% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings columns: Dependent Variable: \| Hourly Rating Share Top 25% (8)” |
| E33 | T1 | T1 vs C | O11 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table 4 | In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating, for Bottom 75% Earners | p. 18 ✓ “Table 4 Effects on Earnings and Ratings columns: Dependent Variable: \| Hourly Rating Share Bottom 75% (9)” |
| E34 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals | p. 31 ✓ “Table A5 Null results ... Number of fixed-price proposals All” |
| E35 | T1 | T1 vs C | O12 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Number of fixed-price proposals Top 25% Earners” |
| E36 | T1 | T1 vs C | O12 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Number of fixed-price proposals Bottom 75% Earners” |
| E37 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate | p. 31 ✓ “Table A5 Null results ... Fixed-price-job hiring success rate All” |
| E38 | T1 | T1 vs C | O13 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Fixed-price-job hiring success rate Top 25% Earners” |
| E39 | T1 | T1 vs C | O13 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Fixed-price-job hiring success rate Bottom 75% Earners” |
| E40 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate | p. 31 ✓ “Table A5 Null results ... Hourly-job hiring success rate All” |
| E41 | T1 | T1 vs C | O14 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Hourly-job hiring success rate Top 25% Earners” |
| E42 | T1 | T1 vs C | O14 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Hourly-job hiring success rate Bottom 75% Earners” |
| E43 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new contracts | p. 31 ✓ “Table A5 Null results ... Number of new jobs All” |
| E44 | T1 | T1 vs C | O15 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new contracts, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Number of new jobs Top 25% Earners” |
| E45 | T1 | T1 vs C | O15 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new contracts, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Number of new jobs Bottom 75% Earners” |
| E46 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs | p. 31 ✓ “Table A5 Null results ... Number of new fixed-price jobs All” |
| E47 | T1 | T1 vs C | O16 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Number of new fixed-price jobs Top 25% Earners” |
| E48 | T1 | T1 vs C | O16 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Number of new fixed-price jobs Bottom 75% Earners” |
| E49 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs | p. 31 ✓ “Table A5 Null results ... Number of new hourly jobs All” |
| E50 | T1 | T1 vs C | O17 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Number of new hourly jobs Top 25% Earners” |
| E51 | T1 | T1 vs C | O17 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Number of new hourly jobs Bottom 75% Earners” |
| E52 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Monthly earnings | p. 31 ✓ “Table A5 Null results ... Monthly earnings All” |
| E53 | T1 | T1 vs C | O18 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Monthly earnings, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Monthly earnings Top 25% Earners” |
| E54 | T1 | T1 vs C | O18 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Monthly earnings, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Monthly earnings Bottom 75% Earners” |
| E55 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs | p. 31 ✓ “Table A5 Null results ... Fixed-price job earnings All” |
| E56 | T1 | T1 vs C | O19 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Fixed-price job earnings Top 25% Earners” |
| E57 | T1 | T1 vs C | O19 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Fixed-price job earnings Bottom 75% Earners” |
| E58 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs | p. 31 ✓ “Table A5 Null results ... Normalized fixed-price job earnings All” |
| E59 | T1 | T1 vs C | O20 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Normalized fixed-price job earnings Top 25% Earners” |
| E60 | T1 | T1 vs C | O20 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Normalized fixed-price job earnings Bottom 75% Earners” |
| E61 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs | p. 31 ✓ “Table A5 Null results ... Normalized hourly-job earnings All” |
| E62 | T1 | T1 vs C | O21 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Normalized hourly-job earnings Top 25% Earners” |
| E63 | T1 | T1 vs C | O21 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Normalized hourly-job earnings Bottom 75% Earners” |
| E64 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs | p. 31 ✓ “Table A5 Null results ... Median completion time for fixed-price jobs All” |
| E65 | T1 | T1 vs C | O22 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Median completion time for fixed-price jobs Top 25% Earners” |
| E66 | T1 | T1 vs C | O22 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Median completion time for fixed-price jobs Bottom 75% Earners” |
| E67 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs | p. 31 ✓ “Table A5 Null results ... Relative fixed-price job completion time bid All” |
| E68 | T1 | T1 vs C | O23 | Top 25% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs, for Top 25% Earners | p. 31 ✓ “Table A5 Null results ... Relative fixed-price job completion time bid Top 25% Earners” |
| E69 | T1 | T1 vs C | O23 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A5 | In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs, for Bottom 75% Earners | p. 31 ✓ “Table A5 Null results ... Relative fixed-price job completion time bid Bottom 75% Earners” |
| E70 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Average client rating score | p. 32 ✓ “Table A6 Null Results on Ratings ... Overall ratings All” |
| E71 | T1 | T1 vs C | O24 | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Average client rating score, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Overall ratings Top 25% Earners” |
| E72 | T1 | T1 vs C | O24 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Average client rating score, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Overall ratings Bottom 75% Earners” |
| E73 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs | p. 32 ✓ “Table A6 Null Results on Ratings ... Fixed-price job ratings All” |
| E74 | T1 | T1 vs C | O25 | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Fixed-price job ratings Top 25% Earners” |
| E75 | T1 | T1 vs C | O25 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Fixed-price job ratings Bottom 75% Earners” |
| E76 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated | p. 32 ✓ “Table A6 Null Results on Ratings ... Share of fixed-price ratings All” |
| E77 | T1 | T1 vs C | O26 | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Share of fixed-price ratings Top 25% Earners” |
| E78 | T1 | T1 vs C | O26 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Share of fixed-price ratings Bottom 75% Earners” |
| E79 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs | p. 32 ✓ “Table A6 Null Results on Ratings ... Hourly-job rating All” |
| E80 | T1 | T1 vs C | O27 | Top 25% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs, for Top 25% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Hourly-job rating Top 25% Earners” |
| E81 | T1 | T1 vs C | O27 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A6 | In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs, for Bottom 75% Earners | p. 32 ✓ “Table A6 Null Results on Ratings ... Hourly-job rating Bottom 75% Earners” |
| E82 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of number of bids | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log” |
| E83 | T1 | T1 vs C | O28 | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of number of bids, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log Fixed Bid Price” |
| E84 | T1 | T1 vs C | O28 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of number of bids, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures columns: Dependent Variable: \| log Nbr Bids Bottom 75% (3)” |
| E85 | T1 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log Fixed Bid Price log” |
| E86 | T1 | T1 vs C | O29 | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log Fixed Bid Price log” |
| E87 | T1 | T1 vs C | O29 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures columns: Dependent Variable: \| log Fixed Bid Price Bottom 75% (6)” |
| E88 | T1 | T1 vs C | O30 | full sample |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate | p. 32 ✓ “Table A7 Effects on Logged Measures Dependent Variable: log Nbr Bids log Fixed Bid Price log” |
| E89 | T1 | T1 vs C | O30 | Top 25% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate, for Top 25% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures columns: Dependent Variable: \| log Hourly Bid Price Top 25% (8)” |
| E90 | T1 | T1 vs C | O30 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A7 | In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate, for Bottom 75% Earners | p. 32 ✓ “Table A7 Effects on Logged Measures columns: Dependent Variable: \| log Hourly Bid Price Bottom 75% (9)” |
| E91 | T1 | T1 vs C | O31 | full sample |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating” |
| E92 | T1 | T1 vs C | O31 | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating” |
| E93 | T1 | T1 vs C | O31 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating” |
| E94 | T1 | T1 vs C | O32 | full sample |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating” |
| E95 | T1 | T1 vs C | O32 | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating If Fixed Rating” |
| E96 | T1 | T1 vs C | O32 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating If Fixed Rating” |
| E97 | T1 | T1 vs C | O33 | full sample |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month | p. 32 ✓ “Table A8 Effects on Earnings and Ratings Dependent Variable: If Rating If Hourly Rating” |
| E98 | T1 | T1 vs C | O33 | Top 25% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month, for Top 25% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings columns: Dependent Variable: \| If Fixed Rating Top 25% (8)” |
| E99 | T1 | T1 vs C | O33 | Bottom 75% Earners |  | ai_vs_no_ai |  | Table A8 | In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month, for Bottom 75% Earners | p. 32 ✓ “Table A8 Effects on Earnings and Ratings columns: Dependent Variable: \| If Fixed Rating Bottom 75% (9)” |
| E100 | T1 | T1 vs C | O34 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Upwork freelancing, M365 Copilot versus Control on Usage frequency of other generative AI tools | p. 29 ✓ “Figure A3 Usage Frequency of Other generative AI Tools after the Experiment” |
| E101 | T1 | T1 vs C | O35 | full sample |  | ai_vs_no_ai |  | Figure A2 | In Upwork freelancing, M365 Copilot versus Control on Copilot usage | p. 28 ✓ “Figure A2 MS365 Copilot Usage — Describes the usage frequency of the generative AI tool and Copilot usage.” |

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

### E1 — In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col Nbr Bids All (1), row Treatment | OLS with controls |  | 8.822 |  |  |  |  | 647 | 0.229 | 0.229 | regression_coefficient | count | 0.955 |  |  |  |  |  | p. 14 ✗ “0.229” |  |

*Why E1_1 is the main estimate:* Main table estimate for the full sample.

### E2 — In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col Nbr Bids Top 25% (2), row Treatment | OLS with controls |  | 19.179 |  |  |  |  | 162 | -0.041 | -0.041 | regression_coefficient | count | 2.902 |  |  |  |  |  | p. 14 ✗ “-0.041” |  |

*Why E2_1 is the main estimate:* Main table estimate for the subgroup.

### E3 — In Upwork freelancing, M365 Copilot versus Control on Number of bids submitted, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col Nbr Bids Bottom 75% (3), row Treatment | OLS with controls |  | 5.501 |  |  |  |  | 485 | 0.496 | 0.496 | regression_coefficient | count | 0.825 |  |  |  |  |  | p. 14 ✗ “0.496” |  |

*Why E3_1 is the main estimate:* Main table estimate for the subgroup.

### E4 — In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col Win Prob All (4), row Treatment | OLS with controls |  | 0.062 |  |  |  |  | 570 | 0.009 | 0.009 | regression_coefficient | proportion | 0.01 |  |  |  |  |  | p. 14 ✗ “0.009” |  |

*Why E4_1 is the main estimate:* Main table estimate for the full sample.

### E5 — In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col Win Prob Top 25% (5), row Treatment | OLS with controls |  | 0.078 |  |  |  |  | 154 | -0.012 | -0.012 | regression_coefficient | proportion | 0.016 |  |  |  |  |  | p. 14 ✗ “-0.012” |  |

*Why E5_1 is the main estimate:* Main table estimate for the subgroup.

### E6 — In Upwork freelancing, M365 Copilot versus Control on Share of applications resulting in a hire, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 1, col Win Prob Bottom 75% (6), row Treatment | OLS with controls |  | 0.056 |  |  |  |  | 416 | 0.017 | 0.017 | regression_coefficient | proportion | 0.012 |  |  |  |  |  | p. 14 ✗ “0.017” |  |

*Why E6_1 is the main estimate:* Main table estimate for the subgroup.

### E7 — In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 1, col Fixed Percent All (7), row Treatment | OLS with controls |  | 0.381 |  |  |  |  | 570 | 0.009 | 0.009 | regression_coefficient | proportion | 0.019 |  |  |  |  |  | p. 14 ✗ “0.009” |  |
| E7_2 | robustness | Table A4, col All, row Fixed Bids Percent | Difference-in-Differences |  |  |  |  |  |  |  | 0.022 | 0.022 | regression_coefficient | proportion | 0.017 |  |  |  |  | freelancer | p. 30 ✗ “0.022” |  |

*Why E7_1 is the main estimate:* Main table estimate for the full sample.

### E8 — In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 1, col Fixed Percent Top 25% (8), row Treatment | OLS with controls |  | 0.282 |  |  |  |  | 154 | 0.047* | 0.047 | regression_coefficient | proportion | 0.027 |  |  | * |  |  | p. 14 ✗ “0.047 ∗” |  |
| E8_2 | robustness | Table A4, col Top 25% Earners, row Fixed Bids Percent | Difference-in-Differences |  |  |  |  |  |  |  | 0.041* | 0.041 | regression_coefficient | proportion | 0.022 |  |  | * |  | freelancer | p. 30 ✗ “0.041*” |  |

*Why E8_1 is the main estimate:* Main table estimate for the subgroup.

### E9 — In Upwork freelancing, M365 Copilot versus Control on Share of applications for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 1, col Fixed Percent Bottom 75% (9), row Treatment | OLS with controls |  | 0.417 |  |  |  |  | 416 | -0.005 | -0.005 | regression_coefficient | proportion | 0.024 |  |  |  |  |  | p. 14 ✗ “-0.005” |  |
| E9_2 | robustness | Table A4, col Bottom 75% Earners, row Fixed Bids Percent | Difference-in-Differences |  |  |  |  |  |  |  | 0.013 | 0.013 | regression_coefficient | proportion | 0.022 |  |  |  |  | freelancer | p. 30 ✗ “0.013” |  |

*Why E9_1 is the main estimate:* Main table estimate for the subgroup.

### E10 — In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, col Bid Price All (1), row Treatment | OLS with controls |  | 1057.59 |  |  |  |  | 515 | 77.752 | 77.752 | regression_coefficient | USD | 306.019 |  |  |  |  |  | p. 15 ✗ “77.752” |  |

*Why E10_1 is the main estimate:* Main table estimate for the full sample.

### E11 — In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, col Bid Price Top 25% (2), row Treatment | OLS with controls |  | 1457.729 |  |  |  |  | 140 | 569.520 | 569.52 | regression_coefficient | USD | 814.539 |  |  |  |  |  | p. 15 ✗ “569.520” |  |

*Why E11_1 is the main estimate:* Main table estimate for the subgroup.

### E12 — In Upwork freelancing, M365 Copilot versus Control on Bid price for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, col Bid Price Bottom 75% (3), row Treatment | OLS with controls |  | 912.085 |  |  |  |  | 375 | -109.063 | -109.063 | regression_coefficient | USD | 294.239 |  |  |  |  |  | p. 15 ✗ “-109.063” |  |

*Why E12_1 is the main estimate:* Main table estimate for the subgroup.

### E13 — In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 2, col Completion Time All (4), row Treatment | OLS with controls |  | 2.658 |  |  |  |  | 503 | -0.181 | -0.181 | regression_coefficient | months | 0.163 |  |  |  |  |  | p. 15 ✗ “-0.181” |  |
| E13_2 | robustness | Table A4, col All, row Proposed completion time | Difference-in-Differences |  |  |  |  |  |  |  | -0.051 | -0.051 | regression_coefficient | months | 0.049 |  |  |  |  | freelancer | p. 30 ✗ “-0.051” |  |

*Why E13_1 is the main estimate:* Main table estimate for the full sample.

### E14 — In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, col Completion Time Top 25% (5), row Treatment | OLS with controls |  | 2.99 |  |  |  |  | 137 | -0.598** | -0.598 | regression_coefficient | months | 0.274 |  |  | ** |  |  | p. 15 ✗ “-0.598 ∗∗” | p. 14 ✓ “Turning to completion time, we find that top-earning freelancers (Column 5) with Copilot access submitted bids with expected durations that are 0.598 months shorter on average ( p < 0.05).” |
| E14_2 | robustness | Table A4, col Top 25% Earners, row Proposed completion time | Difference-in-Differences |  |  |  |  |  |  |  | -0.173** | -0.173 | regression_coefficient | months | 0.074 |  |  | ** |  | freelancer | p. 30 ✗ “-0.173**” |  |

*Why E14_1 is the main estimate:* Main table estimate for the subgroup.

### E15 — In Upwork freelancing, M365 Copilot versus Control on Proposed completion time for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, col Completion Time Bottom 75% (6), row Treatment | OLS with controls |  | 2.539 |  |  |  |  | 366 | -0.033 | -0.033 | regression_coefficient | months | 0.198 |  |  |  |  |  | p. 15 ✗ “-0.033” |  |
| E15_2 | robustness | Table A4, col Bottom 75% Earners, row Proposed completion time | Difference-in-Differences |  |  |  |  |  |  |  | 0.013 | 0.013 | regression_coefficient | months | 0.063 |  |  |  |  | freelancer | p. 30 ✗ “0.013” |  |

*Why E15_1 is the main estimate:* Main table estimate for the subgroup.

### E16 — In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 3, col Median Bid All (1), row Treatment | OLS with controls |  | 31.31 |  |  |  |  | 482 | -0.168 | -0.168 | regression_coefficient | USD | 0.956 |  |  |  |  |  | p. 15 ✗ “-0.168” |  |
| E16_2 | robustness | Table A4, col All, row Median hourly rate of applied job post | Difference-in-Differences |  |  |  |  |  |  |  | -0.96 | -0.96 | regression_coefficient | USD | 0.797 |  |  |  |  | freelancer | p. 30 ✗ “-0.96” |  |

*Why E16_1 is the main estimate:* Main table estimate for the full sample.

### E17 — In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 3, col Median Bid Top 25% (2), row Treatment | OLS with controls |  | 46.861 |  |  |  |  | 148 | -3.494* | -3.494 | regression_coefficient | USD | 1.785 |  |  | * |  |  | p. 15 ✗ “-3.494 ∗” |  |
| E17_2 | robustness | Table A4, col Top 25% Earners, row Median hourly rate of applied job post | Difference-in-Differences |  |  |  |  |  |  |  | -2.51* | -2.51 | regression_coefficient | USD | 1.334 |  |  | * |  | freelancer | p. 30 ✗ “-2.51*” |  |

*Why E17_1 is the main estimate:* Main table estimate for the subgroup.

### E18 — In Upwork freelancing, M365 Copilot versus Control on Median hourly rate bid by other freelancers on the same job, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 3, col Median Bid Bottom 75% (3), row Treatment | OLS with controls |  | 25.479 |  |  |  |  | 334 | 1.127 | 1.127 | regression_coefficient | USD | 1.131 |  |  |  |  |  | p. 15 ✗ “1.127” |  |
| E18_2 | robustness | Table A4, col Bottom 75% Earners, row Median hourly rate of applied job post | Difference-in-Differences |  |  |  |  |  |  |  | 0.152 | 0.152 | regression_coefficient | USD | 0.973 |  |  |  |  | freelancer | p. 30 ✗ “0.152” |  |

*Why E18_1 is the main estimate:* Main table estimate for the subgroup.

### E19 — In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 3, col Relative Bid All (4), row Treatment | OLS with controls |  | 26.996 |  |  |  |  | 482 | -1.170 | -1.17 | regression_coefficient | ratio | 1.281 |  |  |  |  |  | p. 15 ✗ “-1.170” |  |
| E19_2 | robustness | Table A4, col All, row Relative Hourly Bid | Difference-in-Differences |  |  |  |  |  |  |  | -0.309 | -0.309 | regression_coefficient | ratio | 1.212 |  |  |  |  | freelancer | p. 30 ✗ “-0.309” |  |

*Why E19_1 is the main estimate:* Main table estimate for the full sample.

### E20 — In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 3, col Relative Bid Top 25% (5), row Treatment | OLS with controls |  | 35.348 |  |  |  |  | 148 | 4.108** | 4.108 | regression_coefficient | ratio | 2.025 |  |  | ** |  |  | p. 15 ✗ “4.108 ∗∗” |  |
| E20_2 | robustness | Table A4, col Top 25% Earners, row Relative Hourly Bid | Difference-in-Differences |  |  |  |  |  |  |  | 3.045 | 3.045 | regression_coefficient | ratio | 2.073 |  |  |  |  | freelancer | p. 30 ✗ “3.045” |  |

*Why E20_1 is the main estimate:* Main table estimate for the subgroup.

### E21 — In Upwork freelancing, M365 Copilot versus Control on Normalized difference between own bid and median bid, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 3, col Relative Bid Bottom 75% (6), row Treatment | OLS with controls |  | 23.39 |  |  |  |  | 334 | -3.545** | -3.545 | regression_coefficient | ratio | 1.567 |  |  | ** |  |  | p. 15 ✗ “-3.545∗∗” |  |
| E21_2 | robustness | Table A4, col Bottom 75% Earners, row Relative Hourly Bid | Difference-in-Differences |  |  |  |  |  |  |  | -2.556* | -2.556 | regression_coefficient | ratio | 1.413 |  |  | * |  | freelancer | p. 30 ✗ “-2.556*” |  |

*Why E21_1 is the main estimate:* Main table estimate for the subgroup.

### E22 — In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 3, col Hourly Rate All (7), row Treatment | OLS with controls |  | 4.553 |  |  |  |  | 541 | -1.557 | -1.557 | regression_coefficient | USD | 1.189 |  |  |  |  |  | p. 15 ✗ “-1.557” |  |
| E22_2 | robustness | Table A4, col All, row Hourly rate bid | Difference-in-Differences |  |  |  |  |  |  |  | -1.197 | -1.197 | regression_coefficient | USD | 1.102 |  |  |  |  | freelancer | p. 30 ✗ “-1.197” |  |

*Why E22_1 is the main estimate:* Main table estimate for the full sample.

### E23 — In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 3, col Hourly Rate Top 25% (8), row Treatment | OLS with controls |  | 8.847 |  |  |  |  | 151 | 0.734 | 0.734 | regression_coefficient | USD | 2.037 |  |  |  |  |  | p. 15 ✗ “0.734” |  |
| E23_2 | robustness | Table A4, col Top 25% Earners, row Hourly rate bid | Difference-in-Differences |  |  |  |  |  |  |  | 1.121 | 1.121 | regression_coefficient | USD | 1.999 |  |  |  |  | freelancer | p. 30 ✗ “1.121” |  |

*Why E23_1 is the main estimate:* Main table estimate for the subgroup.

### E24 — In Upwork freelancing, M365 Copilot versus Control on Hourly rate bid on hourly jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 3, col Hourly Rate Bottom 75% (9), row Treatment | OLS with controls |  | 2.698 |  |  |  |  | 390 | -2.480* | -2.48 | regression_coefficient | USD | 1.444 |  |  | * |  |  | p. 15 ✗ “-2.480 ∗” | p. 16 ✓ “For lower earners, we see suggestive evidence of a decrease in the hourly rate (β = -2.48, p < 0.1)...” |
| E24_2 | robustness | Table A4, col Bottom 75% Earners, row Hourly rate bid | Difference-in-Differences |  |  |  |  |  |  |  | -2.453* | -2.453 | regression_coefficient | USD | 1.294 |  |  | * |  | freelancer | p. 30 ✗ “-2.453*” |  |

*Why E24_1 is the main estimate:* Main table estimate for the subgroup.

### E25 — In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 4, col Norm Monthly Earnings All (1), row Treatment | OLS with controls; outcome is transformed using asinh |  | 2.292 |  |  |  |  | 647 | 0.066 | 0.066 | regression_coefficient | asinh | 0.141 |  |  |  |  |  | p. 18 ✗ “0.066” |  |
| E25_2 | robustness | Table A5, col All, row Normalized monthly earnings | OLS with controls; outcome is transformed using asinh |  | 2.292 |  |  |  |  | 647 | 0.066 | 0.066 | regression_coefficient | asinh | 0.141 |  |  |  |  |  | p. 31 ✗ “0.066” |  |

*Why E25_1 is the main estimate:* Main table estimate for the full sample.

### E26 — In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment | OLS with controls; outcome is transformed using asinh |  | 4.995 |  |  |  |  | 162 | 0.163 | 0.163 | regression_coefficient | asinh | 0.288 |  |  |  |  |  | p. 18 ✗ “0.163” |  |
| E26_2 | robustness | Table A5, col Top 25% Earners, row Normalized monthly earnings | OLS with controls; outcome is transformed using asinh |  | 4.995 |  |  |  |  | 162 | 0.163 | 0.163 | regression_coefficient | asinh | 0.288 |  |  |  |  |  | p. 31 ✗ “0.163” |  |

*Why E26_1 is the main estimate:* Main table estimate for the subgroup.

### E27 — In Upwork freelancing, M365 Copilot versus Control on Normalized monthly earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment | OLS with controls; outcome is transformed using asinh |  | 1.425 |  |  |  |  | 485 | 0.056 | 0.056 | regression_coefficient | asinh | 0.162 |  |  |  |  |  | p. 18 ✗ “0.056” |  |
| E27_2 | robustness | Table A5, col Bottom 75% Earners, row Normalized monthly earnings | OLS with controls; outcome is transformed using asinh |  | 1.425 |  |  |  |  | 485 | 0.056 | 0.056 | regression_coefficient | asinh | 0.162 |  |  |  |  |  | p. 31 ✗ “0.056” |  |

*Why E27_1 is the main estimate:* Main table estimate for the subgroup.

### E28 — In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 4, col Overall Rating Share All (4), row Treatment | OLS with controls |  | 0.338 |  |  |  |  | 424 | 0.056* | 0.056 | regression_coefficient | proportion | 0.031 |  |  | * |  |  | p. 18 ✗ “0.056 ∗” |  |
| E28_2 | robustness | Table A4, col All, row Rating share | Difference-in-Differences |  |  |  |  |  |  |  | 0.098** | 0.098 | regression_coefficient | proportion | 0.044 |  |  | ** |  | freelancer | p. 30 ✗ “0.098**” |  |

*Why E28_1 is the main estimate:* Main table estimate for the full sample.

### E29 — In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 4, col Overall Rating Share Top 25% (5), row Treatment | OLS with controls |  | 0.29 |  |  |  |  | 141 | 0.068 | 0.068 | regression_coefficient | proportion | 0.045 |  |  |  |  |  | p. 18 ✗ “0.068” |  |
| E29_2 | robustness | Table A4, col Top 25% Earners, row Rating share | Difference-in-Differences |  |  |  |  |  |  |  | 0.137** | 0.137 | regression_coefficient | proportion | 0.054 |  |  | ** |  | freelancer | p. 30 ✗ “0.137**” |  |

*Why E29_1 is the main estimate:* Main table estimate for the subgroup.

### E30 — In Upwork freelancing, M365 Copilot versus Control on Share of completed jobs with a client rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment | OLS with controls |  | 0.368 |  |  |  |  | 283 | 0.058 | 0.058 | regression_coefficient | proportion | 0.042 |  |  |  |  |  | p. 18 ✗ “0.058” |  |
| E30_2 | robustness | Table A4, col Bottom 75% Earners, row Rating share | Difference-in-Differences |  |  |  |  |  |  |  | 0.056 | 0.056 | regression_coefficient | proportion | 0.069 |  |  |  |  | freelancer | p. 30 ✗ “0.056” |  |

*Why E30_1 is the main estimate:* Main table estimate for the subgroup.

### E31 — In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 4, col Hourly Rating Share All (7), row Treatment | OLS with controls |  | 0.338 |  |  |  |  | 313 | 0.095** | 0.095 | regression_coefficient | proportion | 0.041 |  |  | ** |  |  | p. 18 ✗ “0.095 ∗∗” |  |

*Why E31_1 is the main estimate:* Main table estimate for the full sample.

### E32 — In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 4, col Hourly Rating Share Top 25% (8), row Treatment | OLS with controls |  | 0.29 |  |  |  |  | 127 | 0.148** | 0.148 | regression_coefficient | proportion | 0.058 |  |  | ** |  |  | p. 18 ✗ “0.148∗∗” |  |

*Why E32_1 is the main estimate:* Main table estimate for the subgroup.

### E33 — In Upwork freelancing, M365 Copilot versus Control on Share of hourly jobs with a client rating, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment | OLS with controls |  | 0.368 |  |  |  |  | 186 | 0.064 | 0.064 | regression_coefficient | proportion | 0.057 |  |  |  |  |  | p. 18 ✗ “0.064” |  |

*Why E33_1 is the main estimate:* Main table estimate for the subgroup.

### E34 — In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table A5, col All, row Number of fixed-price proposals | OLS with controls |  |  |  |  |  |  | 647 | 0.205 | 0.205 | regression_coefficient | count | 0.296 |  |  |  |  |  | p. 31 ✗ “0.205” |  |

*Why E34_1 is the main estimate:* Table A5 estimate for the full sample.

### E35 — In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table A5, col Top 25% Earners, row Number of fixed-price proposals | OLS with controls |  |  |  |  |  |  | 162 | -0.059 | -0.059 | regression_coefficient | count | 0.829 |  |  |  |  |  | p. 31 ✗ “-0.059” |  |

*Why E35_1 is the main estimate:* Table A5 estimate for the subgroup.

### E36 — In Upwork freelancing, M365 Copilot versus Control on Number of fixed-price proposals, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals | OLS with controls |  |  |  |  |  |  | 485 | 0.317 | 0.317 | regression_coefficient | count | 0.278 |  |  |  |  |  | p. 31 ✗ “0.317” |  |

*Why E36_1 is the main estimate:* Table A5 estimate for the subgroup.

### E37 — In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table A5, col All, row Fixed-price-job hiring success rate | OLS with controls |  |  |  |  |  |  | 515 | -0.003 | -0.003 | regression_coefficient | proportion | 0.014 |  |  |  |  |  | p. 31 ✗ “-0.003” |  |

*Why E37_1 is the main estimate:* Table A5 estimate for the full sample.

### E38 — In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate | OLS with controls |  |  |  |  |  |  | 140 | -0.005 | -0.005 | regression_coefficient | proportion | 0.025 |  |  |  |  |  | p. 31 ✗ “-0.005” |  |

*Why E38_1 is the main estimate:* Table A5 estimate for the subgroup.

### E39 — In Upwork freelancing, M365 Copilot versus Control on Fixed-price-job hiring success rate, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate | OLS with controls |  |  |  |  |  |  | 375 | -0.001 | -0.001 | regression_coefficient | proportion | 0.017 |  |  |  |  |  | p. 31 ✗ “-0.001” |  |

*Why E39_1 is the main estimate:* Table A5 estimate for the subgroup.

### E40 — In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table A5, col All, row Hourly-job hiring success rate | OLS with controls |  |  |  |  |  |  | 541 | 0.007 | 0.007 | regression_coefficient | proportion | 0.011 |  |  |  |  |  | p. 31 ✗ “0.007” |  |

*Why E40_1 is the main estimate:* Table A5 estimate for the full sample.

### E41 — In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | Table A5, col Top 25% Earners, row Hourly-job hiring success rate | ITT regression |  |  |  |  |  |  | 151 | -0.008 | -0.008 | regression_coefficient | proportion | 0.015 |  |  |  |  |  | p. 31 ✓ “Hourly-job hiring success rate \| 0.007 \| -0.008 \| 0.013” |  |

*Why est_E41_1 is the main estimate:* Only estimate for this estimand

### E42 — In Upwork freelancing, M365 Copilot versus Control on Hourly-job hiring success rate, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate | ITT regression |  |  |  |  |  |  | 390 | 0.013 | 0.013 | regression_coefficient | proportion | 0.014 |  |  |  |  |  | p. 31 ✓ “Hourly-job hiring success rate \| 0.007 \| -0.008 \| 0.013” |  |

*Why est_E42_1 is the main estimate:* Only estimate for this estimand

### E43 — In Upwork freelancing, M365 Copilot versus Control on Number of new contracts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | Table A5, col All, row Number of new jobs | ITT regression |  | 1.166 |  |  |  |  | 647 | 0.026 | 0.026 | regression_coefficient | count | 0.118 |  |  |  |  |  | p. 31 ✓ “Number of new jobs \| 0.026 \| 0.130 \| 0.008” |  |

*Why est_E43_1 is the main estimate:* Only estimate for this estimand

### E44 — In Upwork freelancing, M365 Copilot versus Control on Number of new contracts, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_1 | main | Table A5, col Top 25% Earners, row Number of new jobs | ITT regression |  |  |  |  |  |  | 162 | 0.130 | 0.13 | regression_coefficient | count | 0.329 |  |  |  |  |  | p. 31 ✓ “Number of new jobs \| 0.026 \| 0.130 \| 0.008” |  |

*Why est_E44_1 is the main estimate:* Only estimate for this estimand

### E45 — In Upwork freelancing, M365 Copilot versus Control on Number of new contracts, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_1 | main | Table A5, col Bottom 75% Earners, row Number of new jobs | ITT regression |  |  |  |  |  |  | 485 | 0.008 | 0.008 | regression_coefficient | count | 0.114 |  |  |  |  |  | p. 31 ✓ “Number of new jobs \| 0.026 \| 0.130 \| 0.008” |  |

*Why est_E45_1 is the main estimate:* Only estimate for this estimand

### E46 — In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | Table A5, col All, row Number of new fixed-price jobs | ITT regression |  | 0.689 |  |  |  |  | 647 | -0.023 | -0.023 | regression_coefficient | count | 0.074 |  |  |  |  |  | p. 31 ✓ “Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018” |  |

*Why est_E46_1 is the main estimate:* Only estimate for this estimand

### E47 — In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_1 | main | Table A5, col Top 25% Earners, row Number of new fixed-price jobs | ITT regression |  |  |  |  |  |  | 162 | 0.017 | 0.017 | regression_coefficient | count | 0.206 |  |  |  |  |  | p. 31 ✓ “Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018” |  |

*Why est_E47_1 is the main estimate:* Only estimate for this estimand

### E48 — In Upwork freelancing, M365 Copilot versus Control on Number of new fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_1 | main | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs | ITT regression |  |  |  |  |  |  | 485 | -0.018 | -0.018 | regression_coefficient | count | 0.071 |  |  |  |  |  | p. 31 ✓ “Number of new fixed-price jobs \| -0.023 \| 0.017 \| -0.018” |  |

*Why est_E48_1 is the main estimate:* Only estimate for this estimand

### E49 — In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_1 | main | Table A5, col All, row Number of new hourly jobs | ITT regression |  | 0.478 |  |  |  |  | 647 | 0.039 | 0.039 | regression_coefficient | count | 0.058 |  |  |  |  |  | p. 31 ✓ “Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039” |  |

*Why est_E49_1 is the main estimate:* Only estimate for this estimand

### E50 — In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_1 | main | Table A5, col Top 25% Earners, row Number of new hourly jobs | ITT regression |  |  |  |  |  |  | 162 | 0.055 | 0.055 | regression_coefficient | count | 0.161 |  |  |  |  |  | p. 31 ✓ “Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039” |  |

*Why est_E50_1 is the main estimate:* Only estimate for this estimand

### E51 — In Upwork freelancing, M365 Copilot versus Control on Number of new hourly jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_1 | main | Table A5, col Bottom 75% Earners, row Number of new hourly jobs | ITT regression |  |  |  |  |  |  | 485 | 0.039 | 0.039 | regression_coefficient | count | 0.055 |  |  |  |  |  | p. 31 ✓ “Number of new hourly jobs \| 0.039 \| 0.055 \| 0.039” |  |

*Why est_E51_1 is the main estimate:* Only estimate for this estimand

### E52 — In Upwork freelancing, M365 Copilot versus Control on Monthly earnings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_1 | main | Table A5, col All, row Monthly earnings | ITT regression |  | 110.074 |  |  |  |  | 647 | -9.625 | -9.625 | regression_coefficient | USD | 33.25 |  |  |  |  |  | p. 31 ✓ “Monthly earnings \| -9.625 \| -104.430 \| 4.870” |  |

*Why est_E52_1 is the main estimate:* Only estimate for this estimand

### E53 — In Upwork freelancing, M365 Copilot versus Control on Monthly earnings, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_1 | main | Table A5, col Top 25% Earners, row Monthly earnings | ITT regression |  |  |  |  |  |  | 162 | -104.430 | -104.43 | regression_coefficient | USD | 117.845 |  |  |  |  |  | p. 31 ✓ “Monthly earnings \| -9.625 \| -104.430 \| 4.870” |  |

*Why est_E53_1 is the main estimate:* Only estimate for this estimand

### E54 — In Upwork freelancing, M365 Copilot versus Control on Monthly earnings, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_1 | main | Table A5, col Bottom 75% Earners, row Monthly earnings | ITT regression |  |  |  |  |  |  | 485 | 4.870 | 4.87 | regression_coefficient | USD | 9.492 |  |  |  |  |  | p. 31 ✓ “Monthly earnings \| -9.625 \| -104.430 \| 4.870” |  |

*Why est_E54_1 is the main estimate:* Only estimate for this estimand

### E55 — In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_1 | main | Table A5, col All, row Fixed-price job earnings | ITT regression |  | 34.121 |  |  |  |  | 647 | -10.316 | -10.316 | regression_coefficient | USD | 26.703 |  |  |  |  |  | p. 31 ✓ “Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308” |  |

*Why est_E55_1 is the main estimate:* Only estimate for this estimand

### E56 — In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_1 | main | Table A5, col Top 25% Earners, row Fixed-price job earnings | ITT regression |  |  |  |  |  |  | 162 | -40.043 | -40.043 | regression_coefficient | USD | 105.854 |  |  |  |  |  | p. 31 ✓ “Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308” |  |

*Why est_E56_1 is the main estimate:* Only estimate for this estimand

### E57 — In Upwork freelancing, M365 Copilot versus Control on Earnings from fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_1 | main | Table A5, col Bottom 75% Earners, row Fixed-price job earnings | ITT regression |  |  |  |  |  |  | 485 | -0.308 | -0.308 | regression_coefficient | USD | 2.272 |  |  |  |  |  | p. 31 ✓ “Fixed-price job earnings \| -10.316 \| -40.043 \| -0.308” |  |

*Why est_E57_1 is the main estimate:* Only estimate for this estimand

### E58 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_1 | main | Table A5, col All, row Normalized fixed-price job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 647 | 0.087 | 0.087 | regression_coefficient | log points | 0.11 |  |  |  |  |  | p. 31 ✓ “Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134” |  |

*Why est_E58_1 is the main estimate:* Only estimate for this estimand

### E59 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_1 | main | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 162 | -0.071 | -0.071 | regression_coefficient | log points | 0.269 |  |  |  |  |  | p. 31 ✓ “Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134” |  |

*Why est_E59_1 is the main estimate:* Only estimate for this estimand

### E60 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_1 | main | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 485 | 0.134 | 0.134 | regression_coefficient | log points | 0.115 |  |  |  |  |  | p. 31 ✓ “Normalized fixed-price job earnings \| 0.087 \| -0.071 \| 0.134” |  |

*Why est_E60_1 is the main estimate:* Only estimate for this estimand

### E61 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_1 | main | Table A5, col All, row Normalized hourly-job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 647 | -0.009 | -0.009 | regression_coefficient | log points | 0.149 |  |  |  |  |  | p. 31 ✓ “Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007” |  |

*Why est_E61_1 is the main estimate:* Only estimate for this estimand

### E62 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_1 | main | Table A5, col Top 25% Earners, row Normalized hourly-job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 162 | -0.008 | -0.008 | regression_coefficient | log points | 0.318 |  |  |  |  |  | p. 31 ✓ “Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007” |  |

*Why est_E62_1 is the main estimate:* Only estimate for this estimand

### E63 — In Upwork freelancing, M365 Copilot versus Control on Normalized earnings from hourly jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63_1 | main | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings | ITT regression, outcome transformed with inverse hyperbolic sine |  |  |  |  |  |  | 485 | 0.007 | 0.007 | regression_coefficient | log points | 0.167 |  |  |  |  |  | p. 31 ✓ “Normalized hourly-job earnings \| -0.009 \| -0.008 \| 0.007” |  |

*Why est_E63_1 is the main estimate:* Only estimate for this estimand

### E64 — In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_1 | main | Table A5, col All, row Median completion time for fixed-price jobs | ITT regression |  |  |  |  |  |  | 444 | -0.001 | -0.001 | regression_coefficient | months | 0.048 |  |  |  |  |  | p. 31 ✓ “Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032” |  |

*Why est_E64_1 is the main estimate:* Only estimate for this estimand

### E65 — In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_1 | main | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs | ITT regression |  |  |  |  |  |  | 132 | 0.076 | 0.076 | regression_coefficient | months | 0.08 |  |  |  |  |  | p. 31 ✓ “Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032” |  |

*Why est_E65_1 is the main estimate:* Only estimate for this estimand

### E66 — In Upwork freelancing, M365 Copilot versus Control on Median completion time for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66_1 | main | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs | ITT regression |  |  |  |  |  |  | 312 | -0.032 | -0.032 | regression_coefficient | months | 0.06 |  |  |  |  |  | p. 31 ✓ “Median completion time for fixed-price jobs \| -0.001 \| 0.076 \| -0.032” |  |

*Why est_E66_1 is the main estimate:* Only estimate for this estimand

### E67 — In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67_1 | main | Table A5, col All, row Relative fixed-price job completion time bid | ITT regression |  |  |  |  |  |  | 434 | -0.021 | -0.021 | regression_coefficient | ratio | 0.063 |  |  |  |  |  | p. 31 ✓ “Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040” |  |

*Why est_E67_1 is the main estimate:* Only estimate for this estimand

### E68 — In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68_1 | main | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid | ITT regression |  |  |  |  |  |  | 129 | -0.163 | -0.163 | regression_coefficient | ratio | 0.107 |  |  |  |  |  | p. 31 ✓ “Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040” |  |

*Why est_E68_1 is the main estimate:* Only estimate for this estimand

### E69 — In Upwork freelancing, M365 Copilot versus Control on Relative proposed completion time for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69_1 | main | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid | ITT regression |  |  |  |  |  |  | 305 | 0.040 | 0.04 | regression_coefficient | ratio | 0.079 |  |  |  |  |  | p. 31 ✓ “Relative fixed-price job completion time bid \| -0.021 \| -0.163 \| 0.040” |  |

*Why est_E69_1 is the main estimate:* Only estimate for this estimand

### E70 — In Upwork freelancing, M365 Copilot versus Control on Average client rating score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70_1 | main | Table A6, col All, row Overall ratings | ITT regression |  | 4.847 |  |  |  |  | 287 | -0.003 | -0.003 | regression_coefficient | score | 0.062 |  |  |  |  |  | p. 32 ✓ “Overall ratings \| -0.003 \| -0.115 \| 0.058” |  |

*Why est_E70_1 is the main estimate:* Only estimate for this estimand

### E71 — In Upwork freelancing, M365 Copilot versus Control on Average client rating score, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71_1 | main | Table A6, col Top 25% Earners, row Overall ratings | ITT regression |  |  |  |  |  |  | 107 | -0.115 | -0.115 | regression_coefficient | score | 0.11 |  |  |  |  |  | p. 32 ✓ “Overall ratings \| -0.003 \| -0.115 \| 0.058” |  |

*Why est_E71_1 is the main estimate:* Only estimate for this estimand

### E72 — In Upwork freelancing, M365 Copilot versus Control on Average client rating score, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72_1 | main | Table A6, col Bottom 75% Earners, row Overall ratings | ITT regression |  |  |  |  |  |  | 180 | 0.058 | 0.058 | regression_coefficient | score | 0.075 |  |  |  |  |  | p. 32 ✓ “Overall ratings \| -0.003 \| -0.115 \| 0.058” |  |

*Why est_E72_1 is the main estimate:* Only estimate for this estimand

### E73 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73_1 | main | Table A6, col All, row Fixed-price job ratings | ITT regression |  |  |  |  |  |  | 199 | 0.052 | 0.052 | regression_coefficient | score | 0.366 |  |  |  |  |  | p. 32 ✓ “Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063” |  |

*Why est_E73_1 is the main estimate:* Only estimate for this estimand

### E74 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74_1 | main | Table A6, col Top 25% Earners, row Fixed-price job ratings | ITT regression |  |  |  |  |  |  | 72 | 0.033 | 0.033 | regression_coefficient | score | 0.483 |  |  |  |  |  | p. 32 ✓ “Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063” |  |

*Why est_E74_1 is the main estimate:* Only estimate for this estimand

### E75 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75_1 | main | Table A6, col Bottom 75% Earners, row Fixed-price job ratings | ITT regression |  |  |  |  |  |  | 127 | -0.063 | -0.063 | regression_coefficient | score | 0.517 |  |  |  |  |  | p. 32 ✓ “Fixed-price job ratings \| 0.052 \| 0.033 \| -0.063” |  |

*Why est_E75_1 is the main estimate:* Only estimate for this estimand

### E76 — In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76_1 | main | Table A6, col All, row Share of fixed-price ratings | ITT regression |  |  |  |  |  |  | 324 | 0.037 | 0.037 | regression_coefficient | proportion | 0.04 |  |  |  |  |  | p. 32 ✓ “Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061” |  |

*Why est_E76_1 is the main estimate:* Only estimate for this estimand

### E77 — In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77_1 | main | Table A6, col Top 25% Earners, row Share of fixed-price ratings | ITT regression |  |  |  |  |  |  | 110 | -0.013 | -0.013 | regression_coefficient | proportion | 0.059 |  |  |  |  |  | p. 32 ✓ “Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061” |  |

*Why est_E77_1 is the main estimate:* Only estimate for this estimand

### E78 — In Upwork freelancing, M365 Copilot versus Control on Share of fixed-price contracts rated, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78_1 | main | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings | ITT regression |  |  |  |  |  |  | 214 | 0.061 | 0.061 | regression_coefficient | proportion | 0.053 |  |  |  |  |  | p. 32 ✓ “Share of fixed-price ratings \| 0.037 \| -0.013 \| 0.061” |  |

*Why est_E78_1 is the main estimate:* Only estimate for this estimand

### E79 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79_1 | main | Table A6, col All, row Hourly-job rating | ITT regression |  |  |  |  |  |  | 158 | 0.213 | 0.213 | regression_coefficient | score | 0.369 |  |  |  |  |  | p. 32 ✓ “Hourly-job rating \| 0.213 \| -0.377 \| 0.760” |  |

*Why est_E79_1 is the main estimate:* Only estimate for this estimand

### E80 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80_1 | main | Table A6, col Top 25% Earners, row Hourly-job rating | ITT regression |  |  |  |  |  |  | 80 | -0.377 | -0.377 | regression_coefficient | score | 0.417 |  |  |  |  |  | p. 32 ✓ “Hourly-job rating \| 0.213 \| -0.377 \| 0.760” |  |

*Why est_E80_1 is the main estimate:* Only estimate for this estimand

### E81 — In Upwork freelancing, M365 Copilot versus Control on Client ratings on hourly jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E81_A6 | main | Table A6, col Bottom 75% Earners, row Hourly-job rating | Linear model controlling for baseline characteristics |  |  |  |  |  |  | 78 | 0.760 | 0.76 | regression_coefficient | score | 0.654 |  |  |  |  |  | p. 32 ✓ “Hourly-job rating 0.760 (0.654)” |  |

*Why est_E81_A6 is the main estimate:* Appendix table.

### E82 — In Upwork freelancing, M365 Copilot versus Control on Log of number of bids

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E82_A7 | main | Table A7, col log Nbr Bids All (1), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 1.419 |  |  |  |  | 647 | 0.041 | 0.041 | regression_coefficient | log(count) | 0.058 |  |  |  |  |  | p. 32 ✓ “0.041 (0.058)” |  |

*Why est_E82_A7 is the main estimate:* Appendix table.

### E83 — In Upwork freelancing, M365 Copilot versus Control on Log of number of bids, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E83_A7 | main | Table A7, col log Nbr Bids Top 25% (2), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 2.137 |  |  |  |  | 162 | 0.010 | 0.01 | regression_coefficient | log(count) | 0.103 |  |  |  |  |  | p. 32 ✓ “0.010 (0.103)” |  |

*Why est_E83_A7 is the main estimate:* Appendix table.

### E84 — In Upwork freelancing, M365 Copilot versus Control on Log of number of bids, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84_A7 | main | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 1.189 |  |  |  |  | 485 | 0.054 | 0.054 | regression_coefficient | log(count) | 0.068 |  |  |  |  |  | p. 32 ✓ “0.054 (0.068)” |  |

*Why est_E84_A7 is the main estimate:* Appendix table.

### E85 — In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85_A7 | main | Table A7, col log Fixed Bid Price All (4), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 5.603 |  |  |  |  | 515 | -0.033 | -0.033 | regression_coefficient | log(USD) | 0.124 |  |  |  |  |  | p. 32 ✓ “-0.033 (0.124)” |  |

*Why est_E85_A7 is the main estimate:* Appendix table.

### E86 — In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86_A7 | main | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 6.357 |  |  |  |  | 140 | -0.095 | -0.095 | regression_coefficient | log(USD) | 0.215 |  |  |  |  |  | p. 32 ✓ “-0.095 (0.215)” |  |

*Why est_E86_A7 is the main estimate:* Appendix table.

### E87 — In Upwork freelancing, M365 Copilot versus Control on Log of bid price for fixed-price jobs, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E87_A7 | main | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 5.329 |  |  |  |  | 375 | -0.022 | -0.022 | regression_coefficient | log(USD) | 0.148 |  |  |  |  |  | p. 32 ✓ “-0.022 (0.148)” |  |

*Why est_E87_A7 is the main estimate:* Appendix table.

### E88 — In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E88_A7 | main | Table A7, col log Hourly Bid Price All (7), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 3.118 |  |  |  |  | 541 | -0.023 | -0.023 | regression_coefficient | log(USD) | 0.027 |  |  |  |  |  | p. 32 ✓ “-0.023 (0.027)” |  |

*Why est_E88_A7 is the main estimate:* Appendix table.

### E89 — In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E89_A7 | main | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 3.595 |  |  |  |  | 151 | -0.004 | -0.004 | regression_coefficient | log(USD) | 0.032 |  |  |  |  |  | p. 32 ✓ “-0.004 (0.032)” |  |

*Why est_E89_A7 is the main estimate:* Appendix table.

### E90 — In Upwork freelancing, M365 Copilot versus Control on Log of bid hourly rate, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E90_A7 | main | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 2.939 |  |  |  |  | 390 | -0.030 | -0.03 | regression_coefficient | log(USD) | 0.035 |  |  |  |  |  | p. 32 ✓ “-0.030 (0.035)” |  |

*Why est_E90_A7 is the main estimate:* Appendix table.

### E91 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E91_A8 | main | Table A8, col If Rating All (1), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.197 |  |  |  |  | 647 | 0.019 | 0.019 | regression_coefficient | probability | 0.019 |  |  |  |  |  | p. 32 ✓ “0.019 (0.019)” |  |

*Why est_E91_A8 is the main estimate:* Appendix table.

### E92 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E92_A8 | main | Table A8, col If Rating Top 25% (2), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.35 |  |  |  |  | 162 | 0.062 | 0.062 | regression_coefficient | probability | 0.043 |  |  |  |  |  | p. 32 ✓ “0.062 (0.043)” |  |

*Why est_E92_A8 is the main estimate:* Appendix table.

### E93 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having any feedback in a month, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E93_A8 | main | Table A8, col If Rating Bottom 75% (3), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.148 |  |  |  |  | 485 | 0.008 | 0.008 | regression_coefficient | probability | 0.02 |  |  |  |  |  | p. 32 ✓ “0.008 (0.020)” |  |

*Why est_E93_A8 is the main estimate:* Appendix table.

### E94 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E94_A8 | main | Table A8, col If Hourly Rating All (4), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.105 |  |  |  |  | 647 | 0.020 | 0.02 | regression_coefficient | probability | 0.014 |  |  |  |  |  | p. 32 ✓ “0.020 (0.014)” |  |

*Why est_E94_A8 is the main estimate:* Appendix table.

### E95 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95_A8 | main | Table A8, col If Hourly Rating Top 25% (5), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.198 |  |  |  |  | 162 | 0.069 ∗∗ | 0.069 | regression_coefficient | probability | 0.034 |  |  | ∗∗ |  |  | p. 32 ✓ “0.069 ∗∗ (0.034)” |  |

*Why est_E95_A8 is the main estimate:* Appendix table.

### E96 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on an hourly job in a month, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96_A8 | main | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.075 |  |  |  |  | 485 | 0.007 | 0.007 | regression_coefficient | probability | 0.015 |  |  |  |  |  | p. 32 ✓ “0.007 (0.015)” |  |

*Why est_E96_A8 is the main estimate:* Appendix table.

### E97 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E97_A8 | main | Table A8, col If Fixed Rating All (7), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.134 |  |  |  |  | 647 | 0.013 | 0.013 | regression_coefficient | probability | 0.015 |  |  |  |  |  | p. 32 ✓ “0.013 (0.015)” |  |

*Why est_E97_A8 is the main estimate:* Appendix table.

### E98 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month, for Top 25% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E98_A8 | main | Table A8, col If Fixed Rating Top 25% (8), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.245 |  |  |  |  | 162 | 0.022 | 0.022 | regression_coefficient | probability | 0.037 |  |  |  |  |  | p. 32 ✓ “0.022 (0.037)” |  |

*Why est_E98_A8 is the main estimate:* Appendix table.

### E99 — In Upwork freelancing, M365 Copilot versus Control on Average likelihood of having feedback on a fixed-price job in a month, for Bottom 75% Earners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99_A8 | main | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment | Linear model controlling for pre-experiment dependent variable, tenure, Word frequency, AI proficiency, and AI frequency |  | 0.098 |  |  |  |  | 485 | 0.012 | 0.012 | regression_coefficient | probability | 0.016 |  |  |  |  |  | p. 32 ✓ “0.012 (0.016)” |  |

*Why est_E99_A8 is the main estimate:* Appendix table.

### E100 — In Upwork freelancing, M365 Copilot versus Control on Usage frequency of other generative AI tools

*No estimate mapped.*

### E101 — In Upwork freelancing, M365 Copilot versus Control on Copilot usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E101_text | main | text | Descriptive percentage of reported Copilot use |  | 20.0 |  |  | 78.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “For the treated users who completed our post-experiment survey, 78.7% opted to use Copilot at least once after the treatment date.” |  |

*Why est_E101_text is the main estimate:* Descriptive percentage in text.

### Estimands without a number

- E100: Figure A3 displays usage frequency of other generative AI tools but prints no numerical values.

*Pass c was asked in 3 request(s) of 40, 40, 21 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data", "online_freelancing_data", "worker_household_survey"] (p. 10 ✓) |
| period_start_year | 2022 (p. 10 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 10 ✓) |
| period_end_month | 3 |
| sample_size | 647 (p. 8 ✓) |
| preregistered | "not_stated" (p. 6 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "other" [proposed: market behaviors] (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study focuses on freelancers' behavior in an online labor market in response to generative AI access." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Freelancers applying for and completing jobs on Upwork.com over a 6-month post-treatment period." |
| task_label | null (p. 8 ✓) |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "General work spanning multiple domains; no single core activity is given for all freelancers, making this 'general_work'." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "freelancers in the control group" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 346 (p. 8 ✓) |
| arm_description | "No access to Microsoft 365 Copilot provided by the researchers." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "M365 Copilot" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "freelancers in the treatment group" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 301 (p. 8 ✓) |
| arm_description | "Access to Microsoft 365 Copilot licenses valid for 6 months." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 221 result row(s) (100 reference-arm rows, 200 marked main). Quotes found: 342/386.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of bids submitted | full sample |  | reference | ✓ |  | 8.822 |  |  |  |  | Table 1, col Nbr Bids All (1), row Treatment |
| T1 | T1 | C | Number of bids submitted | full sample |  | main | ✓ |  |  |  | 0.229 | 0.955 |  | Table 1, col Nbr Bids All (1), row Treatment |
| T1 | C |  | Number of bids submitted | Top 25% Earners |  | reference | ✓ |  | 19.179 |  |  |  |  | Table 1, col Nbr Bids Top 25% (2), row Treatment |
| T1 | T1 | C | Number of bids submitted | Top 25% Earners |  | main | ✓ |  |  |  | -0.041 | 2.902 |  | Table 1, col Nbr Bids Top 25% (2), row Treatment |
| T1 | C |  | Number of bids submitted | Bottom 75% Earners |  | reference | ✓ |  | 5.501 |  |  |  |  | Table 1, col Nbr Bids Bottom 75% (3), row Treatment |
| T1 | T1 | C | Number of bids submitted | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.496 | 0.825 |  | Table 1, col Nbr Bids Bottom 75% (3), row Treatment |
| T1 | C |  | Share of applications resulting in a hire | full sample |  | reference | ✓ |  | 0.062 |  |  |  |  | Table 1, col Win Prob All (4), row Treatment |
| T1 | T1 | C | Share of applications resulting in a hire | full sample |  | main | ✓ |  |  |  | 0.009 | 0.01 |  | Table 1, col Win Prob All (4), row Treatment |
| T1 | C |  | Share of applications resulting in a hire | Top 25% Earners |  | reference | ✓ |  | 0.078 |  |  |  |  | Table 1, col Win Prob Top 25% (5), row Treatment |
| T1 | T1 | C | Share of applications resulting in a hire | Top 25% Earners |  | main | ✓ |  |  |  | -0.012 | 0.016 |  | Table 1, col Win Prob Top 25% (5), row Treatment |
| T1 | C |  | Share of applications resulting in a hire | Bottom 75% Earners |  | reference | ✓ |  | 0.056 |  |  |  |  | Table 1, col Win Prob Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of applications resulting in a hire | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.017 | 0.012 |  | Table 1, col Win Prob Bottom 75% (6), row Treatment |
| T1 | C |  | Share of applications for fixed-price jobs | full sample |  | reference | ✓ |  | 0.381 |  |  |  |  | Table 1, col Fixed Percent All (7), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | full sample |  | main | ✓ |  |  |  | 0.009 | 0.019 |  | Table 1, col Fixed Percent All (7), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | full sample |  | robustness |  |  |  |  | 0.022 | 0.017 |  | Table A4, col All, row Fixed Bids Percent |
| T1 | C |  | Share of applications for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  | 0.282 |  |  |  |  | Table 1, col Fixed Percent Top 25% (8), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.047* | 0.027 | * | Table 1, col Fixed Percent Top 25% (8), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | Top 25% Earners |  | robustness |  |  |  |  | 0.041* | 0.022 | * | Table A4, col Top 25% Earners, row Fixed Bids Percent |
| T1 | C |  | Share of applications for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  | 0.417 |  |  |  |  | Table 1, col Fixed Percent Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.005 | 0.024 |  | Table 1, col Fixed Percent Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of applications for fixed-price jobs | Bottom 75% Earners |  | robustness |  |  |  |  | 0.013 | 0.022 |  | Table A4, col Bottom 75% Earners, row Fixed Bids Percent |
| T1 | C |  | Bid price for fixed-price jobs | full sample |  | reference | ✓ |  | 1057.59 |  |  |  |  | Table 2, col Bid Price All (1), row Treatment |
| T1 | T1 | C | Bid price for fixed-price jobs | full sample |  | main | ✓ |  |  |  | 77.752 | 306.019 |  | Table 2, col Bid Price All (1), row Treatment |
| T1 | C |  | Bid price for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  | 1457.729 |  |  |  |  | Table 2, col Bid Price Top 25% (2), row Treatment |
| T1 | T1 | C | Bid price for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 569.520 | 814.539 |  | Table 2, col Bid Price Top 25% (2), row Treatment |
| T1 | C |  | Bid price for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  | 912.085 |  |  |  |  | Table 2, col Bid Price Bottom 75% (3), row Treatment |
| T1 | T1 | C | Bid price for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -109.063 | 294.239 |  | Table 2, col Bid Price Bottom 75% (3), row Treatment |
| T1 | C |  | Proposed completion time for fixed-price jobs | full sample |  | reference | ✓ |  | 2.658 |  |  |  |  | Table 2, col Completion Time All (4), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | full sample |  | main | ✓ |  |  |  | -0.181 | 0.163 |  | Table 2, col Completion Time All (4), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | full sample |  | robustness |  |  |  |  | -0.051 | 0.049 |  | Table A4, col All, row Proposed completion time |
| T1 | C |  | Proposed completion time for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  | 2.99 |  |  |  |  | Table 2, col Completion Time Top 25% (5), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.598** | 0.274 | ** | Table 2, col Completion Time Top 25% (5), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | Top 25% Earners |  | robustness |  |  |  |  | -0.173** | 0.074 | ** | Table A4, col Top 25% Earners, row Proposed completion time |
| T1 | C |  | Proposed completion time for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  | 2.539 |  |  |  |  | Table 2, col Completion Time Bottom 75% (6), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.033 | 0.198 |  | Table 2, col Completion Time Bottom 75% (6), row Treatment |
| T1 | T1 | C | Proposed completion time for fixed-price jobs | Bottom 75% Earners |  | robustness |  |  |  |  | 0.013 | 0.063 |  | Table A4, col Bottom 75% Earners, row Proposed completion time |
| T1 | C |  | Median hourly rate bid by other freelancers on the same job | full sample |  | reference | ✓ |  | 31.31 |  |  |  |  | Table 3, col Median Bid All (1), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | full sample |  | main | ✓ |  |  |  | -0.168 | 0.956 |  | Table 3, col Median Bid All (1), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | full sample |  | robustness |  |  |  |  | -0.96 | 0.797 |  | Table A4, col All, row Median hourly rate of applied job post |
| T1 | C |  | Median hourly rate bid by other freelancers on the same job | Top 25% Earners |  | reference | ✓ |  | 46.861 |  |  |  |  | Table 3, col Median Bid Top 25% (2), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | Top 25% Earners |  | main | ✓ |  |  |  | -3.494* | 1.785 | * | Table 3, col Median Bid Top 25% (2), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | Top 25% Earners |  | robustness |  |  |  |  | -2.51* | 1.334 | * | Table A4, col Top 25% Earners, row Median hourly rate of applied job post |
| T1 | C |  | Median hourly rate bid by other freelancers on the same job | Bottom 75% Earners |  | reference | ✓ |  | 25.479 |  |  |  |  | Table 3, col Median Bid Bottom 75% (3), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | Bottom 75% Earners |  | main | ✓ |  |  |  | 1.127 | 1.131 |  | Table 3, col Median Bid Bottom 75% (3), row Treatment |
| T1 | T1 | C | Median hourly rate bid by other freelancers on the same job | Bottom 75% Earners |  | robustness |  |  |  |  | 0.152 | 0.973 |  | Table A4, col Bottom 75% Earners, row Median hourly rate of applied job post |
| T1 | C |  | Normalized difference between own bid and median bid | full sample |  | reference | ✓ |  | 26.996 |  |  |  |  | Table 3, col Relative Bid All (4), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | full sample |  | main | ✓ |  |  |  | -1.170 | 1.281 |  | Table 3, col Relative Bid All (4), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | full sample |  | robustness |  |  |  |  | -0.309 | 1.212 |  | Table A4, col All, row Relative Hourly Bid |
| T1 | C |  | Normalized difference between own bid and median bid | Top 25% Earners |  | reference | ✓ |  | 35.348 |  |  |  |  | Table 3, col Relative Bid Top 25% (5), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | Top 25% Earners |  | main | ✓ |  |  |  | 4.108** | 2.025 | ** | Table 3, col Relative Bid Top 25% (5), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | Top 25% Earners |  | robustness |  |  |  |  | 3.045 | 2.073 |  | Table A4, col Top 25% Earners, row Relative Hourly Bid |
| T1 | C |  | Normalized difference between own bid and median bid | Bottom 75% Earners |  | reference | ✓ |  | 23.39 |  |  |  |  | Table 3, col Relative Bid Bottom 75% (6), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | Bottom 75% Earners |  | main | ✓ |  |  |  | -3.545** | 1.567 | ** | Table 3, col Relative Bid Bottom 75% (6), row Treatment |
| T1 | T1 | C | Normalized difference between own bid and median bid | Bottom 75% Earners |  | robustness |  |  |  |  | -2.556* | 1.413 | * | Table A4, col Bottom 75% Earners, row Relative Hourly Bid |
| T1 | C |  | Hourly rate bid on hourly jobs | full sample |  | reference | ✓ |  | 4.553 |  |  |  |  | Table 3, col Hourly Rate All (7), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | full sample |  | main | ✓ |  |  |  | -1.557 | 1.189 |  | Table 3, col Hourly Rate All (7), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | full sample |  | robustness |  |  |  |  | -1.197 | 1.102 |  | Table A4, col All, row Hourly rate bid |
| T1 | C |  | Hourly rate bid on hourly jobs | Top 25% Earners |  | reference | ✓ |  | 8.847 |  |  |  |  | Table 3, col Hourly Rate Top 25% (8), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.734 | 2.037 |  | Table 3, col Hourly Rate Top 25% (8), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | Top 25% Earners |  | robustness |  |  |  |  | 1.121 | 1.999 |  | Table A4, col Top 25% Earners, row Hourly rate bid |
| T1 | C |  | Hourly rate bid on hourly jobs | Bottom 75% Earners |  | reference | ✓ |  | 2.698 |  |  |  |  | Table 3, col Hourly Rate Bottom 75% (9), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -2.480* | 1.444 | * | Table 3, col Hourly Rate Bottom 75% (9), row Treatment |
| T1 | T1 | C | Hourly rate bid on hourly jobs | Bottom 75% Earners |  | robustness |  |  |  |  | -2.453* | 1.294 | * | Table A4, col Bottom 75% Earners, row Hourly rate bid |
| T1 | C |  | Normalized monthly earnings | full sample |  | reference | ✓ |  | 2.292 |  |  |  |  | Table 4, col Norm Monthly Earnings All (1), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | full sample |  | main | ✓ |  |  |  | 0.066 | 0.141 |  | Table 4, col Norm Monthly Earnings All (1), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | full sample |  | robustness |  |  |  |  | 0.066 | 0.141 |  | Table A5, col All, row Normalized monthly earnings |
| T1 | C |  | Normalized monthly earnings | Top 25% Earners |  | reference | ✓ |  | 4.995 |  |  |  |  | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Top 25% Earners |  | main | ✓ |  |  |  | 0.163 | 0.288 |  | Table 4, col Norm Monthly Earnings Top 25% (2), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Top 25% Earners |  | robustness |  |  |  |  | 0.163 | 0.288 |  | Table A5, col Top 25% Earners, row Normalized monthly earnings |
| T1 | C |  | Normalized monthly earnings | Bottom 75% Earners |  | reference | ✓ |  | 1.425 |  |  |  |  | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.056 | 0.162 |  | Table 4, col Norm Monthly Earnings Bottom 75% (3), row Treatment |
| T1 | T1 | C | Normalized monthly earnings | Bottom 75% Earners |  | robustness |  |  |  |  | 0.056 | 0.162 |  | Table A5, col Bottom 75% Earners, row Normalized monthly earnings |
| T1 | C |  | Share of completed jobs with a client rating | full sample |  | reference | ✓ |  | 0.338 |  |  |  |  | Table 4, col Overall Rating Share All (4), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | full sample |  | main | ✓ |  |  |  | 0.056* | 0.031 | * | Table 4, col Overall Rating Share All (4), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | full sample |  | robustness |  |  |  |  | 0.098** | 0.044 | ** | Table A4, col All, row Rating share |
| T1 | C |  | Share of completed jobs with a client rating | Top 25% Earners |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 4, col Overall Rating Share Top 25% (5), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | Top 25% Earners |  | main | ✓ |  |  |  | 0.068 | 0.045 |  | Table 4, col Overall Rating Share Top 25% (5), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | Top 25% Earners |  | robustness |  |  |  |  | 0.137** | 0.054 | ** | Table A4, col Top 25% Earners, row Rating share |
| T1 | C |  | Share of completed jobs with a client rating | Bottom 75% Earners |  | reference | ✓ |  | 0.368 |  |  |  |  | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.058 | 0.042 |  | Table 4, col Overall Rating Share Bottom 75% (6), row Treatment |
| T1 | T1 | C | Share of completed jobs with a client rating | Bottom 75% Earners |  | robustness |  |  |  |  | 0.056 | 0.069 |  | Table A4, col Bottom 75% Earners, row Rating share |
| T1 | C |  | Share of hourly jobs with a client rating | full sample |  | reference | ✓ |  | 0.338 |  |  |  |  | Table 4, col Hourly Rating Share All (7), row Treatment |
| T1 | T1 | C | Share of hourly jobs with a client rating | full sample |  | main | ✓ |  |  |  | 0.095** | 0.041 | ** | Table 4, col Hourly Rating Share All (7), row Treatment |
| T1 | C |  | Share of hourly jobs with a client rating | Top 25% Earners |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 4, col Hourly Rating Share Top 25% (8), row Treatment |
| T1 | T1 | C | Share of hourly jobs with a client rating | Top 25% Earners |  | main | ✓ |  |  |  | 0.148** | 0.058 | ** | Table 4, col Hourly Rating Share Top 25% (8), row Treatment |
| T1 | C |  | Share of hourly jobs with a client rating | Bottom 75% Earners |  | reference | ✓ |  | 0.368 |  |  |  |  | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment |
| T1 | T1 | C | Share of hourly jobs with a client rating | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.064 | 0.057 |  | Table 4, col Hourly Rating Share Bottom 75% (9), row Treatment |
| T1 | C |  | Number of fixed-price proposals | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | full sample |  | main | ✓ |  |  |  | 0.205 | 0.296 |  | Table A5, col All, row Number of fixed-price proposals |
| T1 | C |  | Number of fixed-price proposals | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | Top 25% Earners |  | main | ✓ |  |  |  | -0.059 | 0.829 |  | Table A5, col Top 25% Earners, row Number of fixed-price proposals |
| T1 | C |  | Number of fixed-price proposals | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals |
| T1 | T1 | C | Number of fixed-price proposals | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.317 | 0.278 |  | Table A5, col Bottom 75% Earners, row Number of fixed-price proposals |
| T1 | C |  | Fixed-price-job hiring success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | full sample |  | main | ✓ |  |  |  | -0.003 | 0.014 |  | Table A5, col All, row Fixed-price-job hiring success rate |
| T1 | C |  | Fixed-price-job hiring success rate | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | Top 25% Earners |  | main | ✓ |  |  |  | -0.005 | 0.025 |  | Table A5, col Top 25% Earners, row Fixed-price-job hiring success rate |
| T1 | C |  | Fixed-price-job hiring success rate | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate |
| T1 | T1 | C | Fixed-price-job hiring success rate | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.001 | 0.017 |  | Table A5, col Bottom 75% Earners, row Fixed-price-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | full sample |  | main | ✓ |  |  |  | 0.007 | 0.011 |  | Table A5, col All, row Hourly-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | Top 25% Earners |  | main | ✓ |  |  |  | -0.008 | 0.015 |  | Table A5, col Top 25% Earners, row Hourly-job hiring success rate |
| T1 | C |  | Hourly-job hiring success rate | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate |
| T1 | T1 | C | Hourly-job hiring success rate | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.013 | 0.014 |  | Table A5, col Bottom 75% Earners, row Hourly-job hiring success rate |
| T1 | C |  | Number of new contracts | full sample |  | reference | ✓ |  | 1.166 |  |  |  |  | Table A5, col All, row Number of new jobs |
| T1 | T1 | C | Number of new contracts | full sample |  | main | ✓ |  |  |  | 0.026 | 0.118 |  | Table A5, col All, row Number of new jobs |
| T1 | C |  | Number of new contracts | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new jobs |
| T1 | T1 | C | Number of new contracts | Top 25% Earners |  | main | ✓ |  |  |  | 0.130 | 0.329 |  | Table A5, col Top 25% Earners, row Number of new jobs |
| T1 | C |  | Number of new contracts | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new jobs |
| T1 | T1 | C | Number of new contracts | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.008 | 0.114 |  | Table A5, col Bottom 75% Earners, row Number of new jobs |
| T1 | C |  | Number of new fixed-price jobs | full sample |  | reference | ✓ |  | 0.689 |  |  |  |  | Table A5, col All, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | full sample |  | main | ✓ |  |  |  | -0.023 | 0.074 |  | Table A5, col All, row Number of new fixed-price jobs |
| T1 | C |  | Number of new fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.017 | 0.206 |  | Table A5, col Top 25% Earners, row Number of new fixed-price jobs |
| T1 | C |  | Number of new fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs |
| T1 | T1 | C | Number of new fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.018 | 0.071 |  | Table A5, col Bottom 75% Earners, row Number of new fixed-price jobs |
| T1 | C |  | Number of new hourly jobs | full sample |  | reference | ✓ |  | 0.478 |  |  |  |  | Table A5, col All, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | full sample |  | main | ✓ |  |  |  | 0.039 | 0.058 |  | Table A5, col All, row Number of new hourly jobs |
| T1 | C |  | Number of new hourly jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.055 | 0.161 |  | Table A5, col Top 25% Earners, row Number of new hourly jobs |
| T1 | C |  | Number of new hourly jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Number of new hourly jobs |
| T1 | T1 | C | Number of new hourly jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.039 | 0.055 |  | Table A5, col Bottom 75% Earners, row Number of new hourly jobs |
| T1 | C |  | Monthly earnings | full sample |  | reference | ✓ |  | 110.074 |  |  |  |  | Table A5, col All, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | full sample |  | main | ✓ |  |  |  | -9.625 | 33.25 |  | Table A5, col All, row Monthly earnings |
| T1 | C |  | Monthly earnings | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | Top 25% Earners |  | main | ✓ |  |  |  | -104.430 | 117.845 |  | Table A5, col Top 25% Earners, row Monthly earnings |
| T1 | C |  | Monthly earnings | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Monthly earnings |
| T1 | T1 | C | Monthly earnings | Bottom 75% Earners |  | main | ✓ |  |  |  | 4.870 | 9.492 |  | Table A5, col Bottom 75% Earners, row Monthly earnings |
| T1 | C |  | Earnings from fixed-price jobs | full sample |  | reference | ✓ |  | 34.121 |  |  |  |  | Table A5, col All, row Fixed-price job earnings |
| T1 | T1 | C | Earnings from fixed-price jobs | full sample |  | main | ✓ |  |  |  | -10.316 | 26.703 |  | Table A5, col All, row Fixed-price job earnings |
| T1 | C |  | Earnings from fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Fixed-price job earnings |
| T1 | T1 | C | Earnings from fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | -40.043 | 105.854 |  | Table A5, col Top 25% Earners, row Fixed-price job earnings |
| T1 | C |  | Earnings from fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Fixed-price job earnings |
| T1 | T1 | C | Earnings from fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.308 | 2.272 |  | Table A5, col Bottom 75% Earners, row Fixed-price job earnings |
| T1 | C |  | Normalized earnings from fixed-price jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized earnings from fixed-price jobs | full sample |  | main | ✓ |  |  |  | 0.087 | 0.11 |  | Table A5, col All, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized earnings from fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized earnings from fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.071 | 0.269 |  | Table A5, col Top 25% Earners, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized earnings from fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings |
| T1 | T1 | C | Normalized earnings from fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.134 | 0.115 |  | Table A5, col Bottom 75% Earners, row Normalized fixed-price job earnings |
| T1 | C |  | Normalized earnings from hourly jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized earnings from hourly jobs | full sample |  | main | ✓ |  |  |  | -0.009 | 0.149 |  | Table A5, col All, row Normalized hourly-job earnings |
| T1 | C |  | Normalized earnings from hourly jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized earnings from hourly jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.008 | 0.318 |  | Table A5, col Top 25% Earners, row Normalized hourly-job earnings |
| T1 | C |  | Normalized earnings from hourly jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings |
| T1 | T1 | C | Normalized earnings from hourly jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.007 | 0.167 |  | Table A5, col Bottom 75% Earners, row Normalized hourly-job earnings |
| T1 | C |  | Median completion time for fixed-price jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | full sample |  | main | ✓ |  |  |  | -0.001 | 0.048 |  | Table A5, col All, row Median completion time for fixed-price jobs |
| T1 | C |  | Median completion time for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.076 | 0.08 |  | Table A5, col Top 25% Earners, row Median completion time for fixed-price jobs |
| T1 | C |  | Median completion time for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs |
| T1 | T1 | C | Median completion time for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.032 | 0.06 |  | Table A5, col Bottom 75% Earners, row Median completion time for fixed-price jobs |
| T1 | C |  | Relative proposed completion time for fixed-price jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col All, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative proposed completion time for fixed-price jobs | full sample |  | main | ✓ |  |  |  | -0.021 | 0.063 |  | Table A5, col All, row Relative fixed-price job completion time bid |
| T1 | C |  | Relative proposed completion time for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative proposed completion time for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.163 | 0.107 |  | Table A5, col Top 25% Earners, row Relative fixed-price job completion time bid |
| T1 | C |  | Relative proposed completion time for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid |
| T1 | T1 | C | Relative proposed completion time for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.040 | 0.079 |  | Table A5, col Bottom 75% Earners, row Relative fixed-price job completion time bid |
| T1 | C |  | Average client rating score | full sample |  | reference | ✓ |  | 4.847 |  |  |  |  | Table A6, col All, row Overall ratings |
| T1 | T1 | C | Average client rating score | full sample |  | main | ✓ |  |  |  | -0.003 | 0.062 |  | Table A6, col All, row Overall ratings |
| T1 | C |  | Average client rating score | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Overall ratings |
| T1 | T1 | C | Average client rating score | Top 25% Earners |  | main | ✓ |  |  |  | -0.115 | 0.11 |  | Table A6, col Top 25% Earners, row Overall ratings |
| T1 | C |  | Average client rating score | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Overall ratings |
| T1 | T1 | C | Average client rating score | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.058 | 0.075 |  | Table A6, col Bottom 75% Earners, row Overall ratings |
| T1 | C |  | Client ratings on fixed-price jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Fixed-price job ratings |
| T1 | T1 | C | Client ratings on fixed-price jobs | full sample |  | main | ✓ |  |  |  | 0.052 | 0.366 |  | Table A6, col All, row Fixed-price job ratings |
| T1 | C |  | Client ratings on fixed-price jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Fixed-price job ratings |
| T1 | T1 | C | Client ratings on fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | 0.033 | 0.483 |  | Table A6, col Top 25% Earners, row Fixed-price job ratings |
| T1 | C |  | Client ratings on fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Fixed-price job ratings |
| T1 | T1 | C | Client ratings on fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.063 | 0.517 |  | Table A6, col Bottom 75% Earners, row Fixed-price job ratings |
| T1 | C |  | Share of fixed-price contracts rated | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price contracts rated | full sample |  | main | ✓ |  |  |  | 0.037 | 0.04 |  | Table A6, col All, row Share of fixed-price ratings |
| T1 | C |  | Share of fixed-price contracts rated | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price contracts rated | Top 25% Earners |  | main | ✓ |  |  |  | -0.013 | 0.059 |  | Table A6, col Top 25% Earners, row Share of fixed-price ratings |
| T1 | C |  | Share of fixed-price contracts rated | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings |
| T1 | T1 | C | Share of fixed-price contracts rated | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.061 | 0.053 |  | Table A6, col Bottom 75% Earners, row Share of fixed-price ratings |
| T1 | C |  | Client ratings on hourly jobs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A6, col All, row Hourly-job rating |
| T1 | T1 | C | Client ratings on hourly jobs | full sample |  | main | ✓ |  |  |  | 0.213 | 0.369 |  | Table A6, col All, row Hourly-job rating |
| T1 | C |  | Client ratings on hourly jobs | Top 25% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Top 25% Earners, row Hourly-job rating |
| T1 | T1 | C | Client ratings on hourly jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.377 | 0.417 |  | Table A6, col Top 25% Earners, row Hourly-job rating |
| T1 | C |  | Client ratings on hourly jobs | Bottom 75% Earners |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Bottom 75% Earners, row Hourly-job rating |
| T1 | T1 | C | Client ratings on hourly jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.760 | 0.654 |  | Table A6, col Bottom 75% Earners, row Hourly-job rating |
| T1 | C |  | Log of number of bids | full sample |  | reference | ✓ |  | 1.419 |  |  |  |  | Table A7, col log Nbr Bids All (1), row Treatment |
| T1 | T1 | C | Log of number of bids | full sample |  | main | ✓ |  |  |  | 0.041 | 0.058 |  | Table A7, col log Nbr Bids All (1), row Treatment |
| T1 | C |  | Log of number of bids | Top 25% Earners |  | reference | ✓ |  | 2.137 |  |  |  |  | Table A7, col log Nbr Bids Top 25% (2), row Treatment |
| T1 | T1 | C | Log of number of bids | Top 25% Earners |  | main | ✓ |  |  |  | 0.010 | 0.103 |  | Table A7, col log Nbr Bids Top 25% (2), row Treatment |
| T1 | C |  | Log of number of bids | Bottom 75% Earners |  | reference | ✓ |  | 1.189 |  |  |  |  | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment |
| T1 | T1 | C | Log of number of bids | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.054 | 0.068 |  | Table A7, col log Nbr Bids Bottom 75% (3), row Treatment |
| T1 | C |  | Log of bid price for fixed-price jobs | full sample |  | reference | ✓ |  | 5.603 |  |  |  |  | Table A7, col log Fixed Bid Price All (4), row Treatment |
| T1 | T1 | C | Log of bid price for fixed-price jobs | full sample |  | main | ✓ |  |  |  | -0.033 | 0.124 |  | Table A7, col log Fixed Bid Price All (4), row Treatment |
| T1 | C |  | Log of bid price for fixed-price jobs | Top 25% Earners |  | reference | ✓ |  | 6.357 |  |  |  |  | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment |
| T1 | T1 | C | Log of bid price for fixed-price jobs | Top 25% Earners |  | main | ✓ |  |  |  | -0.095 | 0.215 |  | Table A7, col log Fixed Bid Price Top 25% (5), row Treatment |
| T1 | C |  | Log of bid price for fixed-price jobs | Bottom 75% Earners |  | reference | ✓ |  | 5.329 |  |  |  |  | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment |
| T1 | T1 | C | Log of bid price for fixed-price jobs | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.022 | 0.148 |  | Table A7, col log Fixed Bid Price Bottom 75% (6), row Treatment |
| T1 | C |  | Log of bid hourly rate | full sample |  | reference | ✓ |  | 3.118 |  |  |  |  | Table A7, col log Hourly Bid Price All (7), row Treatment |
| T1 | T1 | C | Log of bid hourly rate | full sample |  | main | ✓ |  |  |  | -0.023 | 0.027 |  | Table A7, col log Hourly Bid Price All (7), row Treatment |
| T1 | C |  | Log of bid hourly rate | Top 25% Earners |  | reference | ✓ |  | 3.595 |  |  |  |  | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment |
| T1 | T1 | C | Log of bid hourly rate | Top 25% Earners |  | main | ✓ |  |  |  | -0.004 | 0.032 |  | Table A7, col log Hourly Bid Price Top 25% (8), row Treatment |
| T1 | C |  | Log of bid hourly rate | Bottom 75% Earners |  | reference | ✓ |  | 2.939 |  |  |  |  | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment |
| T1 | T1 | C | Log of bid hourly rate | Bottom 75% Earners |  | main | ✓ |  |  |  | -0.030 | 0.035 |  | Table A7, col log Hourly Bid Price Bottom 75% (9), row Treatment |
| T1 | C |  | Average likelihood of having any feedback in a month | full sample |  | reference | ✓ |  | 0.197 |  |  |  |  | Table A8, col If Rating All (1), row Treatment |
| T1 | T1 | C | Average likelihood of having any feedback in a month | full sample |  | main | ✓ |  |  |  | 0.019 | 0.019 |  | Table A8, col If Rating All (1), row Treatment |
| T1 | C |  | Average likelihood of having any feedback in a month | Top 25% Earners |  | reference | ✓ |  | 0.35 |  |  |  |  | Table A8, col If Rating Top 25% (2), row Treatment |
| T1 | T1 | C | Average likelihood of having any feedback in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.062 | 0.043 |  | Table A8, col If Rating Top 25% (2), row Treatment |
| T1 | C |  | Average likelihood of having any feedback in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.148 |  |  |  |  | Table A8, col If Rating Bottom 75% (3), row Treatment |
| T1 | T1 | C | Average likelihood of having any feedback in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.008 | 0.02 |  | Table A8, col If Rating Bottom 75% (3), row Treatment |
| T1 | C |  | Average likelihood of having feedback on an hourly job in a month | full sample |  | reference | ✓ |  | 0.105 |  |  |  |  | Table A8, col If Hourly Rating All (4), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on an hourly job in a month | full sample |  | main | ✓ |  |  |  | 0.020 | 0.014 |  | Table A8, col If Hourly Rating All (4), row Treatment |
| T1 | C |  | Average likelihood of having feedback on an hourly job in a month | Top 25% Earners |  | reference | ✓ |  | 0.198 |  |  |  |  | Table A8, col If Hourly Rating Top 25% (5), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on an hourly job in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.069 ∗∗ | 0.034 | ∗∗ | Table A8, col If Hourly Rating Top 25% (5), row Treatment |
| T1 | C |  | Average likelihood of having feedback on an hourly job in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.075 |  |  |  |  | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on an hourly job in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.007 | 0.015 |  | Table A8, col If Hourly Rating Bottom 75% (6), row Treatment |
| T1 | C |  | Average likelihood of having feedback on a fixed-price job in a month | full sample |  | reference | ✓ |  | 0.134 |  |  |  |  | Table A8, col If Fixed Rating All (7), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on a fixed-price job in a month | full sample |  | main | ✓ |  |  |  | 0.013 | 0.015 |  | Table A8, col If Fixed Rating All (7), row Treatment |
| T1 | C |  | Average likelihood of having feedback on a fixed-price job in a month | Top 25% Earners |  | reference | ✓ |  | 0.245 |  |  |  |  | Table A8, col If Fixed Rating Top 25% (8), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on a fixed-price job in a month | Top 25% Earners |  | main | ✓ |  |  |  | 0.022 | 0.037 |  | Table A8, col If Fixed Rating Top 25% (8), row Treatment |
| T1 | C |  | Average likelihood of having feedback on a fixed-price job in a month | Bottom 75% Earners |  | reference | ✓ |  | 0.098 |  |  |  |  | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment |
| T1 | T1 | C | Average likelihood of having feedback on a fixed-price job in a month | Bottom 75% Earners |  | main | ✓ |  |  |  | 0.012 | 0.016 |  | Table A8, col If Fixed Rating Bottom 75% (9), row Treatment |
| T1 | C |  | Copilot usage | full sample |  | reference | ✓ |  | 20.0 |  |  |  |  | text |
| T1 | T1 | C | Copilot usage | full sample |  | main | ✓ |  | 78.7 |  |  |  |  | text |

### Checks: 95 failing, 427 warnings

- **fail** `tasks[0].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[87].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[89].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[91].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[93].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[95].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[97].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[99].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[101].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[103].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[107].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[109].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[113].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[115].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[119].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[121].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[125].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[127].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[131].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[133].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[135].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[137].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[139].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[141].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[143].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[145].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[147].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[149].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[151].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[153].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[155].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[157].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[161].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[163].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[165].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[167].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[169].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[171].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[173].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[175].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[177].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[179].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
- **fail** `tasks[0].results[181].stats` quote_not_found: quote not found in the PDF text (p. 8): "We did not restrict the sampled freelancers’ access to other generative AI tools; however, we collected information on t"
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
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 4.995 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 1.425 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 0.338 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 0.29 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 0.368 does not appear in its quote
- **fail** `tasks[0].results[81].stats:mean` number_not_in_quote: mean = 0.338 does not appear in its quote
- **fail** `tasks[0].results[83].stats:mean` number_not_in_quote: mean = 0.29 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = 0.368 does not appear in its quote
- **fail** `tasks[0].results[183].stats:mean` number_not_in_quote: mean = 1.419 does not appear in its quote
- **fail** `tasks[0].results[185].stats:mean` number_not_in_quote: mean = 2.137 does not appear in its quote
- **fail** `tasks[0].results[187].stats:mean` number_not_in_quote: mean = 1.189 does not appear in its quote
- **fail** `tasks[0].results[189].stats:mean` number_not_in_quote: mean = 5.603 does not appear in its quote
- **fail** `tasks[0].results[191].stats:mean` number_not_in_quote: mean = 6.357 does not appear in its quote
- **fail** `tasks[0].results[193].stats:mean` number_not_in_quote: mean = 5.329 does not appear in its quote
- **fail** `tasks[0].results[195].stats:mean` number_not_in_quote: mean = 3.118 does not appear in its quote
- **fail** `tasks[0].results[197].stats:mean` number_not_in_quote: mean = 3.595 does not appear in its quote
- **fail** `tasks[0].results[199].stats:mean` number_not_in_quote: mean = 2.939 does not appear in its quote
- **fail** `tasks[0].results[201].stats:mean` number_not_in_quote: mean = 0.197 does not appear in its quote
- **fail** `tasks[0].results[203].stats:mean` number_not_in_quote: mean = 0.35 does not appear in its quote
- **fail** `tasks[0].results[205].stats:mean` number_not_in_quote: mean = 0.148 does not appear in its quote
- **fail** `tasks[0].results[207].stats:mean` number_not_in_quote: mean = 0.105 does not appear in its quote
- **fail** `tasks[0].results[209].stats:mean` number_not_in_quote: mean = 0.198 does not appear in its quote
- **fail** `tasks[0].results[211].stats:mean` number_not_in_quote: mean = 0.075 does not appear in its quote
- **fail** `tasks[0].results[213].stats:mean` number_not_in_quote: mean = 0.134 does not appear in its quote
- **fail** `tasks[0].results[215].stats:mean` number_not_in_quote: mean = 0.245 does not appear in its quote
- **fail** `tasks[0].results[217].stats:mean` number_not_in_quote: mean = 0.098 does not appear in its quote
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
- estimands: 101 in both runs, 0 only here, 0 only in r2
- estimates: 121 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('online_freelancing_data', 'worker_household_survey') by 2 of 3 readings; also ('experimental_data', 'online_freelancing_data', 'worker_household_survey') (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 43 (1)
