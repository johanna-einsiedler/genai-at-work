# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-10-27 23:18 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 159,206 input and 81,051 output tokens, about $1.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Technical support chat resolution | Answering technical support questions from small business owners using a chat interface. | 5,179 customer support agents | p. 2 ✓ “we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | No AI access | No access to the generative AI tool. | Customer support agents | 3523 | p. 53 ✓ “never treated... 3,523” | p. 13 ✓ “agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre”)” |
| T1 | T1 |  |  | AI access | Access to a generative AI-based conversational assistant providing real-time response suggestions and technical documentation links. | Customer support agents | 1636 | p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” | p. 12 ✓ “The AI system we study combines a recent version of GPT with additional ML algorithms... generates two main types of output: 1) real-time suggestions for how agents should respond to customers and 2) links to the data firm’s internal documentation” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O_RPH | Resolutions per Hour | chats | up | productivity_volume | performance | worker | the number of customer issues they are able to resolve per hour | p. 14 ✓ “Our primary measure of productivity is resolutions per hour (RPH)” |
| O_LogRPH | Log(Resolutions per Hour) | log chats | up | productivity_volume | performance | worker | natural log of the number of issues resolved per hour | p. 16 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| O_AHT | Average Handle Time | minutes | down | productivity_time | performance | worker | the average time an agent takes to finish a chat | p. 14 ✓ “average handle time (AHT)... the average time an agent takes to finish a chat” |
| O_LogAHT | Log(Average Handle Time) | log minutes | down | productivity_time | performance | worker | natural log of the average time an agent takes to finish a chat | p. 17 ✓ “average handle time ... Columns 5 through 8 report these results for logged outcomes.” |
| O_CPH | Chats per Hour | chats | up | productivity_volume | performance | worker | the number of conversations they are able to handle per hour | p. 14 ✓ “chats per hour (CPH)... the number of conversations they are able to handle per hour” |
| O_LogCPH | Log(Chats per Hour) | log chats | up | productivity_volume | performance | worker | natural log of the number of conversations they are able to handle per hour | p. 17 ✓ “chats per hour ... Columns 5 through 8 report these results for logged outcomes.” |
| O_RR | Resolution Rate | share | up | productivity_quality | performance | worker | the share of conversations that the agent successfully resolves | p. 14 ✓ “resolution rate (RR)... the share of conversations that the agent successfully resolves” |
| O_LogRR | Log(Resolution Rate) | log share | up | productivity_quality | performance | worker | natural log of the share of conversations that the agent successfully resolves | p. 17 ✓ “resolution rate ... Columns 5 through 8 report these results for logged outcomes.” |
| O_NPS | Customer Satisfaction (NPS) | score | up | productivity_quality | subjective | recipient | percentage of customers who would recommend an agent minus the percentage who would not | p. 14 ✓ “net promoter score (NPS), which is collected by the firm from post-call customer surveys.” |
| O_LogNPS | Log(Customer Satisfaction) | log score | up | productivity_quality | subjective | recipient | natural log of the percentage of customers who would recommend an agent minus the percentage who would not | p. 17 ✓ “net promoter score ... Columns 5 through 8 report these results for logged outcomes.” |
| O_CustSent | Mean Customer Sentiment | score | up | secondary_outcome | behaviour | recipient | affective nature of customer text, using sentiment analysis (SiEBERT) | p. 26 ✓ “we attempt to capture the affective nature of both agent and customer text, using sentiment analysis” |
| O_AgentSent | Mean Agent Sentiment | score | up | secondary_outcome | behaviour | worker | affective nature of agent text, using sentiment analysis (SiEBERT) | p. 26 ✓ “we attempt to capture the affective nature of both agent and customer text, using sentiment analysis” |
| O_Escalation | Chat Escalation | share | down | secondary_outcome | behaviour | recipient | the share of an agent’s chats in which a customer requests to speak to a manager or supervisor | p. 27 ✓ “The outcome variable we focus on is the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O_Attrition | Worker Attrition | likelihood | down | employment_hiring | labour_market | worker | attrition rates among treated agents compared to untreated agents with the same tenure | p. 28 ✓ “we compare attrition rates among treated agents to those of untreated agents with the same tenure” |
| O_CallDurationOutage | Log(Call Duration) | log minutes | down | productivity_time | learning | worker | duration of individual chats during periods in which a significant fraction of chats are impacted by outages | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods... on chat duration” |
| O_TextSimWithin | Within-Person Textual Similarity | cosine similarity | neutral | task_shift | behaviour | worker | cosine similarity of conversational embeddings compared to pre-AI window | p. 24 ✗ “within-person changes in communication... We find that textual similarity to the pre-AI window is stable... and drops immediately following AI deployment.” |
| O_TextSimChange | Within-Person Textual Change | difference | neutral | task_shift | behaviour | worker | average difference between an agent's pre-AI corpus of chat messages and post-AI corpus | p. 48 ✓ “average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus” |
| O_TextSimAcross | Text Similarity Between Low-Skill and High-Skill Workers | cosine similarity | neutral | output_diversity | behaviour | worker | cosine similarity between high- and low-skill agents at specific moments in calendar time | p. 49 ✓ “average text similarity between the top and bottom quintile of agents” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_RPH | full sample |  | ai_vs_no_ai | itt | Table 2 | In Technical support chat resolution, AI access versus No AI access on Resolutions per Hour, for full sample. | p. 16 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour” |
| E2 | T1 | T1 vs C | O_LogRPH | full sample |  | ai_vs_no_ai | itt | Table 2, Table A.1 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for full sample. | p. 16 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| E3 | T1 | T1 vs C | O_AHT | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Average Handle Time, for full sample. | p. 16 ✓ “In Table 3, we report additional results using our preferred specification... Column 1 documents a 3.8 minute decrease in the average duration” |
| E4 | T1 | T1 vs C | O_CPH | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Chats per Hour, for full sample. | p. 16 ✓ “Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E5 | T1 | T1 vs C | O_RR | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Resolution Rate, for full sample. | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates” |
| E6 | T1 | T1 vs C | O_NPS | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Customer Satisfaction (NPS), for full sample. | p. 17 ✓ “Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores” |
| E7 | T1 | T1 vs C | O_LogAHT | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for full sample. | p. 17 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E8 | T1 | T1 vs C | O_LogCPH | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for full sample. | p. 17 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E9 | T1 | T1 vs C | O_LogRR | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for full sample. | p. 17 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E10 | T1 | T1 vs C | O_LogNPS | full sample |  | ai_vs_no_ai | itt | Table 3 | In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for full sample. | p. 17 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E11 | T1 | T1 vs C | O_CustSent | full sample |  | ai_vs_no_ai | itt | Table 4 | In Technical support chat resolution, AI access versus No AI access on Mean Customer Sentiment, for full sample. | p. 27 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment. This effect is economically large” |
| E12 | T1 | T1 vs C | O_AgentSent | full sample |  | ai_vs_no_ai | itt | Table 4 | In Technical support chat resolution, AI access versus No AI access on Mean Agent Sentiment, for full sample. | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points” |
| E13 | T1 | T1 vs C | O_RPH | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 3, Figure A.3 | In Technical support chat resolution, AI access versus No AI access on Resolutions per Hour, for full sample, at by month to/from AI deployment. | p. 16 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH, in levels and logs.” |
| E14 | T1 | T1 vs C | O_LogRPH | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 3, Figure A.3 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for full sample, at by month to/from AI deployment. | p. 16 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH, in levels and logs.” |
| E15 | T1 | T1 vs C | O_LogAHT | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 4 | In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for full sample, at by month to/from AI deployment. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E16 | T1 | T1 vs C | O_LogCPH | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 4 | In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for full sample, at by month to/from AI deployment. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on ... chats per hour” |
| E17 | T1 | T1 vs C | O_LogRR | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 4 | In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for full sample, at by month to/from AI deployment. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes... and relatively flat patterns for resolution rate” |
| E18 | T1 | T1 vs C | O_LogNPS | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 4 | In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for full sample, at by month to/from AI deployment. | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes... and relatively flat patterns for ... customer satisfaction” |
| E19 | T1 | T1 vs C | O_CustSent | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 15 | In Technical support chat resolution, AI access versus No AI access on Mean Customer Sentiment, for full sample, at by month to/from AI deployment. | p. 27 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment.” |
| E20 | T1 | T1 vs C | O_AgentSent | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 15 | In Technical support chat resolution, AI access versus No AI access on Mean Agent Sentiment, for full sample, at by month to/from AI deployment. | p. 27 ✓ “In Panel D, we see no detectable effect for agent sentiment, which is already very high at baseline.” |
| E21 | T1 | T1 vs C | O_Escalation | full sample | by month to/from AI deployment | ai_vs_no_ai | itt | Figure 16 | In Technical support chat resolution, AI access versus No AI access on Chat Escalation, for full sample, at by month to/from AI deployment. | p. 27 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E22 | T1 | T1 vs C | O_LogRPH | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q1 (Lowest) agent skill. | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E23 | T1 | T1 vs C | O_LogRPH | Q2 agent skill |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q2 agent skill. | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E24 | T1 | T1 vs C | O_LogRPH | Q3 agent skill |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q3 agent skill. | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E25 | T1 | T1 vs C | O_LogRPH | Q4 agent skill |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q4 agent skill. | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E26 | T1 | T1 vs C | O_LogRPH | Q5 (Highest) agent skill |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q5 (Highest) agent skill. | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E27 | T1 | T1 vs C | O_LogRPH | 0 months tenure |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 0 months tenure. | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E28 | T1 | T1 vs C | O_LogRPH | 1-2 months tenure |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 1-2 months tenure. | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E29 | T1 | T1 vs C | O_LogRPH | 3-6 months tenure |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 3-6 months tenure. | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E30 | T1 | T1 vs C | O_LogRPH | 7-12 months tenure |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 7-12 months tenure. | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E31 | T1 | T1 vs C | O_LogRPH | >12 months tenure |  | ai_vs_no_ai | itt | Figure 5 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for >12 months tenure. | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E32 | T1 | T1 vs C | O_LogAHT | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 6 | In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for Q1 (Lowest) agent skill. | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E33 | T1 | T1 vs C | O_LogCPH | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 6 | In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for Q1 (Lowest) agent skill. | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E34 | T1 | T1 vs C | O_LogRR | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 6 | In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for Q1 (Lowest) agent skill. | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E35 | T1 | T1 vs C | O_LogNPS | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 6 | In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for Q1 (Lowest) agent skill. | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E36 | T1 | T1 vs C | O_LogAHT | 0 months tenure |  | ai_vs_no_ai | itt | Figure 7 | In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for 0 months tenure. | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E37 | T1 | T1 vs C | O_LogCPH | 0 months tenure |  | ai_vs_no_ai | itt | Figure 7 | In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for 0 months tenure. | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E38 | T1 | T1 vs C | O_LogRR | 0 months tenure |  | ai_vs_no_ai | itt | Figure 7 | In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for 0 months tenure. | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E39 | T1 | T1 vs C | O_LogNPS | 0 months tenure |  | ai_vs_no_ai | itt | Figure 7 | In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for 0 months tenure. | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E40 | T1 | T1 vs C | O_LogRPH | Q1 (Low) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q1 (Low) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E41 | T1 | T1 vs C | O_LogRPH | Q5 (High) initial adherence |  | ai_vs_no_ai | itt | Figure 9 | In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q5 (High) initial adherence. | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E42 | T1 | T1 vs C | O_CallDurationOutage | Non-Outage Periods | by week to/from AI deployment | ai_vs_no_ai | itt | Figure 11 | In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Non-Outage Periods, at by week to/from AI deployment. | p. 21 ✓ “In Panel B, we use the same pre-treatment observations, but now restrict to post-adoption periods that are impacted by large outages.” |
| E43 | T1 | T1 vs C | O_CallDurationOutage | Outage Periods | by week to/from AI deployment | ai_vs_no_ai | itt | Figure 11 | In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Outage Periods, at by week to/from AI deployment. | p. 21 ✓ “In Panel B, we use the same pre-treatment observations, but now restrict to post-adoption periods that are impacted by large outages.” |
| E44 | T1 | T1 vs C | O_CallDurationOutage | High initial adherence (top tercile) | by week to/from AI deployment | ai_vs_no_ai | itt | Figure 12 | In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for High initial adherence (top tercile), at by week to/from AI deployment. | p. 21 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence” |
| E45 | T1 | T1 vs C | O_CallDurationOutage | Low initial adherence (bottom tercile) | by week to/from AI deployment | ai_vs_no_ai | itt | Figure 12 | In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Low initial adherence (bottom tercile), at by week to/from AI deployment. | p. 21 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence” |
| E46 | T1 | T1 vs C | O_TextSimWithin | full sample | by week to/from AI deployment | ai_vs_no_ai | itt | Figure 13 | In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Similarity, for full sample, at by week to/from AI deployment. | p. 22 ✓ “We find that textual similarity to the pre-AI window is stable in the weeks leading up to the AI roll-out and drops immediately following AI deployment.” |
| E47 | T1 | T1 vs C | O_TextSimChange | Low Skill |  | ai_vs_no_ai | itt | Figure 13 | In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Change, for Low Skill. | p. 23 ✓ “Next, Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E48 | T1 | T1 vs C | O_TextSimChange | High Skill |  | ai_vs_no_ai | itt | Figure 13 | In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Change, for High Skill. | p. 23 ✓ “Next, Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E49 | T1 | T1 vs C | O_TextSimAcross | full sample | by calendar month | ai_vs_no_ai | itt | Figure 14 | In Technical support chat resolution, AI access versus No AI access on Text Similarity Between Low-Skill and High-Skill Workers, for full sample, at by calendar month. | p. 23 ✓ “To examine this, we plot the cosine similarity between high- and low-skill agents at specific moments in calendar time, separately for workers with” |
| E50 | T1 | T1 vs C | O_Attrition | 0 months tenure |  | ai_vs_no_ai | itt | Figure 17 | In Technical support chat resolution, AI access versus No AI access on Worker Attrition, for 0 months tenure. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |
| E51 | T1 | T1 vs C | O_Attrition | Q1 (Lowest) agent skill |  | ai_vs_no_ai | itt | Figure 17 | In Technical support chat resolution, AI access versus No AI access on Worker Attrition, for Q1 (Lowest) agent skill. | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure while Panel B considers heterogeneity by agent skill.” |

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

