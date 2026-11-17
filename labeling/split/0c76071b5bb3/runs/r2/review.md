# Split extraction, a trial — Generative AI at Work (0c76071b5bb3)

Four passes run 2026-11-17 04:51 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 159,739 input and 102,709 output tokens, about $1.55. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chat | Agents provide chat-based technical support to US-based small business owners using business process software. Agents diagnose technical problems and attempt to resolve issues while maintaining high customer satisfaction. | 5,179 customer support agents | p. 3 ✓ “We study the adoption of a generative AI tool that provides conversational guidance for customer support agents. ... data from 5,000 agents working for a Fortune 500 software firm” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI (Never Treated and Pre-Treatment) | Agents handle customer chats without access to the AI tool (combines never-treated agents and the pre-rollout periods of eventually treated agents). | Agents not yet given access or never given access | 3523 | p. 53 ✓ “Agents \| 5,179 (All) \| 3,523 (Never Treated) \| 1,341 (Treated, Pre)” | p. 13 ✓ “Table 1 provides details on sample characteristics, divided into three groups: agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access” |
| C2 | T1 | yes | none | No comparison (Descriptive) | Used as a baseline for purely descriptive outcomes within the treatment arm, such as adherence over time. | Treated agents | 1636 | p. 53 ✓ “1,636 (Treated, Post)” | p. 20 ✓ “The AI tool we study makes suggestions, but agents are ultimately responsible for what they say to the customer.” |
| T1 | T1 |  |  | AI Assistant | Agents are given access to an AI assistant that monitors chats and provides real-time text suggestions and links to technical documentation. | Treated agents post-rollout | 1636 | p. 53 ✓ “1,636 (Treated, Post)” | p. 13 ✓ “The AI system we study is designed to augment, rather than replace, human agents. The output is shown only to the agent, who has full discretion over whether to incorporate” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | Extracted from firm's internal software systems and chat logs. | p. 14 ✓ “Our primary measure of productivity is resolutions per hour (RPH), the number of chats a worker is able to successfully resolve per hour.” |
| O2 | Average Handle Time | minutes | down | performance | duration | productivity_time | worker | Extracted from firm's internal software systems and chat logs. | p. 14 ✗ “We measure these individually as, respectively, average handle time (AHT), the average time an agent takes to finish a chat” |
| O3 | Chats Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | Extracted from firm's internal software systems and chat logs. | p. 14 ✓ “conversation, the number of conversations they are able to handle per hour” |
| O4 | Resolution Rate | share | up | performance | pass_rate | productivity_quality | worker | Extracted from firm's internal software systems and chat logs. | p. 12 ✓ “resolution rate,” the share of conversations that the agent successfully resolves” |
| O5 | Customer Satisfaction (NPS) | score | up | performance | rating | productivity_quality | recipient | Calculated by randomly surveying customers after a chat and assessing recommendations. | p. 14 ✓ “net promoter score (NPS), which is collected by the firm from post-call customer surveys.” |
| O6 | Customer Sentiment | score (-1 to 1) | up | behaviour |  | secondary_outcome | recipient | Calculated using SiEBERT sentiment analysis on chat text. | p. 5 ✓ “how customers treat agents, as measured by the sentiment of their chat messages.” |
| O7 | Agent Sentiment | score (-1 to 1) | up | behaviour |  | secondary_outcome | worker | Calculated using SiEBERT sentiment analysis on chat text. | p. 26 ✓ “In a given conversation, we compute separate sentiment scores for both” |
| O8 | Chat Escalation | share | down | performance | error_count | productivity_quality | worker | Extracted from firm's internal chat logs. | p. 27 ✓ “The outcome variable we focus on is the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O9 | Worker Attrition | probability | down | labour_market |  | employment_hiring | worker | Extracted from firm's employment records. | p. 37 ✗ “Graphs the effect of AI assistance on the likelihood of worker attrition” |
| O10 | AI Adherence | share | up | behaviour |  | adoption_usage | worker | Extracted from AI software interaction logs. | p. 20 ✓ “We measure “adherence” starting at the chat level, using the share of AI recommendations that each agent follows.” |
| O11 | Within-Person Textual Similarity | cosine similarity | neutral | behaviour |  | performance_dispersion | worker | Cosine similarity of text embeddings using all-MiniLM-L6-v2. | p. 37 ✗ “within-person textual similarity relative to the pre-AI window, and textual change separated by high and low skill.” |
| O12 | Across-Person Textual Similarity | cosine similarity | neutral | behaviour |  | performance_dispersion | worker | Cosine similarity of text embeddings using all-MiniLM-L6-v2. | p. 49 ✓ “plots the average text similarity between the top and bottom quintile of agents. The blue line” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 2, Table A.1 | In T1, T1_AI versus C1 on RPH, for Full sample. | p. 16 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity” |
| E2 | T1 | T1 vs C | O1 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 3, Figure A.3 | In T1, T1_AI versus C1 on RPH, for Full sample, at Months -10 to 5. | p. 16 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH” |
| E3 | T1 | T1 vs C | O1 | Skill quintiles |  | ai_vs_no_ai |  | Figure 5 | In T1, T1_AI versus C1 on RPH, for Skill quintiles. | p. 40 ✓ “plot the impacts of AI model deployment on log(resolutions per hour) for different” |
| E4 | T1 | T1 vs C | O1 | Tenure groups |  | ai_vs_no_ai |  | Figure 5 | In T1, T1_AI versus C1 on RPH, for Tenure groups. | p. 40 ✓ “plot the impacts of AI model deployment on log(resolutions per hour) for different groups” |
| E5 | T1 | T1 vs C | O1 | Deployment cohorts | Tenure 0 to 10 Months | ai_vs_no_ai |  | Figure 8 | In T1, T1_AI versus C1 on RPH, for Deployment cohorts, at Tenure 0 to 10 Months. | p. 43 ✗ “Plots the relationship between productivity (resolutions per hour) and job tenure across different deployment cohorts.” |
| E6 | T1 | T1 vs C | O1 | Initial Adherence quintiles |  | ai_vs_no_ai |  | Figure 9 | In T1, T1_AI versus C1 on RPH, for Initial Adherence quintiles. | p. 44 ✗ “Shows the distribution of AI adherence and the heterogeneous impact of AI on resolutions per hour by initial adherence quintiles.” |
| E7 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1_AI versus C1 on AHT, for Full sample. | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E8 | T1 | T1 vs C | O2 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 4 | In T1, T1_AI versus C1 on AHT, for Full sample, at Months -10 to 5. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E9 | T1 | T1 vs C | O2 | Skill quintiles |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on AHT, for Skill quintiles. | p. 41 ✗ “Shows the impacts of AI deployment on additional productivity metrics broken down by pre-deployment worker skill quintiles.” |
| E10 | T1 | T1 vs C | O2 | Tenure groups |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on AHT, for Tenure groups. | p. 42 ✗ “Plots the impacts of AI deployment on additional productivity metrics broken down by pre-AI worker tenure groups.” |
| E11 | T1 | T1 vs C | O2 | Deployment cohorts | Tenure 0 to 10 Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1_AI versus C1 on AHT, for Deployment cohorts, at Tenure 0 to 10 Months. | p. 61 ✗ “Plots the experience curves mapping various productivity outcomes over job tenure across different deployment cohorts.” |
| E12 | T1 | T1 vs C | O2 | Initial Adherence quintiles |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1_AI versus C1 on AHT, for Initial Adherence quintiles. | p. 62 ✓ “plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share” |
| E13 | T1 | T1 vs C | O2 | Non-outage periods | Weeks -20 to 20 | ai_vs_no_ai |  | Figure 11 | In T1, T1_AI versus C1 on AHT, for Non-outage periods, at Weeks -20 to 20. | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E14 | T1 | T1 vs C | O2 | Outage periods | Weeks -20 to 20 | ai_vs_no_ai |  | Figure 11 | In T1, T1_AI versus C1 on AHT, for Outage periods, at Weeks -20 to 20. | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E15 | T1 | T1 vs C | O2 | High Initial Adherence during outages | Weeks -20 to 20 | ai_vs_no_ai |  | Figure 12 | In T1, T1_AI versus C1 on AHT, for High Initial Adherence during outages, at Weeks -20 to 20. | p. 23 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence” |
| E16 | T1 | T1 vs C | O2 | Low Initial Adherence during outages | Weeks -20 to 20 | ai_vs_no_ai |  | Figure 12 | In T1, T1_AI versus C1 on AHT, for Low Initial Adherence during outages, at Weeks -20 to 20. | p. 23 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence” |
| E17 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1_AI versus C1 on CPH, for Full sample. | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E18 | T1 | T1 vs C | O3 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 4 | In T1, T1_AI versus C1 on CPH, for Full sample, at Months -10 to 5. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes.” |
| E19 | T1 | T1 vs C | O3 | Skill quintiles |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on CPH, for Skill quintiles. | p. 41 ✗ “Shows the impacts of AI deployment on additional productivity metrics broken down by pre-deployment worker skill quintiles.” |
| E20 | T1 | T1 vs C | O3 | Tenure groups |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on CPH, for Tenure groups. | p. 42 ✗ “Plots the impacts of AI deployment on additional productivity metrics broken down by pre-AI worker tenure groups.” |
| E21 | T1 | T1 vs C | O3 | Deployment cohorts | Tenure 0 to 10 Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1_AI versus C1 on CPH, for Deployment cohorts, at Tenure 0 to 10 Months. | p. 61 ✗ “Plots the experience curves mapping various productivity outcomes over job tenure across different deployment cohorts.” |
| E22 | T1 | T1 vs C | O3 | Initial Adherence quintiles |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1_AI versus C1 on CPH, for Initial Adherence quintiles. | p. 62 ✓ “plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share” |
| E23 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1_AI versus C1 on RR, for Full sample. | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E24 | T1 | T1 vs C | O4 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 4 | In T1, T1_AI versus C1 on RR, for Full sample, at Months -10 to 5. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes.” |
| E25 | T1 | T1 vs C | O4 | Skill quintiles |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on RR, for Skill quintiles. | p. 41 ✗ “Shows the impacts of AI deployment on additional productivity metrics broken down by pre-deployment worker skill quintiles.” |
| E26 | T1 | T1 vs C | O4 | Tenure groups |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on RR, for Tenure groups. | p. 42 ✗ “Plots the impacts of AI deployment on additional productivity metrics broken down by pre-AI worker tenure groups.” |
| E27 | T1 | T1 vs C | O4 | Deployment cohorts | Tenure 0 to 10 Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1_AI versus C1 on RR, for Deployment cohorts, at Tenure 0 to 10 Months. | p. 61 ✗ “Plots the experience curves mapping various productivity outcomes over job tenure across different deployment cohorts.” |
| E28 | T1 | T1 vs C | O4 | Initial Adherence quintiles |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1_AI versus C1 on RR, for Initial Adherence quintiles. | p. 62 ✓ “plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share” |
| E29 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1_AI versus C1 on NPS, for Full sample. | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E30 | T1 | T1 vs C | O5 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 4 | In T1, T1_AI versus C1 on NPS, for Full sample, at Months -10 to 5. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes.” |
| E31 | T1 | T1 vs C | O5 | Skill quintiles |  | ai_vs_no_ai |  | Figure 6 | In T1, T1_AI versus C1 on NPS, for Skill quintiles. | p. 41 ✗ “Shows the impacts of AI deployment on additional productivity metrics broken down by pre-deployment worker skill quintiles.” |
| E32 | T1 | T1 vs C | O5 | Tenure groups |  | ai_vs_no_ai |  | Figure 7 | In T1, T1_AI versus C1 on NPS, for Tenure groups. | p. 42 ✗ “Plots the impacts of AI deployment on additional productivity metrics broken down by pre-AI worker tenure groups.” |
| E33 | T1 | T1 vs C | O5 | Deployment cohorts | Tenure 0 to 10 Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1_AI versus C1 on NPS, for Deployment cohorts, at Tenure 0 to 10 Months. | p. 61 ✗ “Plots the experience curves mapping various productivity outcomes over job tenure across different deployment cohorts.” |
| E34 | T1 | T1 vs C | O5 | Initial Adherence quintiles |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1_AI versus C1 on NPS, for Initial Adherence quintiles. | p. 62 ✓ “plot the impact of AI model deployment on additional measures of performance by quintile of initial adherence, the share” |
| E35 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1_AI versus C1 on Customer Sentiment, for Full sample. | p. 27 ✓ “Column 1 of Table 4, access to AI improves the mean customer sentiments” |
| E36 | T1 | T1 vs C | O6 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 15 | In T1, T1_AI versus C1 on Customer Sentiment, for Full sample, at Months -10 to 5. | p. 27 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment.” |
| E37 | T1 | T1 vs C | O6 | Tenure groups |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1_AI versus C1 on Customer Sentiment, for Tenure groups. | p. 27 ✓ “Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E38 | T1 | T1 vs C | O6 | Skill quintiles |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1_AI versus C1 on Customer Sentiment, for Skill quintiles. | p. 27 ✓ “Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E39 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1_AI versus C1 on Agent Sentiment, for Full sample. | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points” |
| E40 | T1 | T1 vs C | O7 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 15 | In T1, T1_AI versus C1 on Agent Sentiment, for Full sample, at Months -10 to 5. | p. 27 ✓ “In Panel D, we see no detectable effect for agent sentiment” |
| E41 | T1 | T1 vs C | O8 | Full sample | Months -10 to 5 | ai_vs_no_ai |  | Figure 16 | In T1, T1_AI versus C1 on Chat Escalation, for Full sample, at Months -10 to 5. | p. 27 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E42 | T1 | T1 vs C | O8 | Skill quintiles |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1_AI versus C1 on Chat Escalation, for Skill quintiles. | p. 28 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E43 | T1 | T1 vs C | O8 | Tenure groups |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1_AI versus C1 on Chat Escalation, for Tenure groups. | p. 28 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E44 | T1 | T1 vs C | O9 | Tenure groups |  | ai_vs_no_ai |  | Figure 17 | In T1, T1_AI versus C1 on Worker Attrition, for Tenure groups. | p. 28 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure” |
| E45 | T1 | T1 vs C | O9 | Skill quintiles |  | ai_vs_no_ai |  | Figure 17 | In T1, T1_AI versus C1 on Worker Attrition, for Skill quintiles. | p. 28 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure” |
| E46 | T1 | T1 vs C2 | O10 | Full sample |  | other |  | Figure 9 | In T1, T1_AI versus C2 on AI Adherence, for Full sample. | p. 20 ✓ “Panel A of Figure 9 shows the distribution of average agent-month-level adherence for our post-AI sample” |
| E47 | T1 | T1 vs C2 | O10 | Initial Adherence terciles | Months 0 to 5 | other |  | Figure 10, Figure A.6 | In T1, T1_AI versus C2 on AI Adherence, for Initial Adherence terciles, at Months 0 to 5. | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E48 | T1 | T1 vs C2 | O10 | Tenure terciles | Months 0 to 5 | other |  | Figure 10, Figure A.6 | In T1, T1_AI versus C2 on AI Adherence, for Tenure terciles, at Months 0 to 5. | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E49 | T1 | T1 vs C2 | O10 | Skill terciles | Months 0 to 5 | other |  | Figure 10, Figure A.6 | In T1, T1_AI versus C2 on AI Adherence, for Skill terciles, at Months 0 to 5. | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E50 | T1 | T1 vs C | O11 | Full sample | Weeks -10 to 10 | ai_vs_no_ai |  | Figure 13 | In T1, T1_AI versus C1 on Within-Person Textual Similarity, for Full sample, at Weeks -10 to 10. | p. 24 ✓ “Panel A of Figure 13 plots the cosine similarity associated with these comparisons, We find that textual similarity to the pre-AI window is stable” |
| E51 | T1 | T1 vs C | O11 | Low and High Skill |  | interaction |  | Figure 13 | In T1, T1_AI versus C1 on Within-Person Textual Similarity, for Low and High Skill. | p. 25 ✓ “Next, Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E52 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Figure 14 | In T1, T1_AI versus C1 on Across-Person Textual Similarity, for Full sample. | p. 25 ✓ “Figure 14 considers whether individual level changes in communication lead low- and high-skill workers to sound more alike.” |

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
| Ever Treated | 0.109* |  | 0.0572* |  |  |  |
| Ever Treated (SE) | (0.0582) |  | (0.0316) |  |  |  |
| Observations | 13,225 | 12,328 | 12,328 | 12,776 | 11,904 | 11,904 |
| R-squared | 0.250 | 0.563 | 0.575 | 0.260 | 0.571 | 0.592 |
| Year Month FE | YES | YES | YES | YES | YES | YES |
| Location FE | YES | YES | YES | YES | YES | YES |
| Agent FE | - | YES | YES | - | YES | YES |
| Agent Tenure FE | - | - | YES | - | - | YES |
| DV Mean | 2.121 |  | 2.174 |  |  | 2.174 |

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

