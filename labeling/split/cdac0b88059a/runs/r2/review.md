# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-11-17 06:23 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 164,584 input and 91,431 output tokens, about $1.43. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chats | Agents answer technical support questions from US-based small business owners via chat, resolving issues and utilizing the AI assistant when available. | 5,179 customer support agents for a Fortune 500 enterprise software company | p. 2 ✓ “In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Never Treated | Standard chat support without the AI assistant | Agents who never receive access to the AI system during the sample period | 3523 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” |
| C2 | T1 | yes | no_ai_prior | Pre-AI | Standard chat support before AI deployment | Agents who eventually receive access to the AI system, observed before deployment | 1341 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” |
| T1 | T1 |  |  | Post-AI | Access to a Generative AI conversational assistant providing real-time suggestions and technical documentation links | Agents who receive access to the AI system | 1636 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_RPH | Resolutions Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | firm software systems | p. 37 ✓ “Our primary productivity measure is “resolutions per hour,” the number of customer issues the agent is able to successfully resolve per hour.” |
| O_AHT | Average Handle Time | minutes | down | performance | duration | productivity_time | worker | firm software systems | p. 37 ✓ “We also provide descriptives for “average handle time,” the average length of time an agent takes to finish a chat” |
| O_CPH | Chats Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | firm software systems | p. 37 ✓ ““chats per hour,” the number of chats completed per hour incorporating multitasking” |
| O_RR | Resolution Rate | share | up | performance | pass_rate | productivity_quality | worker | firm software systems | p. 37 ✓ ““resolution rate,” the share of conversations that the agent is able to resolve successfully” |
| O_NPS | Customer Satisfaction (NPS) | score | up | subjective |  | productivity_quality | recipient | post-chat customer surveys | p. 37 ✓ ““net promoter score” (NPS), which are calculated by randomly surveying customers after a chat” |
| O_CUST_SENT | Customer Sentiment | sentiment score | up | behaviour |  | secondary_outcome | recipient | SiEBERT transformer model on chat text | p. 26 ✓ “In a given conversation, we compute separate sentiment scores for both” |
| O_AGENT_SENT | Agent Sentiment | sentiment score | up | behaviour |  | secondary_outcome | worker | SiEBERT transformer model on chat text | p. 26 ✓ “In a given conversation, we compute separate sentiment scores for both” |
| O_ESCALATION | Requests for Manager Assistance | share of chats | down | behaviour |  | other | recipient | firm software systems | p. 51 ✓ “This figure reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance.” |
| O_ATTRITION | Worker Attrition | probability | down | labour_market |  | employment_hiring | worker | firm personnel records | p. 52 ✓ “This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition.” |
| O_ADHERENCE | AI Adherence | percent | up | behaviour |  | adoption_usage | worker | firm software systems | p. 44 ✓ “Panel A plots the distribution of AI adherence, averaged at the agent-month level, weighted by the log of the number of AI recommendations for that agent-month.” |
| O_DURATION | Call Duration | log duration | down | performance | duration | productivity_time | worker | firm software systems | p. 46 ✓ “This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level.” |
| O_TEXT_SIM_WITHIN | Within-Person Textual Similarity | cosine similarity | neutral | behaviour |  | other | worker | all-MiniLM-L6-v2 embeddings | p. 48 ✓ “Panel A plots the average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment.” |
| O_TEXT_SIM_ACROSS | Across-Person Textual Similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion | output | all-MiniLM-L6-v2 embeddings | p. 49 ✓ “This figure plots the average text similarity between the top and bottom quintile of agents.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_RPH | Full sample |  | ai_vs_no_ai |  | Table 2, Table A.1 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Full sample. | p. 54 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity” |
| E2 | T1 | T1 vs C | O_AHT | Full sample |  | ai_vs_no_ai |  | Table 3 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Full sample. | p. 55 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance.” |
| E3 | T1 | T1 vs C | O_CPH | Full sample |  | ai_vs_no_ai |  | Table 3 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Full sample. | p. 55 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance.” |
| E4 | T1 | T1 vs C | O_RR | Full sample |  | ai_vs_no_ai |  | Table 3 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Full sample. | p. 55 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance.” |
| E5 | T1 | T1 vs C | O_NPS | Full sample |  | ai_vs_no_ai |  | Table 3 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Full sample. | p. 55 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance.” |
| E6 | T1 | T1 vs C | O_CUST_SENT | Full sample |  | ai_vs_no_ai |  | Table 4 | In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Full sample. | p. 56 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment.” |
| E7 | T1 | T1 vs C | O_AGENT_SENT | Full sample |  | ai_vs_no_ai |  | Table 4 | In Customer Support Chats, Post-AI versus Never Treated on Agent Sentiment, for Full sample. | p. 56 ✓ “This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment.” |
| E8 | T1 | T1 vs C | O_RPH | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 3, Figure A.3 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 38 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment” |
| E9 | T1 | T1 vs C | O_AHT | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 4 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 39 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment” |
| E10 | T1 | T1 vs C | O_CPH | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 4 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 39 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment” |
| E11 | T1 | T1 vs C | O_RR | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 4 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 39 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment” |
| E12 | T1 | T1 vs C | O_NPS | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 4 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 39 ✓ “These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment” |
| E13 | T1 | T1 vs C | O_RPH | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 5 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Agent Skill at AI Deployment. | p. 40 ✓ “These figures plot the impacts of AI model deployment on log(resolutions per hour) for different groups of agents.” |
| E14 | T1 | T1 vs C | O_RPH | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 5 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Agent Tenure at AI Deployment. | p. 40 ✓ “These figures plot the impacts of AI model deployment on log(resolutions per hour) for different groups of agents.” |
| E15 | T1 | T1 vs C | O_AHT | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Agent Skill at AI Deployment. | p. 41 ✓ “These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill.” |
| E16 | T1 | T1 vs C | O_CPH | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Agent Skill at AI Deployment. | p. 41 ✓ “These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill.” |
| E17 | T1 | T1 vs C | O_RR | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Agent Skill at AI Deployment. | p. 41 ✓ “These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill.” |
| E18 | T1 | T1 vs C | O_NPS | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Agent Skill at AI Deployment. | p. 41 ✓ “These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill.” |
| E19 | T1 | T1 vs C | O_AHT | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Agent Tenure at AI Deployment. | p. 42 ✓ “These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure” |
| E20 | T1 | T1 vs C | O_CPH | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Agent Tenure at AI Deployment. | p. 42 ✓ “These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure” |
| E21 | T1 | T1 vs C | O_RR | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Agent Tenure at AI Deployment. | p. 42 ✓ “These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure” |
| E22 | T1 | T1 vs C | O_NPS | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Agent Tenure at AI Deployment. | p. 42 ✓ “These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure” |
| E23 | T1 | T1 vs C | O_RPH | Deployment Cohort | Agent Tenure, Months (0 to 10) | ai_vs_no_ai |  | Figure 8 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Deployment Cohort, at Agent Tenure, Months (0 to 10). | p. 43 ✓ “This figure plot the relationship between productivity and job tenure.” |
| E24 | T1 | T1 vs C | O_AHT | Deployment Cohort | Agent Tenure, Months (0 to 10) | ai_vs_no_ai |  | Figure A.4 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Deployment Cohort, at Agent Tenure, Months (0 to 10). | p. 61 ✓ “These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance.” |
| E25 | T1 | T1 vs C | O_CPH | Deployment Cohort | Agent Tenure, Months (0 to 10) | ai_vs_no_ai |  | Figure A.4 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Deployment Cohort, at Agent Tenure, Months (0 to 10). | p. 61 ✓ “These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance.” |
| E26 | T1 | T1 vs C | O_RR | Deployment Cohort | Agent Tenure, Months (0 to 10) | ai_vs_no_ai |  | Figure A.4 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Deployment Cohort, at Agent Tenure, Months (0 to 10). | p. 61 ✓ “These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance.” |
| E27 | T1 | T1 vs C | O_NPS | Deployment Cohort | Agent Tenure, Months (0 to 10) | ai_vs_no_ai |  | Figure A.4 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Deployment Cohort, at Agent Tenure, Months (0 to 10). | p. 61 ✓ “These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance.” |
| E28 | T1 | T1 vs C | O_RPH | Initial Adherence at AI Deployment (%) |  | ai_vs_no_ai |  | Figure 9 | In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Initial Adherence at AI Deployment (%). | p. 44 ✓ “Panel B shows the impact of AI assistance on resolutions by hour, by agents grouped by their initial adherence” |
| E29 | T1 | T1 vs C | O_AHT | Initial Adherence at AI Deployment (%) |  | ai_vs_no_ai |  | Figure A.5 | In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Initial Adherence at AI Deployment (%). | p. 62 ✓ “These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence” |
| E30 | T1 | T1 vs C | O_CPH | Initial Adherence at AI Deployment (%) |  | ai_vs_no_ai |  | Figure A.5 | In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Initial Adherence at AI Deployment (%). | p. 62 ✓ “These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence” |
| E31 | T1 | T1 vs C | O_RR | Initial Adherence at AI Deployment (%) |  | ai_vs_no_ai |  | Figure A.5 | In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Initial Adherence at AI Deployment (%). | p. 62 ✓ “These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence” |
| E32 | T1 | T1 vs C | O_NPS | Initial Adherence at AI Deployment (%) |  | ai_vs_no_ai |  | Figure A.5 | In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Initial Adherence at AI Deployment (%). | p. 62 ✓ “These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence” |
| E33 | T1 | T1 vs C | O_ADHERENCE | Initial Adherence terciles | Months Since AI Deployment (0 to 5) | ai_vs_no_ai |  | Figure 10, Figure A.6 | In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Initial Adherence terciles, at Months Since AI Deployment (0 to 5). | p. 45 ✓ “This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model.” |
| E34 | T1 | T1 vs C | O_ADHERENCE | Tenure at AI Model Deployment | Months Since AI Deployment (0 to 5) | ai_vs_no_ai |  | Figure 10, Figure A.6 | In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Tenure at AI Model Deployment, at Months Since AI Deployment (0 to 5). | p. 45 ✓ “This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model.” |
| E35 | T1 | T1 vs C | O_ADHERENCE | Skill at AI Model Deployment | Months Since AI Deployment (0 to 5) | ai_vs_no_ai |  | Figure 10, Figure A.6 | In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Skill at AI Model Deployment, at Months Since AI Deployment (0 to 5). | p. 45 ✓ “This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model.” |
| E36 | T1 | T1 vs C | O_DURATION | Non-outage periods | Weeks to/from AI Deployment (-20 to 20) | ai_vs_no_ai |  | Figure 11 | In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Non-outage periods, at Weeks to/from AI Deployment (-20 to 20). | p. 46 ✓ “This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level.” |
| E37 | T1 | T1 vs C | O_DURATION | Outage periods | Weeks to/from AI Deployment (-20 to 20) | ai_vs_no_ai |  | Figure 11 | In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Outage periods, at Weeks to/from AI Deployment (-20 to 20). | p. 46 ✓ “This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level.” |
| E38 | T1 | T1 vs C | O_DURATION | High Initial Adherence | Weeks to/from AI Deployment (-30 to 20) | ai_vs_no_ai |  | Figure 12 | In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for High Initial Adherence, at Weeks to/from AI Deployment (-30 to 20). | p. 47 ✓ “This figure plots event studies for the impact of AI system rollout of chat duration.” |
| E39 | T1 | T1 vs C | O_DURATION | Low Initial Adherence | Weeks to/from AI Deployment (-30 to 20) | ai_vs_no_ai |  | Figure 12 | In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Low Initial Adherence, at Weeks to/from AI Deployment (-30 to 20). | p. 47 ✓ “This figure plots event studies for the impact of AI system rollout of chat duration.” |
| E40 | T1 | T1 vs C2 | O_TEXT_SIM_WITHIN | Full sample | Event Time (Weeks -10 to 10) | pre_vs_post |  | Figure 13 | In Customer Support Chats, Post-AI versus Pre-AI on Within-Person Textual Similarity, for Full sample, at Event Time (Weeks -10 to 10). | p. 48 ✓ “Panel A plots the average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment.” |
| E41 | T1 | T1 vs C2 | O_TEXT_SIM_WITHIN | High Skill vs Low Skill |  | interaction |  | Figure 13 | In Customer Support Chats, Post-AI versus Pre-AI on Within-Person Textual Similarity, for High Skill vs Low Skill. | p. 48 ✓ “Panel B plots the average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus, controlling for year-month and agent tenure.” |
| E42 | T1 | T1 vs C | O_TEXT_SIM_ACROSS | Top vs bottom skill quintile | Calendar time | ai_vs_no_ai |  | Figure 14 | In Customer Support Chats, Post-AI versus Never Treated on Across-Person Textual Similarity, for Top vs bottom skill quintile, at Calendar time. | p. 49 ✓ “This figure plots the average text similarity between the top and bottom quintile of agents.” |
| E43 | T1 | T1 vs C | O_CUST_SENT | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 15 | In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 50 ✓ “Each panel of this figure plots the impact of AI model deployment on conversational sentiment.” |
| E44 | T1 | T1 vs C | O_AGENT_SENT | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 15 | In Customer Support Chats, Post-AI versus Never Treated on Agent Sentiment, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 50 ✓ “Each panel of this figure plots the impact of AI model deployment on conversational sentiment.” |
| E45 | T1 | T1 vs C | O_CUST_SENT | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure A.8 | In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Agent Tenure at AI Deployment. | p. 65 ✓ “Each panel of this figure plots the impact of AI model deployment on the mean sentiment per conversation.” |
| E46 | T1 | T1 vs C | O_CUST_SENT | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure A.8 | In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Agent Skill at AI Deployment. | p. 65 ✓ “Each panel of this figure plots the impact of AI model deployment on the mean sentiment per conversation.” |
| E47 | T1 | T1 vs C | O_ESCALATION | Full sample | Months to/from AI Deployment (-10 to 5) | ai_vs_no_ai |  | Figure 16 | In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Full sample, at Months to/from AI Deployment (-10 to 5). | p. 51 ✓ “This figure reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance.” |
| E48 | T1 | T1 vs C | O_ESCALATION | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure A.9 | In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Agent Skill at AI Deployment. | p. 66 ✓ “Panels A and B show the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure.” |
| E49 | T1 | T1 vs C | O_ESCALATION | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure A.9 | In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Agent Tenure at AI Deployment. | p. 66 ✓ “Panels A and B show the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure.” |
| E50 | T1 | T1 vs C | O_ATTRITION | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 17 | In Customer Support Chats, Post-AI versus Never Treated on Worker Attrition, for Agent Tenure at AI Deployment. | p. 52 ✓ “This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition.” |
| E51 | T1 | T1 vs C | O_ATTRITION | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 17 | In Customer Support Chats, Post-AI versus Never Treated on Worker Attrition, for Agent Skill at AI Deployment. | p. 52 ✓ “This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition.” |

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