*Notes:* This table shows conversations, agent characteristics and issue resolution rates, customer satisfaction and average call duration. The sample in Column 1 consists of all agents in our sample. Column 2 includes control agents who were never given access to the AI model. Column 3 and 4 present pre-and-post AI model deployment summary statistics for treated agents who were given access to the AI model. All data come from the firm’s internal software systems.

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

Shows sample suggestions of output generated by the AI model.

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Shows the distribution of various outcome measures.

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Plots event study of AI model deployment on resolutions per hour.

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Plots event study on additional outcomes such as average handle time and chats per hour.

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Plots impacts on resolutions per hour for different groups of agents.

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Plots impacts on measures of productivity and performance by pre-deployment worker skill.

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Plots impacts on measures of productivity and performance by pre-AI worker tenure.

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Plots the relationship between productivity and job tenure.

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Plots the distribution of AI adherence and its impact on resolutions per hour.

### Figure 10 (p. 45) — AI Adherence over Time

Plots the share of AI suggestions followed by agents over time.

### Figure 11 (p. 46) — Productivity during AI System Outages

Plots event studies of the impact of AI-assistance on chat times during outages.

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Plots event studies for the impact of AI system rollout of chat duration during outages.

### Figure 13 (p. 48) — Within Agent Textual Analysis

