# Split extraction, a trial — Generative AI at Work (0c76071b5bb3)

Four passes run 2026-11-17 02:07 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 171,146 input and 80,355 output tokens, about $1.31. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chats | Answering technical support questions from US-based small business owners via online chat. | 5,179 technical support agents at a Fortune 500 enterprise software company. | p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No access to the AI conversational assistant. | Agents who never receive access to the AI system and pre-deployment periods for ever-treated agents. | 3523 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 37 ✓ “We split this sample into agent-month observations for agents who eventually receive access to the AI system before deployment (“Pre AI”), after deployment (“Post AI”), and for agent-months associated with agents who never receive access (“Never AI”).” |
| T1 | T1 |  |  | AI-assisted | Access to real-time AI suggestions for customer responses and technical documentation links. | Treated agents post-deployment. | 1636 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 4 ✓ “The tool we study is built on a recent version of the Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI (OpenAI, 2023). It monitors customer chats and provides agents with real-time suggestions for how to respond.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_rph | Resolutions per hour | count per hour | up | performance | throughput | productivity_time | worker | calculated from software systems data as successful resolutions per hour | p. 37 ✓ “Our primary productivity measure is “resolutions per hour,” the number of customer issues the agent is able to successfully resolve per hour.” |
| out_aht | Average handle time | minutes | down | performance | duration | productivity_time | worker | tracked in software systems as average chat duration | p. 37 ✓ ““average handle time,” the average length of time an agent takes to finish a chat” |
| out_cph | Chats per hour | count per hour | up | performance | throughput | productivity_time | worker | tracked in software systems as number of completed chats per hour | p. 37 ✓ ““chats per hour,” the number of chats completed per hour incorporating multitasking” |
| out_rr | Resolution rate | share | up | performance | pass_rate | productivity_quality | worker | tracked in software systems as percentage successfully resolved | p. 37 ✓ ““resolution rate,” the share of conversations that the agent is able to resolve successfully” |
| out_nps | Net promoter score | percentage points | up | performance | rating | productivity_quality | recipient | calculated by randomly surveying customers after a chat | p. 37 ✓ ““net promoter score” (NPS), which are calculated by randomly surveying customers after a chat” |
| out_cust_sent | Customer sentiment | index score | up | subjective |  | secondary_outcome | recipient | measured using an ML model on customer chat text | p. 50 ✓ “Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an English language transformer model.” |
| out_agent_sent | Agent sentiment | index score | up | subjective |  | secondary_outcome | worker | measured using an ML model on agent chat text | p. 50 ✓ “Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an English language transformer model.” |
| out_esc | Requests for manager assistance | share of chats | down | behaviour |  | productivity_quality | recipient | software systems tracking customer requests for escalation | p. 27 ✓ “the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| out_attr | Worker attrition | likelihood | down | labour_market |  | employment_hiring | worker | HR data from software systems tracking agent retention | p. 52 ✓ “This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_rph_full | T1 | T1 vs C | out_rph | full sample |  | ai_vs_no_ai | itt | Table 2, Table A.1 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for full sample. | p. 14 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour, using a standard two-way fixed effects model.” |
| e_aht_full | T1 | T1 vs C | out_aht | full sample |  | ai_vs_no_ai | itt | Table 3 | In Customer support chats, AI-assisted versus Control on Average handle time, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| e_cph_full | T1 | T1 vs C | out_cph | full sample |  | ai_vs_no_ai | itt | Table 3 | In Customer support chats, AI-assisted versus Control on Chats per hour, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| e_rr_full | T1 | T1 vs C | out_rr | full sample |  | ai_vs_no_ai | itt | Table 3 | In Customer support chats, AI-assisted versus Control on Resolution rate, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| e_nps_full | T1 | T1 vs C | out_nps | full sample |  | ai_vs_no_ai | itt | Table 3 | In Customer support chats, AI-assisted versus Control on Net promoter score, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| e_csent_full | T1 | T1 vs C | out_cust_sent | full sample |  | ai_vs_no_ai | itt | Table 4 | In Customer support chats, AI-assisted versus Control on Customer sentiment, for full sample. | p. 25 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment. This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments” |
| e_asent_full | T1 | T1 vs C | out_agent_sent | full sample |  | ai_vs_no_ai | itt | Table 4 | In Customer support chats, AI-assisted versus Control on Agent sentiment, for full sample. | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |
| e_rph_es | T1 | T1 vs C | out_rph | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 3, Figure A.3 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for full sample, at Months to/from AI Deployment. | p. 38 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator.” |
| e_aht_es | T1 | T1 vs C | out_aht | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 4 | In Customer support chats, AI-assisted versus Control on Average handle time, for full sample, at Months to/from AI Deployment. | p. 39 ✓ “Panel A plots the average handle time or the average duration of each technical support chat.” |
| e_cph_es | T1 | T1 vs C | out_cph | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 4 | In Customer support chats, AI-assisted versus Control on Chats per hour, for full sample, at Months to/from AI Deployment. | p. 39 ✓ “Panel B plots the number of chats an agent completes per hour, incorporating multitasking.” |
| e_rr_es | T1 | T1 vs C | out_rr | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 4 | In Customer support chats, AI-assisted versus Control on Resolution rate, for full sample, at Months to/from AI Deployment. | p. 39 ✓ “Panel C plots the resolution rate, the share of chats successfully resolved” |
| e_nps_es | T1 | T1 vs C | out_nps | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 4 | In Customer support chats, AI-assisted versus Control on Net promoter score, for full sample, at Months to/from AI Deployment. | p. 39 ✓ “Panel D plots net promoter score, which is an average of surveyed customer satisfaction.” |
| e_csent_es | T1 | T1 vs C | out_cust_sent | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 15 | In Customer support chats, AI-assisted versus Control on Customer sentiment, for full sample, at Months to/from AI Deployment. | p. 50 ✓ “Panel C plots the event study of AI model deployment on customer sentiment” |
| e_asent_es | T1 | T1 vs C | out_agent_sent | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 15 | In Customer support chats, AI-assisted versus Control on Agent sentiment, for full sample, at Months to/from AI Deployment. | p. 50 ✓ “Panel D plots the corresponding estimate for agent sentiment.” |
| e_esc_es | T1 | T1 vs C | out_esc | full sample | Months to/from AI Deployment | ai_vs_no_ai | itt | Figure 16 | In Customer support chats, AI-assisted versus Control on Requests for manager assistance, for full sample, at Months to/from AI Deployment. | p. 27 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| e_rph_skill_q1 | T1 | T1 vs C | out_rph | Q1 (Lowest) skill |  | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q1 (Lowest) skill. | p. 15 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| e_rph_skill_q5 | T1 | T1 vs C | out_rph | Q5 (Highest) skill |  | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q5 (Highest) skill. | p. 15 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| e_rph_tenure_0 | T1 | T1 vs C | out_rph | 0 Mos. tenure |  | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for 0 Mos. tenure. | p. 16 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| e_rph_tenure_12 | T1 | T1 vs C | out_rph | >12 Mos. tenure |  | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for >12 Mos. tenure. | p. 16 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| e_aht_skill_q1 | T1 | T1 vs C | out_aht | Q1 (Lowest) skill |  | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, AI-assisted versus Control on Average handle time, for Q1 (Lowest) skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| e_aht_skill_q5 | T1 | T1 vs C | out_aht | Q5 (Highest) skill |  | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, AI-assisted versus Control on Average handle time, for Q5 (Highest) skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| e_aht_tenure_0 | T1 | T1 vs C | out_aht | 0 Mos. tenure |  | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, AI-assisted versus Control on Average handle time, for 0 Mos. tenure. | p. 16 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| e_aht_tenure_12 | T1 | T1 vs C | out_aht | >12 Mos. tenure |  | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, AI-assisted versus Control on Average handle time, for >12 Mos. tenure. | p. 16 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| e_rph_adh_q1 | T1 | T1 vs C | out_rph | Q1 (Low) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q1 (Low) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| e_rph_adh_q5 | T1 | T1 vs C | out_rph | Q5 (High) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q5 (High) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| e_attr_skill_q1 | T1 | T1 vs C | out_attr | Q1 (Lowest) skill |  | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, AI-assisted versus Control on Worker attrition, for Q1 (Lowest) skill. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| e_attr_skill_q5 | T1 | T1 vs C | out_attr | Q5 (Highest) skill |  | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, AI-assisted versus Control on Worker attrition, for Q5 (Highest) skill. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| e_attr_tenure_0 | T1 | T1 vs C | out_attr | 0 Mos. tenure |  | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, AI-assisted versus Control on Worker attrition, for 0 Mos. tenure. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| e_attr_tenure_12 | T1 | T1 vs C | out_attr | >12 Mos. tenure |  | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, AI-assisted versus Control on Worker attrition, for >12 Mos. tenure. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |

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
| Ever Treated | 0.109* | 0.0572* |  |  |  |  |
| Ever Treated (SE) | (0.0582) | (0.0316) |  |  |  |  |
| Observations | 13,225 | 12,328 | 12,328 | 12,776 | 11,904 | 11,904 |
| R-squared | 0.250 | 0.563 | 0.575 | 0.260 | 0.571 | 0.592 |
| Year Month FE | YES | YES | YES | YES | YES | YES |
| Location FE | YES | YES | YES | YES | YES | YES |
| Agent FE | - | YES | YES | - | YES | YES |
| Agent Tenure FE | - | - | YES | - | - | YES |
| DV Mean | 2.121 | 2.174 | 2.174 |  |  |  |