Notes: This figure shows sample suggestions of output generated by the AI model. The suggested responses are only visible to the agent. Workers can choose to ignore, accept or somewhat incorporate the AI suggestions into their response to the customer.

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Notes: This figure shows the distribution various outcome measures. We split this sample into agent-month observa- tions for agents who eventually receive access to the AI system before deployment (“Pre AI”), after deployment (“Post AI”), and for agent-months associated with agents who never receive access (“Never AI”). Our primary productivity measure is “resolutions per hour,” the number of customer issues the agent is able to successfully resolve per hour. We also provide descriptives for “average handle time,” the average length of time an agent takes to finish a chat; “chats per hour,” the number of chats completed per hour incorporating multitasking; “resolution rate,” the share of conversations that the agent is able to resolve successfully; and “net promoter score” (NPS), which are calculated by randomly surveying customers after a chat and calculating the percentage of customers who would recommend an agent minus the percentage who would not. All data come from the firm’s software systems.

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Notes: These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the resolutions per hour and Panel B plots the natural log of the measure. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Notes: These figures plot the coefficients and 95% confidence intervals from event study regressions of AI model deployment using the Sun and Abraham (2021) interaction weighted estimator. See text for additional details. Panel A plots the average handle time or the average duration of each technical support chat. Panel B plots the number of chats an agent completes per hour, incorporating multitasking. Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots net promoter score, which is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, agent tenure and company fixed effects. Robust standard errors are clustered at the agent level.

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Notes: These figures plot the impacts of AI model deployment on log(resolutions per hour) for different groups of agents. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses to assess agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents in quintile 5 and the least productive in quintile 1. Pre-AI worker tenure is the number of months an agent has been employed when they receive access to AI recommendations. All specifications include agent and chat year-month, location, and company fixed effects and standard errors are clustered at the agent level. Panel A includes controls for agent tenure at deployment and Panel B includes controls for agent skill at deployment.

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Notes: These figures plot the impacts of AI model deployment on four measures of productivity and performance, by pre-deployment worker skill. Agent skill is calculated as the agent’s trailing three month average of performance on average handle time, call resolution, and customer satisfaction, the three metrics our firm uses for agent performance. Within each month and company, agents are grouped into quintiles, with the most productive agents within each firm in quintile 5 and the least productive in quintile 1. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent tenure and standard errors are clustered at the agent level.

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Notes: These figures plot the impacts of AI model deployment on measures of productivity and performance by pre-AI worker tenure, defined as the number of months an agent has been employed when they receive access to the AI model. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour. Panel C plots the resolution rate, and Panel D plots net promoter score, an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects, controls for agent skill at deployment and standard errors are clustered at the agent level.

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Notes: This figure plot the relationship between productivity and job tenure. The red line plots the performance of always-treated agents, those who have access to AI assistance from their first month on the job. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI assistance, and gain access to the AI model during their fifth month on the job. 95% confidence intervals are shown.

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Notes: Panel A plots the distribution of AI adherence, averaged at the agent-month level, weighted by the log of the number of AI recommendations for that agent-month. Panel B shows the impact of AI assistance on resolutions by hour, by agents grouped by their initial adherence, defined as the share of AI recommendations they followed in the first month of treatment.