Plots average textual similarity before and after AI deployment.

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Plots the average text similarity between the top and bottom quintile of agents.

### Figure 15 (p. 50) — Conversation Sentiment

Plots the impact of AI model deployment on conversational sentiment.

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Reports the coefficients and 95% confidence intervals for the event study of AI model deployment on requests for manager assistance.

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Presents the results of the impact of AI model deployment on workers’ likelihood of attrition.

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Shows a sample technical documentation suggestion made by the AI.

### Figure A.2 (p. 59) — Deployment Timeline

Shows the share of agents deployed onto the AI system over the study period.

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Presents the effect of AI model deployment on resolutions per hour using a variety of robust dynamic difference-in-differences estimators.

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Plots the experience curves of three groups of agents over their tenure against five measures of productivity and performance.

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Plots the impact of AI model deployment on additional measures of performance by quintile of initial adherence.

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Plots the residualized percentage of AI suggestions followed by agents as a function of the number of months each agent has had access to the AI model.

### Figure A.7 (p. 64) — Sample AI Outage

Plots the share of post-treatment chats with no AI suggestions during a period of a documented software outage.

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Plots the impact of AI model deployment on the mean sentiment per conversation by agent tenure and ex-ante productivity.

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Shows the effects of AI on customer requests for manager assistance, by pre-AI agent skill and in by pre-AI agent tenure.

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity.
- p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Sample size of agents.
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Productivity impact.
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity impact on less-skilled workers.
- p. 11 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Initial pilot sample size.
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total sample size.
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Post-AI period sample size.
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Demographics of sample.
- p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Resolutions per hour.
- p. 14 ✓ “Some of this difference may be due to differences in the initial section: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Baseline productivity differences.
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Effect on resolutions per hour.
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Effect on RPH with controls.
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Effect on average chat duration.
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Effect on chats handled per hour.
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage effect on chats per hour.
- p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Effect on resolution rates.
- p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Effect on customer satisfaction.
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity impact by skill level.
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Impact on lowest-tenure workers.
- p. 19 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Starting resolution rate.
- p. 19 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Improvement in non-treated workers.
- p. 19 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Improvement in treated workers.
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Average adherence to AI suggestions.
- p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Returns to productivity by adherence level.
- p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Adherence rate for initially compliant.
- p. 21 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Change in adherence for less initially compliant.
- p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Adherence by worker tenure.
- p. 22 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Frequency of chats without recommendations.
- p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Decline in chat duration post-adoption.
- p. 23 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Chat duration decline during outages.
- p. 25 ✓ “Focusing on the blue dots, we see that the average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access to AI assistance.” — Baseline textual similarity across workers.
- p. 25 ✓ “The magnitude of this change—moving from 0.55 similarity to 0.61 similarity—may appear small, but given that the average within-person similarity for high-skill workers is around 0.67, this result suggests that AI assistance is associated with a substantial narrowing of language gaps.” — Change in textual similarity post-AI.
- p. 27 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Average customer sentiment.
- p. 27 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Average agent sentiment.
- p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Effect on customer sentiment.
- p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Effect on agent sentiment.
- p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Impact on customer escalation requests.
- p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Impact on worker attrition.