### Figure 1 (p. 36) — Figure 1: Sample AI Output

Shows an example of suggested output generated by the AI model in the chat interface.

### Figure 2 (p. 37) — Figure 2: Raw Productivity Distributions, by AI Treatment

Plots the raw distribution of various outcome measures for Pre AI, Post AI, and Never AI groups.

| label | value |
|---|---|
| Resolutions Per Hour | 0, 1, 2, 3, 4, 5 |
| Average Handle Time | 0, 20, 40, 60, 80 |
| Chats Per Hour | 0, 2, 4, 6 |
| Share Resolved | 0, .2, .4, .6, .8, 1 |
| Customer Satisfaction (NPS) | 0, 20, 40, 60, 80, 100 |

Numbers found on the page: 5/5.

### Figure 3 (p. 38) — Figure 3: Event Studies, Resolutions Per Hour

Plots the coefficients and 95% confidence intervals from event study regressions of AI model deployment on resolutions per hour.

| label | value |
|---|---|
| Months to/from AI Deployment | -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5 |
| Change in Resolutions Per Hour | -.2, 0, .2, .4, .6, .8 |
| Change in Log(Resolutions Per Hour) | -.1, 0, .1, .2, .3, .4 |

Numbers found on the page: 2/3.

### Figure 4 (p. 39) — Figure 4: Event Studies, Additional Outcomes