*Notes:* Robust standard errors in parentheses *** p<0.01, ** p<0.05, * p<0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses *** p<0.01, ** p<0.05, * p<0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance. Post AI X Treated measures the impact of AI model deployment after deployment on treated agents for average handle time or average call duration, chats per hour, the number of chats an agent handles per hour, resolution rate, the share of technical support problems they can resolve and net promoter score (NPS), an estimate of customer satisfaction, and each metrics corresponding natural log equivalents. All specifications include agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses *** p<0.01, ** p<0.05, * p<0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment. All specifications include agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure, which account for differing likelihood of attrition by agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table A.1 (p. 65) — Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

Cells found on the page: 20/20 (table_cells).

|  | Point Estimate | Standard Error | Lower Bound 95% Confidence Interval | Upper Bound 95% Confidence Interval |
|---|---|---|---|---|
| TWFE-OLS | 0.137 | 0.014 | 0.108 | 0.165 |
| Borusyak-Jaravel-Spiess | 0.257 | 0.028 | 0.203 | 0.311 |
| Callaway-Sant’Anna | 0.239 | 0.025 | 0.189 | 0.289 |
| DeChaisemartin-D’Haultfoeuille | 0.116 | 0.021 | 0.075 | 0.156 |
| Sun-Abraham | 0.237 | 0.037 | 0.165 | 0.308 |

*Notes:* Notes: This table shows the impact of AI model deployment on the log of our main productivity outcome, resolutions per hour, using robust difference-in-differences estimators introduced in Borusyak et al. (2022), Callaway and Sant’Anna (2021), de Chaisemartin and D’Haultfœuille (2020) and Sun and Abraham (2021). All regressions include agent level, chat-year fixed effects and controls for agent tenure. The standard errors are clustered at the agent level.

### Figure 1 (p. 36) — Sample AI Output

This figure shows sample suggestions of output generated by the AI model. The suggested responses are only visible to the agent. Workers can choose to ignore, accept or somewhat incorporate the AI suggestions into their response to the customer.

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

This figure shows the distribution various outcome measures. We split this sample into agent-month observations for agents who eventually receive access to the AI system before deployment (“Pre AI”), after deployment (“Post AI”), and for agent-months associated with agents who never receive access (“Never AI”). Our primary productivity measure is “resolutions per hour,” the number of customer issues the agent is able to successfully resolve per hour. We also provide descriptives for “average handle time,” the average length of time an agent takes to finish a chat; “chats per hour,” the number of chats completed per hour incorporating multitasking; “resolution rate,” the share of conversations that the agent is able to resolve successfully; and “net promoter score” (NPS), which are calculated by randomly surveying customers after a chat and calculating the percentage of customers who would recommend an agent minus the percentage who would not. All data come from the firm’s software systems.

| label | value |
|---|---|
| Density | 0 |
| Density | .2 |
| Density | .4 |
| Density | .6 |
| Density | 1 |
| Density | 2 |
| Density | 3 |
| Density | 4 |
| Density | .01 |
| Density | .02 |
| Density | .03 |
| Density | .04 |
| Density | .05 |
| Resolutions Per Hour | 0 |
| Resolutions Per Hour | 1 |
| Resolutions Per Hour | 2 |
| Resolutions Per Hour | 3 |
| Resolutions Per Hour | 4 |
| Resolutions Per Hour | 5 |
| Average Handle Time | 0 |
| Average Handle Time | 20 |
| Average Handle Time | 40 |
| Average Handle Time | 60 |
| Average Handle Time | 80 |
| Chats Per Hour | 0 |
| Chats Per Hour | 2 |
| Chats Per Hour | 4 |
| Chats Per Hour | 6 |
| Share Resolved | 0 |
| Share Resolved | .2 |
| Share Resolved | .4 |
| Share Resolved | .6 |
| Share Resolved | .8 |
| Share Resolved | 1 |
| Customer Satisfaction (NPS) | 0 |
| Customer Satisfaction (NPS) | 20 |
| Customer Satisfaction (NPS) | 40 |
| Customer Satisfaction (NPS) | 60 |
| Customer Satisfaction (NPS) | 80 |
| Customer Satisfaction (NPS) | 100 |

Numbers found on the page: 40/40.

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the resolutions per hour and Panel B plots the natural log of the measure. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Resolutions Per Hour | -.2 |
| Change in Resolutions Per Hour | 0 |
| Change in Resolutions Per Hour | .2 |
| Change in Resolutions Per Hour | .4 |
| Change in Resolutions Per Hour | .6 |
| Change in Resolutions Per Hour | .8 |
| Change in Log(Resolutions Per Hour) | -.1 |
| Change in Log(Resolutions Per Hour) | 0 |
| Change in Log(Resolutions Per Hour) | .1 |
| Change in Log(Resolutions Per Hour) | .2 |
| Change in Log(Resolutions Per Hour) | .3 |
| Change in Log(Resolutions Per Hour) | .4 |
| Months to/from AI Deployment | -10 |
| Months to/from AI Deployment | -9 |
| Months to/from AI Deployment | -8 |
| Months to/from AI Deployment | -7 |
| Months to/from AI Deployment | -6 |
| Months to/from AI Deployment | -5 |
| Months to/from AI Deployment | -4 |
| Months to/from AI Deployment | -3 |
| Months to/from AI Deployment | -2 |
| Months to/from AI Deployment | -1 |
| Months to/from AI Deployment | 0 |
| Months to/from AI Deployment | 1 |
| Months to/from AI Deployment | 2 |
| Months to/from AI Deployment | 3 |
| Months to/from AI Deployment | 4 |
| Months to/from AI Deployment | 5 |