## c. The estimates mapped to the estimands

### E1 — In Technical support chat resolution, AI access versus No AI access on Resolutions per Hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_c1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Difference-in-differences with year-month and location fixed effects |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | chats | 0.0542 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| E1_T2_c2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Difference-in-differences with year-month, location, and agent fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | chats | 0.052 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| E1_T2_c3 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | chats | 0.0498 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |

*Why E1_T2_c3 is the main estimate:* The text states that columns 3 and 6 are their preferred specification.

### E2 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T2_c4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences with year-month and location fixed effects |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| E2_T2_c5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences with year-month, location, and agent fixed effects |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| E2_T2_c6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| E2_TA1_1 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS difference-in-differences estimator with agent level, chat-year, and agent tenure fixed effects |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✓ “TWFE-OLS \| 0.137 \| 0.014 \| 0.108 \| 0.165” |  |
| E2_TA1_2 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess difference-in-differences estimator with agent level, chat-year, and agent tenure fixed effects |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✓ “Borusyak-Jaravel-Spiess \| 0.257 \| 0.028 \| 0.203 \| 0.311” |  |
| E2_TA1_3 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant’Anna difference-in-differences estimator with agent level, chat-year, and agent tenure fixed effects |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✓ “Callaway-Sant’Anna \| 0.239 \| 0.025 \| 0.189 \| 0.289” |  |
| E2_TA1_4 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D’Haultfoeuille difference-in-differences estimator with agent level, chat-year, and agent tenure fixed effects |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille \| 0.116 \| 0.021 \| 0.075 \| 0.156” |  |
| E2_TA1_5 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham difference-in-differences estimator with agent level, chat-year, and agent tenure fixed effects |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✓ “Sun-Abraham \| 0.237 \| 0.037 \| 0.165 \| 0.308” |  |

