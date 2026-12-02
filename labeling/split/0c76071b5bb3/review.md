# Split extraction, a trial — Generative AI at Work (0c76071b5bb3)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 130,242 input and 61,336 output tokens, about $1.00. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chat | Providing technical support to customers via chat. | 5,179 customer support agents working for a Fortune 500 enterprise software company | p. 9 ✓ “answering technical support questions from US-based small business owners.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | No AI access (Control) | Standard customer support work without generative AI recommendations. | Customer service agents before receiving the AI tool or who never receive it | 5179 | p. 11 ✓ “3 million chats by 5,179 agents.” | p. 11 ✓ “agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre”)” |
| T1 | T1 |  |  | AI model deployed | Access to generative AI recommendations for customer responses and technical links. | Customer service agents who receive access to the AI tool | 1636 | p. 11 ✓ “we observe 1.2 million chats by 1,636 agents in the post-AI period.” | p. 2 ✓ “monitors customer chats and provides agents with real-time suggestions for how to respond.” |
| T2 | T1 |  |  | AI system outage | Periods during which the AI system fails to provide recommendations to agents who otherwise have access. | Agents experiencing a software outage after deployment |  |  | p. 20 ✓ “periods in which a significant fraction of chats are impacted by outages.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_rph | Resolutions per hour (RPH) | chats per hour | up | performance | throughput | productivity_time | worker | calculated by our data firm based on resolution and handling metrics | p. 12 ✓ “the number of chats a worker is able to successfully resolve per hour” |
| o_log_rph | Log Resolutions per hour | log chats per hour | up | performance | throughput | productivity_time | worker | calculated by taking the natural log of RPH | p. 14 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| o_aht | Average handle time (AHT) | minutes | down | performance | duration | productivity_time | worker | average length of time an agent takes to finish a chat | p. 12 ✓ “the average time an agent takes to finish a chat” |
| o_log_aht | Log Average handle time | log minutes | down | performance | duration | productivity_time | worker | log transformation of handle time | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| o_cph | Chats per hour (CPH) | chats per hour | up | performance | throughput | productivity_time | worker | accounting for multiple simultaneous conversations | p. 12 ✓ “the number of conversations they are able to handle per hour” |
| o_log_cph | Log Chats per hour | log chats per hour | up | performance | throughput | productivity_time | worker | log transformation of chats per hour | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| o_rr | Resolution rate | share | up | performance | pass_rate | productivity_quality | worker | share of conversations that the agent successfully resolves | p. 12 ✓ “the share of conversations that the agent successfully resolves” |
| o_log_rr | Log Resolution rate | log share | up | performance | pass_rate | productivity_quality | worker | log transformation of resolution rate | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| o_nps | Net promoter score (NPS) | score | up | subjective |  | secondary_outcome | recipient | randomly surveying customers after a chat | p. 12 ✓ “percentage of customers who would recommend an agent minus the percentage who would not.” |
| o_log_nps | Log Net promoter score | log score | up | subjective |  | secondary_outcome | recipient | log transformation of net promoter score | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| o_cust_sent | Mean customer sentiment | index -1 to 1 | up | subjective |  | secondary_outcome | recipient | using SiEBERT, an LLM fine-tuned for sentiment analysis | p. 24 ✗ “We compute separate sentiment scores for both agent and customer text.” |
| o_agent_sent | Mean agent sentiment | index -1 to 1 | up | subjective |  | secondary_outcome | worker | using SiEBERT sentiment analysis | p. 26 ✓ “In a given conversation, we compute separate sentiment scores for both” |
| o_manager | Share of chats requesting manager assistance | percentage | down | behaviour |  | productivity_quality | recipient | share of an agent's chats in which a customer requests to speak to a manager | p. 25 ✓ “the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| o_attrition | Attrition Likelihood | percentage | down | labour_market |  | employment_hiring | worker | tracking if agents leave the firm | p. 26 ✓ “compare attrition rates among treated agents to those of untreated agents with the same tenure.” |
| o_call_duration | Call duration | log minutes | down | performance | duration | productivity_time | worker | chat level duration during outages | p. 20 ✓ “decline in the duration of individual chats” |
| o_text_sim | Within-person textual similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion | worker | cosine similarities of their associated vectors using all-MiniLM-L6-v2 | p. 22 ✓ “compare the similarity of conversations by looking at the cosine similarities of their associated vectors” |
| o_text_diff | Textual Difference Pre vs Post AI | difference in cosine similarity | neutral | behaviour |  | other | worker | difference between pre-AI corpus and post-AI corpus | p. 23 ✓ “pre- versus post-deployment change in textual content” |
| o_text_sim_hl | Across-person text similarity (High vs Low Skill) | cosine similarity | up | performance | dispersion | performance_dispersion | worker | cosine similarity between high- and low-skill agents | p. 23 ✓ “cosine similarity between high- and low-skill agents at specific moments in calendar time” |
| o_adherence | AI Percent Adherence | percentage | up | behaviour |  | adoption_usage | worker | clicking to copy suggested text or inputting something similar | p. 18 ✓ “share of AI recommendations that each agent follows.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_full | T1 | T1 vs C | o_rph | full sample |  | ai_vs_no_ai |  | Table 2 | In Customer support chat, AI model deployed versus No AI access (Control) on Resolutions per hour (RPH) | p. 14 ✓ “access to AI recommendations increases resolutions per hour by 0.47 chats” |
| est_log_rph_full | T1 | T1 vs C | o_log_rph | full sample |  | ai_vs_no_ai |  | Table 2, Table A.1, Figure A.3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour | p. 14 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| est_aht_full | T1 | T1 vs C | o_aht | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Average handle time (AHT) | p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats” |
| est_cph_full | T1 | T1 vs C | o_cph | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Chats per hour (CPH) | p. 14 ✓ “Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| est_rr_full | T1 | T1 vs C | o_rr | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Resolution rate | p. 14 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates” |
| est_nps_full | T1 | T1 vs C | o_nps | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Net promoter score (NPS) | p. 15 ✓ “Column 4 finds no economically significant change in customer satisfaction” |
| est_log_aht_full | T1 | T1 vs C | o_log_aht | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Average handle time | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| est_log_cph_full | T1 | T1 vs C | o_log_cph | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Chats per hour | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| est_log_rr_full | T1 | T1 vs C | o_log_rr | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolution rate | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| est_log_nps_full | T1 | T1 vs C | o_log_nps | full sample |  | ai_vs_no_ai |  | Table 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Net promoter score | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| est_cust_sent_full | T1 | T1 vs C | o_cust_sent | full sample |  | ai_vs_no_ai |  | Table 4 | In Customer support chat, AI model deployed versus No AI access (Control) on Mean customer sentiment | p. 25 ✓ “access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points” |
| est_agent_sent_full | T1 | T1 vs C | o_agent_sent | full sample |  | ai_vs_no_ai |  | Table 4 | In Customer support chat, AI model deployed versus No AI access (Control) on Mean agent sentiment | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points” |
| est_log_rph_skill_q1 | T1 | T1 vs C | o_log_rph | Lowest skill quintile |  | ai_vs_no_ai |  | Figure 5 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Lowest skill quintile | p. 15 ✓ “productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| est_log_rph_skill_q5 | T1 | T1 vs C | o_log_rph | Highest skill quintile |  | ai_vs_no_ai |  | Figure 5 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Highest skill quintile | p. 15 ✓ “AI assistance does not lead to any productivity increase for the most skilled workers” |
| est_log_rph_tenure_0 | T1 | T1 vs C | o_log_rph | 0 Mos. tenure |  | ai_vs_no_ai |  | Figure 5 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for 0 Mos. tenure | p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points” |
| est_log_rph_tenure_12plus | T1 | T1 vs C | o_log_rph | >12 Mos. tenure |  | ai_vs_no_ai |  | Figure 5 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for >12 Mos. tenure | p. 16 ✓ “we see no effect for agents with more than a year of tenure.” |
| est_log_rph_adh_q1 | T1 | T1 vs C | o_log_rph | Lowest initial adherence quintile |  | ai_vs_no_ai |  | Figure 9 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Lowest initial adherence quintile | p. 19 ✓ “steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile” |
| est_log_rph_m0 | T1 | T1 vs C | o_log_rph | full sample | Month 0 | ai_vs_no_ai |  | Figure 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, at Month 0 | p. 14 ✓ “immediate increase in productivity in the first month of deployment.” |
| est_log_rph_m1 | T1 | T1 vs C | o_log_rph | full sample | Month 1 | ai_vs_no_ai |  | Figure 3 | In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, at Month 1 | p. 14 ✓ “This effect grows slightly in the second month” |
| est_adh_low_m0 | T1 | T1 vs C | o_adherence | Low initial adherence (bottom tercile) | Month 0 | association |  | Figure 10 | In Customer support chat, AI model deployed versus No AI access (Control) on AI Percent Adherence, for Low initial adherence (bottom tercile), at Month 0 | p. 19 ✓ “those in the bottom tercile initially follow recommendations less than 20% of the time” |
| est_adh_low_m5 | T1 | T1 vs C | o_adherence | Low initial adherence (bottom tercile) | Month 5 | association |  | Figure 10 | In Customer support chat, AI model deployed versus No AI access (Control) on AI Percent Adherence, for Low initial adherence (bottom tercile), at Month 5 | p. 19 ✓ “by month five, their compliance rates have increased by over 50%” |
| est_dur_outage_w0 | T1 | T2 vs C | o_call_duration | full sample | Week 0 | ai_vs_no_ai |  | Figure 11 | In Customer support chat, AI system outage versus No AI access (Control) on Call duration, at Week 0 | p. 21 ✓ “we see an immediate decline in the duration of individual chats” |
| est_dur_outage_w15 | T1 | T2 vs C | o_call_duration | full sample | Week 15 | ai_vs_no_ai |  | Figure 11 | In Customer support chat, AI system outage versus No AI access (Control) on Call duration, at Week 15 | p. 21 ✓ “Panel B shows that the benefit of exposure to AI assistance increases with time during outage periods.” |
| est_dur_outage_adh_high_w15 | T1 | T2 vs C | o_call_duration | High initial adherence (top tercile) | Week 15 | ai_vs_no_ai |  | Figure 12 | In Customer support chat, AI system outage versus No AI access (Control) on Call duration, for High initial adherence (top tercile), at Week 15 | p. 21 ✓ “Panel A shows that workers with high initial AI adherence see large and fast declines” |
| est_text_sim_w5 | T1 | T1 vs C | o_text_sim | full sample | Week 5 | pre_vs_post |  | Figure 13 | In Customer support chat, AI model deployed versus No AI access (Control) on Within-person textual similarity, at Week 5 | p. 22 ✓ “conversations 12 to 5 weeks before deployment are quite similar to conversations 4 to 1 week before, but conversations 0 to 12 weeks after are all less similar.” |
| est_text_diff_q1 | T1 | T1 vs C | o_text_diff | Lowest skill quintile |  | pre_vs_post |  | Figure 13 | In Customer support chat, AI model deployed versus No AI access (Control) on Textual Difference Pre vs Post AI, for Lowest skill quintile | p. 23 ✓ “lower-skill agents (those in the bottom quintile of the pre-AI skill distribution) experience greater textual change” |
| est_text_sim_hl_full | T1 | T1 vs C | o_text_sim_hl | High skill vs Low skill |  | ai_vs_no_ai |  | Figure 14 | In Customer support chat, AI model deployed versus No AI access (Control) on Across-person text similarity (High vs Low Skill), for High skill vs Low skill | p. 49 ✓ “average text similarity between the top and bottom quintile of agents. The blue line” |
| est_manager_m5 | T1 | T1 vs C | o_manager | full sample | Month 5 | ai_vs_no_ai |  | Figure 16 | In Customer support chat, AI model deployed versus No AI access (Control) on Share of chats requesting manager assistance, at Month 5 | p. 26 ✓ “almost 25% decline in customer requests to speak to a manager.” |
| est_attrition_tenure_0 | T1 | T1 vs C | o_attrition | 0 Mos. tenure |  | ai_vs_no_ai |  | Figure 17 | In Customer support chat, AI model deployed versus No AI access (Control) on Attrition Likelihood, for 0 Mos. tenure | p. 26 ✓ “strongest reductions in attrition among newer agents, those with less than 6 months of experience.” |