### Figure 10 (p. 45) — AI Adherence over Time

Notes: This figure plots the share of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

### Figure 11 (p. 46) — Productivity during AI System Outages

Notes: This figure plots event studies of the impact of the roll out of AI-assistance on chat times at the individual chat level. Panel A restricts to post-treatment chats that do not occur during any period where there is a system outage. Panel B restricts to post-treatment chats that only occur during a large system outage. Standard errors are clustered at the agent level.

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Notes: This figure plots event studies for the impact of AI system rollout of chat duration. All post-adoption data is restricted to periods in which there is a major outage. Panel A restricts to only chats generated by ever-treated agents who with high initial AI adherence (top tercile) while Panel B restricts to agents with low initial adherence (bottom tercile). Agents who are never treated are excluded from this analysis.

### Figure 13 (p. 48) — Within Agent Textual Analysis

Notes: Panel A plots the average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment. To avoid comparing conversations to themselves, we exclude calculating the similarity in the month prior to deployment. Panel B plots the average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus, controlling for year-month and agent tenure. The first bar represents the average pre-post text difference for agents in the highest quintile of pre-AI skill, as measured by a weighted index of their chats per hour, resolution rate, and customer satisfaction score. The low-skill bar represents the same type of pre-post text difference among the lowest skill quintile. Agent skill, or relative productivity, is defined at the time of treatment.

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Notes: This figure plots the average text similarity between the top and bottom quintile of agents. The blue line plots the similarity for never treated or pre-treatment agents, the red line plots the similarity for agents with access to the AI model. For agents in the treatment group, we define agent skill prior to AI model deployment. Our analysis includes controls for agent tenure.