*Why E2_T2_c6 is the main estimate:* The text states that columns 3 and 6 are their preferred specification.

### E3 — In Technical support chat resolution, AI access versus No AI access on Average Handle Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T3_c1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” |

*Why E3_T3_c1 is the main estimate:* Main table for additional outcomes.

### E4 — In Technical support chat resolution, AI access versus No AI access on Chats per Hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T3_c2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats | 0.0363 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |

*Why E4_T3_c2 is the main estimate:* Main table for additional outcomes.

### E5 — In Technical support chat resolution, AI access versus No AI access on Resolution Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T3_c3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |

*Why E5_T3_c3 is the main estimate:* Main table for additional outcomes.

### E6 — In Technical support chat resolution, AI access versus No AI access on Customer Satisfaction (NPS), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T3_c4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | difference_in_differences | points | 0.66 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |

*Why E6_T3_c4 is the main estimate:* Main table for additional outcomes.

### E7 — In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T3_c5 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why E7_T3_c5 is the main estimate:* Main table for additional outcomes.

### E8 — In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T3_c6 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why E8_T3_c6 is the main estimate:* Main table for additional outcomes.

### E9 — In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T3_c7 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why E9_T3_c7 is the main estimate:* Main table for additional outcomes.

### E10 — In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T3_c8 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why E10_T3_c8 is the main estimate:* Main table for additional outcomes.