## b. The exhibits as printed

### Table 1 (p. 53) — Applicant Summary Statistics

Cells found on the page: 44/44 (table_cells).

| Variable | All | Never Treated | Treated, Pre | Treated, Post |
|---|---|---|---|---|
| Chats | 3,007,501 | 945,954 | 882,105 | 1,180,446 |
| Agents | 5,179 | 3,523 | 1,341 | 1,636 |
| Number of Teams | 133 | 111 | 80 | 81 |
| Share US Agents | .11 | .15 | .081 | .072 |
| Distinct Locations | 25 | 25 | 18 | 17 |
| Average Chats per Month | 127 | 83 | 147 | 188 |
| Average Handle Time (Min) | 41 | 43 | 43 | 35 |
| St. Average Handle Time (Min) | 23 | 24 | 24 | 22 |
| Resolution Rate | .82 | .78 | .82 | .84 |
| Resolutions Per Hour | 2.1 | 1.7 | 2 | 2.5 |
| Customer Satisfaction (NPS) | 79 | 78 | 80 | 80 |

*Notes:* Notes: This table shows conversations, agent characteristics and issue resolution rates, customer satisfaction and average call duration. The sample in Column 1 consists of all agents in our sample. Column 2 includes control agents who were never given access to the AI model. Column 3 and 4 present pre-and-post AI model deployment summary statistics for treated agents who were given access to the AI model. All data come from the firm’s internal software systems.

