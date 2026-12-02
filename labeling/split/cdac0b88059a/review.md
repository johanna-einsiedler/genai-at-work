# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 130,312 input and 69,914 output tokens, about $1.10. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Technical Support Chat | Agents provide chat-based technical support to small business owners. Note: Performance during AI system outages (unaided work) is tracked but not listed as a contrast outcome here. | 5,179 customer support agents | p. 9 ✓ “answering technical support questions from US-based small business owners.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI Access | No access to the AI tool | never-treated agents and pre-treatment observations | 3523 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 11 ✓ “agents who are never given access to the AI tool during our sample period” |
| T1 | T1 |  |  | AI Access | Access to the generative AI conversational assistant | treated agents post-deployment | 1636 | p. 53 ✓ “Agents \| 5,179 \| 3,523 \| 1,341 \| 1,636” | p. 2 ✓ “The tool we study is built on a recent version of the Generative Pre-trained Transformer” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Resolutions Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | number of customer issues successfully resolved per hour | p. 12 ✓ “Our primary measure of productivity is resolutions per hour (RPH)” |
| o2 | Log(Resolutions Per Hour) | log chats per hour | up | performance | throughput | productivity_time | worker | log of number of customer issues successfully resolved per hour | p. 14 ✓ “produce these same patterns and magnitudes for the log of RPH.” |
| o3 | Average Handle Time | minutes | down | performance | duration | productivity_time | worker | average time to finish a chat | p. 12 ✓ “average handle time (AHT), the average time an agent takes” |
| o4 | Log(Average Handle Time) | log minutes | down | performance | duration | productivity_time | worker | log of average time to finish a chat | p. 15 ✓ “report these results for logged outcomes.” |
| o5 | Chats Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | number of chats handled per hour | p. 12 ✓ “chats per hour (CPH), the number of chats that an agent handles” |
| o6 | Log(Chats Per Hour) | log chats per hour | up | performance | throughput | productivity_time | worker | log of number of chats handled per hour | p. 15 ✓ “report these results for logged outcomes.” |
| o7 | Resolution Rate | share | up | performance | pass_rate | productivity_quality | output | share of conversations successfully resolved | p. 12 ✓ “resolution rate (RR), the share of conversations that are successfully” |
| o8 | Log(Resolution Rate) | log share | up | performance | pass_rate | productivity_quality | output | log of share of conversations successfully resolved | p. 15 ✓ “report these results for logged outcomes.” |
| o9 | Customer Satisfaction (NPS) | score | up | subjective |  | secondary_outcome | recipient | post-call customer surveys | p. 12 ✓ “net promoter score (NPS), which is collected by the firm” |
| o10 | Log(Customer Satisfaction (NPS)) | log score | up | subjective |  | secondary_outcome | recipient | log of post-call customer surveys | p. 15 ✓ “report these results for logged outcomes.” |
| o11 | Mean(Customer Sentiment) | score | up | behaviour |  | secondary_outcome | recipient | sentiment analysis of customer text | p. 24 ✓ “aggregate these chat-level variables into a measure of average agent sentiment” |
| o12 | Mean(Agent Sentiment) | score | up | behaviour |  | secondary_outcome | worker | sentiment analysis of agent text | p. 24 ✓ “aggregate these chat-level variables into a measure of average agent sentiment” |
| o13 | Share Requests Manager | share | down | performance | error_count | productivity_quality | recipient | share of chats escalated to manager | p. 25 ✓ “share of an agent’s chats in which a customer requests” |
| o14 | Attrition Likelihood | probability | down | labour_market |  | employment_hiring | worker | likelihood of worker attrition | p. 26 ✓ “compare attrition rates among treated agents to those of untreated” |
| o15 | AI Percent Adherence | share | neutral | behaviour |  | adoption_usage | worker | share of recommendations followed | p. 18 ✓ “using the share of AI recommendations that each agent follows.” |
| o16 | Text Similarity Between High and Low Skill | cosine similarity | neutral | performance | dispersion | performance_dispersion | output | cosine similarity of textual embeddings | p. 23 ✓ “plot the cosine similarity between high- and low-skill agents at specific” |
| o17 | Within-Person Textual Similarity to Pre AI Window | cosine similarity | neutral | behaviour |  | other | worker | cosine similarity to own prior chats | p. 22 ✓ “comparing the similarity of their chats in each given event-time week” |
| o18 | Text Difference Within Worker Pre vs Post AI | difference in cosine similarity | neutral | behaviour |  | other | worker | difference in similarity pre vs post | p. 23 ✓ “compares the magnitude of this pre- versus post-deployment change in textual” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | Table 2 | In t1, T vs C on o1 | p. 52 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e2 | T1 | T1 vs C | o2 | full sample |  | ai_vs_no_ai |  | Table 2, Table A.1 | In t1, T vs C on o2 | p. 52 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e3 | T1 | T1 vs C | o3 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o3 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e4 | T1 | T1 vs C | o4 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o4 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e5 | T1 | T1 vs C | o5 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o5 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e6 | T1 | T1 vs C | o6 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o6 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e7 | T1 | T1 vs C | o7 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o7 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e8 | T1 | T1 vs C | o8 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o8 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e9 | T1 | T1 vs C | o9 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o9 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e10 | T1 | T1 vs C | o10 | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, T vs C on o10 | p. 53 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e11 | T1 | T1 vs C | o11 | full sample |  | ai_vs_no_ai |  | Table 4 | In t1, T vs C on o11 | p. 54 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e12 | T1 | T1 vs C | o12 | full sample |  | ai_vs_no_ai |  | Table 4 | In t1, T vs C on o12 | p. 54 ✓ “presents the results of difference-in-difference regressions estimating the impact” |
| e13 | T1 | T1 vs C | o13 | full sample |  | ai_vs_no_ai |  |  | In t1, T vs C on o13 | p. 49 ✓ “reports the coefficients and 95% confidence intervals for the event study” |
| e14 | T1 | T1 vs C | o14 | full sample |  | ai_vs_no_ai |  |  | In t1, T vs C on o14 | p. 50 ✓ “presents the results of the impact of AI model deployment” |
| e15 | T1 | T1 vs C | o15 | full sample |  | ai_vs_no_ai |  | Figure 9, Figure 10 | In t1, T vs C on o15 | p. 42 ✓ “plots the distribution of AI adherence, averaged at the agent-month” |
| e16 | T1 | T1 vs C | o16 | full sample |  | ai_vs_no_ai |  | Figure 14 | In t1, T vs C on o16 | p. 47 ✓ “plots the average text similarity between the top and bottom” |
| e17 | T1 | T1 vs C | o17 | full sample |  | ai_vs_no_ai |  | Figure 13 | In t1, T vs C on o17 | p. 46 ✓ “plots the average similarity between an agent’s chats each week” |
| e18 | T1 | T1 vs C | o18 | High Skill |  | ai_vs_no_ai |  | Figure 13 | In t1, T vs C on o18 for SG25 | p. 46 ✓ “plots the average difference between an agent’s pre-AI corpus of” |
| e19 | T1 | T1 vs C | o18 | Low Skill |  | ai_vs_no_ai |  | Figure 13 | In t1, T vs C on o18 for SG26 | p. 46 ✓ “plots the average difference between an agent’s pre-AI corpus of” |
| e20 | T1 | T1 vs C | o2 | Skill Quintile 1 (Lowest) |  | ai_vs_no_ai |  | Figure 5 | In t1, T vs C on o2 for SG1 | p. 38 ✓ “plot the impacts of AI model deployment on log(resolutions per” |
| e21 | T1 | T1 vs C | o2 | Skill Quintile 5 (Highest) |  | ai_vs_no_ai |  | Figure 5 | In t1, T vs C on o2 for SG5 | p. 38 ✓ “plot the impacts of AI model deployment on log(resolutions per” |
| e22 | T1 | T1 vs C | o4 | 0 Mos. Tenure |  | ai_vs_no_ai |  | Figure 7 | In t1, T vs C on o4 for SG6 | p. 40 ✓ “plot the impacts of AI model deployment on measures of” |
| e23 | T1 | T1 vs C | o4 | Initial Adherence Q1 (Low) |  | ai_vs_no_ai |  | Figure A.5 | In t1, T vs C on o4 for SG11 | p. 60 ✓ “plot the impact of AI model deployment on additional measures” |
| e24 | T1 | T1 vs C | o2 | full sample | month 0 post-deployment | ai_vs_no_ai |  | Figure 3, Figure A.3 | In t1, T vs C on o2 at H0 | p. 36 ✓ “plot the coefficients and 95% confidence intervals from event study” |
| e25 | T1 | T1 vs C | o2 | full sample | month 1 post-deployment | ai_vs_no_ai |  | Figure 3, Figure A.3 | In t1, T vs C on o2 at H1 | p. 36 ✓ “plot the coefficients and 95% confidence intervals from event study” |
| e26 | T1 | T1 vs C | o2 | full sample | month 5 post-deployment | ai_vs_no_ai |  | Figure 3, Figure A.3 | In t1, T vs C on o2 at H5 | p. 36 ✓ “plot the coefficients and 95% confidence intervals from event study” |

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
| Agent FE | _ | YES | YES | _ | YES | YES |
| Agent Tenure FE | _ | _ | YES | _ | _ | YES |
| DV Mean | 2.121 | 2.174 | 2.174 |  |  |  |

*Notes:* Robust standard errors in parentheses *** p<0.01, ** p<0.05, * p<0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table 3 (p. 55) — Main Effects: Additional Outcomes

Cells found on the page: 36/36 (table_cells).

| VARIABLES | (1) AHT | (2) Calls/Hr | (3) Res. Rate | (4) NPS | (5) Log(AHT) | (6) Log(Calls/Hr) | (7) Log(Res. Rate) | (8) Log(NPS) |
|---|---|---|---|---|---|---|---|---|
| Post AI X Ever Treated | _3.750*** | 0.366*** | 0.0128* | _0.128 | _0.0851*** | 0.149*** | 0.00973* | _0.000406 |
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

### Table A.1 (p. 67) — Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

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

Shows sample AI suggestions for customer issues.

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Shows distribution of outcome measures like resolutions per hour.

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Plots event study coefficients for the impact on resolutions per hour.

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Plots event study coefficients for handle time, chats per hour, resolution rate, and satisfaction.

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Plots AI impact on resolutions per hour by agent skill quintile and tenure.

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Plots AI impact on additional outcomes by pre-deployment worker skill.

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Plots AI impact on additional outcomes by pre-AI worker tenure.

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Plots the relationship between productivity and job tenure for different cohorts.

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Shows distribution of AI adherence and its impact on resolutions per hour.

### Figure 10 (p. 45) — AI Adherence over Time

Plots the share of AI suggestions followed by agents over time.

### Figure 11 (p. 46) — Productivity during AI System Outages

Plots event studies of AI rollout impact on chat times during normal and outage periods.

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Plots event studies for AI impact on chat duration during outages, split by initial adherence.

### Figure 13 (p. 48) — Within Agent Textual Analysis

Plots average text similarity within agents before and after AI deployment.

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Plots average text similarity between top and bottom quintile agents.

### Figure 15 (p. 50) — Conversation Sentiment

Plots the impact of AI model deployment on conversational sentiment.

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Reports event study of AI deployment on requests for manager assistance.

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Plots the impact of AI access on worker attrition by tenure and skill.

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Shows a sample technical documentation suggestion made by the AI.

### Figure A.2 (p. 59) — Deployment Timeline

Shows the share of agents deployed onto the AI system over the study period.

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Presents effect of AI deployment on resolutions per hour using robust estimators.

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Plots experience curves for different cohorts across additional productivity measures.

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Plots impact of AI on performance by quintile of initial adherence.

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Plots the residualized percentage of AI suggestions followed by agents over time.

### Figure A.7 (p. 64) — Sample AI Outage

Plots the share of post-treatment chats with no AI suggestions during a software outage.

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Plots impact of AI on mean sentiment per conversation by agent tenure and skill.

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Shows effects of AI on customer requests for manager assistance by skill and tenure.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity due to AI assistance
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Increase in chats successfully resolved per hour with AI
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for less-skilled and less-experienced workers
- p. 6 ✓ “OECD (2023) reports that when surveyed firms are asked directly, 57% of employers in finance and 63% in manufacturing reported that AI positively impacted productivity and 80% of surveyed workers who work with AI report higher job performance.” — Surveyed firms and workers reporting AI productivity benefits
- p. 7 ✓ “The GPT-3 model included 175 billion parameters, was trained on 300 billion tokens, and generated approximately $5 million dollars in computing costs alone; the GPT-4 model, meanwhile, is estimated to include 1.8 trillion parameters, trained on 13 trillion tokens, at a rumored computing-only cost of $ 65 million (Li,2020; Brown et al., 2020; Patel and Wong,2023)” — Parameters, training tokens, and compute cost for GPT-3 and GPT-4
- p. 8 ✓ “industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Agent turnover rate and associated costs
- p. 8 ✓ “The average supervisor spends at least 20 hours per week coaching agents with lower performance (Berg et al.,2018).” — Time supervisors spend coaching low-performing agents
- p. 9 ✓ “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Average duration of support sessions
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Length and participant size of the initial pilot
- p. 11 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total observed chats and agents in sample
- p. 11 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Chats and agents observed in the post-AI period
- p. 11 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Percentage of agents located outside the US
- p. 12 ✓ “Panel A of Figure 2 and Table1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Resolutions per hour for never-treated vs post-treatment agents
- p. 12 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Pre-deployment resolutions per hour differences
- p. 12 ✓ “When looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents have a lower average handle time of 35 minutes.” — Average handle times across treatment status
- p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Increase in resolutions per hour in column 1 specification
- p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Increase in RPH with agent and tenure fixed effects
- p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average duration of customer chats
- p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in the number of chats handled per hour
- p. 14 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase relative to baseline mean chats per hour
- p. 14 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Increase in chat resolution rates
- p. 17 ✓ “This effect is economically modest, given a high baseline resolution rate of 82%; we interpret this as evidence that improvements in chat handling do not come at the expense of problem solving on average.” — Baseline resolution rate
- p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Impact of AI on customer satisfaction (net promoter score)
- p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity increase for lowest skill quintile workers
- p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Improvement in RPH for agents with less than 1 month tenure
- p. 17 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Starting resolutions per hour for all agents
- p. 17 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity plateau for never treated agents
- p. 17 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity progression for always treated agents
- p. 17 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence rate to AI recommendations
- p. 18 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Average and interquartile range of adherence rate in agent-month level data
- p. 18 ✓ “In fact, the share of recommendations followed is similar to the share of other publicly reported numbers for generative AI tools; a study of GitHub Copilot reports that individual developers use 27% to 46% of code recommendations (Zhao,2023).” — Reported usage rates for GitHub Copilot recommendations
- p. 19 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains by agent adherence quintiles
- p. 19 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Compliance rate of initially most compliant agents over time
- p. 19 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Compliance increase for the initially least compliant agents
- p. 19 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial AI recommendation adherence rates by agent tenure
- p. 20 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Share of chats without AI recommendations during normal operation
- p. 20 ✓ “On the morning of September 10th, however, we see a notable spike in the number of chats without recommendations, increasing to almost 100%.” — Spike in chats without AI recommendations during an outage
- p. 20 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Decline in chat duration post-adoption during non-outage periods
- p. 21 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Estimated declines in chat duration during AI outage periods
- p. 22 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of 0.68 in our model.” — Cosine similarity score for sample sentences
- p. 22 ✓ “That is, conversations 12 to 5 weeks before deployment are quite similar to conversations 4 to 1 week before, but conversations 0 to 12 weeks after are all less similar.” — Similarity of conversations in specified weeks before and after deployment
- p. 23 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access to AI assistance.” — Average textual similarity between high- and low-productivity workers without AI access
- p. 23 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Change in textual similarity between high- and low-productivity workers post-AI
- p. 25 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Mean of customer sentiment scores
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Mean of agent sentiment scores
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Improvement in mean customer sentiment due to AI access
- p. 25 ✓ “Column 2 of Table4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Increase in agent sentiment scores due to AI access
- p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Decline in customer requests to escalate to a manager
- p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Decrease in attrition rate for newer agents

## c. The estimates mapped to the estimands

### e1 — In t1, T vs C on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_t2_1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | agent geographic location and year-by-month fixed effects |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | chats per hour | 0.0542 |  |  | p<0.01 |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0.221” | p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| e1_t2_1_pct | supporting | text | agent geographic location and year-by-month fixed effects |  | 2.12 |  |  |  |  |  | 22.2% | 22.2 | percent_change | percent |  |  |  |  |  |  | p. 14 ✓ “increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |  |
| e1_t2_2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | agent-level fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | chats per hour | 0.052 |  |  | p<0.01 |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0.221” |  |
| e1_t2_3 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | agent and tenure fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | chats per hour | 0.0498 |  |  | p<0.01 |  | agent location | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133” | p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| e1_t2_3_pct | supporting | text | agent and tenure fixed effects |  |  |  |  |  |  |  | 13.8% | 13.8 | percent_change | percent |  |  |  |  |  |  | p. 14 ✓ “increases RPH by 0.30 chats or 13.8%.” |  |
| e1_t1 | robustness | Table 1, col Treated, Post, row Resolutions Per Hour | sample descriptives | 3523 | 1.7 |  | 1636 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolutions Per Hour 2.1 1.7 2 2.5” | p. 12 ✓ “Panel A of Figure 2 and Table1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” |

*Why e1_t2_3 is the main estimate:* The table note identifies columns 3 and 6 as the preferred specification.

### e2 — In t1, T vs C on o2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_t2_4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | agent geographic location and year-by-month fixed effects |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | p<0.01 |  | agent location | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133” |  |
| e2_t2_5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | agent-level fixed effects |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | p<0.01 |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301” |  |
| e2_t2_6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | agent and tenure fixed effects |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | p<0.01 |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301” |  |
| e2_ta1_1 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS estimator |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✓ “TWFE-OLS 0.137 0.014 0.108 0.165” |  |
| e2_ta1_2 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess estimator |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✓ “Borusyak-Jaravel-Spiess 0.257 0.028 0.203 0.311” |  |
| e2_ta1_3 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant'Anna estimator |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✓ “Callaway-Sant’Anna 0.239 0.025 0.189 0.289” |  |
| e2_ta1_4 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D'Haultfoeuille estimator |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille 0.116 0.021 0.075 0.156” |  |
| e2_ta1_5 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham estimator |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✓ “Sun-Abraham 0.237 0.037 0.165 0.308” |  |

*Why e2_t2_6 is the main estimate:* The table note identifies columns 3 and 6 as the preferred specification.

### e3 — In t1, T vs C on o3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_t3_1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | p<0.01 |  | agent location | p. 55 ✓ “Post AI X Ever Treated _3.750*** (0.476)” | p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean” |
| e3_t3_1_pct | supporting | text | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  |  | 9% decline | -9.0 | percent_change | percent |  |  |  |  |  |  | p. 14 ✓ “a 9% decline from the baseline mean” |  |
| e3_t1 | robustness | Table 1, col Treated, Post, row Average Handle Time (Min) | sample descriptives | 3523 | 43.0 |  | 1636 | 35.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Average Handle Time (Min) 41 43 43 35” | p. 14 ✓ “pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents” |

*Why e3_t3_1 is the main estimate:* Text states these columns use the preferred specification.

### e4 — In t1, T vs C on o4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_t3_5 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | p<0.01 |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0.301*** 0” |  |

*Why e4_t3_5 is the main estimate:* Text states these columns use the preferred specification.

### e5 — In t1, T vs C on o5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e5_t3_2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats per hour | 0.0363 |  |  | p<0.01 |  | agent location | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128” | p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| e5_t3_2_pct | supporting | text | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  |  | 14% | 14.0 | percent_change | percent |  |  |  |  |  |  | p. 14 ✓ “represents an increase of roughly 14%.” |  |

*Why e5_t3_2 is the main estimate:* Text states these columns use the preferred specification.

### e6 — In t1, T vs C on o6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e6_t3_6 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | p<0.01 |  | agent location | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128” |  |

*Why e6_t3_6 is the main estimate:* Text states these columns use the preferred specification.

### e7 — In t1, T vs C on o7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_t3_3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | p<0.10 |  | agent location | p. 55 ✓ “P ost AI X Ever Treated -3.750*** 0.366*** 0.0128* -0.128” | p. 14 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| e7_t1 | robustness | Table 1, col Treated, Post, row Resolution Rate | sample descriptives | 3523 | 0.78 |  | 1636 | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolution Rate .82 .78 .82 .84” |  |

*Why e7_t3_3 is the main estimate:* Text states these columns use the preferred specification.

### e8 — In t1, T vs C on o8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_t3_7 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | p<0.10 |  | agent location | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133) (0.00315” |  |

*Why e8_t3_7 is the main estimate:* Text states these columns use the preferred specification.

### e9 — In t1, T vs C on o9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_t3_4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | score | 0.66 |  |  |  |  | agent location | p. 54 ✓ “P ost AI X Ever Treated 0.468*** 0.371*** 0” | p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| e9_t1 | robustness | Table 1, col Treated, Post, row Customer Satisfaction (NPS) | sample descriptives | 3523 | 78.0 |  | 1636 | 80.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Customer Satisfaction (NPS) 79 78 80 80” |  |

*Why e9_t3_4 is the main estimate:* Text states these columns use the preferred specification.

### e10 — In t1, T vs C on o10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_t3_8 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated _0.000406 (0.00915)” |  |

*Why e10_t3_8 is the main estimate:* Text states these columns use the preferred specification.

### e11 — In t1, T vs C on o11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_t4_1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | score | 0.0133 |  |  | p<0.01 |  | agent location | p. 56 ✓ “Post AI X Ever Treated 0.177*** (0.0133)” | p. 25 ✓ “This effect is economically large: according to Column 1 of Table4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why e11_t4_1 is the main estimate:* Only table specification reported for this outcome.

### e12 — In t1, T vs C on o12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_t4_2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | score | 0.00315 |  |  | p<0.01 |  | agent location | p. 56 ✓ “Post AI X Ever Treated 0.177*** 0.0198*** (0.0133) (0” | p. 25 ✓ “Column 2 of Table4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why e12_t4_2 is the main estimate:* Only table specification reported for this outcome.

### e13 — In t1, T vs C on o13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_text_1 | main | text | difference in means based on event study |  | 0.06 |  |  |  |  |  | 25% decline | -25.0 | percent_change | percent |  |  |  |  |  |  | p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |  |

*Why e13_text_1 is the main estimate:* Only estimate of this estimand reported with a number.

### e14 — In t1, T vs C on o14

*No estimate mapped.*

### e15 — In t1, T vs C on o15

*No estimate mapped.*

### e16 — In t1, T vs C on o16

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_text_1 | main | text | Difference in means |  | 0.55 |  |  | 0.61 |  |  |  | 0.06 | mean_difference | cosine similarity |  |  |  |  |  |  | p. 23 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” |  |

*Why e16_text_1 is the main estimate:* Only estimate of this estimand reported with a number.

### e17 — In t1, T vs C on o17

*No estimate mapped.*

### e18 — In t1, T vs C on o18 for SG25

*No estimate mapped.*

### e19 — In t1, T vs C on o18 for SG26

*No estimate mapped.*

### e20 — In t1, T vs C on o2 for SG1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_text_1 | main | text | lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 15 ✓ “who see a .29 log point or 34% increase in resolutions per hour.” |  |
| e20_text_2 | supporting | text | lowest skill quintile |  |  |  |  |  |  |  | 34% | 34.0 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why e20_text_1 is the main estimate:* Only estimate of this estimand.

### e21 — In t1, T vs C on o2 for SG5

*No estimate mapped.*

### e22 — In t1, T vs C on o4 for SG6

*No estimate mapped.*

### e23 — In t1, T vs C on o4 for SG11

*No estimate mapped.*

### e24 — In t1, T vs C on o2 at H0

*No estimate mapped.*

### e25 — In t1, T vs C on o2 at H1

*No estimate mapped.*

### e26 — In t1, T vs C on o2 at H5

*No estimate mapped.*

### Estimands without a number

- e14: Text discusses effect on attrition for newer agents but no number is printed for the full sample.
- e15: AI adherence is only observed for treated agents, so a T vs C contrast is not estimated.
- e17: Figure 13 prints no numbers and text does not state the estimate.
- e18: Figure 13 Panel B prints no numbers.
- e19: Figure 13 Panel B prints no numbers.
- e21: Figure 5 prints no numbers and text does not state the exact estimate for highest skill.
- e22: Figure 7 prints no numbers for Log(AHT) by tenure.
- e23: Figure A.5 prints no numbers.
- e24: Figure 3 and Figure A.3 print no numbers for event studies.
- e25: Figure 3 and Figure A.3 print no numbers for event studies.
- e26: Figure 3 and Figure A.3 print no numbers for event studies.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row Ever Treated, Columns 1 and 2: Baseline difference in productivity (Resolutions per Hour) between ever-treated and never-treated agents
- text, Page 16, Agents with less than 1 month of tenure...: Effect of AI access on log(resolutions per hour) for subgroup 0 Mos. Tenure
- text, Page 19, among agents in the lowest quintile...: Effect of AI access on productivity (resolutions per hour) for subgroups based on AI adherence
- text, Page 26, The magnitude of this coefficient, around 10 percentage points...: Effect of AI access on attrition likelihood for subgroup of newer agents (<6 months tenure)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 11 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 51 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The exact start and end dates of the data period are not stated explicitly, although figures indicate data spanning roughly early 2020 through mid 2021." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Technical Support Chat" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 1 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI Access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "No access to the AI tool" (p. 11 ✓) |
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
| arm_label | "AI Access" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Access to the generative AI conversational assistant" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT)" (p. 2 ✓) |
| ai_role | "human_review" (p. 11 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 48 result row(s) (15 reference-arm rows, 29 marked main). Quotes found: 122/122.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Resolutions Per Hour | full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | p<0.01 | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | C |  | Resolutions Per Hour | full sample |  | reference |  |  | 2.12 |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | supporting |  |  |  |  | 22.2% |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | p<0.01 | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0498 | p<0.01 | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | supporting |  |  |  |  | 13.8% |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | robustness |  | 1636 | 2.5 |  |  |  |  | Table 1, col Treated, Post, row Resolutions Per Hour |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | p<0.01 | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | p<0.01 | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolutions Per Hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | p<0.01 | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Log(Resolutions Per Hour) | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average Handle Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | p<0.01 | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | full sample |  | supporting |  |  |  |  | 9% decline |  |  | text |
| T1 | T1 | C | Average Handle Time | full sample |  | robustness |  | 1636 | 35.0 |  |  |  |  | Table 1, col Treated, Post, row Average Handle Time (Min) |
| T1 | C |  | Log(Average Handle Time) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Average Handle Time) | full sample |  | main | ✓ |  |  |  | -0.0851*** | 0.011 | p<0.01 | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Chats Per Hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | p<0.01 | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | full sample |  | supporting |  |  |  |  | 14% |  |  | text |
| T1 | C |  | Log(Chats Per Hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Chats Per Hour) | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | p<0.01 | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | p<0.10 | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | full sample |  | robustness |  | 1636 | 0.84 |  |  |  |  | Table 1, col Treated, Post, row Resolution Rate |
| T1 | C |  | Log(Resolution Rate) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolution Rate) | full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | p<0.10 | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Customer Satisfaction (NPS) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | full sample |  | robustness |  | 1636 | 80.0 |  |  |  |  | Table 1, col Treated, Post, row Customer Satisfaction (NPS) |
| T1 | C |  | Log(Customer Satisfaction (NPS)) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Customer Satisfaction (NPS)) | full sample |  | main | ✓ |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Mean(Customer Sentiment) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean(Customer Sentiment) | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | p<0.01 | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Mean(Agent Sentiment) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean(Agent Sentiment) | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | p<0.01 | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Share Requests Manager | full sample |  | reference | ✓ |  | 0.06 |  |  |  |  | text |
| T1 | T1 | C | Share Requests Manager | full sample |  | main | ✓ |  |  |  | 25% decline |  |  | text |
| T1 | C |  | Text Similarity Between High and Low Skill | full sample |  | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Text Similarity Between High and Low Skill | full sample |  | main | ✓ |  | 0.61 |  |  |  |  | text |
| T1 | C |  | Log(Resolutions Per Hour) | Skill Quintile 1 (Lowest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions Per Hour) | Skill Quintile 1 (Lowest) |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | T1 | C | Log(Resolutions Per Hour) | Skill Quintile 1 (Lowest) |  | supporting |  |  |  |  | 34% |  |  | text |