Numbers found on the page: 28/28.

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the average handle time or the average duration of each technical support chat. Panel B plots the number of chats an agent completes per hour, incorporating multitasking. Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots net promoter score, which is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Log(Average Handle Time) | -.2 |
| Change in Log(Average Handle Time) | -.1 |
| Change in Log(Average Handle Time) | 0 |
| Change in Log(Average Handle Time) | .1 |
| Change in Log(Chats Per Hour) | -.1 |
| Change in Log(Chats Per Hour) | 0 |
| Change in Log(Chats Per Hour) | .1 |
| Change in Log(Chats Per Hour) | .2 |
| Change in Log(Chats Per Hour) | .3 |
| Change in Log(Share Resolved) | -.05 |
| Change in Log(Share Resolved) | 0 |
| Change in Log(Share Resolved) | .05 |
| Change in Log(Share Resolved) | .1 |
| Change in Log(Share Resolved) | .15 |
| Change in Log(Customer Satisfaction) | -.1 |
| Change in Log(Customer Satisfaction) | -.05 |
| Change in Log(Customer Satisfaction) | 0 |
| Change in Log(Customer Satisfaction) | .05 |
| Change in Log(Customer Satisfaction) | .1 |
| Months to/from AI Deployment | -10 |
| Months to/from AI Deployment | -9 |
| Months to/from AI Deployment | -8 |
| Months to/from AI Deployment | -7 |
| Months to/from AI Deployment | -6 |
| Months to/from AI Deployment | -5 |
| Months to/from AI Deployment | -4 |
| Months to/from AI Deployment | -3 |
| Months to/from AI Deployment | -2 |
| Months to/from AI Deployment | -1 |
| Months to/from AI Deployment | 0 |
| Months to/from AI Deployment | 1 |
| Months to/from AI Deployment | 2 |
| Months to/from AI Deployment | 3 |
| Months to/from AI Deployment | 4 |
| Months to/from AI Deployment | 5 |

Numbers found on the page: 35/35.

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

These figures plot the impacts of AI model deployment on log(resolutions per hour) for different groups of agents. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses to assess agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents in quintile 5 and the least productive in quintile 1. Pre-AI worker tenure is the number of months an agent has been employed when they receive access to AI recommendations. All specifications include agent and chat year-month, location, and company fixed effects and standard errors are clustered at the agent level. Panel A includes controls for agent tenure at deployment and Panel B includes controls for agent skill at deployment.

| label | value |
|---|---|
| Change in Log(Resolutions Per Hour) | -.1 |
| Change in Log(Resolutions Per Hour) | 0 |
| Change in Log(Resolutions Per Hour) | .1 |
| Change in Log(Resolutions Per Hour) | .2 |
| Change in Log(Resolutions Per Hour) | .3 |
| Change in Log(RPH) | -.1 |
| Change in Log(RPH) | 0 |
| Change in Log(RPH) | .1 |
| Change in Log(RPH) | .2 |
| Change in Log(RPH) | .3 |
| Change in Log(RPH) | .4 |
| Agent Skill at AI Deployment | Q1 (Lowest) |
| Agent Skill at AI Deployment | Q2 |
| Agent Skill at AI Deployment | Q3 |
| Agent Skill at AI Deployment | Q4 |
| Agent Skill at AI Deployment | Q5 (Highest) |
| Agent Tenure at AI Deployment | 0 Mos. |
| Agent Tenure at AI Deployment | 1-2 Mos. |
| Agent Tenure at AI Deployment | 3-6 Mos. |
| Agent Tenure at AI Deployment | 7-12 Mos. |
| Agent Tenure at AI Deployment | >12 Mos. |

Numbers found on the page: 21/21.

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses for agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents within each firm in quintile 5 and the least productive in quintile 1. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent tenure and standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Log(Average Handle Time) | -.15 |
| Change in Log(Average Handle Time) | -.1 |
| Change in Log(Average Handle Time) | -.05 |
| Change in Log(Average Handle Time) | 0 |
| Change in Log(Average Handle Time) | .05 |
| Change in Log(Chats Per Hour) | 0 |
| Change in Log(Chats Per Hour) | .05 |
| Change in Log(Chats Per Hour) | .1 |
| Change in Log(Chats Per Hour) | .15 |
| Change in Log(Chats Per Hour) | .2 |
| Change in Log(Chats Per Hour) | .25 |
| Change in Log(Share Resolved) | -.1 |
| Change in Log(Share Resolved) | -.05 |
| Change in Log(Share Resolved) | 0 |
| Change in Log(Share Resolved) | .05 |
| Change in Log(Share Resolved) | .1 |
| Change in Log(Share Resolved) | .15 |
| Change in Log(Customer Satisfaction) | -.05 |
| Change in Log(Customer Satisfaction) | 0 |
| Change in Log(Customer Satisfaction) | .05 |
| Change in Log(Customer Satisfaction) | .1 |
| Agent Skill at AI Deployment | Q1 (Lowest) |
| Agent Skill at AI Deployment | Q2 |
| Agent Skill at AI Deployment | Q3 |
| Agent Skill at AI Deployment | Q4 |
| Agent Skill at AI Deployment | Q5 (Highest) |

Numbers found on the page: 26/26.

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure, defined as the number of months an agent has been employed when they receive access to the AI model. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent skill at deployment and standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Log(AHT) | -.2 |
| Change in Log(AHT) | -.15 |
| Change in Log(AHT) | -.1 |
| Change in Log(AHT) | -.05 |
| Change in Log(AHT) | 0 |
| Change in Log(CPH) | 0 |
| Change in Log(CPH) | .1 |
| Change in Log(CPH) | .2 |
| Change in Log(CPH) | .3 |
| Change in Log(CPH) | .4 |
| Change in Log(Share Resolved) | -.05 |
| Change in Log(Share Resolved) | 0 |
| Change in Log(Share Resolved) | .05 |
| Change in Log(Share Resolved) | .1 |
| Change in Log(Share Resolved) | .15 |
| Change in Log(CSAT) | -.05 |
| Change in Log(CSAT) | 0 |
| Change in Log(CSAT) | .05 |
| Change in Log(CSAT) | .1 |
| Change in Log(CSAT) | .15 |
| Agent Tenure at AI Deployment | 0 Mos. |
| Agent Tenure at AI Deployment | 1-2 Mos. |
| Agent Tenure at AI Deployment | 3-6 Mos. |
| Agent Tenure at AI Deployment | 7-12 Mos. |
| Agent Tenure at AI Deployment | >12 Mos. |

Numbers found on the page: 25/25.

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

This figure plot the relationship between productivity and job tenure. The red line plots the performance of always-treated agents, those who have access to AI assistance from their first month on the job. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI assistance, and gain access to the AI model during their fifth month on the job. 95% confidence intervals are shown.

| label | value |
|---|---|
| Resolutions Per Hour | 1 |
| Resolutions Per Hour | 2 |
| Resolutions Per Hour | 3 |
| Resolutions Per Hour | 4 |
| Agent Tenure, Months | 0 |
| Agent Tenure, Months | 2 |
| Agent Tenure, Months | 4 |
| Agent Tenure, Months | 6 |
| Agent Tenure, Months | 8 |
| Agent Tenure, Months | 10 |

Numbers found on the page: 10/10.

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Panel A plots the distribution of AI adherence, averaged at the agent-month level, weighted by the log of the number of AI recommendations for that agent-month. Panel B shows the impact of AI assistance on resolutions by hour, by agents grouped by their initial adherence, defined as the share of AI recommendations they followed in the first month of treatment.