### Table 2 (p. 54) — Main Effects: Productivity (Resolutions per Hour)

Cells found on the page: 31/31 (table_cells).

| VARIABLES | (1) Res./Hr | (2) Res./Hr | (3) Res./Hr | (4) Log(Res./Hr) | (5) Log(Res./Hr) | (6) Log(Res./Hr) |
|---|---|---|---|---|---|---|
| Post AI X Ever Treated | 0.468*** | 0.371*** | 0.301*** | 0.221*** | 0.180*** | 0.138*** |
| Post AI X Ever Treated (SE) | (0.0542) | (0.0520) | (0.0498) | (0.0211) | (0.0188) | (0.0199) |
| Ever Treated | 0.109* |  |  | 0.0572* |  |  |
| Ever Treated (SE) | (0.0582) |  |  | (0.0316) |  |  |
| Observations | 13,225 | 12,328 | 12,328 | 12,776 | 11,904 | 11,904 |
| R-squared | 0.250 | 0.563 | 0.575 | 0.260 | 0.571 | 0.592 |
| Year Month FE | YES | YES | YES | YES | YES | YES |
| Location FE | YES | YES | YES | YES | YES | YES |
| Agent FE | - | YES | YES | - | YES | YES |
| Agent Tenure FE | - | - | YES | - | - | YES |
| DV Mean | 2.121 | 2.174 | 2.174 |  |  |  |

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table 3 (p. 55) — Main Effects: Additional Outcomes