### Figure 15 (p. 50) — Conversation Sentiment

Notes: Each panel of this figure plots the impact of AI model deployment on conversational sentiment. Panel A shows average customer sentiments. Panel B shows average agent sentiments. Panel C plots the event study of AI model deployment on customer sentiment and Panel D plots the corresponding estimate for agent sentiment. Sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an English language transformer model. All data come from the firm’s internal software systems.

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Notes: This figure reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance. Standard errors are clustered at the agent level.

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Notes: This figure presents the results of the impact of AI model deployment on workers’ likelihood of attrition. Panel A graphs the effects of AI assistance on attrition by agent tenure at AI model deployment. Panel B plots the same impact by agent skill index at AI model deployment. All specifications include chat year and month fixed effects, as well as agent location, company and agent tenure. All robust standard errors are clustered at the agent level. All data come from the firm’s internal software systems.

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Notes: This figure shows a sample technical documentation suggestions made the by AI. Our data firm has an extensive set of documentation for their technical support agents, known as the knowledge base, which is like an internal company Wikipedia for product and process information. The AI will attempt to surface the most helpful technical documentation page when triggered to do so during a customer interaction. These links are only visible to the agent and agents must review to see if the resource is helpful. Workers can choose to read the suggested technical documentation or ignore the recommendation.

### Figure A.2 (p. 59) — Deployment Timeline