Event studies estimating the impact of AI deployment on average handle time, chats per hour, resolution rate, and customer satisfaction.

| label | value |
|---|---|
| Change in Log(Average Handle Time) | -.2, -.1, 0, .1 |
| Change in Log(Chats Per Hour) | -.1, 0, .1, .2, .3 |
| Change in Log(Share Resolved) | -.05, 0, .05, .1, .15 |
| Change in Log(Customer Satisfaction) | -.1, -.05, 0, .05, .1 |

Numbers found on the page: 4/4.

### Figure 5 (p. 40) — Figure 5: Heterogeneity of AI Impact, by Skill and Tenure

Plots the impacts of AI deployment on log resolutions per hour by agent skill and tenure at deployment.

| label | value |
|---|---|
| Change in Log(Resolutions Per Hour) | -.1, 0, .1, .2, .3 |
| Change in Log(RPH) | -.1, 0, .1, .2, .3, .4 |

Numbers found on the page: 2/2.

### Figure 6 (p. 41) — Figure 6: Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Shows the impacts of AI deployment on additional productivity metrics broken down by pre-deployment worker skill quintiles.

| label | value |
|---|---|
| Change in Log(Average Handle Time) | -.15, -.1, -.05, 0, .05 |
| Change in Log(Chats Per Hour) | 0, .05, .1, .15, .2, .25 |
| Change in Log(Share Resolved) | -.1, -.05, 0, .05, .1, .15 |
| Change in Log(Customer Satisfaction) | -.05, 0, .05, .1 |