### E11 — In Technical support chat resolution, AI access versus No AI access on Mean Customer Sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_T4_c1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | points | 0.0133 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 27 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why E11_T4_c1 is the main estimate:* Main table for sentiment outcomes.

### E12 — In Technical support chat resolution, AI access versus No AI access on Mean Agent Sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T4_c2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Difference-in-differences with year-month, location, agent, and agent tenure fixed effects |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | points | 0.00315 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 27 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why E12_T4_c2 is the main estimate:* Main table for sentiment outcomes.

### E13 — In Technical support chat resolution, AI access versus No AI access on Resolutions per Hour, for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E14 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E15 — In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E16 — In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E17 — In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E18 — In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E19 — In Technical support chat resolution, AI access versus No AI access on Mean Customer Sentiment, for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E20 — In Technical support chat resolution, AI access versus No AI access on Mean Agent Sentiment, for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E21 — In Technical support chat resolution, AI access versus No AI access on Chat Escalation, for full sample, at by month to/from AI deployment.

*No estimate mapped.*

### E22 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q1 (Lowest) agent skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_text | main | text | Difference-in-differences for lowest skill quintile, controlling for tenure |  |  |  |  |  |  |  |  | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why E22_text is the main estimate:* Only point estimate provided for this estimand, reported in the text referencing Figure 5.

### E23 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q2 agent skill.

*No estimate mapped.*

### E24 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q3 agent skill.

*No estimate mapped.*

### E25 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q4 agent skill.

*No estimate mapped.*

### E26 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q5 (Highest) agent skill.

*No estimate mapped.*

### E27 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 0 months tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_text | main | text | Difference-in-differences for agents with less than 1 month of tenure, controlling for skill |  |  |  |  |  |  |  |  | 0.38 | difference_in_differences | log points |  |  |  |  |  |  | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why E27_text is the main estimate:* Only point estimate provided for this estimand, reported in the text referencing Figure 5.

### E28 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 1-2 months tenure.

*No estimate mapped.*

### E29 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 3-6 months tenure.

*No estimate mapped.*

### E30 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for 7-12 months tenure.

*No estimate mapped.*

### E31 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for >12 months tenure.

*No estimate mapped.*

### E32 — In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for Q1 (Lowest) agent skill.

*No estimate mapped.*

### E33 — In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for Q1 (Lowest) agent skill.

*No estimate mapped.*