Notes: This figure shows the share of agents deployed onto the AI system over the study period. Agents are deployed onto the AI system after a training session. The firm ran a small randomized control trial in August and September of 2020. All data are from the firm’s internal software systems.

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Notes: This table presents the effect of AI model deployment on our main productivity outcome, resolutions per hour, using a variety of robust dynamic difference-in-differences estimators introduced in Borusyak et al. (2022), Callaway and Sant’Anna (2021), de Chaisemartin and D’Haultfœuille (2020) and Sun and Abraham (2021) and a standard two-way fixed effects regression model. All regressions include agent level, chat-year fixed effects and controls for agent tenure. Standard errors are clustered at the agent level. Because of the number of post-treatment periods and high turnover of agents in our sample, we can only estimate five months of preperiod using Borusyak et al. (2022) and de Chaisemartin and D’Haultfœuille (2020).

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Notes: These figures plot the experience curves of three groups of agents over their tenure, the x-axis, against five measures of productivity and performance. The red lines plot the performance of always-treated agents, those who are start work in their first month with the AI and always have access to the AI suggestions. The blue line plots agents who are never treated. The green line plots agents who spend their first four months of work without the AI model, and gain access to the AI during their fifth month on the job. All panels include 95% confidence intervals.

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Notes: These figures plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share of AI recommendations followed in the first month of treatment. Panel A plots the average handle time or the average duration of each technical support chat. Panel B graphs chats per hour, or the number of chats an agent can handle per hour (including working on multiple chats simultaneously). Panel C plots the resolution rate, the share of chats successfully resolved, and Panel D plots NPS, or net promoter score, is an average of surveyed customer satisfaction. All specifications include agent and chat year-month, location, and company fixed effects and controls for agent tenure. All data come from the firm’s internal software systems.

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Notes: This figure plots the residualized percentage of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model, after controlling for agent level fixed effects. In Panel A, we divide agents into terciles based on their adherence to AI suggestions in the first month. In Panel B, we divide agents into groups based on their tenure at the firm at the time of AI model deployment. In Panel C, we divide workers into terciles of pre-deployment productivity as defined by our skill index. All data come from the firm’s internal software systems.

### Figure A.7 (p. 64) — Sample AI Outage