Numbers found on the page: 4/4.

### Figure 7 (p. 42) — Figure 7: Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Plots the impacts of AI deployment on additional productivity metrics broken down by pre-AI worker tenure groups.

| label | value |
|---|---|
| Change in Log(AHT) | -.2, -.15, -.1, -.05, 0 |
| Change in Log(CPH) | 0, .1, .2, .3, .4 |
| Change in Log(Share Resolved) | -.05, 0, .05, .1, .15 |
| Change in Log(CSAT) | -.05, 0, .05, .1, .15 |

Numbers found on the page: 4/4.

### Figure 8 (p. 43) — Figure 8: Experience Curves by Deployment Cohort

Plots the relationship between productivity (resolutions per hour) and job tenure across different deployment cohorts.

| label | value |
|---|---|
| Resolutions Per Hour | 1, 2, 3, 4 |
| Agent Tenure, Months | 0, 2, 4, 6, 8, 10 |

Numbers found on the page: 2/2.

### Figure 9 (p. 44) — Figure 9: Heterogeneity of AI Impact, by AI Adherence

Shows the distribution of AI adherence and the heterogeneous impact of AI on resolutions per hour by initial adherence quintiles.

| label | value |
|---|---|
| AI Percent Adherance | 0, 20, 40, 60, 80, 100 |
| Change in Log(RPH) | .05, .1, .15, .2, .25, .3 |

Numbers found on the page: 2/2.

### Figure 10 (p. 45) — Figure 10: AI Adherence over Time

Plots the share of AI suggestions followed over time by adherence at deployment, agent tenure, and agent skill.

| label | value |
|---|---|
| AI Percent Adherence (Panel A) | 10, 20, 30, 40, 50, 60, 70 |
| AI Percent Adherance (Panels B and C) | 25, 30, 35, 40, 45, 50 |
| Months Since AI Deployment | 0, 1, 2, 3, 4, 5 |

Numbers found on the page: 3/3.

### Figure 11 (p. 46) — Figure 11: Productivity during AI System Outages

Event studies comparing the impact of AI deployment on chat times during post-treatment non-outage periods versus outage periods.

| label | value |
|---|---|
| Change in Log(Call Duration) (Panel A) | -.4, -.3, -.2, -.1, 0, .1, .2 |
| Change in Log(Call Duration) (Panel B) | -.4, -.2, 0, .2 |
| Weeks to/from AI Deployment | -20, -15, -10, -5, 0, 5, 10, 15, 20 |

Numbers found on the page: 3/3.

### Figure 12 (p. 47) — Figure 12: Productivity during AI system Outages, by Initial AI Adherence

Plots event studies for chat duration during system outages, split by high and low initial AI adherence.

| label | value |
|---|---|
| Impact of AI Access on Log(Call Duration) (Panel A) | -.6, -.4, -.2, 0, .2 |
| Impact of AI Access on Log(Call Duration) (Panel B) | -1, -.5, 0, .5 |

Numbers found on the page: 2/2.

### Figure 13 (p. 48) — Figure 13: Within Agent Textual Analysis

Shows the within-person textual similarity relative to the pre-AI window, and textual change separated by high and low skill.

| label | value |
|---|---|
| Within Agent Similarity to Pre AI Window | .62, .64, .66, .68 |
| Text Difference, Within Worker Pre vs. Post AI | 0, .1, .2, .3 |

Numbers found on the page: 2/2.

### Figure 14 (p. 49) — Figure 14: Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Plots the average text similarity between the top and bottom quintile of agents over time, by AI access.

| label | value |
|---|---|
| Text Similarity, High vs. Low Skill Workers | .5, .55, .6, .65 |

Numbers found on the page: 1/1.

### Figure 15 (p. 50) — Figure 15: Conversation Sentiment

Shows distributions of customer and agent sentiments alongside event studies mapping the impact of AI access on those sentiments.

| label | value |
|---|---|
| Mean(Customer Sentiment) | -1, -.5, 0, .5, 1 |
| Mean(Agent Sentiment) | -1, -.5, 0, .5, 1 |
| Change in Mean(Customer Sentiment) | -.1, 0, .1, .2, .3 |
| Change in Mean(Agent Sentiment) | -.04, -.02, 0, .02, .04 |