Cells found on the page: 36/36 (table_cells).

| VARIABLES | (1) AHT | (2) Calls/Hr | (3) Res. Rate | (4) NPS | (5) Log(AHT) | (6) Log(Calls/Hr) | (7) Log(Res. Rate) | (8) Log(NPS) |
|---|---|---|---|---|---|---|---|---|
| Post AI X Ever Treated | -3.750*** | 0.366*** | 0.0128* | -0.128 | -0.0851*** | 0.149*** | 0.00973* | -0.000406 |
| Post AI X Ever Treated (SE) | (0.476) | (0.0363) | (0.00717) | (0.660) | (0.0110) | (0.0142) | (0.00529) | (0.00915) |
| Observations | 21,885 | 21,885 | 12,328 | 12,578 | 21,885 | 21,885 | 11,904 | 12,188 |
| R-squared | 0.590 | 0.564 | 0.369 | 0.525 | 0.622 | 0.610 | 0.394 | 0.565 |
| Year Month FE | YES | YES | YES | YES | YES | YES | YES | YES |
| Location FE | YES | YES | YES | YES | YES | YES | YES | YES |
| Agent FE | YES | YES | YES | YES | YES | YES | YES | YES |
| Agent Tenure FE | YES | YES | YES | YES | YES | YES | YES | YES |
| DV Mean | 40.65 | 2.557 | 0.821 | 79.58 |  |  |  |  |

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance. Post AI X Treated measures the impact of AI model deployment after deployment on treated agents for average handle time or average call duration, chats per hour, the number of chats an agent handles per hour, resolution rate, the share of technical support problems they can resolve and net promoter score (NPS), an estimate of customer satisfaction, and each metrics corresponding natural log equivalents. All specifications include agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table 4 (p. 56) — Agent and Customer Sentiment

Cells found on the page: 10/10 (table_cells).

| VARIABLES | (1) Mean(Customer Sentiment) | (2) Mean(Agent Sentiment) |
|---|---|---|
| Post AI X Ever Treated | 0.177*** | 0.0198*** |
| Post AI X Ever Treated (SE) | (0.0133) | (0.00315) |
| Observations | 21,218 | 21,218 |
| R-squared | 0.485 | 0.596 |
| Year Month FE | YES | YES |
| Location FE | YES | YES |
| Agent FE | YES | YES |
| Agent Tenure FE | YES | YES |
| DV Mean | 0.141 | 0.896 |

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment. All specifications include agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure, which account for differing likelihood of attrition by agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table A.1 (p. 67) — Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

Cells found on the page: 20/20 (table_cells).

|  | Point Estimate | Standard Error | Lower Bound 95% Confidence Interval | Upper Bound 95% Confidence Interval |
|---|---|---|---|---|
| TWFE-OLS | 0.137 | 0.014 | 0.108 | 0.165 |
| Borusyak-Jaravel-Spiess | 0.257 | 0.028 | 0.203 | 0.311 |
| Callaway-Sant’Anna | 0.239 | 0.025 | 0.189 | 0.289 |
| DeChaisemartin-D’Haultfoeuille | 0.116 | 0.021 | 0.075 | 0.156 |
| Sun-Abraham | 0.237 | 0.037 | 0.165 | 0.308 |

*Notes:* Notes: This table shows the impact of AI model deployment on the log of our main productivity outcome, resolutions per hour, using robust difference-in-differences estimators introduced in Borusyak et al.(2022), Callaway and Sant’Anna(2021), de Chaisemartin and D’Haultfœuille(2020) and Sun and Abraham(2021). All regressions include agent level, chat-year fixed effects and controls for agent tenure. The standard errors are clustered at the agent level.