### E34 — In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for Q1 (Lowest) agent skill.

*No estimate mapped.*

### E35 — In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for Q1 (Lowest) agent skill.

*No estimate mapped.*

### E36 — In Technical support chat resolution, AI access versus No AI access on Log(Average Handle Time), for 0 months tenure.

*No estimate mapped.*

### E37 — In Technical support chat resolution, AI access versus No AI access on Log(Chats per Hour), for 0 months tenure.

*No estimate mapped.*

### E38 — In Technical support chat resolution, AI access versus No AI access on Log(Resolution Rate), for 0 months tenure.

*No estimate mapped.*

### E39 — In Technical support chat resolution, AI access versus No AI access on Log(Customer Satisfaction), for 0 months tenure.

*No estimate mapped.*

### E40 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q1 (Low) initial adherence.

*No estimate mapped.*

### E41 — In Technical support chat resolution, AI access versus No AI access on Log(Resolutions per Hour), for Q5 (High) initial adherence.

*No estimate mapped.*

### E42 — In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Non-Outage Periods, at by week to/from AI deployment.

*No estimate mapped.*

### E43 — In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Outage Periods, at by week to/from AI deployment.

*No estimate mapped.*

### E44 — In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for High initial adherence (top tercile), at by week to/from AI deployment.

*No estimate mapped.*

### E45 — In Technical support chat resolution, AI access versus No AI access on Log(Call Duration), for Low initial adherence (bottom tercile), at by week to/from AI deployment.

*No estimate mapped.*

### E46 — In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Similarity, for full sample, at by week to/from AI deployment.

*No estimate mapped.*

### E47 — In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Change, for Low Skill.

*No estimate mapped.*

### E48 — In Technical support chat resolution, AI access versus No AI access on Within-Person Textual Change, for High Skill.

*No estimate mapped.*

### E49 — In Technical support chat resolution, AI access versus No AI access on Text Similarity Between Low-Skill and High-Skill Workers, for full sample, at by calendar month.

*No estimate mapped.*

### E50 — In Technical support chat resolution, AI access versus No AI access on Worker Attrition, for 0 months tenure.

*No estimate mapped.*

### E51 — In Technical support chat resolution, AI access versus No AI access on Worker Attrition, for Q1 (Lowest) agent skill.

*No estimate mapped.*

### Estimands without a number