| label | value |
|---|---|
| Density | 0 |
| Density | .005 |
| Density | .01 |
| Density | .015 |
| Density | .02 |
| AI Percent Adherance | 0 |
| AI Percent Adherance | 20 |
| AI Percent Adherance | 40 |
| AI Percent Adherance | 60 |
| AI Percent Adherance | 80 |
| AI Percent Adherance | 100 |
| Change in Log(RPH) | .05 |
| Change in Log(RPH) | .1 |
| Change in Log(RPH) | .15 |
| Change in Log(RPH) | .2 |
| Change in Log(RPH) | .25 |
| Change in Log(RPH) | .3 |
| Initial Adherence at AI Deployment (%) | Q1 (Low) |
| Initial Adherence at AI Deployment (%) | Q2 |
| Initial Adherence at AI Deployment (%) | Q3 |
| Initial Adherence at AI Deployment (%) | Q4 |
| Initial Adherence at AI Deployment (%) | Q5 (High) |

Numbers found on the page: 22/22.

### Figure 10 (p. 45) — AI Adherence over Time

This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| AI Percent Adherence | 10 |
| AI Percent Adherence | 20 |
| AI Percent Adherence | 30 |
| AI Percent Adherence | 40 |
| AI Percent Adherence | 50 |
| AI Percent Adherence | 60 |
| AI Percent Adherence | 70 |
| AI Percent Adherance | 25 |
| AI Percent Adherance | 30 |
| AI Percent Adherance | 35 |
| AI Percent Adherance | 40 |
| AI Percent Adherance | 45 |
| AI Percent Adherance | 50 |
| Months Since AI Deployment | 0 |
| Months Since AI Deployment | 1 |
| Months Since AI Deployment | 2 |
| Months Since AI Deployment | 3 |
| Months Since AI Deployment | 4 |
| Months Since AI Deployment | 5 |

Numbers found on the page: 19/19.

### Figure 11 (p. 46) — Productivity during AI System Outages

This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level. Panel A restricts to post-treatment chats that do not occur during any period where there is a system outage. Panel B restricts to post-treatment chats that only occur during a large system outage. Standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Log(Call Duration) | -.4 |
| Change in Log(Call Duration) | -.3 |
| Change in Log(Call Duration) | -.2 |
| Change in Log(Call Duration) | -.1 |
| Change in Log(Call Duration) | 0 |
| Change in Log(Call Duration) | .1 |
| Change in Log(Call Duration) | .2 |
| Weeks to/from AI Deployment | -20 |
| Weeks to/from AI Deployment | -15 |
| Weeks to/from AI Deployment | -10 |
| Weeks to/from AI Deployment | -5 |
| Weeks to/from AI Deployment | 0 |
| Weeks to/from AI Deployment | 5 |
| Weeks to/from AI Deployment | 10 |
| Weeks to/from AI Deployment | 15 |
| Weeks to/from AI Deployment | 20 |

Numbers found on the page: 16/16.

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

This figure plots event studies for the impact of AI system rollout of chat duration. All post-adoption data is restricted to periods in which there is a major outage. Panel A restricts to only chats generated by ever-treated agents who with high initial AI adherence (top tercile) while Panel B restricts to agents with low initial adherence (bottom tercile). Agents who are never treated are excluded from this analysis.

| label | value |
|---|---|
| Impact of AI Access on Log(Call Duration) | -.6 |
| Impact of AI Access on Log(Call Duration) | -.4 |
| Impact of AI Access on Log(Call Duration) | -.2 |
| Impact of AI Access on Log(Call Duration) | 0 |
| Impact of AI Access on Log(Call Duration) | .2 |
| Impact of AI Access on Log(Call Duration) | -1 |
| Impact of AI Access on Log(Call Duration) | -.5 |
| Impact of AI Access on Log(Call Duration) | .5 |
| Weeks to/from AI Deployment | -30 |
| Weeks to/from AI Deployment | -25 |
| Weeks to/from AI Deployment | -20 |
| Weeks to/from AI Deployment | -15 |
| Weeks to/from AI Deployment | -10 |
| Weeks to/from AI Deployment | -5 |
| Weeks to/from AI Deployment | 0 |
| Weeks to/from AI Deployment | 5 |
| Weeks to/from AI Deployment | 10 |
| Weeks to/from AI Deployment | 15 |
| Weeks to/from AI Deployment | 20 |

Numbers found on the page: 19/19.

### Figure 13 (p. 48) — Within Agent Textual Analysis

Panel A plots the average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment. To avoid comparing conversations to themselves, we exclude calculating the similarity in the month prior to deployment. Panel B plots the average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus, controlling for year-month and agent tenure. The first bar represents the average pre-post text difference for agents in the highest quintile of pre-AI skill, as measured by a weighted index of their chats per hour, resolution rate, and customer satisfaction score. The low-skill bar represents the same type of pre-post text difference among the lowest skill quintile. Agent skill, or relative productivity, is defined at the time of treatment.

| label | value |
|---|---|
| Within Agent Similarity to Pre AI Window | .62 |
| Within Agent Similarity to Pre AI Window | .64 |
| Within Agent Similarity to Pre AI Window | .66 |
| Within Agent Similarity to Pre AI Window | .68 |
| Event Time (Weeks) | -10 |
| Event Time (Weeks) | -5 |
| Event Time (Weeks) | 0 |
| Event Time (Weeks) | 5 |
| Event Time (Weeks) | 10 |
| Text Difference, Within Worker Pre vs. Post AI | 0 |
| Text Difference, Within Worker Pre vs. Post AI | .1 |
| Text Difference, Within Worker Pre vs. Post AI | .2 |
| Text Difference, Within Worker Pre vs. Post AI | .3 |

Numbers found on the page: 13/13.

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

This figure plots the average text similarity between the top and bottom quintile of agents. The blue line plots the similarity for never treated or pre-treatment agents, the red line plots the similarity for agents with access to the AI model. For agents in the treatment group, we define agent skill prior to AI model deployment. Our analysis includes controls for agent tenure.

| label | value |
|---|---|
| Text Similarity, High vs. Low Skill Workers | .5 |
| Text Similarity, High vs. Low Skill Workers | .55 |
| Text Similarity, High vs. Low Skill Workers | .6 |
| Text Similarity, High vs. Low Skill Workers | .65 |

Numbers found on the page: 4/4.

### Figure 15 (p. 50) — Conversation Sentiment