Numbers found on the page: 4/4.

### Figure 16 (p. 51) — Figure 16: Impact of AI on Chat Escalation

Plots the event study coefficients showing the impact of AI model deployment on the share of customer requests for a manager.

| label | value |
|---|---|
| Change in Share Req. Manager | -.03, -.02, -.01, 0, .01 |

Numbers found on the page: 1/1.

### Figure 17 (p. 52) — Figure 17: Impact of AI Model Deployment on Worker Attrition

Graphs the effect of AI assistance on the likelihood of worker attrition, split by agent tenure and agent skill at deployment.

| label | value |
|---|---|
| Change in Attrition Likelihood (Panel A) | -.2, -.1, 0, .1 |
| Change in Attrition Likelihood (Panel B) | -.15, -.1, -.05, 0 |

Numbers found on the page: 2/2.

### Figure A.1 (p. 58) — Figure A.1: Sample AI Technical Suggestion

Displays a sample of an AI-generated technical documentation link presented to the agent.

### Figure A.2 (p. 59) — Figure A.2: Deployment Timeline

A graph documenting the proportion of eventual AI users who received access to the system over time.

| label | value |
|---|---|
| Share of Agents Onboarded | 0, 20, 40, 60, 80, 100 |

Numbers found on the page: 1/1.

### Figure A.3 (p. 60) — Figure A.3: Event Studies, Resolutions Per Hour

Presents event studies for resolutions per hour using several robust dynamic difference-in-differences estimators.

| label | value |
|---|---|
| Change in Resolutions Per Hour | -.6, -.4, -.2, 0, .2, .4, .6, .8, 1, 1.2 |
| Change in Log(Res. Per Hour) | -.2, 0, .2, .4, .6 |

Numbers found on the page: 2/2.

### Figure A.4 (p. 61) — Figure A.4: Experience Curves by Deployment Cohort, Additional Outcomes

Plots the experience curves mapping various productivity outcomes over job tenure across different deployment cohorts.

| label | value |
|---|---|
| Average Handle Time | 30, 35, 40, 45, 50 |
| Chats Per Hour | 1.5, 2, 2.5, 3, 3.5, 4 |
| Share Resolved | .7, .75, .8, .85, .9, .95 |
| Customer Satisfaction (NPS) | 65, 70, 75, 80, 85 |

Numbers found on the page: 4/4.

### Figure A.5 (p. 62) — Figure A.5: Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Plots the impact of AI model deployment on additional measures of performance by initial adherence quintiles.

| label | value |
|---|---|
| Change in Log(AHT) | -.2, -.15, -.1, -.05, 0 |
| Change in Log(CPH) | 0, .05, .1, .15, .2, .25 |
| Change in Log(Share Resolved) | -.02, 0, .02, .04, .06 |
| Change in Log(CSAT) | -.04, -.02, 0, .02, .04, .06 |

Numbers found on the page: 4/4.

### Figure A.6 (p. 63) — Figure A.6: Within-agent AI Adherence over Time

Plots the residualized adherence to AI suggestions over time (controlling for agent fixed effects) by initial adherence, tenure, and skill.

| label | value |
|---|---|
| AI Percent Adherence | 30, 35, 40, 45 |

Numbers found on the page: 1/1.

### Figure A.7 (p. 64) — Figure A.7: Sample AI Outage

Graphs the share of post-treatment chats that occurred without AI suggestions during a documented software outage.

| label | value |
|---|---|
| Share of AI-Enabled Chats with no AI | 0, 20, 40, 60, 80, 100 |

Numbers found on the page: 1/1.

### Figure A.8 (p. 65) — Figure A.8: Heterogeneity in Customer Sentiment

Plots the impact of AI deployment on the mean customer sentiment by agent tenure and ex-ante agent productivity.

| label | value |
|---|---|
| Change in Mean(Cust Sent) | .05, .1, .15, .2, .25 |

Numbers found on the page: 1/1.

### Figure A.9 (p. 66) — Figure A.9: Escalation, Heterogeneity by Worker Tenure and Skill

Shows the effects of AI on customer requests for manager assistance by pre-AI agent skill and pre-AI agent tenure.

| label | value |
|---|---|
| Change in Share Req. Manager (Panel A) | -.02, -.015, -.01, -.005, 0, .005 |
| Change in Share Req. Manager (Panel B) | -.02, -.01, 0, .01 |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Productivity increase
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Productivity increase
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for low-skilled workers
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Sample size for the pilot
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Overall sample size
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Post-AI sample size
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Sample location demographics
- p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Raw resolutions per hour by arm
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Effect on resolutions per hour
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Effect on resolutions per hour with controls
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Effect on average handle time
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Effect on chats per hour
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percent effect on chats per hour
- p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Effect on chat resolution rates
- p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Effect on customer satisfaction
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity effect by worker skill
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity effect by worker tenure
- p. 19 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Baseline resolutions per hour
- p. 19 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity progression for never treated arm
- p. 19 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity progression for treated arm
- p. 19 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence to AI recommendations
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Average adherence and interquartile range
- p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Returns to productivity by adherence rate
- p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Adherence rate over time for compliant agents
- p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Adherence by worker tenure
- p. 22 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Share of chats without recommendations during normal conditions
- p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Effect on chat duration in outage analysis
- p. 25 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access to AI assistance.” — Baseline textual similarity without AI
- p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Effect on textual similarity with AI
- p. 27 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Baseline average customer sentiment
- p. 27 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Baseline average agent sentiment
- p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Effect on customer sentiment
- p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Effect on agent sentiment
- p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Effect on customer requests for escalation
- p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Effect on worker attrition

## c. The estimates mapped to the estimands