### Figure 1 (p. 36) — Sample AI Output

A sample illustration of AI-generated responses in a chat interface

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Kernel density plots of productivity outcomes by AI treatment group

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Event study coefficients and confidence intervals for resolutions per hour over event time

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Event study coefficients and confidence intervals for additional outcomes over event time

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Point estimates of the AI impact on resolutions per hour across different skill and tenure groups

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Point estimates for additional outcomes across different agent skill quintiles

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Point estimates for additional outcomes across different agent tenure bins

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Resolutions per hour plotted over job tenure for different deployment cohorts

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Distribution of AI adherence and AI impact estimates by initial adherence quintile

### Figure 10 (p. 45) — AI Adherence over Time

Share of AI recommendations followed over time, categorized by initial adherence, tenure, and skill

### Figure 11 (p. 46) — Productivity during AI System Outages

Event study plots of chat duration during outage and non-outage periods

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Event study plots for the impact of AI outages on call duration by initial AI adherence subgroups

### Figure 13 (p. 48) — Within Agent Textual Analysis

Within-person text similarity over event time and textual difference by skill group

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Average text similarity between the top and bottom skill quintiles over calendar time

### Figure 15 (p. 50) — Conversation Sentiment

Distributions and event studies of customer and agent sentiments

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Event study coefficients and confidence intervals for requests for manager assistance

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Point estimates of AI impact on worker attrition likelihood across tenure and skill groups

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Sample AI-generated technical link visible to agents

### Figure A.2 (p. 59) — Deployment Timeline

Share of agents onboarded onto the AI system over the study period

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Event studies using robust difference-in-differences estimators for resolutions per hour

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Performance over tenure for different cohorts across additional productivity metrics

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Estimates for additional performance metrics by quintile of initial AI adherence

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Residualized percentage of AI suggestions followed over time by different subgroups

### Figure A.7 (p. 64) — Sample AI Outage

Share of post-treatment chats with no AI suggestions during an outage period

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Impact of AI on customer sentiment by agent tenure and ex-ante productivity

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Impact of AI on customer requests for manager assistance by skill and tenure

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity due to AI assistance
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Percentage increase in resolved chats per hour from AI assistance
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for less-skilled workers
- p. 7 ✓ “The GPT-3 model included 175 billion parameters, was trained on 300 billion tokens, and generated approximately $5 million dollars in computing costs alone; the GPT-4 model, meanwhile, is estimated to include 1.8 trillion parameters, trained on 13 trillion tokens, at a rumored computing-only cost of $ 65 million (Li,2020; Brown et al., 2020; Patel and Wong,2023)” — Specifications and costs of GPT-3 and GPT-4 models
- p. 10 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Turnover rates and costs per agent in contact centers
- p. 10 ✓ “To address these workforce challenges, the average supervisor spends at least 20 hours per week coaching agents with lower performance (Berg et al.,2018).” — Time spent coaching agents by supervisors
- p. 11 ✓ “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Average length of customer support sessions
- p. 13 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Length and size of the initial randomized pilot
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total sample size of chats and agents
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Sample size in the post-AI period
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Percentage of agents located outside the US
- p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Average resolutions per hour for never-treated vs post-treatment agents
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Effect of AI access on resolutions per hour without agent FE
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Effect of AI access on resolutions per hour with full controls
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average duration of customer chats due to AI
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in chats an agent handles per hour
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in chats handled per hour
- p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Increase in chat resolution rates
- p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Effect of AI on customer satisfaction (Net Promoter Score)
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity increase for workers in the lowest skill quintile
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity increase for least experienced agents
- p. 19 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Baseline resolutions per hour for starting agents
- p. 19 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity of never treated agents after 8-10 months
- p. 19 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity of always-treated agents over time
- p. 19 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence rate to AI recommendations
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Summary statistics of agent adherence to AI recommendations
- p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains across different adherence quintiles
- p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Compliance rate over time for most initially compliant agents
- p. 21 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Change in adherence over time for less initially compliant agents
- p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial adherence rates by worker tenure
- p. 22 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Typical share of chats without AI recommendations during normal function
- p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Decline in individual chat duration in non-outage periods
- p. 23 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Estimated chat duration decline during AI outage periods
- p. 24 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of 0.68 in our model.” — Example of cosine similarity score between two sentences
- p. 25 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Distribution and mean of customer sentiments
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Mean sentiment score for agents
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Impact of AI access on customer sentiment
- p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Impact of AI access on agent sentiment
- p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Reduction in customer requests for manager escalation due to AI
- p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Reduction in attrition for newer agents due to AI access