Notes: This figure plots the share of post-treatment chats with no AI suggestions during a period of a documented software outage.

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Notes: Each panel of this figure plots the impact of AI model deployment on the mean sentiment per conversation. Sentiment refers to the emotion or attitude expressed in the text of the customer chat and ranges from -1 to 1 where -1 indicates very negative sentiment and 1 indicates very positive sentiment. Panel A plots the effects of AI model deployment on customer sentiment by agent tenure when AI deployed and Panel B plots the impacts by agent ex-ante productivity. All data come from the firm’s internal software systems. Average sentiment is measured using SiEBERT, a fine-tuned checkpoint of a RoBERTA, an english language transformer model.

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Notes: Panels A and B show the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure. All robust standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — 14% productivity increase.
- p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Sample size of agents.
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Overall productivity increase.
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for lower-skilled workers.
- p. 4 ✓ “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” — Tenure equivalence with AI access.
- p. 6 ✓ “Peng et al. (2023b) recruit software engineers for a specific coding task (writing an HTTP server in JavaScript) and show that those given access to GitHub Copilot complete this task twice as quickly.” — Effect size from an external study.
- p. 6 ✓ “OECD (2023) reports that when surveyed firms are asked directly, 57% of employers in finance and 63% in manufacturing reported that AI positively impacted productivity and 80% of surveyed workers who work with AI report higher job performance.” — Statistics on external AI adoption.
- p. 7 ✓ “The GPT-3 model included 175 billion parameters, was trained on 300 billion tokens, and generated approximately $5 million dollars in computing costs alone; the GPT-4 model, meanwhile, is estimated to include 1.8 trillion parameters, trained on 13 trillion tokens, at a rumored computing-only cost of $ 65 million (Li,2020; Brown et al., 2020; Patel and Wong,2023)” — GPT parameter and cost statistics.
- p. 10 ✓ “instance, of the businesses that report using AI, 22% use AI in their customer service centers (Chui et al., 2021” — AI adoption statistic in customer service.
- p. 10 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Baseline industry turnover details.
- p. 10 ✓ “To address these workforce challenges, the average supervisor spends at least 20 hours per week coaching agents with lower performance (Berg et al.,2018).” — Average supervisor coaching time.
- p. 11 ✓ “Support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Baseline average handle time.
- p. 13 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Pilot duration and sample size.
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total sample size.
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Treated sample size.
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Location breakdown of agents.
- p. 14 ✓ “Panel A of Figure 2 and Table1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Summary statistics for resolutions per hour.
- p. 14 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Baseline RPH differences.
- p. 14 ✓ “pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents” — Average handle time summary statistics.
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Main effect of AI on RPH.
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Controlled effect on RPH.
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Effect on average handle time.
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Effect on chats per hour.
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in CPH.
- p. 16 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Effect on chat resolution rates.
- p. 17 ✓ “This effect is economically modest, given a high baseline resolution rate of 82%; we interpret this as evidence that improvements in chat handling do not come at the expense of problem solving on average.” — Baseline resolution rate context.
- p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Effect on customer satisfaction score.
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity impact for low-skill workers.
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity impact for low-tenure workers.
- p. 19 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Starting baseline RPH.
- p. 19 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Untreated workers' experience curve.
- p. 19 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Treated workers' experience curve.
- p. 19 ✓ “Across many of the outcomes in Figure8, agents with two months of tenure and access to AI assistance perform as well as or better than agents with more than six months of tenure who do not have access.” — Tenure equivalence comparing treated and untreated agents.
- p. 19 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average AI adherence rate.
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — AI adherence rate statistics.
- p. 20 ✓ “In fact, the share of recommendations followed is similar to the share of other publicly reported numbers for generative AI tools; a study of GitHub Copilot reports that individual developers use 27% to 46% of code recommendations (Zhao,2023).” — External developer adherence rate statistics.
- p. 20 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains by adherence quintile.
- p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Adherence rate of initially compliant agents.
- p. 21 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Adherence increase over time for initially non-compliant agents.
- p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial adherence rates by worker tenure.
- p. 22 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Base rate of chats with no AI recommendations.
- p. 22 ✓ “On the morning of September 10th, however, we see a notable spike in the number of chats without recommendations, increasing to almost 100%.” — AI outage incident details.
- p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Effect of AI on individual chat duration.
- p. 23 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Estimated chat duration decline during outages.
- p. 24 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of 0.68 in our model.” — Example of cosine similarity score.
- p. 24 ✓ “That is, conversations 12 to 5 weeks before deployment are quite similar to conversations 4 to 1 week before, but conversations 0 to 12 weeks after are all less similar.” — Timeframe details for textual similarity comparisons.
- p. 25 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Baseline customer sentiment mean.
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Baseline agent sentiment mean.
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Impact of AI on customer sentiment.
- p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Impact of AI on agent sentiment.
- p. 25 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low- productivity workers is 0.55 among workers who do not have access to AI assistance.” — Textual similarity between workers without AI.
- p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high- skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Change in textual similarity across workers.
- p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Decline in escalation requests.
- p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Decline in new worker attrition.

## c. The estimates mapped to the estimands

### E1 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T2_c1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Location and year-by-month FE |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences |  | 0.0542 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats” |
| est_E1_T2_c2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Agent and year-by-month FE |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences |  | 0.052 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” |  |
| est_E1_T2_c3 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Agent, year-by-month FE, agent tenure |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences |  | 0.0498 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats” |
| est_E1_T2_c4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Location and year-by-month FE, logged outcome |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” |  |
| est_E1_T2_c5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Agent and year-by-month FE, logged outcome |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” |  |
| est_E1_T2_c6 | supporting | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Agent, year-by-month FE, agent tenure, logged outcome |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location level | p. 54 ✓ “\| Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138*** \|” | p. 16 ✓ “the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| est_E1_A1_twfe | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent level | p. 65 ✓ “\| TWFE-OLS \| 0.137 \| 0.014 \| 0.108 \| 0.165 \|” |  |
| est_E1_A1_bjs | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess estimator |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent level | p. 65 ✓ “\| Borusyak-Jaravel-Spiess \| 0.257 \| 0.028 \| 0.203 \| 0.311 \|” |  |
| est_E1_A1_cs | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna estimator |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent level | p. 65 ✓ “\| Callaway-Sant’Anna \| 0.239 \| 0.025 \| 0.189 \| 0.289 \|” |  |
| est_E1_A1_dcd | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D’Haultfoeuille estimator |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent level | p. 65 ✓ “\| DeChaisemartin-D’Haultfoeuille \| 0.116 \| 0.021 \| 0.075 \| 0.156 \|” |  |
| est_E1_A1_sa | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham estimator |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent level | p. 65 ✓ “\| Sun-Abraham \| 0.237 \| 0.037 \| 0.165 \| 0.308 \|” |  |
| est_E1_T1 | robustness | Table 1, col Never Treated / Treated, Post, row Resolutions Per Hour | Raw per-arm means | 3523 | 1.7 |  | 1636 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\| Resolutions Per Hour \| 2.1 \| 1.7 \| 2 \| 2.5 \|” |  |

*Why est_E1_T2_c3 is the main estimate:* Authors' preferred specification for the level outcome, heavily cited in the text.

### E2 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T3_c1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean” |
| est_E2_T3_c5 | supporting | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure, logged outcome |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” |  |
| est_E2_T1 | robustness | Table 1, col Never Treated / Treated, Post, row Average Handle Time (Min) | Raw per-arm means | 3523 | 43 |  | 1636 | 35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\| Average Handle Time (Min) \| 41 \| 43 \| 43 \| 35 \|” |  |

*Why est_E2_T3_c1 is the main estimate:* Preferred specification, quoted in the main text.

### E3 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T3_c2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats per hour | 0.0363 |  |  | *** |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| est_E3_T3_c6 | supporting | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure, logged outcome |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” |  |

*Why est_E3_T3_c2 is the main estimate:* Preferred specification, quoted in the main text.

### E4 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T3_c3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | * |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” | p. 16 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| est_E4_T3_c7 | supporting | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure, logged outcome |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” |  |
| est_E4_T1 | robustness | Table 1, col Never Treated / Treated, Post, row Resolution Rate | Raw per-arm means | 3523 | 0.78 |  | 1636 | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\| Resolution Rate \| .82 \| .78 \| .82 \| .84 \|” |  |

*Why est_E4_T3_c3 is the main estimate:* Preferred specification, quoted in the main text.

### E5 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T3_c4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | score | 0.66 |  |  |  |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” | p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| est_E5_T3_c8 | supporting | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure, logged outcome |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location level | p. 55 ✓ “\| Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406 \|” |  |
| est_E5_T1 | robustness | Table 1, col Never Treated / Treated, Post, row Customer Satisfaction (NPS) | Raw per-arm means | 3523 | 78 |  | 1636 | 80 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\| Customer Satisfaction (NPS) \| 79 \| 78 \| 80 \| 80 \|” |  |

*Why est_E5_T3_c4 is the main estimate:* Preferred specification, quoted in the main text.

### E6 — In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_T4_c1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | sentiment score | 0.0133 |  |  | *** |  | agent location level | p. 56 ✓ “\| Post AI X Ever Treated \| 0.177*** \| 0.0198*** \|” | p. 25 ✓ “access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points” |

*Why est_E6_T4_c1 is the main estimate:* Only estimate of this outcome in main tables.

### E7 — In Customer Support Chats, Post-AI versus Never Treated on Agent Sentiment, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_T4_c2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Agent, year-month FE, location and agent tenure |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | sentiment score | 0.00315 |  |  | *** |  | agent location level | p. 56 ✓ “\| Post AI X Ever Treated \| 0.177*** \| 0.0198*** \|” | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points” |

*Why est_E7_T4_c2 is the main estimate:* Only estimate of this outcome in main tables.

### E8 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E9 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E10 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E11 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E12 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E13 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Agent Skill at AI Deployment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_text | main | text | Lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why est_E13_text is the main estimate:* Reported in text as main heterogeneity result

### E14 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Agent Tenure at AI Deployment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_text | main | text | Less than 1 month of tenure |  |  |  |  |  |  |  | .38 | 0.38 | difference_in_differences | log points |  |  |  |  |  |  | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why est_E14_text is the main estimate:* Reported in text as main heterogeneity result

### E15 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Agent Skill at AI Deployment.

*No estimate mapped.*

### E16 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Agent Skill at AI Deployment.

*No estimate mapped.*

### E17 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Agent Skill at AI Deployment.

*No estimate mapped.*

### E18 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Agent Skill at AI Deployment.

*No estimate mapped.*

### E19 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E20 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E21 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E22 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E23 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Deployment Cohort, at Agent Tenure, Months (0 to 10).

*No estimate mapped.*

### E24 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Deployment Cohort, at Agent Tenure, Months (0 to 10).

*No estimate mapped.*

### E25 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Deployment Cohort, at Agent Tenure, Months (0 to 10).

*No estimate mapped.*

### E26 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Deployment Cohort, at Agent Tenure, Months (0 to 10).

*No estimate mapped.*

### E27 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Deployment Cohort, at Agent Tenure, Months (0 to 10).

*No estimate mapped.*

### E28 — In Customer Support Chats, Post-AI versus Never Treated on Resolutions Per Hour, for Initial Adherence at AI Deployment (%).

*No estimate mapped.*

### E29 — In Customer Support Chats, Post-AI versus Never Treated on Average Handle Time, for Initial Adherence at AI Deployment (%).

*No estimate mapped.*

### E30 — In Customer Support Chats, Post-AI versus Never Treated on Chats Per Hour, for Initial Adherence at AI Deployment (%).

*No estimate mapped.*

### E31 — In Customer Support Chats, Post-AI versus Never Treated on Resolution Rate, for Initial Adherence at AI Deployment (%).

*No estimate mapped.*

### E32 — In Customer Support Chats, Post-AI versus Never Treated on Customer Satisfaction (NPS), for Initial Adherence at AI Deployment (%).

*No estimate mapped.*

### E33 — In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Initial Adherence terciles, at Months Since AI Deployment (0 to 5).

*No estimate mapped.*

### E34 — In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Tenure at AI Model Deployment, at Months Since AI Deployment (0 to 5).

*No estimate mapped.*

### E35 — In Customer Support Chats, Post-AI versus Never Treated on AI Adherence, for Skill at AI Model Deployment, at Months Since AI Deployment (0 to 5).

*No estimate mapped.*

### E36 — In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Non-outage periods, at Weeks to/from AI Deployment (-20 to 20).

*No estimate mapped.*

### E37 — In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Outage periods, at Weeks to/from AI Deployment (-20 to 20).

*No estimate mapped.*

### E38 — In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for High Initial Adherence, at Weeks to/from AI Deployment (-30 to 20).

*No estimate mapped.*

### E39 — In Customer Support Chats, Post-AI versus Never Treated on Call Duration, for Low Initial Adherence, at Weeks to/from AI Deployment (-30 to 20).

*No estimate mapped.*

### E40 — In Customer Support Chats, Post-AI versus Pre-AI on Within-Person Textual Similarity, for Full sample, at Event Time (Weeks -10 to 10).

*No estimate mapped.*

### E41 — In Customer Support Chats, Post-AI versus Pre-AI on Within-Person Textual Similarity, for High Skill vs Low Skill.

*No estimate mapped.*

### E42 — In Customer Support Chats, Post-AI versus Never Treated on Across-Person Textual Similarity, for Top vs bottom skill quintile, at Calendar time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_text | main | text | Across-Person Textual Similarity |  | 0.55 |  |  | 0.61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small” |  |

*Why est_E42_text is the main estimate:* Reported in text as descriptive similarity change

### E43 — In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E44 — In Customer Support Chats, Post-AI versus Never Treated on Agent Sentiment, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E45 — In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E46 — In Customer Support Chats, Post-AI versus Never Treated on Customer Sentiment, for Agent Skill at AI Deployment.

*No estimate mapped.*

### E47 — In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Full sample, at Months to/from AI Deployment (-10 to 5).

*No estimate mapped.*

### E48 — In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Agent Skill at AI Deployment.

*No estimate mapped.*

### E49 — In Customer Support Chats, Post-AI versus Never Treated on Requests for Manager Assistance, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E50 — In Customer Support Chats, Post-AI versus Never Treated on Worker Attrition, for Agent Tenure at AI Deployment.

*No estimate mapped.*

### E51 — In Customer Support Chats, Post-AI versus Never Treated on Worker Attrition, for Agent Skill at AI Deployment.

*No estimate mapped.*

### Estimands without a number

- E8: Event study figures have no numbers printed
- E9: Event study figures have no numbers printed
- E10: Event study figures have no numbers printed
- E11: Event study figures have no numbers printed
- E12: Event study figures have no numbers printed
- E15: Heterogeneity figures have no numbers printed
- E16: Heterogeneity figures have no numbers printed
- E17: Heterogeneity figures have no numbers printed
- E18: Heterogeneity figures have no numbers printed
- E19: Heterogeneity figures have no numbers printed
- E20: Heterogeneity figures have no numbers printed
- E21: Heterogeneity figures have no numbers printed
- E22: Heterogeneity figures have no numbers printed
- E23: Experience curve figures have no numbers printed
- E24: Experience curve figures have no numbers printed
- E25: Experience curve figures have no numbers printed
- E26: Experience curve figures have no numbers printed
- E27: Experience curve figures have no numbers printed
- E28: Adherence heterogeneity figures have no numbers printed
- E29: Adherence heterogeneity figures have no numbers printed
- E30: Adherence heterogeneity figures have no numbers printed
- E31: Adherence heterogeneity figures have no numbers printed
- E32: Adherence heterogeneity figures have no numbers printed
- E33: Adherence over time figures have no numbers printed
- E34: Adherence over time figures have no numbers printed
- E35: Adherence over time figures have no numbers printed
- E36: Outage event studies have no numbers printed
- E37: Outage event studies have no numbers printed
- E38: Outage event studies have no numbers printed
- E39: Outage event studies have no numbers printed
- E40: Text similarity figures have no numbers printed
- E41: Text similarity figures have no numbers printed
- E43: Sentiment event studies and heterogeneity figures have no numbers printed
- E44: Sentiment event studies and heterogeneity figures have no numbers printed
- E45: Sentiment event studies and heterogeneity figures have no numbers printed
- E46: Sentiment event studies and heterogeneity figures have no numbers printed
- E47: Escalation event study and heterogeneity figures have no numbers printed
- E48: Escalation event study and heterogeneity figures have no numbers printed
- E49: Escalation event study and heterogeneity figures have no numbers printed
- E50: Attrition heterogeneity figures have no numbers printed
- E51: Attrition heterogeneity figures have no numbers printed

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Row Average Chats per Month: Difference in Average Chats per Month between arms
- Table 1, Row St. Average Handle Time (Min): Difference in Standard Deviation of Average Handle Time between arms

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 51 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality", "entry_level"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper leverages a staggered rollout of the AI tool across agents by the firm." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer Support Chats" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Agents answer live chats from small business owners attempting to resolve technical issues related to business process software." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Never Treated" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 53 ✓) |
| sample_population | "agents who are never given access to the AI tool during our sample period (“never treated”)" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "Standard chat support without the AI assistant" (p. 53 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 53 ✓) |
| sample_population | "pre-AI observations for those who are eventually given access (“treated, pre”)" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1341 (p. 53 ✓) |
| arm_description | "Standard chat support before AI deployment" (p. 53 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-AI" |
| is_baseline | false |
| control_type | null (p. 53 ✓) |
| sample_population | "post-AI observations (“treated, post”)." (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Access to a Generative AI conversational assistant providing real-time suggestions and technical documentation links" (p. 53 ✓) |
| arm_notes | null |
| ai_model | "recent version of the Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 4 ✓) |
| ai_role | "other" [proposed: real-time suggestions] (p. 10 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 38 result row(s) (10 reference-arm rows, 19 marked main). Quotes found: 115/115.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions Per Hour | Full sample |  | reference |  |  | 2.121 |  |  |  |  | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  | 1636 | 2.5 |  |  |  |  | Table 1, col Never Treated / Treated, Post, row Resolutions Per Hour |
| T1 | C |  | Average Handle Time | Full sample |  | reference | ✓ |  | 40.65 |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | Full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | Full sample |  | supporting |  |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | Full sample |  | robustness |  | 1636 | 35 |  |  |  |  | Table 1, col Never Treated / Treated, Post, row Average Handle Time (Min) |
| T1 | C |  | Chats Per Hour | Full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | supporting |  |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution Rate | Full sample |  | reference | ✓ |  | 0.821 |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | Full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | Full sample |  | supporting |  |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | Full sample |  | robustness |  | 1636 | 0.84 |  |  |  |  | Table 1, col Never Treated / Treated, Post, row Resolution Rate |
| T1 | C |  | Customer Satisfaction (NPS) | Full sample |  | reference | ✓ |  | 79.58 |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | supporting |  |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | robustness |  | 1636 | 80 |  |  |  |  | Table 1, col Never Treated / Treated, Post, row Customer Satisfaction (NPS) |
| T1 | C |  | Customer Sentiment | Full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Customer Sentiment | Full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Agent Sentiment | Full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Agent Sentiment | Full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Resolutions Per Hour | Agent Skill at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Agent Skill at AI Deployment |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Resolutions Per Hour | Agent Tenure at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Agent Tenure at AI Deployment |  | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | C |  | Across-Person Textual Similarity | Top vs bottom skill quintile | Calendar time | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Across-Person Textual Similarity | Top vs bottom skill quintile | Calendar time | main | ✓ |  | 0.61 |  |  |  |  | text |

### Checks: 8 failing, 68 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.121 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 40.65 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.821 does not appear in its quote
- **fail** `tasks[0].results[25].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.476 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.00717 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[est_E1_T2_c1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_T2_c2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_T2_c3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E2_T3_c1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E3_T3_c2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E4_T3_c3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E5_T3_c4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E6_T4_c1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E7_T4_c2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **info** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Share US Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct Locations” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Average Chats per Month” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “St. Average Handle Time (Min)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, Pre” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Treated, Post” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_TEXT_SIM_WITHIN
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ESCALATION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_RR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_RPH
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_AHT
- …