### E1 — In T1, T1_AI versus C1 on RPH, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | Table 1, col Never Treated, row Resolutions Per Hour | Descriptive means |  | 1.7 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolutions Per Hour \| 2.1 \| 1.7 \| 2 \| 2.5” | p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” |
| E1_2 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | TWFE OLS with Location and Year-Month FE |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | chats | 0.0542 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468***” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| E1_3 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | TWFE OLS with Location, Year-Month, and Agent FE |  |  |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | chats | 0.052 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371***” |  |
| E1_4 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | TWFE OLS with Location, Year-Month, Agent, and Tenure FE |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | chats | 0.0498 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301***” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| E1_5 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | TWFE OLS with Location and Year-Month FE (log outcome) |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221***” |  |
| E1_6 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | TWFE OLS with Location, Year-Month, and Agent FE (log outcome) |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180***” |  |
| E1_7 | supporting | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | TWFE OLS with Location, Year-Month, Agent, and Tenure FE (log outcome) |  | 2.174 |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 16 ✗ “or 13.8%.” |
| E1_8 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✓ “TWFE-OLS \| 0.137 \| 0.014 \| 0.108 \| 0.165” |  |
| E1_9 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess estimator |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✓ “Borusyak-Jaravel-Spiess \| 0.257 \| 0.028 \| 0.203 \| 0.311” |  |
| E1_10 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna estimator |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✓ “Callaway-Sant’Anna \| 0.239 \| 0.025 \| 0.189 \| 0.289” |  |
| E1_11 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D’Haultfoeuille estimator |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille \| 0.116 \| 0.021 \| 0.075 \| 0.156” |  |
| E1_12 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham estimator |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✓ “Sun-Abraham \| 0.237 \| 0.037 \| 0.165 \| 0.308” |  |

*Why E1_4 is the main estimate:* The text calls this the preferred specification with agent and tenure fixed effects

### E2 — In T1, T1_AI versus C1 on RPH, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E3 — In T1, T1_AI versus C1 on RPH, for Skill quintiles.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | TWFE OLS for lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why E3_1 is the main estimate:* Text highlights this subgroup finding

### E4 — In T1, T1_AI versus C1 on RPH, for Tenure groups.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | TWFE OLS for less than 1 month tenure |  |  |  |  |  |  |  | .38 | 0.38 | difference_in_differences | log points |  |  |  |  |  |  | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why E4_1 is the main estimate:* Text highlights this subgroup finding

### E5 — In T1, T1_AI versus C1 on RPH, for Deployment cohorts, at Tenure 0 to 10 Months.

*No estimate mapped.*

### E6 — In T1, T1_AI versus C1 on RPH, for Initial Adherence quintiles.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | TWFE OLS for lowest adherence quintile |  |  |  |  |  |  |  | 10% | 0.1 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why E6_1 is the main estimate:* Text highlights this subgroup finding

### E7 — In T1, T1_AI versus C1 on AHT, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | supporting | Table 1, col Never Treated, row Average Handle Time (Min) | Descriptive means |  | 43 |  |  | 35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Average Handle Time (Min) \| 41 \| 43 \| 43 \| 35” |  |
| E7_2 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750***” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” |
| E7_3 | supporting | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | TWFE OLS with preferred controls (log outcome) |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851***” |  |

*Why E7_2 is the main estimate:* Primary difference-in-differences result for AHT

### E8 — In T1, T1_AI versus C1 on AHT, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E9 — In T1, T1_AI versus C1 on AHT, for Skill quintiles.

*No estimate mapped.*

### E10 — In T1, T1_AI versus C1 on AHT, for Tenure groups.

*No estimate mapped.*

### E11 — In T1, T1_AI versus C1 on AHT, for Deployment cohorts, at Tenure 0 to 10 Months.

*No estimate mapped.*

### E12 — In T1, T1_AI versus C1 on AHT, for Initial Adherence quintiles.

*No estimate mapped.*

### E13 — In T1, T1_AI versus C1 on AHT, for Non-outage periods, at Weeks -20 to 20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Event study chat duration |  |  |  |  |  |  |  | -10% to -15% |  | percent_change | percent |  |  |  |  |  |  | p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” |  |

*Why E13_1 is the main estimate:* Text highlights this subgroup finding

### E14 — In T1, T1_AI versus C1 on AHT, for Outage periods, at Weeks -20 to 20.

*No estimate mapped.*

### E15 — In T1, T1_AI versus C1 on AHT, for High Initial Adherence during outages, at Weeks -20 to 20.

*No estimate mapped.*

### E16 — In T1, T1_AI versus C1 on AHT, for Low Initial Adherence during outages, at Weeks -20 to 20.

*No estimate mapped.*

### E17 — In T1, T1_AI versus C1 on CPH, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats | 0.0363 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366***” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E17_2 | supporting | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | TWFE OLS with preferred controls (log outcome) |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149***” |  |

*Why E17_1 is the main estimate:* Primary difference-in-differences result for CPH

### E18 — In T1, T1_AI versus C1 on CPH, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E19 — In T1, T1_AI versus C1 on CPH, for Skill quintiles.

*No estimate mapped.*

### E20 — In T1, T1_AI versus C1 on CPH, for Tenure groups.

*No estimate mapped.*

### E21 — In T1, T1_AI versus C1 on CPH, for Deployment cohorts, at Tenure 0 to 10 Months.

*No estimate mapped.*

### E22 — In T1, T1_AI versus C1 on CPH, for Initial Adherence quintiles.

*No estimate mapped.*

### E23 — In T1, T1_AI versus C1 on RR, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | supporting | Table 1, col Never Treated, row Resolution Rate | Descriptive means |  | 0.78 |  |  | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolution Rate \| .82 \| .78 \| .82 \| .84” |  |
| E23_2 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128*” | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| E23_3 | supporting | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | TWFE OLS with preferred controls (log outcome) |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973*” |  |

*Why E23_2 is the main estimate:* Primary difference-in-differences result for Resolution Rate

### E24 — In T1, T1_AI versus C1 on RR, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E25 — In T1, T1_AI versus C1 on RR, for Skill quintiles.

*No estimate mapped.*

### E26 — In T1, T1_AI versus C1 on RR, for Tenure groups.

*No estimate mapped.*