### Checks: 12 failing, 60 warnings

- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.301 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.221 does not appear in its quote
- **fail** `tasks[0].results[7].effect:se` number_not_in_quote: se = 0.0211 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.18 does not appear in its quote
- **fail** `tasks[0].results[10].effect:effect_value` number_not_in_quote: effect_value = 0.138 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.0851 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.149 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.00973 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = -0.128 does not appear in its quote
- **fail** `tasks[0].results[33].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[44].effect:effect_value` number_not_in_quote: effect_value = 0.06 does not appear in its quote
- **warn** `tasks[0].results[0].effect:n_obs` number_on_page_not_in_quote: n_obs = 13225 is on the cited page but not in the quote
- **warn** `tasks[0].results[0].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 12776 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.00717 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[e1_t2_1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e1_t2_2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e1_t2_3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e3_t3_1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e5_t3_2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e7_t3_3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e9_t3_4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e11_t4_1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[e12_t4_2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Share US Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct Locations” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Average Chats per Month” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “St. Average Handle Time (Min)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Never Treated” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, Pre” of Table 1 is never cited although the panel is in use
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **info** `estimates[e1_t2_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e1_t2_2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e1_t2_3]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e3_t3_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e5_t3_2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e7_t3_3]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e9_t3_4]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e11_t4_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[e12_t4_2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 18 of 18
- estimands: 26 in both runs, 0 only here, 0 only in r2
- estimates: 33 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 30 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'natural_experiment' by 2 of 3 readings; also observational (1)
- `study.period_start_year`: None by 2 of 3 readings; also 2020 (1)
- `study.period_end_year`: None by 2 of 3 readings; also 2021 (1)