Each panel of this figure plots the impact of AI model deployment on conversational sentiment. Panel A shows average customer sentiments. Panel B shows average agent sentiments. Panel C plots the event study of AI model deployment on customer sentiment and Panel D plots the corresponding estimate for agent sentiment. Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an English language transformer model. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| Percent | 0 |
| Percent | 2 |
| Percent | 4 |
| Percent | 6 |
| Percent | 8 |
| Percent | 20 |
| Percent | 40 |
| Percent | 60 |
| Mean(Customer Sentiment) | -1 |
| Mean(Customer Sentiment) | -.5 |
| Mean(Customer Sentiment) | 0 |
| Mean(Customer Sentiment) | .5 |
| Mean(Customer Sentiment) | 1 |
| Mean(Agent Sentiment) | -1 |
| Mean(Agent Sentiment) | -.5 |
| Mean(Agent Sentiment) | 0 |
| Mean(Agent Sentiment) | .5 |
| Mean(Agent Sentiment) | 1 |
| Change in Mean(Customer Sentiment) | -.1 |
| Change in Mean(Customer Sentiment) | 0 |
| Change in Mean(Customer Sentiment) | .1 |
| Change in Mean(Customer Sentiment) | .2 |
| Change in Mean(Customer Sentiment) | .3 |
| Change in Mean(Agent Sentiment) | -.04 |
| Change in Mean(Agent Sentiment) | -.02 |
| Change in Mean(Agent Sentiment) | 0 |
| Change in Mean(Agent Sentiment) | .02 |
| Change in Mean(Agent Sentiment) | .04 |
| Months to/from AI Deployment | -10 |
| Months to/from AI Deployment | -9 |
| Months to/from AI Deployment | -8 |
| Months to/from AI Deployment | -7 |
| Months to/from AI Deployment | -6 |
| Months to/from AI Deployment | -5 |
| Months to/from AI Deployment | -4 |
| Months to/from AI Deployment | -3 |
| Months to/from AI Deployment | -2 |
| Months to/from AI Deployment | -1 |
| Months to/from AI Deployment | 0 |
| Months to/from AI Deployment | 1 |
| Months to/from AI Deployment | 2 |
| Months to/from AI Deployment | 3 |
| Months to/from AI Deployment | 4 |
| Months to/from AI Deployment | 5 |

Numbers found on the page: 40/40.

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

This figure reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance. Standard errors are clustered at the agent level.

| label | value |
|---|---|
| Change in Share Req. Manager | -.03 |
| Change in Share Req. Manager | -.02 |
| Change in Share Req. Manager | -.01 |
| Change in Share Req. Manager | 0 |
| Change in Share Req. Manager | .01 |
| Months to/from AI Deployment | -10 |
| Months to/from AI Deployment | -9 |
| Months to/from AI Deployment | -8 |
| Months to/from AI Deployment | -7 |
| Months to/from AI Deployment | -6 |
| Months to/from AI Deployment | -5 |
| Months to/from AI Deployment | -4 |
| Months to/from AI Deployment | -3 |
| Months to/from AI Deployment | -2 |
| Months to/from AI Deployment | -1 |
| Months to/from AI Deployment | 0 |
| Months to/from AI Deployment | 1 |
| Months to/from AI Deployment | 2 |
| Months to/from AI Deployment | 3 |
| Months to/from AI Deployment | 4 |
| Months to/from AI Deployment | 5 |

Numbers found on the page: 21/21.

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition. Panel A graphs the effects of AI assistance on attrition by agent tenure at AI model deployment. Panel B plots the same impact by agent skill index at AI model deployment. All specifications include chat year and month fixed effects, as well as agent location, company and agent tenure. All robust standard errors are clustered at the agent level. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| Change in Attrition Likelihood | -.2 |
| Change in Attrition Likelihood | -.1 |
| Change in Attrition Likelihood | 0 |
| Change in Attrition Likelihood | .1 |
| Change in Attrition Likelihood | -.15 |
| Change in Attrition Likelihood | -.05 |
| Agent Tenure at AI Deployment | 0 Mos. |
| Agent Tenure at AI Deployment | 1-2 Mos. |
| Agent Tenure at AI Deployment | A3-6 Mos. |
| Agent Tenure at AI Deployment | 7-12 Mos. |
| Agent Tenure at AI Deployment | >12 Mos. |
| Agent Skill at AI Deployment | AI X Q1 (Low) |
| Agent Skill at AI Deployment | AI X Q2 |
| Agent Skill at AI Deployment | AI X Q3 |
| Agent Skill at AI Deployment | AI X Q4 |
| Agent Skill at AI Deployment | AI X Q5 (High) |

Numbers found on the page: 16/16.

### Figure A.1 (p. 56) — Sample AI Technical Suggestion

This figure shows a sample technical documentation suggestions made the by AI. Our data firm has an extensive set of documentation for their technical support agents, known as the knowledge base, which is like an internal company Wikipedia for product and process information. The AI will attempt to surface the most helpful technical documentation page when triggered to do so during a customer interaction. These links are only visible to the agent and agents must review to see if the resource is helpful. Workers can choose to read the suggested technical documentation or ignore the recommendation.

### Figure A.2 (p. 57) — Deployment Timeline

This figure shows the share of agents deployed onto the AI system over the study period. Agents are deployed onto the AI system after a training session. The firm ran a small randomized control trial in August and September of 2020. All data are from the firm’s internal software systems.

| label | value |
|---|---|
| Share of Agents Onboarded | 0 |
| Share of Agents Onboarded | 20 |
| Share of Agents Onboarded | 40 |
| Share of Agents Onboarded | 60 |
| Share of Agents Onboarded | 80 |
| Share of Agents Onboarded | 100 |

Numbers found on the page: 6/6.

### Figure A.3 (p. 58) — Event Studies, Resolutions Per Hour

This table presents the effect of AI model deployment on our main productivity outcome, resolutions per hour, using a variety of robust dynamic difference-in-differences estimators introduced in Borusyak et al. (2022), Callaway and Sant’Anna (2021), de Chaisemartin and D’Haultfœuille (2020) and Sun and Abraham (2021) and a standard two-way fixed effects regression model. All regressions include agent level, chat-year fixed effects and controls for agent tenure. Standard errors are clustered at the agent level. Because of the number of post-treatment periods and high turnover of agents in our sample, we can only estimate five months of preperiod using Borusyak et al. (2022) and de Chaisemartin and D’Haultfœuille (2020).

| label | value |
|---|---|
| Change in Resolutions Per Hour | -.6 |
| Change in Resolutions Per Hour | -.4 |
| Change in Resolutions Per Hour | -.2 |
| Change in Resolutions Per Hour | 0 |
| Change in Resolutions Per Hour | .2 |
| Change in Resolutions Per Hour | .4 |
| Change in Resolutions Per Hour | .6 |
| Change in Resolutions Per Hour | .8 |
| Change in Resolutions Per Hour | 1 |
| Change in Resolutions Per Hour | 1.2 |
| Change in Log(Res. Per Hour) | -.2 |
| Change in Log(Res. Per Hour) | 0 |
| Change in Log(Res. Per Hour) | .2 |
| Change in Log(Res. Per Hour) | .4 |
| Change in Log(Res. Per Hour) | .6 |
| Months to/from AI Deployment | -10 |
| Months to/from AI Deployment | -9 |
| Months to/from AI Deployment | -8 |
| Months to/from AI Deployment | -7 |
| Months to/from AI Deployment | -6 |
| Months to/from AI Deployment | -5 |
| Months to/from AI Deployment | -4 |
| Months to/from AI Deployment | -3 |
| Months to/from AI Deployment | -2 |
| Months to/from AI Deployment | -1 |
| Months to/from AI Deployment | 0 |
| Months to/from AI Deployment | 1 |
| Months to/from AI Deployment | 2 |
| Months to/from AI Deployment | 3 |
| Months to/from AI Deployment | 4 |
| Months to/from AI Deployment | 5 |

Numbers found on the page: 31/31.

### Figure A.4 (p. 59) — Experience Curves by Deployment Cohort, Additional Outcomes

These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance. The red lines plot the performance of always-treated agents, those who are start work in their first month with the AI and always have access to the AI suggestions. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI model, and gain access to the AI during their fifth month on the job. All panels include 95% confidence intervals.

