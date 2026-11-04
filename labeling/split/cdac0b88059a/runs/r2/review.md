# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-11-04 05:53 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 52,434 input and 10,241 output tokens, about $0.23. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chats | Answering technical support questions from small business owners. | Customer support agents | p. 9 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software... answering technical support questions from US-based small business owners.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Without AI assistance | Normal workflow without access to the generative AI tool. | Customer support agents (never treated and pre-treatment observations) | 3523 | p. 51 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 13 ✓ “agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre” |
| T1 | T1 |  |  | With AI assistance | Access to a generative AI conversational assistant providing real-time suggestions and technical documentation links. | Customer support agents (post-treatment observations) | 1636 | p. 51 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 11 ✓ “post-AI observations (“treated, post”)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions per hour | chats per hour | up | performance | throughput | productivity_time | worker | logged by internal software systems | p. 12 ✓ “Our primary measure of productivity is resolutions per hour (RPH), the number of chats a worker is able to successfully resolve per hour.” |
| O2 | Average handle time | minutes | down | performance | duration | productivity_time | worker | logged by internal software systems | p. 10 ✓ “average handle time, the average time an agent takes to finish a chat” |
| O3 | Chats per hour | chats per hour | up | performance | throughput | productivity_time | worker | logged by internal software systems | p. 37 ✓ “chats per hour, the number of chats completed per hour incorporating multitasking” |
| O4 | Resolution rate | share | up | performance | pass_rate | productivity_quality | output | logged by internal software systems | p. 10 ✓ “resolution rate, the share of conversations that the agent successfully resolves” |
| O5 | Net Promoter Score (NPS) | percentage | up | subjective |  | secondary_outcome | recipient | random post-call customer surveys | p. 14 ✓ “net promoter score (NPS), which is collected by the firm from post-call customer surveys” |
| O6 | Customer Sentiment | -1 to 1 index | up | subjective |  | secondary_outcome | recipient | SiEBERT text sentiment analysis | p. 24 ✓ “customer sentiment... Sentiment refers to the emotion or attitude expressed in the text of the customer chat and ranges from −1 to 1” |
| O7 | Agent Sentiment | -1 to 1 index | up | subjective |  | secondary_outcome | worker | SiEBERT text sentiment analysis | p. 24 ✓ “agent sentiment... Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA” |
| O8 | Requests for manager assistance | share | down | behaviour |  | other | recipient | logged by internal software systems | p. 25 ✓ “the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O9 | Worker attrition | likelihood | down | labour_market |  | employment_hiring | worker | logged by internal software systems | p. 26 ✓ “impact of AI model deployment on workers’ likelihood of attrition.” |
| O10 | Within-agent textual similarity | cosine similarity | neutral | behaviour |  | other | worker | all-MiniLM-L6-v2 text embeddings | p. 23 ✓ “average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus” |
| O11 | Text similarity between low-skill and high-skill workers | cosine similarity | neutral | behaviour |  | output_diversity | output | all-MiniLM-L6-v2 text embeddings | p. 23 ✓ “average text similarity between the top and bottom quintile of agents.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, A2 versus A1 on O1, for full sample. | p. 14 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour” |
| E2 | T1 | T1 vs C | O1 | full sample | months to/from AI deployment | ai_vs_no_ai | itt | Figure 3 | In T1, A2 versus A1 on O1, for full sample, at months to/from AI deployment. | p. 14 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH” |
| E3 | T1 | T1 vs C | O1 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 5 | In T1, A2 versus A1 on O1, for Q1 (Lowest) pre-AI skill. | p. 15 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E4 | T1 | T1 vs C | O1 | Q5 (Highest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 5 | In T1, A2 versus A1 on O1, for Q5 (Highest) pre-AI skill. | p. 15 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E5 | T1 | T1 vs C | O1 | 0 Mos. pre-AI tenure |  | ai_vs_no_ai | itt | Figure 5 | In T1, A2 versus A1 on O1, for 0 Mos. pre-AI tenure. | p. 16 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E6 | T1 | T1 vs C | O1 | >12 Mos. pre-AI tenure |  | ai_vs_no_ai | itt | Figure 5 | In T1, A2 versus A1 on O1, for >12 Mos. pre-AI tenure. | p. 16 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E7 | T1 | T1 vs C | O1 | Q1 (Low) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In T1, A2 versus A1 on O1, for Q1 (Low) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E8 | T1 | T1 vs C | O1 | Q5 (High) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In T1, A2 versus A1 on O1, for Q5 (High) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E9 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, A2 versus A1 on O2, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification... average duration... chats per hour... chat resolution rates... customer satisfaction” |
| E10 | T1 | T1 vs C | O2 | full sample | months to/from AI deployment | ai_vs_no_ai | itt | Figure 4 | In T1, A2 versus A1 on O2, for full sample, at months to/from AI deployment. | p. 15 ✓ “Figure 4 presents the accompanying event studies for additional outcomes.” |
| E11 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, A2 versus A1 on O3, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification... average duration... chats per hour... chat resolution rates... customer satisfaction” |
| E12 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, A2 versus A1 on O4, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification... average duration... chats per hour... chat resolution rates... customer satisfaction” |
| E13 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, A2 versus A1 on O5, for full sample. | p. 14 ✓ “In Table 3, we report additional results using our preferred specification... average duration... chats per hour... chat resolution rates... customer satisfaction” |
| E14 | T1 | T1 vs C | O2 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 6 | In T1, A2 versus A1 on O2, for Q1 (Lowest) pre-AI skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E15 | T1 | T1 vs C | O3 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 6 | In T1, A2 versus A1 on O3, for Q1 (Lowest) pre-AI skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E16 | T1 | T1 vs C | O4 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 6 | In T1, A2 versus A1 on O4, for Q1 (Lowest) pre-AI skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E17 | T1 | T1 vs C | O5 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 6 | In T1, A2 versus A1 on O5, for Q1 (Lowest) pre-AI skill. | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E18 | T1 | T1 vs C | O2 | 0 Mos. pre-AI tenure |  | ai_vs_no_ai | itt | Figure 7 | In T1, A2 versus A1 on O2, for 0 Mos. pre-AI tenure. | p. 16 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| E19 | T1 | T1 vs C | O1 | Always Treated | agent tenure (months) | ai_vs_no_ai | itt | Figure 8 | In T1, A2 versus A1 on O1, for Always Treated, at agent tenure (months). | p. 18 ✓ “In Figure8, we plot productivity variables by agent tenure for three distinct 15We avoid” |
| E20 | T1 | T1 vs C | O2 | non-outage periods | weeks to/from AI deployment | pre_vs_post | itt | Figure 11 | In T1, A2 versus A1 on O2, for non-outage periods, at weeks to/from AI deployment. | p. 20 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E21 | T1 | T1 vs C | O2 | outage periods | weeks to/from AI deployment | pre_vs_post | itt | Figure 11 | In T1, A2 versus A1 on O2, for outage periods, at weeks to/from AI deployment. | p. 20 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E22 | T1 | T1 vs C | O2 | high initial adherence (top tercile) | weeks to/from AI deployment | pre_vs_post | itt | Figure 12 | In T1, A2 versus A1 on O2, for high initial adherence (top tercile), at weeks to/from AI deployment. | p. 21 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence” |
| E23 | T1 | T1 vs C | O10 | Low Skill |  | pre_vs_post | itt | Figure 13 | In T1, A2 versus A1 on O10, for Low Skill. | p. 23 ✓ “Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E24 | T1 | T1 vs C | O11 | full sample |  | interaction | itt | Figure 14 | In T1, A2 versus A1 on O11, for full sample. | p. 23 ✓ “Figure 14 considers whether individual level changes in communication lead low- and high-skill workers to sound more alike.” |
| E25 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 4 | In T1, A2 versus A1 on O6, for full sample. | p. 25 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment.” |
| E26 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 4 | In T1, A2 versus A1 on O7, for full sample. | p. 25 ✓ “In Panel D, we see no detectable effect for agent sentiment” |
| E27 | T1 | T1 vs C | O8 | full sample | months to/from AI deployment | ai_vs_no_ai | itt | Figure 16 | In T1, A2 versus A1 on O8, for full sample, at months to/from AI deployment. | p. 25 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E28 | T1 | T1 vs C | O9 | 0 Mos. pre-AI tenure |  | ai_vs_no_ai | itt | Figure 17 | In T1, A2 versus A1 on O9, for 0 Mos. pre-AI tenure. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| E29 | T1 | T1 vs C | O9 | Q1 (Lowest) pre-AI skill |  | ai_vs_no_ai | itt | Figure 17 | In T1, A2 versus A1 on O9, for Q1 (Lowest) pre-AI skill. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |

## b. The exhibits as printed

### Table 1 (p. 53) — Table 1: Applicant Summary Statistics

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

### Table 2 (p. 54) — Table 2: Main Effects: Productivity (Resolutions per Hour)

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

*Notes:* Robust standard errors in parentheses *** p<0.01, ** p<0.05, * p<0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table 3 (p. 55) — Table 3: Main Effects: Additional Outcomes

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

### Table 4 (p. 56) — Table 4: Agent and Customer Sentiment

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

### Table A.1 (p. 67) — Table A.1: Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

Cells found on the page: 20/20 (table_cells).

|  | Point Estimate | Standard Error | Lower Bound 95% Confidence Interval | Upper Bound 95% Confidence Interval |
|---|---|---|---|---|
| TWFE-OLS | 0.137 | 0.014 | 0.108 | 0.165 |
| Borusyak-Jaravel-Spiess | 0.257 | 0.028 | 0.203 | 0.311 |
| Callaway-Sant’Anna | 0.239 | 0.025 | 0.189 | 0.289 |
| DeChaisemartin-D’Haultfoeuille | 0.116 | 0.021 | 0.075 | 0.156 |
| Sun-Abraham | 0.237 | 0.037 | 0.165 | 0.308 |

*Notes:* Notes: This table shows the impact of AI model deployment on the log of our main productivity outcome, resolutions per hour, using robust difference-in-differences estimators introduced in Borusyak et al. (2022), Callaway and Sant’Anna (2021), de Chaisemartin and D’Haultfœuille (2020) and Sun and Abraham (2021). All regressions include agent level, chat-year fixed effects and controls for agent tenure. The standard errors are clustered at the agent level.

### Figure 1 (p. 36) — Figure 1: Sample AI Output

Notes: This figure shows sample suggestions of output generated by the AI model. The suggested responses are only visible to the agent. Workers can choose to ignore, accept or somewhat incorporate the AI suggestions into their response to the customer.

### Figure 2 (p. 37) — Figure 2: Raw Productivity Distributions, by AI Treatment

Notes: This figure shows the distribution various outcome measures. We split this sample into agent-month observations for agents who eventually receive access to the AI system before deployment (“Pre AI”), after deployment (“Post AI”), and for agent-months associated with agents who never receive access (“Never AI”). Our primary productivity measure is “resolutions per hour,” the number of customer issues the agent is able to successfully resolve per hour. We also provide descriptives for “average handle time,” the average length of time an agent takes to finish a chat; “chats per hour,” the number of chats completed per hour incorporating multitasking; “resolution rate,” the share of conversations that the agent is able to resolve successfully; and “net promoter score” (NPS), which are calculated by randomly surveying customers after a chat and calculating the percentage of customers who would recommend an agent minus the percentage who would not. All data come from the firm’s software systems.

### Figure 3 (p. 38) — Figure 3: Event Studies, Resolutions Per Hour

Notes: These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the resolutions per hour and Panel B plots the natural log of the measure. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

### Figure 4 (p. 39) — Figure 4: Event Studies, Additional Outcomes

Notes: These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the average handle time or the average duration of each technical support chat. Panel B plots the number of chats an agent completes per hour, incorporating multitasking. Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots net promoter score, which is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

### Figure 5 (p. 40) — Figure 5: Heterogeneity of AI Impact, by Skill and Tenure

Notes: These figures plot the impacts of AI model deployment on log(resolutions per hour) for different groups of agents. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses to assess agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents in quintile 5 and the least productive in quintile 1. Pre-AI worker tenure is the number of months an agent has been employed when they receive access to AI recommendations. All specifications include agent and chat year-month, location, and company fixed effects and standard errors are clustered at the agent level. Panel A includes controls for agent tenure at deployment and Panel B includes controls for agent skill at deployment.

### Figure 6 (p. 41) — Figure 6: Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Notes: These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses for agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents within each firm in quintile 5 and the least productive in quintile 1. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent tenure and standard errors are clustered at the agent level.

### Figure 7 (p. 42) — Figure 7: Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Notes: These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure, defined as the number of months an agent has been employed when they receive access to the AI model. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent skill at deployment and standard errors are clustered at the agent level.

### Figure 8 (p. 43) — Figure 8: Experience Curves by Deployment Cohort

Notes: This figure plot the relationship between productivity and job tenure. The red line plots the performance of always-treated agents, those who have access to AI assistance from their first month on the job. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI assistance, and gain access to the AI model during their fifth month on the job. 95% confidence intervals are shown.

### Figure 9 (p. 44) — Figure 9: Heterogeneity of AI Impact, by AI Adherence

Notes: Panel A plots the distribution of AI adherence, averaged at the agent-month level, weighted by the log of the number of AI recommendations for that agent-month. Panel B shows the impact of AI assistance on resolutions by hour, by agents grouped by their initial adherence, defined as the share of AI recommendations they followed in the first month of treatment.

### Figure 10 (p. 45) — Figure 10: AI Adherence over Time

Notes: This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

### Figure 11 (p. 46) — Figure 11: Productivity during AI System Outages

Notes: This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level. Panel A restricts to post-treatment chats that do not occur during any period where there is a system outage. Panel B restricts to post-treatment chats that only occur during a large system outage. Standard errors are clustered at the agent level.

### Figure 12 (p. 47) — Figure 12: Productivity during AI system Outages, by Initial AI Adherence

Notes: This figure plots event studies for the impact of AI system rollout of chat duration. All post-adoption data is restricted to periods in which there is a major outage. Panel A restricts to only chats generated by ever-treated agents who with high initial AI adherence (top tercile) while Panel B restricts to agents with low initial adherence (bottom tercile). Agents who are never treated are excluded from this analysis.

### Figure 13 (p. 48) — Figure 13: Within Agent Textual Analysis

Notes: Panel A plots the average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment. To avoid comparing conversations to themselves, we exclude calculating the similarity in the month prior to deployment. Panel B plots the average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus, controlling for year-month and agent tenure. The first bar represents the average pre-post text difference for agents in the highest quintile of pre-AI skill, as measured by a weighted index of their chats per hour, resolution rate, and customer satisfaction score. The low-skill bar represents the same type of pre-post text difference among the lowest skill quintile. Agent skill, or relative productivity, is defined at the time of treatment.

### Figure 14 (p. 49) — Figure 14: Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Notes: This figure plots the average text similarity between the top and bottom quintile of agents. The blue line plots the similarity for never treated or pre-treatment agents, the red line plots the similarity for agents with access to the AI model. For agents in the treatment group, we define agent skill prior to AI model deployment. Our analysis includes controls for agent tenure.

### Figure 15 (p. 50) — Figure 15: Conversation Sentiment

Notes: Each panel of this figure plots the impact of AI model deployment on conversational sentiment. Panel A shows average customer sentiments. Panel B shows average agent sentiments. Panel C plots the event study of AI model deployment on customer sentiment and Panel D plots the corresponding estimate for agent sentiment. Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an English language transformer model. All data come from the firm’s internal software systems.

### Figure 16 (p. 51) — Figure 16: Impact of AI on Chat Escalation

Notes: This figure reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance. Standard errors are clustered at the agent level.

### Figure 17 (p. 52) — Figure 17: Impact of AI Model Deployment on Worker Attrition

Notes: This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition. Panel A graphs the effects of AI assistance on attrition by agent tenure at AI model deployment. Panel B plots the same impact by agent skill index at AI model deployment. All specifications include chat year and month fixed effects, as well as agent location, company and agent tenure. All robust standard errors are clustered at the agent level. All data come from the firm’s internal software systems.

### Figure A.1 (p. 58) — Figure A.1: Sample AI Technical Suggestion

Notes: This figure shows a sample technical documentation suggestions made the by AI. Our data firm has an extensive set of documentation for their technical support agents, known as the knowledge base, which is like an internal company Wikipedia for product and process information. The AI will attempt to surface the most helpful technical documentation page when triggered to do so during a customer interaction. These links are only visible to the agent and agents must review to see if the resource is helpful. Workers can choose to read the suggested technical documentation or ignore the recommendation.

### Figure A.2 (p. 59) — Figure A.2: Deployment Timeline

Notes: This figure shows the share of agents deployed onto the AI system over the study period. Agents are deployed onto the AI system after a training session. The firm ran a small randomized control trial in August and September of 2020. All data are from the firm’s internal software systems.

### Figure A.3 (p. 60) — Figure A.3: Event Studies, Resolutions Per Hour

Notes: This table presents the effect of AI model deployment on our main productivity outcome, resolutions per hour, using a variety of robust dynamic difference-in-differences estimators introduced in Borusyak et al. (2022), Callaway and Sant’Anna (2021), de Chaisemartin and D’Haultfœuille (2020) and Sun and Abraham (2021) and a standard two-way fixed effects regression model. All regressions include agent level, chat-year fixed effects and controls for agent tenure. Standard errors are clustered at the agent level. Because of the number of post-treatment periods and high turnover of agents in our sample, we can only estimate five months of preperiod using Borusyak et al. (2022) and de Chaisemartin and D’Haultfœuille (2020).

### Figure A.4 (p. 61) — Figure A.4: Experience Curves by Deployment Cohort, Additional Outcomes

Notes: These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance. The red lines plot the performance of always-treated agents, those who are start work in their first month with the AI and always have access to the AI suggestions. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI model, and gain access to the AI during their fifth month on the job. All panels include 95% confidence intervals.

### Figure A.5 (p. 62) — Figure A.5: Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Notes: These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share of AI recommendations followed in the first month of treatment. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour (including working on multiple chats simultaneously). Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots NPS, or net promoter score, is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects and controls for agent tenure. All data come from the firm’s internal software systems.

### Figure A.6 (p. 63) — Figure A.6: Within-agent AI Adherence over Time

Notes: This figure plots the residualized percentage of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model, after controlling for agent level fixed effects. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

### Figure A.7 (p. 64) — Figure A.7: Sample AI Outage

Notes: This figure plots the share of post-treatment chats with no AI suggestions during a period of a documented software outage.

### Figure A.8 (p. 65) — Figure A.8: Heterogeneity in Customer Sentiment

Notes: Each panel of this figure plots the impact of AI model deployment on the mean sentiment per conversation. Sentiment refers to the emotion or attitude expressed in the text of the customer chat and ranges from −1 to 1 where −1 indicates very negative sentiment and 1 indicates very positive sentiment. Panel A plots the effects of AI model deployment on customer sentiment by agent tenure when AI deployed and Panel B plots the impacts by agent ex-ante productivity. All data come from the firm’s internal software systems. Average sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an english language transformer model.

### Figure A.9 (p. 66) — Figure A.9: Escalation, Heterogeneity by Worker Tenure and Skill

Notes: Panels A and B show the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure. All robust standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity from access to AI assistance.
- p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Sample of agents and company context for deployment.
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Effect of AI assistance on chats resolved per hour.
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Effect of AI on issues resolved for less-skilled and less-experienced workers.
- p. 10 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Industry turnover rate and attrition cost per agent.
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Details on the initial randomized pilot length and sample.
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total number of chats and agents in the overall sample.
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Number of chats and agents observed post-AI.
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Percentage of agents located outside the US.
- p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Average chats resolved per hour by never-treated and post-treatment agents.
- p. 14 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Pre-deployment resolutions per hour for treated versus never-treated agents.
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Impact on resolutions per hour controlling for time and location.
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Impact on RPH including agent and tenure fixed effects.
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average duration of customer chats.
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in the number of chats handled per hour.
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in chats per hour relative to baseline.
- p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Increase in chat resolution rates.
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity impact of AI assistance on the lowest skill quintile.
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity impact of AI on agents with less than 1 month of tenure.
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Average agent adherence rate to AI recommendations.
- p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Effect of AI model deployment based on adherence quintiles.
- p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Impact of AI access on customer sentiments.
- p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Impact of AI access on agent sentiments.
- p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Effect of AI assistance on customer requests to speak to a manager.
- p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Impact of AI assistance on turnover for newer agents.

## c. The estimates mapped to the estimands

### E1 — In T1, A2 versus A1 on O1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_C1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Difference-in-differences controlling for year-month and location fixed effects. |  |  |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | chats per hour | 0.0542 |  |  | *** |  | agent location | p. 54 ✗ “0.468***” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| E1_T2_C2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Difference-in-differences controlling for year-month, location, and agent fixed effects. |  |  |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | chats per hour | 0.052 |  |  | *** |  | agent location | p. 54 ✗ “0.371***” |  |
| E1_T2_C3 | supporting | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Difference-in-differences controlling for year-month, location, agent, and agent tenure fixed effects. |  |  |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | chats per hour | 0.0498 |  |  | *** |  | agent location | p. 54 ✗ “0.301***” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| E1_T2_C4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences controlling for year-month and location fixed effects (log outcome). |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✗ “0.221***” |  |
| E1_T2_C5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences controlling for year-month, location, and agent fixed effects (log outcome). |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✗ “0.180***” |  |
| E1_T2_C6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences controlling for year-month, location, agent, and agent tenure fixed effects (log outcome). |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✗ “0.138***” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| E1_TA1_TWFE | robustness | Table A.1, col Point Estimate, row TWFE-OLS | Traditional two-way fixed effects OLS controlling for agent level, chat-year fixed effects, and agent tenure. |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent level | p. 67 ✗ “0.137” |  |
| E1_TA1_BJS | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess robust difference-in-differences estimator. |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent level | p. 67 ✗ “0.257” |  |
| E1_TA1_CS | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna robust difference-in-differences estimator. |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent level | p. 67 ✗ “0.239” |  |
| E1_TA1_dCD | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | de Chaisemartin and D’Haultfœuille robust difference-in-differences estimator. |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent level | p. 67 ✗ “0.116” |  |
| E1_TA1_SA | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun and Abraham interaction weighted robust difference-in-differences estimator. |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent level | p. 67 ✗ “0.237” |  |

*Why E1_T2_C6 is the main estimate:* The authors state that columns 3 and 6 are their preferred specification, and that they report log outcomes going forward.

### E2 — In T1, A2 versus A1 on O1, for full sample, at months to/from AI deployment.

*No estimate mapped.*

### E3 — In T1, A2 versus A1 on O1, for Q1 (Lowest) pre-AI skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_F5_Text | main | Figure 5, panel Panel A | Difference-in-differences controlling for agent, chat year-month, location, company fixed effects, and tenure at deployment. |  |  |  |  |  |  |  |  | 0.29 | difference_in_differences | log points |  |  |  |  |  | agent level | p. 40 ✓ “[Bar for Q1]” | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |

*Why E3_F5_Text is the main estimate:* Main estimate for this subgroup stated in the text.

### E4 — In T1, A2 versus A1 on O1, for Q5 (Highest) pre-AI skill.

*No estimate mapped.*

### E5 — In T1, A2 versus A1 on O1, for 0 Mos. pre-AI tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_F5_Text | main | Figure 5, panel Panel B | Difference-in-differences controlling for agent, chat year-month, location, company fixed effects, and skill at deployment. |  |  |  |  |  |  |  |  | 0.38 | difference_in_differences | log points |  |  |  |  |  | agent level | p. 40 ✓ “[Bar for 0 Mos.]” | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |

*Why E5_F5_Text is the main estimate:* Main estimate for this subgroup stated in the text.

### E6 — In T1, A2 versus A1 on O1, for >12 Mos. pre-AI tenure.

*No estimate mapped.*

### E7 — In T1, A2 versus A1 on O1, for Q1 (Low) initial adherence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_F9_Text | main | Figure 9, panel Panel B | Difference-in-differences controlling for year-month and agent fixed effects. |  |  |  |  |  |  |  |  | 10 | percent_change | percent |  |  |  |  |  |  | p. 44 ✓ “[Bar for Q1 Low]” | p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity” |

*Why E7_F9_Text is the main estimate:* Main estimate for this subgroup stated in the text.

### E8 — In T1, A2 versus A1 on O1, for Q5 (High) initial adherence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_F9_Text | main | Figure 9, panel Panel B | Difference-in-differences controlling for year-month and agent fixed effects. |  |  |  |  |  |  |  |  | 25 | percent_change | percent |  |  |  |  |  |  | p. 44 ✓ “[Bar for Q5 High]” | p. 21 ✓ “but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |

*Why E8_F9_Text is the main estimate:* Main estimate for this subgroup stated in the text.

### E9 — In T1, A2 versus A1 on O2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T3_C1 | supporting | Table 3, col (1) AHT, row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✗ “-3.750***” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean” |
| E9_T3_C5 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects (log outcome). |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✗ “-0.0851***” |  |

*Why E9_T3_C5 is the main estimate:* Authors state they report estimates in logs going forward.

### E10 — In T1, A2 versus A1 on O2, for full sample, at months to/from AI deployment.

*No estimate mapped.*

### E11 — In T1, A2 versus A1 on O3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_T3_C2 | supporting | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats per hour | 0.0363 |  |  | *** |  | agent location | p. 55 ✗ “0.366***” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E11_T3_C6 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects (log outcome). |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✗ “0.149***” |  |

*Why E11_T3_C6 is the main estimate:* Authors state they report estimates in logs going forward.

### E12 — In T1, A2 versus A1 on O4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T3_C3 | supporting | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | * |  | agent location | p. 55 ✗ “0.0128*” | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| E12_T3_C7 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects (log outcome). |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✗ “0.00973*” |  |

*Why E12_T3_C7 is the main estimate:* Authors state they report estimates in logs going forward.

### E13 — In T1, A2 versus A1 on O5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T3_C4 | supporting | Table 3, col (4) NPS, row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | percentage points | 0.66 |  |  |  |  | agent location | p. 55 ✗ “-0.128” | p. 17 ✓ “the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| E13_T3_C8 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects (log outcome). |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✗ “-0.000406” |  |

*Why E13_T3_C8 is the main estimate:* Authors state they report estimates in logs going forward.

### E14 — In T1, A2 versus A1 on O2, for Q1 (Lowest) pre-AI skill.

*No estimate mapped.*

### E15 — In T1, A2 versus A1 on O3, for Q1 (Lowest) pre-AI skill.

*No estimate mapped.*

### E16 — In T1, A2 versus A1 on O4, for Q1 (Lowest) pre-AI skill.

*No estimate mapped.*

### E17 — In T1, A2 versus A1 on O5, for Q1 (Lowest) pre-AI skill.

*No estimate mapped.*

### E18 — In T1, A2 versus A1 on O2, for 0 Mos. pre-AI tenure.

*No estimate mapped.*

### E19 — In T1, A2 versus A1 on O1, for Always Treated, at agent tenure (months).

*No estimate mapped.*

### E20 — In T1, A2 versus A1 on O2, for non-outage periods, at weeks to/from AI deployment.

*No estimate mapped.*

### E21 — In T1, A2 versus A1 on O2, for outage periods, at weeks to/from AI deployment.

*No estimate mapped.*

### E22 — In T1, A2 versus A1 on O2, for high initial adherence (top tercile), at weeks to/from AI deployment.

*No estimate mapped.*

### E23 — In T1, A2 versus A1 on O10, for Low Skill.

*No estimate mapped.*

### E24 — In T1, A2 versus A1 on O11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_F14 | main | Figure 14 | Mean difference in textual similarity between groups with and without AI access. |  | 0.55 |  |  | 0.61 |  |  |  | 0.06 | mean_difference | cosine similarity |  |  |  |  |  |  | p. 49 ✗ “[Line graph for text similarity]” | p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity” |

*Why E24_F14 is the main estimate:* Main text estimate corresponding to Figure 14.

### E25 — In T1, A2 versus A1 on O6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_T4_C1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | index | 0.0133 |  |  | *** |  | agent location | p. 56 ✗ “0.177***” | p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why E25_T4_C1 is the main estimate:* Main result for this outcome presented in the main table.

### E26 — In T1, A2 versus A1 on O7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_T4_C2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Difference-in-differences controlling for agent, chat year-month, location, and agent tenure fixed effects. |  |  |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | index | 0.00315 |  |  | *** |  | agent location | p. 56 ✗ “0.0198***” | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why E26_T4_C2 is the main estimate:* Main result for this outcome presented in the main table.

### E27 — In T1, A2 versus A1 on O8, for full sample, at months to/from AI deployment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_F16 | main | Figure 16 | Event study interpreted as an overall percentage decline. |  |  |  |  |  |  |  |  | -25 | percent_change | percent |  |  |  |  |  | agent level | p. 51 ✗ “[Event study coefficients]” | p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |

*Why E27_F16 is the main estimate:* Main text estimate corresponding to Figure 16.

### E28 — In T1, A2 versus A1 on O9, for 0 Mos. pre-AI tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_F17 | main | Figure 17, panel Panel A | Difference-in-differences for attrition likelihood. |  |  |  |  |  |  |  |  | -10 | difference_in_differences | percentage points |  |  |  |  |  | agent level | p. 52 ✓ “[Bar for 0 Mos.]” | p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |

*Why E28_F17 is the main estimate:* Main text estimate corresponding to Figure 17.

### E29 — In T1, A2 versus A1 on O9, for Q1 (Lowest) pre-AI skill.

*No estimate mapped.*

### Estimands without a number

- E2: Only plotted visually as an event study in Figure 3; no numbers are stated in the text.
- E4: Only plotted visually as a bar chart in Figure 5; no numbers are stated in the text.
- E6: Only plotted visually as a bar chart in Figure 5; no numbers are stated in the text.
- E10: Only plotted visually as an event study in Figure 4; no numbers are stated in the text.
- E14: Only plotted visually as bar charts in Figure 6; no exact numbers are stated in the text.
- E15: Only plotted visually as bar charts in Figure 6; no exact numbers are stated in the text.
- E16: Only plotted visually as bar charts in Figure 6; no exact numbers are stated in the text.
- E17: Only plotted visually as bar charts in Figure 6; no exact numbers are stated in the text.
- E18: Only plotted visually as bar charts in Figure 7; no exact numbers are stated in the text.
- E19: Only plotted visually as experience curves in Figure 8; no specific difference-in-differences causal estimate is printed or stated.
- E20: Only plotted visually as event studies in Figure 11; no exact numbers are stated in the text.
- E21: Only plotted visually as event studies in Figure 11; no exact numbers are stated in the text.
- E22: Only plotted visually as event studies in Figure 12; no exact numbers are stated in the text.
- E23: Only plotted visually as a bar chart in Figure 13; no exact numbers are stated in the text.
- E29: Only plotted visually as a bar chart in Figure 17; no exact numbers are stated in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Table 2, row 'Ever Treated', columns 1 and 4: Baseline difference in resolutions per hour between ever-treated and never-treated agents.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["private_admin_data"] (p. 9 ✓) |
| period_start_year | 2020 (p. 11 ✓) |
| period_start_month | 11 |
| period_end_year | 2021 (p. 11 ✓) |
| period_end_month | 2 |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" (p. 13 ✓) |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality", "entry_level"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Staggered rollout of an AI chat assistant at a Fortune 500 software firm." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer Support Chats" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Technical customer support chat handled by agents." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 51 ✓) |
| arm_description | "Normal workflow without access to the generative AI tool." (p. 13 ✓) |
| arm_notes | "Includes never treated agents and pre-treatment observations." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With AI assistance" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 51 ✓) |
| arm_description | "Access to a generative AI conversational assistant providing real-time suggestions and technical documentation links." (p. 11 ✓) |
| arm_notes | "Treated agents in the post-treatment period." |
| ai_model | "Generative Pre-trained Transformer (GPT)" (p. 4 ✓) |
| ai_role | "other" [proposed: real_time_suggestions] (p. 12 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 42 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 116/116.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolutions per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Resolutions per hour | Q1 (Lowest) pre-AI skill |  | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel A |
| T1 | T1 | C | Resolutions per hour | Q1 (Lowest) pre-AI skill |  | main | ✓ |  |  |  |  |  |  | Figure 5, panel Panel A |
| T1 | C |  | Resolutions per hour | 0 Mos. pre-AI tenure |  | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel B |
| T1 | T1 | C | Resolutions per hour | 0 Mos. pre-AI tenure |  | main | ✓ |  |  |  |  |  |  | Figure 5, panel Panel B |
| T1 | C |  | Resolutions per hour | Q1 (Low) initial adherence |  | reference | ✓ |  |  |  |  |  |  | Figure 9, panel Panel B |
| T1 | T1 | C | Resolutions per hour | Q1 (Low) initial adherence |  | main | ✓ |  |  |  |  |  |  | Figure 9, panel Panel B |
| T1 | C |  | Resolutions per hour | Q5 (High) initial adherence |  | reference | ✓ |  |  |  |  |  |  | Figure 9, panel Panel B |
| T1 | T1 | C | Resolutions per hour | Q5 (High) initial adherence |  | main | ✓ |  |  |  |  |  |  | Figure 9, panel Panel B |
| T1 | T1 | C | Average handle time | full sample |  | supporting |  |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | C |  | Average handle time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time | full sample |  | main | ✓ |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample |  | supporting |  |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | C |  | Chats per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample |  | supporting |  |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | C |  | Resolution rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Net Promoter Score (NPS) | full sample |  | supporting |  |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | C |  | Net Promoter Score (NPS) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Net Promoter Score (NPS) | full sample |  | main | ✓ |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Text similarity between low-skill and high-skill workers | full sample |  | reference | ✓ |  | 0.55 |  |  |  |  | Figure 14 |
| T1 | T1 | C | Text similarity between low-skill and high-skill workers | full sample |  | main | ✓ |  | 0.61 |  |  |  |  | Figure 14 |
| T1 | C |  | Customer Sentiment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Customer Sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Agent Sentiment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Agent Sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Requests for manager assistance | full sample | months to/from AI deployment | reference | ✓ |  |  |  |  |  |  | Figure 16 |
| T1 | T1 | C | Requests for manager assistance | full sample | months to/from AI deployment | main | ✓ |  |  |  |  |  |  | Figure 16 |
| T1 | C |  | Worker attrition | 0 Mos. pre-AI tenure |  | reference | ✓ |  |  |  |  |  |  | Figure 17, panel Panel A |
| T1 | T1 | C | Worker attrition | 0 Mos. pre-AI tenure |  | main | ✓ |  |  |  |  |  |  | Figure 17, panel Panel A |

### Checks: 6 failing, 47 warnings

- **fail** `tasks[0].results[2].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[20].effect:se` number_not_in_quote: se = 0.476 does not appear in its quote
- **fail** `tasks[0].results[23].effect:se` number_not_in_quote: se = 0.0363 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.00717 does not appear in its quote
- **fail** `tasks[0].results[29].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = 0.06 does not appear in its quote
- **warn** `tasks[0].results[0].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[0].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[39].finding_type` other_without_term: finding_type is other without a proposed term
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