## c. The estimates mapped to the estimands

### est_rph_full — In Customer support chat, AI model deployed versus No AI access (Control) on Resolutions per hour (RPH)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_full_1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | TWFE without agent or tenure fixed effects |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | outcome_units | 0.0542 |  |  | *** |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0.221” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| est_rph_full_2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | TWFE with agent FE but no tenure FE |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | outcome_units | 0.052 |  |  | *** |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0.221” |  |
| est_rph_full_3 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | TWFE with agent and tenure fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | outcome_units | 0.0498 |  |  | *** |  | agent location level | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |

*Why est_rph_full_3 is the main estimate:* The table notes state 'columns 3 and 6, our preferred specification'.

### est_log_rph_full — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_rph_full_1 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | TWFE without agent or tenure fixed effects |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log_points | 0.0211 |  |  | *** |  | agent location level | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133” |  |
| est_log_rph_full_2 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | TWFE with agent FE but no tenure FE |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log_points | 0.0188 |  |  | *** |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301” |  |
| est_log_rph_full_3 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | TWFE with agent and tenure fixed effects |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log_points | 0.0199 |  |  | *** |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301” | p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” |
| est_log_rph_full_4 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log_points | 0.014 | [0.108, 0.165] |  |  |  | agent level | p. 67 ✓ “TWFE-OLS 0.137 0.014 0.108 0.165” |  |
| est_log_rph_full_5 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess estimator |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log_points | 0.028 | [0.203, 0.311] |  |  |  | agent level | p. 67 ✓ “Borusyak-Jaravel-Spiess 0.257 0.028 0.203 0.311” |  |
| est_log_rph_full_6 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna estimator |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log_points | 0.025 | [0.189, 0.289] |  |  |  | agent level | p. 67 ✓ “Callaway-Sant’Anna 0.239 0.025 0.189 0.289” |  |
| est_log_rph_full_7 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D’Haultfoeuille estimator |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log_points | 0.021 | [0.075, 0.156] |  |  |  | agent level | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille 0.116 0.021 0.075 0.156” |  |
| est_log_rph_full_8 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham estimator |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log_points | 0.037 | [0.165, 0.308] |  |  |  | agent level | p. 67 ✓ “Sun-Abraham 0.237 0.037 0.165 0.308” |  |

*Why est_log_rph_full_3 is the main estimate:* The table notes state 'columns 3 and 6, our preferred specification'.

### est_aht_full — In Customer support chat, AI model deployed versus No AI access (Control) on Average handle time (AHT)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_aht_full_1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | outcome_units | 0.476 |  |  | *** |  | agent location level | p. 55 ✓ “Post AI X Ever Treated -3.750*** (0.476)” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” |

*Why est_aht_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_cph_full — In Customer support chat, AI model deployed versus No AI access (Control) on Chats per hour (CPH)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cph_full_1 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | outcome_units | 0.0363 |  |  | *** |  | agent location level | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |

*Why est_cph_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_rr_full — In Customer support chat, AI model deployed versus No AI access (Control) on Resolution rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rr_full_1 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | outcome_units | 0.00717 |  |  | * |  | agent location level | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128* -0.128” | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |

*Why est_rr_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_nps_full — In Customer support chat, AI model deployed versus No AI access (Control) on Net promoter score (NPS)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nps_full_1 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | outcome_units | 0.66 |  |  |  |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0” | p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |

*Why est_nps_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_log_aht_full — In Customer support chat, AI model deployed versus No AI access (Control) on Log Average handle time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_aht_full_1 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log_points | 0.011 |  |  | *** |  | agent location level | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0” |  |

*Why est_log_aht_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_log_cph_full — In Customer support chat, AI model deployed versus No AI access (Control) on Log Chats per hour

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_cph_full_1 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log_points | 0.0142 |  |  | *** |  | agent location level | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128” |  |