| label | value |
|---|---|
| Average Handle Time | 30 |
| Average Handle Time | 35 |
| Average Handle Time | 40 |
| Average Handle Time | 45 |
| Average Handle Time | 50 |
| Chats Per Hour | 1.5 |
| Chats Per Hour | 2 |
| Chats Per Hour | 2.5 |
| Chats Per Hour | 3 |
| Chats Per Hour | 3.5 |
| Chats Per Hour | 4 |
| Share Resolved | .7 |
| Share Resolved | .75 |
| Share Resolved | .8 |
| Share Resolved | .85 |
| Share Resolved | .9 |
| Share Resolved | .95 |
| Customer Satisfaction (NPS) | 65 |
| Customer Satisfaction (NPS) | 70 |
| Customer Satisfaction (NPS) | 75 |
| Customer Satisfaction (NPS) | 80 |
| Customer Satisfaction (NPS) | 85 |
| Agent Tenure, Months | 0 |
| Agent Tenure, Months | 2 |
| Agent Tenure, Months | 4 |
| Agent Tenure, Months | 6 |
| Agent Tenure, Months | 8 |
| Agent Tenure, Months | 10 |

Numbers found on the page: 28/28.

### Figure A.5 (p. 60) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share of AI recommendations followed in the first month of treatment. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour (including working on multiple chats simultaneously). Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots NPS, or net promoter score, is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects and controls for agent tenure. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| Change in Log(AHT) | -.2 |
| Change in Log(AHT) | -.15 |
| Change in Log(AHT) | -.1 |
| Change in Log(AHT) | -.05 |
| Change in Log(AHT) | 0 |
| Change in Log(CPH) | .05 |
| Change in Log(CPH) | .1 |
| Change in Log(CPH) | .15 |
| Change in Log(CPH) | .2 |
| Change in Log(CPH) | .25 |
| Change in Log(Share Resolved) | -.02 |
| Change in Log(Share Resolved) | 0 |
| Change in Log(Share Resolved) | .02 |
| Change in Log(Share Resolved) | .04 |
| Change in Log(Share Resolved) | .06 |
| Change in Log(CSAT) | -.04 |
| Change in Log(CSAT) | -.02 |
| Change in Log(CSAT) | 0 |
| Change in Log(CSAT) | .02 |
| Change in Log(CSAT) | .04 |
| Change in Log(CSAT) | .06 |
| Initial Adherence at AI Deployment (%) | Q1 (Low) |
| Initial Adherence at AI Deployment (%) | Q2 |
| Initial Adherence at AI Deployment (%) | Q3 |
| Initial Adherence at AI Deployment (%) | Q4 |
| Initial Adherence at AI Deployment (%) | Q5 (High) |

Numbers found on the page: 26/26.

### Figure A.6 (p. 61) — Within-agent AI Adherence over Time

This figure plots the residualized percentage of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model, after controlling for agent level fixed effects. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| AI Percent Adherence | 30 |
| AI Percent Adherence | 35 |
| AI Percent Adherence | 40 |
| AI Percent Adherence | 45 |
| AI Percent Adherance | 30 |
| AI Percent Adherance | 35 |
| AI Percent Adherance | 40 |
| AI Percent Adherance | 45 |
| Months Since AI Deployment | 0 |
| Months Since AI Deployment | 1 |
| Months Since AI Deployment | 2 |
| Months Since AI Deployment | 3 |
| Months Since AI Deployment | 4 |

Numbers found on the page: 13/13.

### Figure A.7 (p. 62) — Sample AI Outage

This figure plots the share of post-treatment chats with no AI suggestions during a period of a documented software outage.

| label | value |
|---|---|
| Share of AI-Enabled Chats with no AI | 0 |
| Share of AI-Enabled Chats with no AI | 20 |
| Share of AI-Enabled Chats with no AI | 40 |
| Share of AI-Enabled Chats with no AI | 60 |
| Share of AI-Enabled Chats with no AI | 80 |
| Share of AI-Enabled Chats with no AI | 100 |

Numbers found on the page: 6/6.

### Figure A.8 (p. 63) — Heterogeneity in Customer Sentiment

Each panel of this figure plots the impact of AI model deployment on the mean sentiment per conversation. Sentiment refers to the emotion or attitude expressed in the text of the customer chat and ranges from -1 to 1 where -1 indicates very negative sentiment and 1 indicates very positive sentiment. Panel A plots the effects of AI model deployment on customer sentiment by agent tenure when AI deployed and Panel B plots the impacts by agent ex-ante productivity. All data come from the firm’s internal software systems. Average sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an english language transformer model.

| label | value |
|---|---|
| Change in Mean(Cust Sent) | .05 |
| Change in Mean(Cust Sent) | .1 |
| Change in Mean(Cust Sent) | .15 |
| Change in Mean(Cust Sent) | .2 |
| Change in Mean(Cust Sent) | .25 |
| Agent Tenure at AI Deployment | 0 Mos. |
| Agent Tenure at AI Deployment | 1-2 Mos. |
| Agent Tenure at AI Deployment | 3-6 Mos. |
| Agent Tenure at AI Deployment | 7-12 Mos. |
| Agent Tenure at AI Deployment | >12 Mos. |
| Agent Skill at AI Deployment | Q1 (Lowest) |
| Agent Skill at AI Deployment | Q2 |
| Agent Skill at AI Deployment | Q3 |
| Agent Skill at AI Deployment | Q4 |
| Agent Skill at AI Deployment | Q5 (Highest) |

Numbers found on the page: 15/15.

### Figure A.9 (p. 64) — Escalation, Heterogeneity by Worker Tenure and Skill

Panels A and B show the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure. All robust standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

| label | value |
|---|---|
| Change in Share Req. Manager | -.02 |
| Change in Share Req. Manager | -.015 |
| Change in Share Req. Manager | -.01 |
| Change in Share Req. Manager | -.005 |
| Change in Share Req. Manager | 0 |
| Change in Share Req. Manager | .005 |
| Change in Share Req. Manager | .01 |
| Agent Skill at AI Deployment | Q1 (Lowest) |
| Agent Skill at AI Deployment | Q2 |
| Agent Skill at AI Deployment | Q3 |
| Agent Skill at AI Deployment | Q4 |
| Agent Skill at AI Deployment | Q5 (Highest) |
| Agent Tenure at AI Deployment | 0 Mos. |
| Agent Tenure at AI Deployment | 1-2 Mos. |
| Agent Tenure at AI Deployment | 3-6 Mos. |
| Agent Tenure at AI Deployment | 7-12 Mos. |
| Agent Tenure at AI Deployment | >12 Mos. |