### E27 — In T1, T1_AI versus C1 on RR, for Deployment cohorts, at Tenure 0 to 10 Months.

*No estimate mapped.*

### E28 — In T1, T1_AI versus C1 on RR, for Initial Adherence quintiles.

*No estimate mapped.*

### E29 — In T1, T1_AI versus C1 on NPS, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | supporting | Table 1, col Never Treated, row Customer Satisfaction (NPS) | Descriptive means |  | 78 |  |  | 80 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Customer Satisfaction (NPS) \| 79 \| 78 \| 80 \| 80” |  |
| E29_2 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | score | 0.66 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128” | p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| E29_3 | supporting | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | TWFE OLS with preferred controls (log outcome) |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why E29_2 is the main estimate:* Primary difference-in-differences result for NPS

### E30 — In T1, T1_AI versus C1 on NPS, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E31 — In T1, T1_AI versus C1 on NPS, for Skill quintiles.

*No estimate mapped.*

### E32 — In T1, T1_AI versus C1 on NPS, for Tenure groups.

*No estimate mapped.*

### E33 — In T1, T1_AI versus C1 on NPS, for Deployment cohorts, at Tenure 0 to 10 Months.

*No estimate mapped.*

### E34 — In T1, T1_AI versus C1 on NPS, for Initial Adherence quintiles.

*No estimate mapped.*

### E35 — In T1, T1_AI versus C1 on Customer Sentiment, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | score | 0.0133 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177***” | p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why E35_1 is the main estimate:* Primary difference-in-differences result for Customer Sentiment

### E36 — In T1, T1_AI versus C1 on Customer Sentiment, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E37 — In T1, T1_AI versus C1 on Customer Sentiment, for Tenure groups.

*No estimate mapped.*

### E38 — In T1, T1_AI versus C1 on Customer Sentiment, for Skill quintiles.

*No estimate mapped.*

### E39 — In T1, T1_AI versus C1 on Agent Sentiment, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | TWFE OLS with preferred controls |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | score | 0.00315 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why E39_1 is the main estimate:* Primary difference-in-differences result for Agent Sentiment

### E40 — In T1, T1_AI versus C1 on Agent Sentiment, for Full sample, at Months -10 to 5.

*No estimate mapped.*

### E41 — In T1, T1_AI versus C1 on Chat Escalation, for Full sample, at Months -10 to 5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | text | Event study coefficients average |  | 0.06 |  |  |  |  |  | -25% | -0.25 | percent_change | percent |  |  |  |  |  |  | p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |  |

*Why E41_1 is the main estimate:* Text highlights this subgroup finding

### E42 — In T1, T1_AI versus C1 on Chat Escalation, for Skill quintiles.

*No estimate mapped.*

### E43 — In T1, T1_AI versus C1 on Chat Escalation, for Tenure groups.

*No estimate mapped.*

### E44 — In T1, T1_AI versus C1 on Worker Attrition, for Tenure groups.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | text | TWFE OLS |  | 0.25 |  |  |  |  |  | -10 percentage points | -0.1 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why E44_1 is the main estimate:* Text highlights this subgroup finding

### E45 — In T1, T1_AI versus C1 on Worker Attrition, for Skill quintiles.

*No estimate mapped.*

### E46 — In T1, T1_AI versus C2 on AI Adherence, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | text | Descriptive mean |  |  |  |  | 0.38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” |  |

*Why E46_1 is the main estimate:* Text states this explicitly

### E47 — In T1, T1_AI versus C2 on AI Adherence, for Initial Adherence terciles, at Months 0 to 5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | text | Descriptive mean over time |  |  |  |  | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” |  |

*Why E47_1 is the main estimate:* Text states this explicitly

### E48 — In T1, T1_AI versus C2 on AI Adherence, for Tenure terciles, at Months 0 to 5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | text | Descriptive mean |  |  |  |  | 0.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” |  |

*Why E48_1 is the main estimate:* Text states this explicitly

### E49 — In T1, T1_AI versus C2 on AI Adherence, for Skill terciles, at Months 0 to 5.

*No estimate mapped.*

### E50 — In T1, T1_AI versus C1 on Within-Person Textual Similarity, for Full sample, at Weeks -10 to 10.

*No estimate mapped.*

### E51 — In T1, T1_AI versus C1 on Within-Person Textual Similarity, for Low and High Skill.

*No estimate mapped.*

### E52 — In T1, T1_AI versus C1 on Across-Person Textual Similarity, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | text | Descriptive means comparison |  | 0.55 |  |  | 0.61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” |  |

*Why E52_1 is the main estimate:* Text states this explicitly

### Estimands without a number

