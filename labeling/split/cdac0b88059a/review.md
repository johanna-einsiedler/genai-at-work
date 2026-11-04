# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-11-04 01:03 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 162,684 input and 75,613 output tokens, about $1.23. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chats | Agents answer technical support questions from small business owners via a chat interface. | 5,179 customer support agents | p. 2 ✓ “In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without AI assistance | Agents perform their job without access to the generative AI tool. | Customer support agents | 3523 | p. 53 ✗ “3,523” | p. 13 ✓ “Table 1 provides details on sample characteristics, divided into three groups: agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre”), and post-AI observations (“treated, post”).” |
| T1 | T1 |  |  | With AI assistance | Agents have access to a generative AI system that provides real-time suggestions for how to respond and links to internal technical documentation. | Customer support agents | 1636 | p. 53 ✗ “1,636” | p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents. Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions per hour | chats per hour | up | performance | throughput | productivity_time | worker | calculated by dividing successfully resolved chats by hours worked | p. 14 ✓ “Our primary measure of productivity is resolutions per hour (RPH), the number of chats a worker is able to successfully resolve per hour.” |
| O2 | Average handle time | minutes | down | performance | duration | productivity_time | worker | timer in chat software tracking the average duration of customer chats | p. 14 ✓ ““average handle time,” the average time an agent takes to finish a chat” |
| O3 | Chats per hour | chats per hour | up | performance | throughput | productivity_time | worker | calculated from chat logs incorporating multitasking | p. 14 ✓ “the number of conversations they are able to handle per hour (accounting for multiple simultaneous conversations)” |
| O4 | Resolution rate | share of chats | up | performance | pass_rate | productivity_quality | output | firm tracking of whether the chat was successfully resolved | p. 14 ✓ ““resolution rate,” the share of conversations that the agent successfully resolves” |
| O5 | Customer satisfaction (NPS) | score | up | subjective |  | productivity_quality | recipient | post-call customer surveys | p. 14 ✓ ““net promoter score,” (customer satisfaction), which is calculated by randomly surveying customers after a chat and calculating the percentage of customers who would recommend an agent minus the percentage who would not.” |
| O6 | Customer sentiment | index score (-1 to 1) | up | subjective |  | secondary_outcome | recipient | sentiment analysis using SiEBERT LLM on customer text | p. 27 ✓ “agent and customer text. We then aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment for each agent-year-month” |
| O7 | Agent sentiment | index score (-1 to 1) | up | subjective |  | secondary_outcome | worker | sentiment analysis using SiEBERT LLM on agent text | p. 27 ✓ “agent and customer text. We then aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment for each agent-year-month” |
| O8 | Chat escalation | share of chats | down | behaviour |  | other | worker | text analysis of chats for requests to speak to a manager | p. 27 ✓ “The outcome variable we focus on is the share of an agent’s chats in which a customer requests to speak to a manager or supervisor, aggregated to the year-month level.” |
| O9 | Worker attrition | likelihood | down | labour_market |  | employment_hiring | worker | firm employment records | p. 28 ✓ “For this analysis, we compare attrition rates among treated agents to those of untreated agents with the same tenure.” |
| O10 | AI adherence | share of recommendations | neutral | behaviour |  | adoption_usage | worker | share of AI recommendations followed, identified by clicking to copy or typing similar text | p. 20 ✓ “We measure “adherence” starting at the chat level, using the share of AI recommendations that each agent follows. Our AI firm codes agents as having adhered to a recommendation if they either click to copy the suggested AI text or if they self-input something very similar.” |
| O11 | Within-worker textual change | cosine similarity | neutral | behaviour |  | other | output | cosine similarity of conversational text embeddings using all-MiniLM-L6-v2 | p. 24 ✓ “Once we create an embedding for each conversation, we can compare the similarity of conversations by looking at the cosine similarities of their associated vectors” |
| O12 | Text similarity between high- and low-skill workers | cosine similarity | up | performance | dispersion | performance_dispersion | output | cosine similarity of conversational text embeddings using all-MiniLM-L6-v2 | p. 25 ✓ “Figure 14 considers whether individual level changes in communication lead low- and high-skill workers to sound more alike. To examine this, we plot the cosine similarity between high- and low-skill agents” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | post-deployment | ai_vs_no_ai | itt | Table 2, Figure 3, Table A.1, Figure A.3 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for full sample, at post-deployment | p. 16 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour” |
| E2 | T1 | T1 vs C | O2 | full sample | post-deployment | ai_vs_no_ai | itt | Table 3, Figure 4 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E3 | T1 | T1 vs C | O3 | full sample | post-deployment | ai_vs_no_ai | itt | Table 3, Figure 4 | In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for full sample, at post-deployment | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E4 | T1 | T1 vs C | O4 | full sample | post-deployment | ai_vs_no_ai | itt | Table 3, Figure 4 | In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for full sample, at post-deployment | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E5 | T1 | T1 vs C | O5 | full sample | post-deployment | ai_vs_no_ai | itt | Table 3, Figure 4 | In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for full sample, at post-deployment | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E6 | T1 | T1 vs C | O6 | full sample | post-deployment | ai_vs_no_ai | itt | Table 4, Figure 15 | In Customer support chats, With AI assistance versus Without AI assistance on Customer sentiment, for full sample, at post-deployment | p. 27 ✓ “Column 1 of Table4, access to AI improves the mean customer sentiments” |
| E7 | T1 | T1 vs C | O7 | full sample | post-deployment | ai_vs_no_ai | itt | Table 4, Figure 15 | In Customer support chats, With AI assistance versus Without AI assistance on Agent sentiment, for full sample, at post-deployment | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |
| E8 | T1 | T1 vs C | O8 | full sample | post-deployment | ai_vs_no_ai | itt | Figure 16 | In Customer support chats, With AI assistance versus Without AI assistance on Chat escalation, for full sample, at post-deployment | p. 27 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E9 | T1 | T1 vs C | O1 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 1 (lowest), at post-deployment | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E10 | T1 | T1 vs C | O1 | pre-AI skill quintile 2 | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 2, at post-deployment | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E11 | T1 | T1 vs C | O1 | pre-AI skill quintile 3 | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 3, at post-deployment | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E12 | T1 | T1 vs C | O1 | pre-AI skill quintile 4 | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 4, at post-deployment | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E13 | T1 | T1 vs C | O1 | pre-AI skill quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 5 (highest), at post-deployment | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E14 | T1 | T1 vs C | O2 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for pre-AI skill quintile 1 (lowest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E15 | T1 | T1 vs C | O3 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for pre-AI skill quintile 1 (lowest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E16 | T1 | T1 vs C | O4 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for pre-AI skill quintile 1 (lowest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E17 | T1 | T1 vs C | O5 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for pre-AI skill quintile 1 (lowest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E18 | T1 | T1 vs C | O2 | pre-AI skill quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for pre-AI skill quintile 5 (highest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E19 | T1 | T1 vs C | O3 | pre-AI skill quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for pre-AI skill quintile 5 (highest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E20 | T1 | T1 vs C | O4 | pre-AI skill quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for pre-AI skill quintile 5 (highest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E21 | T1 | T1 vs C | O5 | pre-AI skill quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 6 | In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for pre-AI skill quintile 5 (highest), at post-deployment | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E22 | T1 | T1 vs C | O1 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 0 months tenure, at post-deployment | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E23 | T1 | T1 vs C | O1 | 1-2 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 1-2 months tenure, at post-deployment | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E24 | T1 | T1 vs C | O1 | 3-6 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 3-6 months tenure, at post-deployment | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E25 | T1 | T1 vs C | O1 | 7-12 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 7-12 months tenure, at post-deployment | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E26 | T1 | T1 vs C | O1 | >12 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 5 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for >12 months tenure, at post-deployment | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E27 | T1 | T1 vs C | O2 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for 0 months tenure, at post-deployment | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| E28 | T1 | T1 vs C | O3 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for 0 months tenure, at post-deployment | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| E29 | T1 | T1 vs C | O4 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for 0 months tenure, at post-deployment | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| E30 | T1 | T1 vs C | O5 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 7 | In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for 0 months tenure, at post-deployment | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes.” |
| E31 | T1 | T1 vs C | O1 | full sample | months of tenure | ai_vs_no_ai | itt | Figure 8 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for full sample, at months of tenure | p. 19 ✓ “groups: agents who never receive access to the AI model (“never treated”), those who have access from the time they join the firm (“always treated”), and those who receive access in their fifth month” |
| E32 | T1 | T1 vs C | O2 | full sample | months of tenure | ai_vs_no_ai | itt | Figure A.4 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at months of tenure | p. 19 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes.” |
| E33 | T1 | T1 vs C | O1 | initial adherence quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 9 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 1 (lowest), at post-deployment | p. 20 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E34 | T1 | T1 vs C | O1 | initial adherence quintile 5 (highest) | post-deployment | ai_vs_no_ai | itt | Figure 9 | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 5 (highest), at post-deployment | p. 20 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E35 | T1 | T1 vs C | O2 | initial adherence quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure A.5 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for initial adherence quintile 1 (lowest), at post-deployment | p. 21 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures.” |
| E36 | T1 | T1 vs C | O10 | low initial adherence tercile | months 0 to 5 post-deployment | none | not_applicable | Figure 10, Figure A.6 | In Customer support chats, With AI assistance versus Without AI assistance on AI adherence, for low initial adherence tercile, at months 0 to 5 post-deployment | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E37 | T1 | T1 vs C | O2 | full sample | post-deployment non-outage periods | ai_vs_no_ai | itt | Figure 11 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment non-outage periods | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E38 | T1 | T1 vs C | O2 | full sample | post-deployment outage periods | ai_vs_no_ai | itt | Figure 11 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment outage periods | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E39 | T1 | T1 vs C | O2 | high initial adherence tercile | post-deployment outage periods | ai_vs_no_ai | itt | Figure 12 | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for high initial adherence tercile, at post-deployment outage periods | p. 23 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence, as described in Section 5.1.” |
| E40 | T1 | T1 vs C | O11 | full sample | post-deployment | ai_vs_no_ai | itt | Figure 13 | In Customer support chats, With AI assistance versus Without AI assistance on Within-worker textual change, for full sample, at post-deployment | p. 24 ✓ “Panel A of Figure 13 plots the cosine similarity associated with these comparisons, We find that textual similarity to the pre-AI window is stable in the weeks leading up to the AI roll-out and drops immediately following AI deployment.” |
| E41 | T1 | T1 vs C | O12 | full sample | post-deployment | ai_vs_no_ai | itt | Figure 14 | In Customer support chats, With AI assistance versus Without AI assistance on Text similarity between high- and low-skill workers, for full sample, at post-deployment | p. 25 ✓ “Figure 14 considers whether individual level changes in communication lead low- and high-skill workers to sound more alike.” |
| E42 | T1 | T1 vs C | O9 | 0 months tenure | post-deployment | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, With AI assistance versus Without AI assistance on Worker attrition, for 0 months tenure, at post-deployment | p. 28 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| E43 | T1 | T1 vs C | O9 | pre-AI skill quintile 1 (lowest) | post-deployment | ai_vs_no_ai | itt | Figure 17 | In Customer support chats, With AI assistance versus Without AI assistance on Worker attrition, for pre-AI skill quintile 1 (lowest), at post-deployment | p. 28 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |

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

*Notes:* Robust standard errors in parentheses *** pă0.01, ** pă0.05, * pă0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses *** pă0.01, ** pă0.05, * pă0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance. Post AI X Treated measures the impact of AI model deployment after deployment on treated agents for average handle time or average call duration, chats per hour, the number of chats an agent handles per hour, resolution rate, the share of technical support problems they can resolve and net promoter score (NPS), an estimate of customer satisfaction, and each metrics corresponding natural log equivalents. All specifications include agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses *** pă0.01, ** pă0.05, * pă0.10 Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment. All specifications include agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure, which account for differing likelihood of attrition by agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table A.1 (p. 67) — Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

Cells found on the page: 20/20 (table_cells).

|  | Point Estimate | Standard Error | Lower Bound 95% Confidence Interval | Upper Bound 95% Confidence Interval |
|---|---|---|---|---|
| TWFE-OLS | 0.137 | 0.014 | 0.108 | 0.165 |
| Borusyak-Jaravel-Spiess | 0.257 | 0.028 | 0.203 | 0.311 |
| Callaway-Sant’Anna | 0.239 | 0.025 | 0.189 | 0.289 |
| DeChaisemartin-D’Haultfoeuille | 0.116 | 0.021 | 0.075 | 0.156 |
| Sun-Abraham | 0.237 | 0.037 | 0.165 | 0.308 |

*Notes:* Notes: This table shows the impact of AI model deployment on the log of our main productivity outcome, resolutions per hour, using robust difference-in-differences estimators introduced inBorusyak et al.(2022), Callaway and Sant’Anna(2021), de Chaisemartin and D’Haultfœuille(2020) andSun and Abraham(2021). All regressions include agent level, chat-year fixed effects and controls for agent tenure. The standard errors are clustered at the agent level.

### Figure 1 (p. 36) — Sample AI Output

Shows sample AI-generated conversational suggestions for agents in the customer service chat interface.

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Shows density plots of raw productivity outcomes for pre-AI, post-AI, and never-AI agents.

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Plots event study regression coefficients tracking the change in resolutions per hour over months relative to AI deployment.

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Plots event study regression coefficients for average handle time, chats per hour, resolution rate, and customer satisfaction over time.

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Plots the differential impacts of AI deployment on resolutions per hour, segmented by agent skill quintiles and pre-AI tenure length.

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Plots effects of AI deployment on various secondary outcomes by baseline agent skill level.

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Plots effects of AI deployment on various secondary outcomes by baseline agent tenure.

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Shows how agent resolutions per hour evolve as a function of job tenure for different AI access cohorts.

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Shows the distribution of AI adherence and the heterogeneous effects of AI access depending on agent initial adherence to AI suggestions.

### Figure 10 (p. 45) — AI Adherence over Time

Plots how agent adherence to AI suggestions evolves over months post-deployment, split by initial adherence, tenure, and skill.

### Figure 11 (p. 46) — Productivity during AI System Outages

Plots event studies showing the effect of AI on chat duration during normal operating periods and periods experiencing software outages.

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Shows the effect of AI on chat duration during system outages, broken down by agents' initial rates of AI adherence.

### Figure 13 (p. 48) — Within Agent Textual Analysis

Plots within-person conversational text similarity over time and compares the magnitude of textual change post-AI for low- versus high-skill agents.

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Plots the average cosine text similarity comparing high- and low-skill workers' conversations with and without AI access.

### Figure 15 (p. 50) — Conversation Sentiment

Shows histograms and event study impacts for customer and agent conversational sentiment scores.

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Plots an event study of the change in the share of chats where customers request manager assistance following AI deployment.

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Shows the estimated effects of AI access on worker attrition likelihood segmented by baseline agent tenure and agent skill.

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Displays an example of the AI system recommending a link to internal technical documentation in the chat window.

### Figure A.2 (p. 59) — Deployment Timeline

Shows the cumulative share of agents onboarded to the AI system over the study period.

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Plots event study estimates of resolutions per hour using a variety of alternative dynamic difference-in-differences estimators.

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Shows how secondary productivity outcomes evolve by job tenure across different cohorts that gained AI access at different times.

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Plots effects of AI access on multiple secondary outcomes depending on the agent's initial AI adherence rate.

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Plots residualized AI adherence percentages over time post-deployment, adjusting for agent fixed effects.

### Figure A.7 (p. 64) — Sample AI Outage

Graphs the share of post-treatment chats lacking AI suggestions during a specific documented software outage.

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Plots the impact of AI deployment on average customer sentiment, broken down by agent tenure and agent productivity.

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Shows impacts on customer requests for manager assistance broken out by the agent's pre-AI skill and tenure.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Overall productivity increase from AI assistance
- p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Study sample size and setting
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Productivity effect in terms of resolved chats per hour
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity effect on less-skilled and less-experienced workers
- p. 4 ✓ “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” — Impact of AI on new agent performance convergence
- p. 6 ✓ “Peng et al. (2023b) recruit software engineers for a specific coding task (writing an HTTP server in JavaScript) and show that those given access to GitHub Copilot complete this task twice as quickly.” — Prior evidence on AI assistance increasing coding speed
- p. 8 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Industry contact center turnover rates and costs
- p. 8 ✓ “To address these workforce challenges, the average supervisor spends at least 20 hours per week coaching agents with lower performance (Berg et al.,2018).” — Time spent by supervisors coaching lower performing agents
- p. 9 ✓ “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Average support session length
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Details on initial randomized pilot deployment
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total dataset size of chats and agents
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Sample size in the post-AI adoption period
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Geographic location of agents in the sample
- p. 14 ✓ “Panel A of Figure 2 and Table1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Baseline and post-treatment resolutions per hour
- p. 14 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Pre-treatment baseline resolutions per hour comparison
- p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Increase in resolutions per hour controlling for time and location
- p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Increase in resolutions per hour controlling for agent and tenure fixed effects
- p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average chat handle time
- p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in chats handled per hour
- p. 14 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in chats handled per hour relative to baseline
- p. 14 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Impact of AI on chat resolution rates
- p. 17 ✓ “This effect is economically modest, given a high baseline resolution rate of 82%; we interpret this as evidence that improvements in chat handling do not come at the expense of problem solving on average.” — Baseline chat resolution rate contextualizing the impact
- p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity gains for workers in the lowest skill quintile
- p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity gains for the least experienced agents
- p. 17 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Initial productivity for new agents
- p. 17 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity improvement over time for never-treated agents
- p. 17 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity improvement curve for always-treated agents
- p. 17 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence rate to AI recommendations
- p. 18 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Average AI adherence rate and its interquartile range
- p. 18 ✓ “In fact, the share of recommendations followed is similar to the share of other publicly reported numbers for generative AI tools; a study of GitHub Copilot reports that individual developers use 27% to 46% of code recommendations (Zhao,2023).” — Comparative adherence rates from a GitHub Copilot study
- p. 18 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains mapped by agent AI adherence levels
- p. 19 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Growth in compliance over time for initially non-compliant agents
- p. 19 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial differences in AI adherence across agent tenure lengths
- p. 20 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Baseline rate of chats functioning without AI recommendations
- p. 21 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Reduction in chat duration from AI usage
- p. 21 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Estimated declines in chat duration during AI outage periods
- p. 22 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of0.68 in our model.” — Example showing the cosine similarity metric in the text model
- p. 23 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access to AI assistance.” — Baseline textual similarity between high- and low-productivity workers without AI
- p. 23 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Increase in cross-skill group textual similarity induced by AI
- p. 25 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Baseline mean for customer sentiment scores
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Baseline mean for agent sentiment scores
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Increase in average customer sentiment following AI access
- p. 25 ✓ “Column 2 of Table4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Increase in average agent sentiment following AI access
- p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Effect of AI access on escalations via customer requests for managers
- p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Decline in attrition rates for newer agents following AI deployment

## c. The estimates mapped to the estimands

### E1 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_C1 | robustness | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Year Month FE, Location FE |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | resolutions per hour | 0.0542 |  |  | *** |  | agent location | p. 54 ✗ “0.468***” | p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| E1_T2_C2 | robustness | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | resolutions per hour | 0.052 |  |  | *** |  | agent location | p. 54 ✗ “0.371***” |  |
| E1_T2_C3 | supporting | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | resolutions per hour | 0.0498 |  |  | *** |  | agent location | p. 54 ✗ “0.301***” | p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| E1_T2_C4 | robustness | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Log, Year Month FE, Location FE |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✗ “0.221***” |  |
| E1_T2_C5 | robustness | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✗ “0.180***” |  |
| E1_T2_C6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE, Agent Tenure FE |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✗ “0.138***” | p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” |
| E1_TA1_R1 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✗ “0.137” |  |
| E1_TA1_R2 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✗ “0.257” |  |
| E1_TA1_R3 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✗ “0.239” |  |
| E1_TA1_R4 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D’Haultfoeuille |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✗ “0.116” |  |
| E1_TA1_R5 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✗ “0.237” |  |

*Why E1_T2_C6 is the main estimate:* The preferred specification cited in the abstract as the main productivity effect (14%).

### E2 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T3_C1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✗ “-3.750***” | p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” |
| E2_T3_C5 | supporting | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE, Agent Tenure FE |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✗ “-0.0851***” |  |

*Why E2_T3_C1 is the main estimate:* This is the primary specification for average handle time cited directly in the text.

### E3 — In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T3_C2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats per hour | 0.0363 |  |  | *** |  | agent location | p. 55 ✗ “0.366***” | p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E3_T3_C6 | supporting | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE, Agent Tenure FE |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✗ “0.149***” |  |

*Why E3_T3_C2 is the main estimate:* Cited in text for chats per hour.

### E4 — In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T3_C3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share of chats | 0.00717 |  |  | * |  | agent location | p. 55 ✗ “0.0128*” | p. 14 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| E4_T3_C7 | supporting | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE, Agent Tenure FE |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✗ “0.00973*” |  |

*Why E4_T3_C3 is the main estimate:* Cited in text for resolution rates.

### E5 — In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T3_C4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | score | 0.66 |  |  |  |  | agent location | p. 55 ✗ “-0.128” |  |
| E5_T3_C8 | supporting | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Log, Year Month FE, Location FE, Agent FE, Agent Tenure FE |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✗ “-0.000406” |  |

*Why E5_T3_C4 is the main estimate:* Primary estimate provided for the net promoter score.

### E6 — In Customer support chats, With AI assistance versus Without AI assistance on Customer sentiment, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T4_C1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | index score | 0.0133 |  |  | *** |  | agent location | p. 56 ✗ “0.177***” | p. 25 ✓ “This effect is economically large: according to Column 1 of Table4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why E6_T4_C1 is the main estimate:* Primary estimate provided for customer sentiment in main text table.

### E7 — In Customer support chats, With AI assistance versus Without AI assistance on Agent sentiment, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T4_C2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Year Month FE, Location FE, Agent FE, Agent Tenure FE |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | index score | 0.00315 |  |  | *** |  | agent location | p. 56 ✗ “0.0198***” | p. 25 ✓ “Column 2 of Table4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why E7_T4_C2 is the main estimate:* Primary estimate provided for agent sentiment in main text table.

### E8 — In Customer support chats, With AI assistance versus Without AI assistance on Chat escalation, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Text_1 | main | text | Event study |  |  |  |  |  |  |  | 25% | -25 | percent_change | percent |  |  |  |  |  |  | p. 26 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |  |

*Why E8_Text_1 is the main estimate:* Only quantitative estimate provided for this estimand.

### E9 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 1 (lowest), at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Text_1 | main | text | Difference-in-differences for lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why E9_Text_1 is the main estimate:* Only numerical estimate provided for the lowest skill quintile subgroup.

### E10 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 2, at post-deployment

*No estimate mapped.*

### E11 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 3, at post-deployment

*No estimate mapped.*

### E12 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 4, at post-deployment

*No estimate mapped.*

### E13 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill quintile 5 (highest), at post-deployment

*No estimate mapped.*

### E14 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for pre-AI skill quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### E15 — In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for pre-AI skill quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### E16 — In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for pre-AI skill quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### E17 — In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for pre-AI skill quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### E18 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for pre-AI skill quintile 5 (highest), at post-deployment

*No estimate mapped.*

### E19 — In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for pre-AI skill quintile 5 (highest), at post-deployment

*No estimate mapped.*

### E20 — In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for pre-AI skill quintile 5 (highest), at post-deployment

*No estimate mapped.*

### E21 — In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for pre-AI skill quintile 5 (highest), at post-deployment

*No estimate mapped.*

### E22 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 0 months tenure, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_Text_1 | main | text | Difference-in-differences for least experienced agents |  |  |  |  |  |  |  | .38 | 0.38 | difference_in_differences | log points |  |  |  |  |  |  | p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why E22_Text_1 is the main estimate:* Only numerical estimate provided for the 0 months tenure subgroup.

### E23 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 1-2 months tenure, at post-deployment

*No estimate mapped.*

### E24 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 3-6 months tenure, at post-deployment

*No estimate mapped.*

### E25 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 7-12 months tenure, at post-deployment

*No estimate mapped.*

### E26 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for >12 months tenure, at post-deployment

*No estimate mapped.*

### E27 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for 0 months tenure, at post-deployment

*No estimate mapped.*

### E28 — In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for 0 months tenure, at post-deployment

*No estimate mapped.*

### E29 — In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for 0 months tenure, at post-deployment

*No estimate mapped.*

### E30 — In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for 0 months tenure, at post-deployment

*No estimate mapped.*

### E31 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for full sample, at months of tenure

*No estimate mapped.*

### E32 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at months of tenure

*No estimate mapped.*

### E33 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 1 (lowest), at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_Text_1 | main | text | Difference-in-differences for lowest initial adherence quintile |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 18 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity” |  |

*Why E33_Text_1 is the main estimate:* Only numerical estimate provided for the lowest initial adherence quintile.

### E34 — In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 5 (highest), at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_Text_1 | main | text | Difference-in-differences for highest initial adherence quintile |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 18 ✓ “but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why E34_Text_1 is the main estimate:* Only numerical estimate provided for the highest initial adherence quintile.

### E35 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for initial adherence quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### E36 — In Customer support chats, With AI assistance versus Without AI assistance on AI adherence, for low initial adherence tercile, at months 0 to 5 post-deployment

*No estimate mapped.*

### E37 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment non-outage periods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_Text_1 | main | text | Chat level analysis for non-outage periods |  |  |  |  |  |  |  | 10% to 15% | -12.5 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” |  |

*Why E37_Text_1 is the main estimate:* Only numerical estimate provided for post-deployment non-outage periods.

### E38 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment outage periods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_Text_1 | main | text | Chat level analysis for outage periods |  |  |  |  |  |  |  | 15% to 25% | -20 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” |  |

*Why E38_Text_1 is the main estimate:* Only numerical estimate provided for post-deployment outage periods.

### E39 — In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for high initial adherence tercile, at post-deployment outage periods

*No estimate mapped.*

### E40 — In Customer support chats, With AI assistance versus Without AI assistance on Within-worker textual change, for full sample, at post-deployment

*No estimate mapped.*

### E41 — In Customer support chats, With AI assistance versus Without AI assistance on Text similarity between high- and low-skill workers, for full sample, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_Text_1 | main | text | Mean text similarity comparison |  | 0.55 |  |  | 0.61 |  |  | 0.06 | 0.06 | mean_difference | cosine similarity |  |  |  |  |  |  | p. 23 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” |  |

*Why E41_Text_1 is the main estimate:* Only quantitative estimate provided for the text similarity gap.

### E42 — In Customer support chats, With AI assistance versus Without AI assistance on Worker attrition, for 0 months tenure, at post-deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_Text_1 | main | text | Difference-in-differences for new agents attrition |  | 25 |  |  |  |  |  | 10 percentage points | -10 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why E42_Text_1 is the main estimate:* Only numerical estimate provided for the attrition rate of new agents.

### E43 — In Customer support chats, With AI assistance versus Without AI assistance on Worker attrition, for pre-AI skill quintile 1 (lowest), at post-deployment

*No estimate mapped.*

### Estimands without a number

- E10: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E11: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E12: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E13: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E14: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E15: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E16: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E17: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E18: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E19: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E20: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E21: Displayed in Figure 6 but no specific numerical point estimate is reported in text or tables.
- E23: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E24: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E25: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E26: Displayed in Figure 5 but no specific numerical point estimate is reported in text or tables.
- E27: Displayed in Figure 7 but no specific numerical point estimate is reported in text or tables.
- E28: Displayed in Figure 7 but no specific numerical point estimate is reported in text or tables.
- E29: Displayed in Figure 7 but no specific numerical point estimate is reported in text or tables.
- E30: Displayed in Figure 7 but no specific numerical point estimate is reported in text or tables.
- E31: Displayed in Figure 8 but no specific numerical point estimate is reported in text or tables.
- E32: Displayed in Figure A.4 but no specific numerical point estimate is reported in text or tables.
- E35: Displayed in Figure A.5 but no specific numerical point estimate is reported in text or tables.
- E36: Displayed in Figure 10 and A.6 showing time trends of adherence, but no specific A1 vs C numerical point estimate is provided.
- E39: Displayed in Figure 12 but no specific numerical point estimate is reported in text or tables.
- E40: Displayed in Figure 13 but no specific difference-in-differences point estimate is reported in text or tables.
- E43: Displayed in Figure 17 but no specific numerical point estimate is reported in text or tables.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row 'Ever Treated', columns (1) and (4): Baseline difference in productivity between ever treated and never treated agents.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2020 (p. 11 ✓) |
| period_start_month | null |
| period_end_year | 2021 (p. 11 ✓) |
| period_end_month | null |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" (p. 2 ✗) |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes a staggered rollout of an AI assistant across customer support agents at a software firm." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chats" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Agents answer technical support questions from small business owners." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "Customer support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "Agents perform their job without access to the generative AI tool." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With AI assistance" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Customer support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 53 ✓) |
| arm_description | "Agents have access to a generative AI system that provides real-time suggestions for how to respond and links to internal technical documentation." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 4 ✓) |
| ai_role | "other" [proposed: real_time_suggestions] (p. 4 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 46 result row(s) (16 reference-arm rows, 31 marked main). Quotes found: 119/121.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour | full sample | post-deployment | reference |  |  | 2.121 |  |  |  |  | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | supporting |  |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Resolutions per hour | full sample | post-deployment | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average handle time | full sample | post-deployment | reference | ✓ |  | 40.65 |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time | full sample | post-deployment | main | ✓ |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average handle time | full sample | post-deployment | supporting |  |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Chats per hour | full sample | post-deployment | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample | post-deployment | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample | post-deployment | supporting |  |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution rate | full sample | post-deployment | reference | ✓ |  | 0.821 |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample | post-deployment | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution rate | full sample | post-deployment | supporting |  |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Customer satisfaction (NPS) | full sample | post-deployment | reference | ✓ |  | 79.58 |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer satisfaction (NPS) | full sample | post-deployment | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer satisfaction (NPS) | full sample | post-deployment | supporting |  |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Customer sentiment | full sample | post-deployment | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Customer sentiment | full sample | post-deployment | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Agent sentiment | full sample | post-deployment | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Agent sentiment | full sample | post-deployment | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Chat escalation | full sample | post-deployment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat escalation | full sample | post-deployment | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | C |  | Resolutions per hour | pre-AI skill quintile 1 (lowest) | post-deployment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | pre-AI skill quintile 1 (lowest) | post-deployment | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Resolutions per hour | 0 months tenure | post-deployment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | 0 months tenure | post-deployment | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | C |  | Resolutions per hour | initial adherence quintile 1 (lowest) | post-deployment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | initial adherence quintile 1 (lowest) | post-deployment | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Resolutions per hour | initial adherence quintile 5 (highest) | post-deployment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | initial adherence quintile 5 (highest) | post-deployment | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | C |  | Average handle time | full sample | post-deployment non-outage periods | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average handle time | full sample | post-deployment non-outage periods | main | ✓ |  |  |  | 10% to 15% |  |  | text |
| T1 | C |  | Average handle time | full sample | post-deployment outage periods | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average handle time | full sample | post-deployment outage periods | main | ✓ |  |  |  | 15% to 25% |  |  | text |
| T1 | C |  | Text similarity between high- and low-skill workers | full sample | post-deployment | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Text similarity between high- and low-skill workers | full sample | post-deployment | main | ✓ |  | 0.61 |  | 0.06 |  |  | text |
| T1 | C |  | Worker attrition | 0 months tenure | post-deployment | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C | Worker attrition | 0 months tenure | post-deployment | main | ✓ |  |  |  | 10 percentage points |  |  | text |

### Checks: 17 failing, 57 warnings

- **fail** `study.preregistered` quote_not_found: quote not found in the PDF text (p. 2): "not_stated"
- **fail** `tasks[0].results[6].effect` quote_not_found: quote not found in the PDF text (p. 54): "0.138*** | We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number o"
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 40.65 does not appear in its quote
- **fail** `tasks[0].results[13].effect:se` number_not_in_quote: se = 0.476 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.0363 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.821 does not appear in its quote
- **fail** `tasks[0].results[19].effect:se` number_not_in_quote: se = 0.00717 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 79.58 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **fail** `tasks[0].results[39].effect:effect_value` number_not_in_quote: effect_value = -12.5 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = -20 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.06 does not appear in its quote
- **fail** `estimates[E37_Text_1]` effect_reported_mismatch: effect_value -12.5 is not in effect_reported “10% to 15%”
- **fail** `estimates[E38_Text_1]` effect_reported_mismatch: effect_value -20 is not in effect_reported “15% to 25%”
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
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 12578 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.66 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[29].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `estimates[E1_T2_C1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E1_T2_C2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E1_T2_C3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E2_T3_C1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E3_T3_C2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E4_T3_C3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E5_T3_C4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E6_T4_C1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[E7_T4_C2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 10 of 12
- estimands: 18 in both runs, 25 only here, 11 only in r2
- estimates: 9 stable, 16 with a differing field, 5 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/13, tasks 4/4, arms 11/16

Disagreements:

- `tasks[0].arms[0].control_type`: the runs give 'no_ai_prior' and 'no_ai_concurrent'
- `tasks[0].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[0].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[0].arms[1].ai_model`: the runs give 'Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI' and 'a recent version of the Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI'
- `tasks[0].arms[1].ai_role`: the runs give 'other' and 'ai_advice'
- `tasks[0].results[1]`: estimate E1_T2_C1: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[2]`: estimate E1_T2_C2: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[3]`: estimate E1_T2_C3: run r2 gives mean_ref=None
- `tasks[0].results[4]`: estimate E1_T2_C4: run r2 gives role=supporting
- `tasks[0].results[5]`: estimate E1_T2_C5: run r2 gives role=supporting
- `tasks[0].results[13]`: estimate E2_T3_C1: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[14]`: estimate E2_T3_C5: run r2 gives role=main
- `tasks[0].results[16]`: estimate E3_T3_C2: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[17]`: estimate E3_T3_C6: run r2 gives role=main
- `tasks[0].results[19]`: estimate E4_T3_C3: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[20]`: estimate E4_T3_C7: run r2 gives role=main
- `tasks[0].results[22]`: estimate E5_T3_C4: run r2 gives mean_ref=None, role=supporting
- `tasks[0].results[23]`: estimate E5_T3_C8: run r2 gives role=main
- `tasks[0].results[25]`: estimate E6_T4_C1: run r2 gives mean_ref=None
- `tasks[0].results[27]`: estimate E7_T4_C2: run r2 gives mean_ref=None
- `tasks[0].results[45]`: estimate E42_Text_1: run r2 gives mean_ref=None