Numbers found on the page: 17/17.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Productivity increase from AI assistance
- p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Sample size of agents
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Productivity increase
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for less-skilled workers
- p. 4 ✓ “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” — Experience curve shift for treated agents
- p. 8 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent” — Industry average attrition and cost
- p. 8 ✓ “To address these workforce challenges, the average supervisor spends at least 20 hours per week coaching agents with lower performance” — Supervisor coaching time
- p. 9 ✓ “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Average chat duration
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Initial pilot sample
- p. 11 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total sample size
- p. 11 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Post-AI sample size
- p. 11 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Agent location
- p. 12 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Resolutions per hour by treatment group
- p. 12 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Pre-treatment resolutions per hour
- p. 14 ✓ “When looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents” — Average handle times by treatment group
- p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Increase in resolutions per hour
- p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Increase in resolutions per hour with controls
- p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average chat duration
- p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in chats handled per hour
- p. 14 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in chats handled per hour
- p. 14 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Increase in chat resolution rates
- p. 17 ✓ “This effect is economically modest, given a high baseline resolution rate of 82%; we interpret this as evidence that improvements in chat handling do not come at the expense of problem solving on average.” — Baseline resolution rate
- p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Change in customer satisfaction
- p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity increase for lowest skill quintile
- p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity increase for newest agents
- p. 17 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Starting resolutions per hour
- p. 17 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity improvement for never treated workers
- p. 17 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity improvement for always treated workers
- p. 17 ✓ “Across many of the outcomes in Figure 8, agents with two months of tenure and access to AI assistance perform as well as or better than agents with more than six months of tenure who do not have access.” — Experience curve shift for treated agents
- p. 17 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence to AI recommendations
- p. 18 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Adherence rate distribution
- p. 18 ✓ “In fact, the share of recommendations followed is similar to the share of other publicly reported numbers for generative AI tools; a study of GitHub Copilot reports that individual developers use 27% to 46% of code recommendations” — GitHub Copilot usage comparison
- p. 18 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains by adherence quintile
- p. 19 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Compliance rate for initially compliant agents
- p. 19 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Compliance increase for initially non-compliant agents
- p. 19 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial adherence by tenure
- p. 20 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Share of chats without recommendations during non-outage periods
- p. 20 ✓ “On the morning of September 10th, however, we see a notable spike in the number of chats without recommendations, increasing to almost 100%.” — Spike in chats without recommendations during outage
- p. 21 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Decline in chat duration during non-outage periods
- p. 21 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Decline in chat duration during outage periods
- p. 22 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of 0.68 in our model.” — Cosine similarity example
- p. 23 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access to AI assistance.” — Textual similarity without AI access
- p. 23 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Change in textual similarity with AI assistance
- p. 24 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Average customer sentiment
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Average agent sentiment
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Improve in customer sentiment
- p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Increase in agent sentiment
- p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Decline in requests to speak to a manager
- p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Decrease in attrition for newer agents

## c. The estimates mapped to the estimands

### e_rph_full — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_t2_c1 | robustness | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Difference-in-difference with location and year-month fixed effects |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | count | 0.0542 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.468***” | p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats” |
| est_rph_t2_c2 | robustness | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Difference-in-difference with agent, location, and year-month fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | count | 0.052 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.371***” |  |
| est_rph_t2_c3 | supporting | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | count | 0.0498 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.301***” | p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats” |
| est_rph_t2_c4 | robustness | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Log difference-in-difference with location and year-month fixed effects |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.221***” |  |
| est_rph_t2_c5 | robustness | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Log difference-in-difference with agent, location, and year-month fixed effects |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.180***” |  |
| est_rph_t2_c6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Log difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | <0.01 |  | agent location | p. 54 ✗ “0.138***” | p. 14 ✓ “so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| est_rph_ta1_r1 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS estimator |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 65 ✗ “0.137” |  |
| est_rph_ta1_r2 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess robust dynamic estimator |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 65 ✗ “0.257” |  |
| est_rph_ta1_r3 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant'Anna robust dynamic estimator |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 65 ✗ “0.239” |  |
| est_rph_ta1_r4 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | de Chaisemartin and D'Haultfoeuille robust dynamic estimator |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 65 ✗ “0.116” |  |
| est_rph_ta1_r5 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun and Abraham robust dynamic estimator |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 65 ✗ “0.237” |  |

*Why est_rph_t2_c6 is the main estimate:* The authors identify this as the preferred specification and focus their primary narrative on log results.

### e_aht_full — In Customer support chats, AI-assisted versus Control on Average handle time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_aht_t3_c1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | <0.01 |  | agent location | p. 55 ✗ “-3.750***” | p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean” |
| est_aht_t3_c5 | supporting | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Log difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | <0.01 |  | agent location | p. 55 ✗ “-0.0851***” |  |

*Why est_aht_t3_c1 is the main estimate:* The level regression result directly quoted in the main text.

### e_cph_full — In Customer support chats, AI-assisted versus Control on Chats per hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cph_t3_c2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | count | 0.0363 |  |  | <0.01 |  | agent location | p. 55 ✗ “0.366***” | p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| est_cph_t3_c6 | supporting | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Log difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | <0.01 |  | agent location | p. 55 ✗ “0.149***” |  |

*Why est_cph_t3_c2 is the main estimate:* The level regression result directly quoted in the main text.

### e_rr_full — In Customer support chats, AI-assisted versus Control on Resolution rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rr_t3_c3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | <0.10 |  | agent location | p. 55 ✗ “0.0128*” | p. 14 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates” |
| est_rr_t3_c7 | supporting | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Log difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | <0.10 |  | agent location | p. 55 ✗ “0.00973*” |  |

*Why est_rr_t3_c3 is the main estimate:* The level regression result directly quoted in the main text.

### e_nps_full — In Customer support chats, AI-assisted versus Control on Net promoter score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nps_t3_c4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | percentage points | 0.66 |  |  |  |  | agent location | p. 55 ✗ “-0.128” | p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| est_nps_t3_c8 | supporting | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Log difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✗ “-0.000406” |  |

*Why est_nps_t3_c4 is the main estimate:* The level regression result directly quoted in the main text.

### e_csent_full — In Customer support chats, AI-assisted versus Control on Customer sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_csent_t4_c1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | index score | 0.0133 |  |  | <0.01 |  | agent location | p. 56 ✗ “0.177***” | p. 25 ✓ “access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points” |

*Why est_csent_t4_c1 is the main estimate:* The unique estimate provided for this outcome.

### e_asent_full — In Customer support chats, AI-assisted versus Control on Agent sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_asent_t4_c2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Difference-in-difference with agent, location, year-month, and agent tenure fixed effects |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | index score | 0.00315 |  |  | <0.01 |  | agent location | p. 56 ✗ “0.0198***” | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points” |

*Why est_asent_t4_c2 is the main estimate:* The unique estimate provided for this outcome.

### e_rph_es — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_aht_es — In Customer support chats, AI-assisted versus Control on Average handle time, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_cph_es — In Customer support chats, AI-assisted versus Control on Chats per hour, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_rr_es — In Customer support chats, AI-assisted versus Control on Resolution rate, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_nps_es — In Customer support chats, AI-assisted versus Control on Net promoter score, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_csent_es — In Customer support chats, AI-assisted versus Control on Customer sentiment, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_asent_es — In Customer support chats, AI-assisted versus Control on Agent sentiment, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_esc_es — In Customer support chats, AI-assisted versus Control on Requests for manager assistance, for full sample, at Months to/from AI Deployment.

*No estimate mapped.*

### e_rph_skill_q1 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q1 (Lowest) skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_skill_q1_text | main | text | Difference-in-difference with agent, chat year-month, location, and company fixed effects, controlling for agent tenure |  |  |  |  |  |  |  | .29 | 0.29 | regression_coefficient | log points |  |  |  |  |  | agent | p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why est_rph_skill_q1_text is the main estimate:* Text specifically quantifies the estimate graphed in the figure.

### e_rph_skill_q5 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q5 (Highest) skill.

*No estimate mapped.*

### e_rph_tenure_0 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for 0 Mos. tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_tenure_0_text | main | text | Difference-in-difference with agent, chat year-month, location, and company fixed effects, controlling for agent skill |  |  |  |  |  |  |  | .38 | 0.38 | regression_coefficient | log points |  |  |  |  |  | agent | p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement” |  |

*Why est_rph_tenure_0_text is the main estimate:* Text specifically quantifies the estimate graphed in the figure.

### e_rph_tenure_12 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for >12 Mos. tenure.

*No estimate mapped.*

### e_aht_skill_q1 — In Customer support chats, AI-assisted versus Control on Average handle time, for Q1 (Lowest) skill.

*No estimate mapped.*