*Why est_log_cph_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_log_rr_full — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolution rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_rr_full_1 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log_points | 0.00529 |  |  | * |  | agent location level | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133) (0.00315” |  |

*Why est_log_rr_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_log_nps_full — In Customer support chat, AI model deployed versus No AI access (Control) on Log Net promoter score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_nps_full_1 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | TWFE with agent and chat year and month fixed effects, and controls for agent location and tenure |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log_points | 0.00915 |  |  |  |  | agent location level | p. 55 ✓ “Post AI X Ever Treated -0.000406 (0.00915)” |  |

*Why est_log_nps_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_cust_sent_full — In Customer support chat, AI model deployed versus No AI access (Control) on Mean customer sentiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cust_sent_full_1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | TWFE estimating the impact of AI model deployment |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | outcome_units | 0.0133 |  |  | *** |  | agent location level | p. 56 ✓ “Post AI X Ever Treated 0.177*** (0.0133)” | p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why est_cust_sent_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_agent_sent_full — In Customer support chat, AI model deployed versus No AI access (Control) on Mean agent sentiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_agent_sent_full_1 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | TWFE estimating the impact of AI model deployment |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | outcome_units | 0.00315 |  |  | *** |  | agent location level | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133) (0” | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why est_agent_sent_full_1 is the main estimate:* Only one specification is reported for this outcome in the main table.

### est_log_rph_skill_q1 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Lowest skill quintile

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_rph_skill_q1_1 | main | text | difference-in-differences for Lowest skill quintile |  |  |  |  |  |  |  |  | 0.29 | difference_in_differences | log_points |  |  |  |  |  |  | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why est_log_rph_skill_q1_1 is the main estimate:* Number is only provided in text.

### est_log_rph_skill_q5 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Highest skill quintile

*No estimate mapped.*

### est_log_rph_tenure_0 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for 0 Mos. tenure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_rph_tenure_0_1 | main | text | difference-in-differences for 0 Mos. tenure |  |  |  |  |  |  |  |  | 0.38 | difference_in_differences | log_points |  |  |  |  |  |  | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why est_log_rph_tenure_0_1 is the main estimate:* Number is only provided in text.

### est_log_rph_tenure_12plus — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for >12 Mos. tenure

*No estimate mapped.*

### est_log_rph_adh_q1 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, for Lowest initial adherence quintile

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_log_rph_adh_q1_1 | main | text | difference-in-differences for agents in the lowest initial adherence quintile |  |  |  |  |  |  |  |  | 10 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why est_log_rph_adh_q1_1 is the main estimate:* Number is only provided in text.

### est_log_rph_m0 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, at Month 0

*No estimate mapped.*

### est_log_rph_m1 — In Customer support chat, AI model deployed versus No AI access (Control) on Log Resolutions per hour, at Month 1

*No estimate mapped.*

### est_adh_low_m0 — In Customer support chat, AI model deployed versus No AI access (Control) on AI Percent Adherence, for Low initial adherence (bottom tercile), at Month 0

*No estimate mapped.*

### est_adh_low_m5 — In Customer support chat, AI model deployed versus No AI access (Control) on AI Percent Adherence, for Low initial adherence (bottom tercile), at Month 5

*No estimate mapped.*

### est_dur_outage_w0 — In Customer support chat, AI system outage versus No AI access (Control) on Call duration, at Week 0

*No estimate mapped.*

### est_dur_outage_w15 — In Customer support chat, AI system outage versus No AI access (Control) on Call duration, at Week 15

*No estimate mapped.*

### est_dur_outage_adh_high_w15 — In Customer support chat, AI system outage versus No AI access (Control) on Call duration, for High initial adherence (top tercile), at Week 15

*No estimate mapped.*

### est_text_sim_w5 — In Customer support chat, AI model deployed versus No AI access (Control) on Within-person textual similarity, at Week 5

*No estimate mapped.*

### est_text_diff_q1 — In Customer support chat, AI model deployed versus No AI access (Control) on Textual Difference Pre vs Post AI, for Lowest skill quintile

*No estimate mapped.*

### est_text_sim_hl_full — In Customer support chat, AI model deployed versus No AI access (Control) on Across-person text similarity (High vs Low Skill), for High skill vs Low skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_text_sim_hl_full_1 | main | text | difference in means post-treatment |  | 0.55 |  |  | 0.61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 25 ✓ “Turning to the red diamonds, we see that, post-AI adoption, high- and low-skilled workers begin to use language that is more similar. The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small” |  |

*Why est_text_sim_hl_full_1 is the main estimate:* Number is only provided in text.

### est_manager_m5 — In Customer support chat, AI model deployed versus No AI access (Control) on Share of chats requesting manager assistance, at Month 5

*No estimate mapped.*

### est_attrition_tenure_0 — In Customer support chat, AI model deployed versus No AI access (Control) on Attrition Likelihood, for 0 Mos. tenure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_attrition_tenure_0_1 | main | text | comparing attrition rates among treated agents to those of untreated agents with the same tenure |  | 25 |  |  |  |  |  |  | 10 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why est_attrition_tenure_0_1 is the main estimate:* Number is only provided in text.

### Estimands without a number

- est_log_rph_skill_q5: The text states that AI assistance does not lead to any productivity increase for the most skilled workers, but it does not print a specific point estimate or number for this subgroup.
- est_log_rph_tenure_12plus: The text states that we see no effect for agents with more than a year of tenure, but it does not print a number.
- est_log_rph_m0: Figure 3 plots the event study without providing numeric labels, and the text describes an immediate increase without stating the exact value at Month 0.
- est_log_rph_m1: Figure 3 plots the event study without numeric labels for specific months.
- est_adh_low_m0: The text describes adherence rates generally ('less than 20%') but prints no precise estimate for Month 0 for this subgroup.
- est_adh_low_m5: The text describes the adherence for month five as 'just over half' but does not print a precise number.
- est_dur_outage_w0: Figure 11 plots the event study without printing numbers. The text only provides wide ranges ('15% to 25% declines').
- est_dur_outage_w15: Figure 11 displays the plotted path but prints no numerical value for Week 15.
- est_dur_outage_adh_high_w15: Figure 12 displays the event study for adherence subgroups without numbers.
- est_text_sim_w5: Figure 13 displays the values graphically without a table or numerical label for Week 5.
- est_text_diff_q1: Figure 13 Panel B uses a bar chart without printed numbers.
- est_manager_m5: Figure 16 is an event study plot and the text only gives a general 'almost 25% decline' relative to baseline, without the specific point estimate for Month 5.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 51 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5179 (p. 13 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Staggered rollout at a Fortune 500 firm." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chat" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 35 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Providing technical support to customers via chat." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI access (Control)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 11 ✓) |
| sample_population | "Customer service agents before receiving the AI tool or who never receive it" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 5179 (p. 11 ✓) |
| arm_description | "Standard customer support work without generative AI recommendations." (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI model deployed" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Customer service agents who receive access to the AI tool" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 11 ✓) |
| arm_description | "Access to generative AI recommendations for customer responses and technical links." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT" (p. 4 ✓) |
| ai_role | "human_review" (p. 4 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI system outage" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "Agents experiencing a software outage after deployment" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Periods during which the AI system fails to provide recommendations to agents who otherwise have access." (p. 20 ✓) |
| arm_notes | "Outage periods are used to study durable learning." |
| ai_model | null (p. 20 ✓) |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 3 arm(s), 43 result row(s) (17 reference-arm rows, 33 marked main). Quotes found: 121/121.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour (RPH) | full sample |  | reference |  |  | 2.121 |  |  |  |  | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | C |  | Log Resolutions per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Log Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average handle time (AHT) | full sample |  | reference | ✓ |  | 40.65 |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time (AHT) | full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | C |  | Chats per hour (CPH) | full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour (CPH) | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | C |  | Resolution rate | full sample |  | reference | ✓ |  | 0.821 |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | C |  | Net promoter score (NPS) | full sample |  | reference | ✓ |  | 79.58 |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Net promoter score (NPS) | full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | C |  | Log Average handle time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Log Average handle time | full sample |  | main | ✓ |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Log Chats per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log Chats per hour | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Log Resolution rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Log Resolution rate | full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Log Net promoter score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Log Net promoter score | full sample |  | main | ✓ |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Mean customer sentiment | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean customer sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Mean agent sentiment | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean agent sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Log Resolutions per hour | Lowest skill quintile |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log Resolutions per hour | Lowest skill quintile |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Log Resolutions per hour | 0 Mos. tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log Resolutions per hour | 0 Mos. tenure |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Log Resolutions per hour | Lowest initial adherence quintile |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log Resolutions per hour | Lowest initial adherence quintile |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Across-person text similarity (High vs Low Skill) | High skill vs Low skill |  | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Across-person text similarity (High vs Low Skill) | High skill vs Low skill |  | main | ✓ |  | 0.61 |  |  |  |  | text |
| T1 | C |  | Attrition Likelihood | 0 Mos. tenure |  | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C | Attrition Likelihood | 0 Mos. tenure |  | main | ✓ |  |  |  |  |  |  | text |

### Checks: 19 failing, 56 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.121 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.301 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.221 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.0211 does not appear in its quote
- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.18 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.138 does not appear in its quote
- **fail** `tasks[0].results[7].effect:se` number_not_in_quote: se = 0.0199 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 40.65 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.821 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 79.58 does not appear in its quote
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = -0.128 does not appear in its quote
- **fail** `tasks[0].results[20].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.0851 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.149 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.00973 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 13225 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 12776 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 11904 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.00717 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[est_rph_full_1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rph_full_2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rph_full_3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_aht_full_1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_cph_full_1]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rr_full_1]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_nps_full_1]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_cust_sent_full_1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_agent_sent_full_1]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o_call_duration
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_aht
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_manager
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_log_rph
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_rr
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_text_diff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_attrition
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_agent_sent
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_log_cph
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_cph
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_text_sim
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_log_nps
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_log_aht
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_text_sim_hl
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_log_rr
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_cust_sent
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_adherence
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_nps
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o_rph

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 19 of 19
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 26 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 39 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[2].ai_measure`: None by 2 of 3 readings; also adoption (1)