- E2: The referenced figure plots data without printing explicit numerical values.
- E5: The referenced figure plots data without printing explicit numerical values.
- E8: The referenced figure plots data without printing explicit numerical values.
- E9: The referenced figure plots data without printing explicit numerical values.
- E10: The referenced figure plots data without printing explicit numerical values.
- E11: The referenced figure plots data without printing explicit numerical values.
- E12: The referenced figure plots data without printing explicit numerical values.
- E14: The referenced figure plots data without printing explicit numerical values.
- E15: The referenced figure plots data without printing explicit numerical values.
- E16: The referenced figure plots data without printing explicit numerical values.
- E18: The referenced figure plots data without printing explicit numerical values.
- E19: The referenced figure plots data without printing explicit numerical values.
- E20: The referenced figure plots data without printing explicit numerical values.
- E21: The referenced figure plots data without printing explicit numerical values.
- E22: The referenced figure plots data without printing explicit numerical values.
- E24: The referenced figure plots data without printing explicit numerical values.
- E25: The referenced figure plots data without printing explicit numerical values.
- E26: The referenced figure plots data without printing explicit numerical values.
- E27: The referenced figure plots data without printing explicit numerical values.
- E28: The referenced figure plots data without printing explicit numerical values.
- E30: The referenced figure plots data without printing explicit numerical values.
- E31: The referenced figure plots data without printing explicit numerical values.
- E32: The referenced figure plots data without printing explicit numerical values.
- E33: The referenced figure plots data without printing explicit numerical values.
- E34: The referenced figure plots data without printing explicit numerical values.
- E36: The referenced figure plots data without printing explicit numerical values.
- E37: The referenced figure plots data without printing explicit numerical values.
- E38: The referenced figure plots data without printing explicit numerical values.
- E40: The referenced figure plots data without printing explicit numerical values.
- E42: The referenced figure plots data without printing explicit numerical values.
- E43: The referenced figure plots data without printing explicit numerical values.
- E45: The referenced figure plots data without printing explicit numerical values.
- E49: The referenced figure plots data without printing explicit numerical values.
- E50: The referenced figure plots data without printing explicit numerical values.
- E51: The referenced figure plots data without printing explicit numerical values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 15 ✓) |
| experimental_design | "within_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["private_admin_data"] (p. 37 ✓) |
| period_start_year | 2020 (p. 57 ✓) |
| period_start_month | 8 |
| period_end_year | 2021 (p. 4 ✓) |
| period_end_month | 5 |
| sample_size | 5179 (p. 13 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The staggered deployment of the tool creates a quasi-experimental setting. The firm ran a pilot earlier, but the main estimates rest on the rollout using a difference-in-differences approach." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer Support Chat" |
| task_label | "customer_interaction" (p. 11 ✓) |
| soc_major_group | "43" (p. 13 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI (Never Treated and Pre-Treatment)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre”)" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "Agents handle customer chats without access to the AI tool (combines never-treated agents and the pre-rollout periods of eventually treated agents)." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison (Descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 20 ✓) |
| sample_population | "Treated agents" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Used as a baseline for purely descriptive outcomes within the treatment arm, such as adherence over time." (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✗) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Assistant" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "post-AI observations (“treated, post”)." (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Agents are given access to an AI assistant that monitors chats and provides real-time text suggestions and links to technical documentation." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 4 ✓) |
| ai_role | "other" [proposed: real-time text suggestions] (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 52 result row(s) (17 reference-arm rows, 30 marked main). Quotes found: 137/138.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions Per Hour | Full sample |  | reference |  |  | 1.7 |  |  |  |  | Table 1, col Never Treated, row Resolutions Per Hour |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  | 2.5 |  |  |  |  | Table 1, col Never Treated, row Resolutions Per Hour |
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
| T1 | C |  | Average Handle Time | Full sample |  | reference |  |  | 43 |  |  |  |  | Table 1, col Never Treated, row Average Handle Time (Min) |
| T1 | T1 | C | Average Handle Time | Full sample |  | supporting |  |  | 35 |  |  |  |  | Table 1, col Never Treated, row Average Handle Time (Min) |
| T1 | T1 | C | Average Handle Time | Full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | Full sample |  | supporting |  |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Chats Per Hour | Full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | supporting |  |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution Rate | Full sample |  | reference |  |  | 0.78 |  |  |  |  | Table 1, col Never Treated, row Resolution Rate |
| T1 | T1 | C | Resolution Rate | Full sample |  | supporting |  |  | 0.84 |  |  |  |  | Table 1, col Never Treated, row Resolution Rate |
| T1 | T1 | C | Resolution Rate | Full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | Full sample |  | supporting |  |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Customer Satisfaction (NPS) | Full sample |  | reference |  |  | 78 |  |  |  |  | Table 1, col Never Treated, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | supporting |  |  | 80 |  |  |  |  | Table 1, col Never Treated, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | supporting |  |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Customer Sentiment | Full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Customer Sentiment | Full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Agent Sentiment | Full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Agent Sentiment | Full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Resolutions Per Hour | Skill quintiles |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Skill quintiles |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Resolutions Per Hour | Tenure groups |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Tenure groups |  | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | C |  | Resolutions Per Hour | Initial Adherence quintiles |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Initial Adherence quintiles |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Average Handle Time | Non-outage periods | Weeks -20 to 20 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average Handle Time | Non-outage periods | Weeks -20 to 20 | main | ✓ |  |  |  | -10% to -15% |  |  | text |
| T1 | C |  | Chat Escalation | Full sample | Months -10 to 5 | reference | ✓ |  | 0.06 |  |  |  |  | text |
| T1 | T1 | C | Chat Escalation | Full sample | Months -10 to 5 | main | ✓ |  |  |  | -25% |  |  | text |
| T1 | C |  | Worker Attrition | Tenure groups |  | reference | ✓ |  | 0.25 |  |  |  |  | text |
| T1 | T1 | C | Worker Attrition | Tenure groups |  | main | ✓ |  |  |  | -10 percentage points |  |  | text |
| T1 | C2 |  | AI Adherence | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | AI Adherence | Full sample |  | main | ✓ |  | 0.38 |  |  |  |  | text |
| T1 | C2 |  | AI Adherence | Initial Adherence terciles | Months 0 to 5 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | AI Adherence | Initial Adherence terciles | Months 0 to 5 | main | ✓ |  | 0.5 |  |  |  |  | text |
| T1 | C2 |  | AI Adherence | Tenure terciles | Months 0 to 5 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | AI Adherence | Tenure terciles | Months 0 to 5 | main | ✓ |  | 0.3 |  |  |  |  | text |
| T1 | C |  | Across-Person Textual Similarity | Full sample |  | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Across-Person Textual Similarity | Full sample |  | main | ✓ |  | 0.61 |  |  |  |  | text |

### Checks: 9 failing, 60 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 18): "Used as a baseline for purely descriptive outcomes within the treatment arm, such as adherence over time."
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[15].effect:se` number_not_in_quote: se = 0.476 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[18].effect:se` number_not_in_quote: se = 0.0363 does not appear in its quote
- **fail** `tasks[0].results[22].effect:se` number_not_in_quote: se = 0.00717 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[E1_2]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E1_4]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E1_7]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E7_2]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E17_1]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E23_2]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E29_2]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E35_1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E39_1]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Share US Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct Locations” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Average Chats per Month” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “St. Average Handle Time (Min)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, Pre” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Treated, Post” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