### e_aht_skill_q5 — In Customer support chats, AI-assisted versus Control on Average handle time, for Q5 (Highest) skill.

*No estimate mapped.*

### e_aht_tenure_0 — In Customer support chats, AI-assisted versus Control on Average handle time, for 0 Mos. tenure.

*No estimate mapped.*

### e_aht_tenure_12 — In Customer support chats, AI-assisted versus Control on Average handle time, for >12 Mos. tenure.

*No estimate mapped.*

### e_rph_adh_q1 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q1 (Low) initial adherence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_adh_q1_text | main | text | Difference-in-difference with year-month and agent fixed effects |  |  |  |  |  |  |  | 10 | 10 | percent_change | percent |  |  |  |  |  |  | p. 18 ✓ “among agents in the lowest quintile, we still see a 10% gain in productivity” |  |

*Why est_rph_adh_q1_text is the main estimate:* Text specifically quantifies the estimate graphed in the figure.

### e_rph_adh_q5 — In Customer support chats, AI-assisted versus Control on Resolutions per hour, for Q5 (High) initial adherence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rph_adh_q5_text | main | text | Difference-in-difference with year-month and agent fixed effects |  |  |  |  |  |  |  | 25 | 25 | percent_change | percent |  |  |  |  |  |  | p. 18 ✓ “for agents in the highest quintile, the estimated impact is over twice as high, close to 25%” |  |

*Why est_rph_adh_q5_text is the main estimate:* Text specifically quantifies the estimate graphed in the figure.

### e_attr_skill_q1 — In Customer support chats, AI-assisted versus Control on Worker attrition, for Q1 (Lowest) skill.

*No estimate mapped.*

### e_attr_skill_q5 — In Customer support chats, AI-assisted versus Control on Worker attrition, for Q5 (Highest) skill.

*No estimate mapped.*

### e_attr_tenure_0 — In Customer support chats, AI-assisted versus Control on Worker attrition, for 0 Mos. tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_attr_tenure_0_text | main | text | Difference-in-difference with chat year and month, agent location, company and agent tenure fixed effects |  |  |  |  |  |  |  | -10 | -10 | difference_in_differences | percentage points |  |  |  |  |  | agent | p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why est_attr_tenure_0_text is the main estimate:* Text specifically quantifies the estimate graphed in the figure.

### e_attr_tenure_12 — In Customer support chats, AI-assisted versus Control on Worker attrition, for >12 Mos. tenure.

*No estimate mapped.*

### Estimands without a number

- e_rph_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_aht_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_cph_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_rr_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_nps_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_csent_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_asent_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_esc_es: Only plotted as an event study graph with no exact numerical values printed in the exhibit or text.
- e_rph_skill_q5: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_rph_tenure_12: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_aht_skill_q1: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_aht_skill_q5: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_aht_tenure_0: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_aht_tenure_12: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_attr_skill_q1: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_attr_skill_q5: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.
- e_attr_tenure_12: Only plotted as a point estimate graph with no exact numerical value printed in the text or exhibit.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 13 ✓) |
| identification_strategy | "difference_in_differences" (p. 15 ✓) |
| experimental_design | "within_person" (p. 16 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["private_admin_data"] (p. 37 ✓) |
| period_start_year | null (p. 13 ✓) |
| period_start_month | null |
| period_end_year | null (p. 13 ✓) |
| period_end_month | null |
| sample_size | 5179 (p. 13 ✓) |
| preregistered | "not_stated" (p. 13 ✓) |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The staggered rollout functions as a natural experiment for this observational study of firm administrative data." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chats" |
| task_label | "customer_interaction" (p. 11 ✓) |
| soc_major_group | "43" (p. 11 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Agents answer technical support queries via chat." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 37 ✓) |
| sample_population | "technical support agents at a Fortune 500 enterprise software company" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "No access to the AI conversational assistant." (p. 37 ✓) |
| arm_notes | "Combined never-treated and pre-treatment observations." |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "technical support agents at a Fortune 500 enterprise software company" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Access to real-time AI suggestions for customer responses and technical documentation links." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "a recent version of the Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "adoption" (p. 13 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 38 result row(s) (12 reference-arm rows, 23 marked main). Quotes found: 110/110.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour | full sample |  | reference |  |  | 2.121 |  |  |  |  | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.468*** | 0.0542 | <0.01 | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.371*** | 0.052 | <0.01 | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.301*** | 0.0498 | <0.01 | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.221*** | 0.0211 | <0.01 | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.180*** | 0.0188 | <0.01 | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | <0.01 | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average handle time | full sample |  | reference | ✓ |  | 40.65 |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time | full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | <0.01 | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time | full sample |  | supporting |  |  |  |  | -0.0851*** | 0.011 | <0.01 | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Chats per hour | full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | <0.01 | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample |  | supporting |  |  |  |  | 0.149*** | 0.0142 | <0.01 | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution rate | full sample |  | reference | ✓ |  | 0.821 |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | <0.10 | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample |  | supporting |  |  |  |  | 0.00973* | 0.00529 | <0.10 | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Net promoter score | full sample |  | reference | ✓ |  | 79.58 |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Net promoter score | full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Net promoter score | full sample |  | supporting |  |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Customer sentiment | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Customer sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | <0.01 | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Agent sentiment | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Agent sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | <0.01 | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Resolutions per hour | Q1 (Lowest) skill |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Q1 (Lowest) skill |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Resolutions per hour | 0 Mos. tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | 0 Mos. tenure |  | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | C |  | Resolutions per hour | Q1 (Low) initial adherence |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Q1 (Low) initial adherence |  | main | ✓ |  |  |  | 10 |  |  | text |
| T1 | C |  | Resolutions per hour | Q5 (High) initial adherence |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Q5 (High) initial adherence |  | main | ✓ |  |  |  | 25 |  |  | text |
| T1 | C |  | Worker attrition | 0 Mos. tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Worker attrition | 0 Mos. tenure |  | main | ✓ |  |  |  | -10 |  |  | text |

### Checks: 11 failing, 54 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.121 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 40.65 does not appear in its quote
- **fail** `tasks[0].results[13].effect:se` number_not_in_quote: se = 0.476 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.0363 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.821 does not appear in its quote
- **fail** `tasks[0].results[19].effect:se` number_not_in_quote: se = 0.00717 does not appear in its quote
- **fail** `tasks[0].results[22].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 11904 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.108 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.203 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.311 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.289 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.156 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.308 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[est_rph_t2_c1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rph_t2_c2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rph_t2_c3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_aht_t3_c1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_cph_t3_c2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_rr_t3_c3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_nps_t3_c4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_csent_t4_c1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_asent_t4_c2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 9 of 9
- estimands: 25 in both runs, 4 only here, 20 only in r2
- estimates: 21 stable, 5 with a differing field, 0 without a counterpart in r2, 5 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_rph_t2_c1: run r2 gives role=supporting
- `tasks[0].results[2]`: estimate est_rph_t2_c2: run r2 gives role=supporting
- `tasks[0].results[4]`: estimate est_rph_t2_c4: run r2 gives role=supporting
- `tasks[0].results[5]`: estimate est_rph_t2_c5: run r2 gives role=supporting
- `tasks[0].results[37]`: estimate est_attr_tenure_0_text: run r2 gives mean_ref=25
- `study.period_start_year`: 2020 by 2 of 3 readings; also None (1)
- `study.period_end_year`: 2021 by 2 of 3 readings; also None (1)
- `study.focus_topic_secondary`: ('entry_level', 'inequality') by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].arms[0].control_type`: 'no_ai_prior' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[0].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