- E13: Reported as event study charts (Figures 3, A.3) with no point estimates printed.
- E14: Reported as event study charts (Figures 3, A.3) with no point estimates printed.
- E15: Reported as an event study chart (Figure 4) with no point estimates printed.
- E16: Reported as an event study chart (Figure 4) with no point estimates printed.
- E17: Reported as an event study chart (Figure 4) with no point estimates printed.
- E18: Reported as an event study chart (Figure 4) with no point estimates printed.
- E19: Reported as an event study chart (Figure 15) with no point estimates printed.
- E20: Reported as an event study chart (Figure 15) with no point estimates printed.
- E21: Reported as an event study chart (Figure 16) with no point estimates printed.
- E23: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these quintiles in the text or exhibits.
- E24: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these quintiles in the text or exhibits.
- E25: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these quintiles in the text or exhibits.
- E26: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these quintiles in the text or exhibits.
- E28: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these tenure groups.
- E29: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these tenure groups.
- E30: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these tenure groups.
- E31: Reported in Figure 5 as a chart, but no exact numerical point estimates are printed for these tenure groups.
- E32: Reported in Figure 6 as a chart, but no exact numerical point estimates are printed.
- E33: Reported in Figure 6 as a chart, but no exact numerical point estimates are printed.
- E34: Reported in Figure 6 as a chart, but no exact numerical point estimates are printed.
- E35: Reported in Figure 6 as a chart, but no exact numerical point estimates are printed.
- E36: Reported in Figure 7 as a chart, but no exact numerical point estimates are printed.
- E37: Reported in Figure 7 as a chart, but no exact numerical point estimates are printed.
- E38: Reported in Figure 7 as a chart, but no exact numerical point estimates are printed.
- E39: Reported in Figure 7 as a chart, but no exact numerical point estimates are printed.
- E40: Reported in Figure 9 as a chart, and the text mentions approximate percentages ('10% gain') rather than exact log point estimates.
- E41: Reported in Figure 9 as a chart, and the text mentions approximate percentages ('close to 25%') rather than exact log point estimates.
- E42: Reported in Figure 11 as a chart, no exact numerical point estimates are printed.
- E43: Reported in Figure 11 as a chart, no exact numerical point estimates are printed.
- E44: Reported in Figure 12 as a chart, no exact numerical point estimates are printed.
- E45: Reported in Figure 12 as a chart, no exact numerical point estimates are printed.
- E46: Reported in Figure 13 as a chart, no exact point estimates of the difference-in-differences are printed.
- E47: Reported in Figure 13 as a chart, no numerical point estimates are printed.
- E48: Reported in Figure 13 as a chart, no numerical point estimates are printed.
- E49: Reported in Figure 14 as a chart, no regression point estimates are printed.
- E50: Reported in Figure 17 as a chart. Text mentions a 10 percentage point decrease for 'newer agents, those with less than 6 months of experience', which does not perfectly match the '0 months tenure' subgroup, and no exact point estimate is printed.
- E51: Reported in Figure 17 as a chart, no exact numerical point estimates are printed for Q1 skill.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row 'Ever Treated', Column '(1) Res./Hr': Cross-sectional difference in resolutions per hour between ever treated and never treated agents
- Table 2, Row 'Ever Treated', Column '(2) Res./Hr': Cross-sectional difference in resolutions per hour between ever treated and never treated agents with agent fixed effects

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 2 ✓) |
| research_design | "staggered_rollout_did" (p. 2 ✓) |
| experimental_design | "within_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 35 ✓) |
| period_start_year | 2020 (p. 57 ✓) |
| period_start_month | null |
| period_end_year | 2021 (p. 57 ✓) |
| period_end_month | null |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes a staggered rollout of a generative AI assistant among customer support agents." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Technical support chat resolution" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Technical support chat for small business owners, mostly handled by remote agents." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI access" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "mixed" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "No access to the generative AI tool." (p. 13 ✓) |
| arm_notes | "Baseline encompasses never-treated agents and the pre-treatment period for ever-treated agents in the staggered rollout." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI access" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "customer support agents" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "mixed" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 13 ✓) |
| arm_description | "Access to a generative AI-based conversational assistant providing real-time response suggestions and technical documentation links." (p. 12 ✓) |
| arm_notes | "Treated agents post-adoption." |
| ai_model | "Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 4 ✓) |
| ai_role | "other" [proposed: real-time suggestions] (p. 10 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 37 result row(s) (14 reference-arm rows, 27 marked main). Quotes found: 104/104.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per Hour | full sample |  | reference |  |  | 2.121 |  |  |  |  | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per Hour | full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per Hour | full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per Hour | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolutions per Hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Log(Resolutions per Hour) | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average Handle Time | full sample |  | reference | ✓ |  | 40.65 |  |  |  |  | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | full sample |  | main | ✓ |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | C |  | Chats per Hour | full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per Hour | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | C |  | Resolution Rate | full sample |  | reference | ✓ |  | 0.821 |  |  |  |  | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | C |  | Customer Satisfaction (NPS) | full sample |  | reference | ✓ |  | 79.58 |  |  |  |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | full sample |  | main | ✓ |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | C |  | Log(Average Handle Time) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Average Handle Time) | full sample |  | main | ✓ |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Log(Chats per Hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Chats per Hour) | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolution Rate) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolution Rate) | full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Log(Customer Satisfaction) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Customer Satisfaction) | full sample |  | main | ✓ |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Mean Customer Sentiment | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean Customer Sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Mean Agent Sentiment | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean Agent Sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolutions per Hour) | Q1 (Lowest) agent skill |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions per Hour) | Q1 (Lowest) agent skill |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Log(Resolutions per Hour) | 0 months tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions per Hour) | 0 months tenure |  | main | ✓ |  |  |  |  |  |  | text |

### Checks: 7 failing, 30 warnings

- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 40.65 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.821 does not appear in its quote
- **fail** `tasks[0].results[20].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.476 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
