# Split extraction, a trial — Generative AI at Work (cdac0b88059a)

Four passes run 2026-11-18 00:47 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 159,721 input and 93,974 output tokens, about $1.45. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chats | Agents answer technical support questions from small business owners using a chat interface. The task involves diagnosing the problem and providing solutions. A subset of the analyses focuses on performance during system outages as a retention test without the AI. | 5,179 customer support agents | p. 2 ✓ “In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI access | Working without the generative AI assistant (includes concurrent never-treated agents and the pre-treatment baseline for those eventually treated). | Customer support agents | 3523 | p. 53 ✓ “Never Treated 3,523” | p. 11 ✓ “agents who are never given access to the AI tool during our sample period (“never treated”), pre-AI observations for those who are eventually given access (“treated, pre”)” |
| T1 | T1 |  |  | AI access | Access to the generative AI tool that monitors customer chats and provides real-time suggestions and technical documentation links. | Customer support agents | 1636 | p. 11 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” | p. 11 ✓ “post-AI observations (“treated, post”). In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_RPH | Resolutions per hour | chats per hour | up | performance | throughput | productivity_time | worker | calculated as the number of chats an agent is able to successfully resolve per hour | p. 12 ✓ “Our primary measure of productivity is resolutions per hour (RPH), the number of chats a worker is able to successfully resolve per hour.” |
| O_LogRPH | Log(Resolutions per hour) | log chats per hour | up | performance | throughput | productivity_time | worker | natural logarithm of resolutions per hour | p. 14 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| O_AHT | Average handle time | minutes | down | performance | duration | productivity_time | worker | the average time it takes an agent to complete a conversation | p. 12 ✓ “the average time it takes an agent to complete a conversation, the number of conversations they are able to handle per hour” |
| O_LogAHT | Log(Average handle time) | log minutes | down | performance | duration | productivity_time | worker | natural logarithm of average handle time | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| O_CPH | Chats per hour | chats per hour | up | performance | throughput | productivity_time | worker | the number of chats completed per hour incorporating multitasking | p. 2 ✓ “the number of chats that an agent handles per hour (agents may handle multiple chats at once)” |
| O_LogCPH | Log(Chats per hour) | log chats per hour | up | performance | throughput | productivity_time | worker | natural logarithm of chats per hour | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| O_ResRate | Resolution rate | share | up | performance | pass_rate | productivity_quality | output | the share of conversations that the agent is able to resolve successfully | p. 2 ✓ “a small increase in the share of chats that are successfully resolved.” |
| O_LogResRate | Log(Resolution rate) | log share | up | performance | pass_rate | productivity_quality | output | natural logarithm of resolution rate | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| O_NPS | Customer satisfaction (NPS) | score | up | performance | rating | productivity_quality | recipient | randomly surveying customers after a chat and calculating the percentage of customers who would recommend an agent minus the percentage who would not | p. 12 ✓ ““net promoter score,” (customer satisfaction), which is calculated by randomly surveying customers after a chat” |
| O_LogNPS | Log(Customer satisfaction (NPS)) | log score | up | performance | rating | productivity_quality | recipient | natural logarithm of NPS score | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| O_CustSentiment | Mean customer sentiment | sentiment score | up | behaviour |  | secondary_outcome | recipient | computed using a language model fine-tuned for sentiment analysis on customer chat text | p. 27 ✓ “agent and customer text. We then aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O_AgentSentiment | Mean agent sentiment | sentiment score | up | behaviour |  | secondary_outcome | worker | computed using a language model fine-tuned for sentiment analysis on agent chat text | p. 27 ✓ “agent and customer text. We then aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O_Escalation | Requests for manager assistance | share | down | behaviour |  | other | recipient | share of an agent's chats in which a customer requests to speak to a manager or supervisor | p. 25 ✓ “The outcome variable we focus on is the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O_Attrition | Attrition likelihood | share | down | labour_market |  | employment_hiring | worker | comparing attrition rates among treated agents to those of untreated agents with the same tenure | p. 26 ✓ “we compare attrition rates among treated agents to those of untreated agents with the same tenure.” |
| O_TextSimPreAI | Within-person textual similarity to pre-AI window | cosine similarity score | neutral | behaviour |  | other | worker | cosine similarity of semantic textual embeddings relative to a pre-AI baseline | p. 46 ✓ “average similarity between an agent’s chats each week and a comparison group of their conversations in the month prior to AI deployment” |
| O_TextDiffPrePost | Text difference, pre vs post AI | difference score | neutral | behaviour |  | other | worker | difference between pre-AI and post-AI text embeddings | p. 46 ✓ “average difference between an agent’s pre-AI corpus of chat messages and that same agent’s post-AI corpus, controlling for year-month and agent tenure.” |
| O_TextSimHighLow | Text similarity between high- and low-skill workers | cosine similarity score | neutral | behaviour |  | output_diversity | worker | cosine similarity of semantic textual embeddings across different workers | p. 47 ✓ “average text similarity between the top and bottom quintile of agents.” |
| O_Adherence | AI adherence | share | neutral | behaviour |  | adoption_usage | worker | share of AI recommendations that the agent copies or incorporates | p. 18 ✓ “We measure “adherence” starting at the chat level, using the share of AI recommendations that each agent follows.” |
| O_ResidAdherence | Residualized AI adherence | residualized share | neutral | behaviour |  | adoption_usage | worker | adherence rates residualized by agent fixed effects | p. 19 ✓ “focusing on within-agent changes in adherence (that is, adherence rates residualized by agent fixed effects).” |
| O_LogCallDur | Log(Call duration) | log minutes | down | performance | duration | productivity_time | output | natural logarithm of chat duration at the individual chat level | p. 22 ✓ “Panel A considers the impact of the introduction of AI assistance on chat duration (shorter is more efficient), using only post-adoption periods in” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_RPH | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Resolutions per hour, for full sample | p. 14 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour, using a standard two-way fixed effects model.” |
| E2 | T1 | T1 vs C | O_LogRPH | full sample |  | ai_vs_no_ai |  | Table 2, Table A.1 | In T1, T1 versus C on Log(Resolutions per hour), for full sample | p. 14 ✓ “Columns 4 through 6 produce these same patterns and magnitudes for the log of RPH.” |
| E3 | T1 | T1 vs C | O_AHT | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Average handle time, for full sample | p. 14 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects. Column 1 documents a 3.8 minute decrease in the average duration of customer chats” |
| E4 | T1 | T1 vs C | O_CPH | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Chats per hour, for full sample | p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E5 | T1 | T1 vs C | O_ResRate | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Resolution rate, for full sample | p. 14 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates” |
| E6 | T1 | T1 vs C | O_NPS | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Customer satisfaction (NPS), for full sample | p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores” |
| E7 | T1 | T1 vs C | O_LogAHT | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Log(Average handle time), for full sample | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E8 | T1 | T1 vs C | O_LogCPH | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Log(Chats per hour), for full sample | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E9 | T1 | T1 vs C | O_LogResRate | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Log(Resolution rate), for full sample | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E10 | T1 | T1 vs C | O_LogNPS | full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on Log(Customer satisfaction (NPS)), for full sample | p. 15 ✓ “Columns 5 through 8 report these results for logged outcomes.” |
| E11 | T1 | T1 vs C | O_CustSentiment | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on Mean customer sentiment, for full sample | p. 25 ✓ “According to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points” |
| E12 | T1 | T1 vs C | O_AgentSentiment | full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on Mean agent sentiment, for full sample | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |
| E13 | T1 | T1 vs C | O_RPH | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 3, Figure A.3 | In T1, T1 versus C on Resolutions per hour, for full sample, at Months to/from AI Deployment | p. 14 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH, in levels and logs.” |
| E14 | T1 | T1 vs C | O_LogRPH | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 3, Figure A.3 | In T1, T1 versus C on Log(Resolutions per hour), for full sample, at Months to/from AI Deployment | p. 14 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH, in levels and logs.” |
| E15 | T1 | T1 vs C | O_LogAHT | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on Log(Average handle time), for full sample, at Months to/from AI Deployment | p. 15 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E16 | T1 | T1 vs C | O_LogCPH | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on Log(Chats per hour), for full sample, at Months to/from AI Deployment | p. 15 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time (Panel A) and chats per hour (Panel B)” |
| E17 | T1 | T1 vs C | O_LogResRate | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on Log(Resolution rate), for full sample, at Months to/from AI Deployment | p. 15 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time (Panel A)... and relatively flat patterns for resolution rate (Panel C)” |
| E18 | T1 | T1 vs C | O_LogNPS | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on Log(Customer satisfaction (NPS)), for full sample, at Months to/from AI Deployment | p. 15 ✓ “and relatively flat patterns for resolution rate (Panel C) and customer satisfaction (Panel D).” |
| E19 | T1 | T1 vs C | O_LogRPH | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Log(Resolutions per hour), for Agent Skill at AI Deployment | p. 15 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E20 | T1 | T1 vs C | O_LogRPH | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C on Log(Resolutions per hour), for Agent Tenure at AI Deployment | p. 16 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains in resolutions per hour.” |
| E21 | T1 | T1 vs C | O_LogAHT | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Log(Average handle time), for Agent Skill at AI Deployment | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E22 | T1 | T1 vs C | O_LogCPH | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Log(Chats per hour), for Agent Skill at AI Deployment | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E23 | T1 | T1 vs C | O_LogResRate | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Log(Resolution rate), for Agent Skill at AI Deployment | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E24 | T1 | T1 vs C | O_LogNPS | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Agent Skill at AI Deployment | p. 15 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E25 | T1 | T1 vs C | O_LogAHT | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C on Log(Average handle time), for Agent Tenure at AI Deployment | p. 16 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains in call handling efficiency” |
| E26 | T1 | T1 vs C | O_LogCPH | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C on Log(Chats per hour), for Agent Tenure at AI Deployment | p. 16 ✓ “In Panels A and B, we see that AI assistance generates large gains in call handling efficiency, measured by average handle times and chats per hour, respectively” |
| E27 | T1 | T1 vs C | O_LogResRate | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C on Log(Resolution rate), for Agent Tenure at AI Deployment | p. 16 ✓ “In Panels C and D, we find positive impacts of AI assistance on chat quality, as measured by resolution rates and customer satisfaction” |
| E28 | T1 | T1 vs C | O_LogNPS | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Agent Tenure at AI Deployment | p. 16 ✓ “In Panels C and D, we find positive impacts of AI assistance on chat quality, as measured by resolution rates and customer satisfaction” |
| E29 | T1 | T1 vs C | O_RPH | Deployment Cohort | Agent Tenure, Months | ai_vs_no_ai |  | Figure 8 | In T1, T1 versus C on Resolutions per hour, for Deployment Cohort, at Agent Tenure, Months | p. 18 ✓ “In Figure 8, we plot productivity variables by agent tenure for three distinct groups: agents who never receive access to the AI model” |
| E30 | T1 | T1 vs C | O_AHT | Deployment Cohort | Agent Tenure, Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C on Average handle time, for Deployment Cohort, at Agent Tenure, Months | p. 17 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes.” |
| E31 | T1 | T1 vs C | O_CPH | Deployment Cohort | Agent Tenure, Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C on Chats per hour, for Deployment Cohort, at Agent Tenure, Months | p. 17 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes.” |
| E32 | T1 | T1 vs C | O_ResRate | Deployment Cohort | Agent Tenure, Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C on Resolution rate, for Deployment Cohort, at Agent Tenure, Months | p. 17 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes.” |
| E33 | T1 | T1 vs C | O_NPS | Deployment Cohort | Agent Tenure, Months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C on Customer satisfaction (NPS), for Deployment Cohort, at Agent Tenure, Months | p. 17 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes.” |
| E34 | T1 | T1 vs C | O_LogRPH | Initial Adherence at AI Deployment |  | ai_vs_no_ai |  | Figure 9 | In T1, T1 versus C on Log(Resolutions per hour), for Initial Adherence at AI Deployment | p. 18 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E35 | T1 | T1 vs C | O_LogAHT | Initial Adherence at AI Deployment |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C on Log(Average handle time), for Initial Adherence at AI Deployment | p. 19 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures. The positive correlation between adherence and returns holds most strongly for average handle time” |
| E36 | T1 | T1 vs C | O_LogCPH | Initial Adherence at AI Deployment |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C on Log(Chats per hour), for Initial Adherence at AI Deployment | p. 19 ✓ “The positive correlation between adherence and returns holds most strongly for average handle time (Panel A) and chats per hour (Panel B)” |
| E37 | T1 | T1 vs C | O_LogResRate | Initial Adherence at AI Deployment |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C on Log(Resolution rate), for Initial Adherence at AI Deployment | p. 19 ✓ “and more noisily for resolution rate (Panel C) and customer satisfaction (Panel D).” |
| E38 | T1 | T1 vs C | O_LogNPS | Initial Adherence at AI Deployment |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Initial Adherence at AI Deployment | p. 19 ✓ “and more noisily for resolution rate (Panel C) and customer satisfaction (Panel D).” |
| E39 | T1 | T1 vs C | O_Adherence | Adherence at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure 10 | In T1, T1 versus C on AI adherence, for Adherence at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “Panel A begins by considering agents who differ in their initial AI compliance, which we categorize based on terciles of AI adherence in the first month” |
| E40 | T1 | T1 vs C | O_Adherence | Agent Tenure at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure 10 | In T1, T1 versus C on AI adherence, for Agent Tenure at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “Next, Panel B divides workers up by tenure at the time of AI deployment.” |
| E41 | T1 | T1 vs C | O_Adherence | Agent Skill at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure 10 | In T1, T1 versus C on AI adherence, for Agent Skill at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “In Panel C, we show the same analysis by worker skill at AI deployment.” |
| E42 | T1 | T1 vs C | O_ResidAdherence | Adherence at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure A.6 | In T1, T1 versus C on Residualized AI adherence, for Adherence at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “In Appendix Figure A.6 we repeat the analysis above, focusing on within-agent changes in adherence (that is, adherence rates residualized by agent fixed effects).” |
| E43 | T1 | T1 vs C | O_ResidAdherence | Agent Tenure at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure A.6 | In T1, T1 versus C on Residualized AI adherence, for Agent Tenure at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “In Appendix Figure A.6 we repeat the analysis above, focusing on within-agent changes in adherence (that is, adherence rates residualized by agent fixed effects).” |
| E44 | T1 | T1 vs C | O_ResidAdherence | Agent Skill at AI Model Deployment | Months Since AI Deployment | ai_vs_no_ai |  | Figure A.6 | In T1, T1 versus C on Residualized AI adherence, for Agent Skill at AI Model Deployment, at Months Since AI Deployment | p. 19 ✓ “In Appendix Figure A.6 we repeat the analysis above, focusing on within-agent changes in adherence (that is, adherence rates residualized by agent fixed effects).” |
| E45 | T1 | T1 vs C | O_TextSimPreAI | full sample | Event Time (Weeks) | ai_vs_no_ai |  | Figure 13 | In T1, T1 versus C on Within-person textual similarity to pre-AI window, for full sample, at Event Time (Weeks) | p. 22 ✓ “Panel A of Figure 13 plots the cosine similarity associated with these comparisons, We find that textual similarity to the pre-AI window is stable in the weeks leading up to the AI roll-out and drops immediately following AI deployment.” |
| E46 | T1 | T1 vs C | O_TextDiffPrePost | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 13 | In T1, T1 versus C on Text difference, pre vs post AI, for Agent Skill at AI Deployment | p. 23 ✓ “Next, Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E47 | T1 | T1 vs C | O_TextSimHighLow | full sample | Chat Date | ai_vs_no_ai |  | Figure 14 | In T1, T1 versus C on Text similarity between high- and low-skill workers, for full sample, at Chat Date | p. 23 ✓ “To examine this, we plot the cosine similarity between high- and low-skill agents at specific moments in calendar time, separately for workers with (blue dots) and without (red diamonds) access to AI assistance.” |
| E48 | T1 | T1 vs C | O_CustSentiment | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 15 | In T1, T1 versus C on Mean customer sentiment, for full sample, at Months to/from AI Deployment | p. 25 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment.” |
| E49 | T1 | T1 vs C | O_AgentSentiment | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 15 | In T1, T1 versus C on Mean agent sentiment, for full sample, at Months to/from AI Deployment | p. 25 ✓ “In Panel D, we see no detectable effect for agent sentiment, which is already very high at baseline.” |
| E50 | T1 | T1 vs C | O_CustSentiment | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1 versus C on Mean customer sentiment, for Agent Tenure at AI Deployment | p. 25 ✓ “Focusing on customer sentiment, Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E51 | T1 | T1 vs C | O_CustSentiment | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1 versus C on Mean customer sentiment, for Agent Skill at AI Deployment | p. 25 ✓ “Focusing on customer sentiment, Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E52 | T1 | T1 vs C | O_Escalation | full sample | Months to/from AI Deployment | ai_vs_no_ai |  | Figure 16 | In T1, T1 versus C on Requests for manager assistance, for full sample, at Months to/from AI Deployment | p. 25 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E53 | T1 | T1 vs C | O_Escalation | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1 versus C on Requests for manager assistance, for Agent Skill at AI Deployment | p. 26 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E54 | T1 | T1 vs C | O_Escalation | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1 versus C on Requests for manager assistance, for Agent Tenure at AI Deployment | p. 26 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E55 | T1 | T1 vs C | O_Attrition | Agent Tenure at AI Deployment |  | ai_vs_no_ai |  | Figure 17 | In T1, T1 versus C on Attrition likelihood, for Agent Tenure at AI Deployment | p. 26 ✓ “Figure 17 plots the impact of AI access on attrition: Panel A considers how this varies by agent tenure” |
| E56 | T1 | T1 vs C | O_Attrition | Agent Skill at AI Deployment |  | ai_vs_no_ai |  | Figure 17 | In T1, T1 versus C on Attrition likelihood, for Agent Skill at AI Deployment | p. 26 ✓ “while Panel B considers heterogeneity by agent skill.” |
| E57 | T1 | T1 vs C | O_LogCallDur | full sample | Weeks to/from AI Deployment | ai_vs_no_ai |  | Figure 11 | In T1, T1 versus C on Log(Call duration), for full sample, at Weeks to/from AI Deployment | p. 20 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |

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
- p. 14 ✓ “When looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents” — Average handle times across treatment status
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

### E1 — In T1, T1 versus C on Resolutions per hour, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_Tab1 | supporting | Table 1, col Never Treated; Treated, Post, row Resolutions Per Hour | Descriptive means | 3523 | 1.7 |  | 1636 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolutions Per Hour \| 2.1 \| 1.7 \| 2 \| 2.5” | p. 12 ✓ “never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” |
| est_E1_Tab2_1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | Location and year-month FE |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | difference_in_differences | chats per hour | 0.0542 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301***” | p. 14 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| est_E1_Tab2_2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | Agent and year-month FE |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | difference_in_differences | chats per hour | 0.052 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301***” |  |
| est_E1_Tab2_3 | main | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | difference_in_differences | chats per hour | 0.0498 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301***” | p. 14 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |

*Why est_E1_Tab2_3 is the main estimate:* Authors state this is their preferred specification with full controls

### E2 — In T1, T1 versus C on Log(Resolutions per hour), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_Tab2_4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | Location and year-month FE |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | difference_in_differences | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221***” |  |
| est_E2_Tab2_5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | Agent and year-month FE |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | difference_in_differences | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180***” |  |
| est_E2_Tab2_6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | difference_in_differences | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” |
| est_E2_TabA1_1 | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | difference_in_differences | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✓ “TWFE-OLS \| 0.137 \| 0.014 \| 0.108 \| 0.165” |  |
| est_E2_TabA1_2 | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✓ “Borusyak-Jaravel-Spiess \| 0.257 \| 0.028 \| 0.203 \| 0.311” |  |
| est_E2_TabA1_3 | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant'Anna |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✓ “Callaway-Sant’Anna \| 0.239 \| 0.025 \| 0.189 \| 0.289” |  |
| est_E2_TabA1_4 | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D'Haultfoeuille |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille \| 0.116 \| 0.021 \| 0.075 \| 0.156” |  |
| est_E2_TabA1_5 | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✓ “Sun-Abraham \| 0.237 \| 0.037 \| 0.165 \| 0.308” |  |

*Why est_E2_Tab2_6 is the main estimate:* Preferred specification with agent and tenure FE

### E3 — In T1, T1 versus C on Average handle time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_Tab1 | supporting | Table 1, col Never Treated; Treated, Post, row Average Handle Time (Min) | Descriptive means | 3523 | 43 |  | 1636 | 35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Average Handle Time (Min) \| 41 \| 43 \| 43 \| 35” |  |
| est_E3_Tab3_1 | main | Table 3, col (1) AHT, row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 40.65 |  |  |  |  | 21885 | _3.750*** | -3.75 | difference_in_differences | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750***” | p. 14 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean” |

*Why est_E3_Tab3_1 is the main estimate:* Main table column containing preferred specification

### E4 — In T1, T1 versus C on Chats per hour, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_Tab3_2 | main | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | difference_in_differences | chats per hour | 0.0363 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366***” | p. 14 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |

*Why est_E4_Tab3_2 is the main estimate:* Main table column containing preferred specification

### E5 — In T1, T1 versus C on Resolution rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_Tab1 | supporting | Table 1, col Never Treated; Treated, Post, row Resolution Rate | Descriptive means | 3523 | 0.78 |  | 1636 | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolution Rate \| .82 \| .78 \| .82 \| .84” |  |
| est_E5_Tab3_3 | main | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | difference_in_differences | share | 0.00717 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128*” | p. 14 ✓ “Column 3 of Table3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |

*Why est_E5_Tab3_3 is the main estimate:* Main table column containing preferred specification

### E6 — In T1, T1 versus C on Customer satisfaction (NPS), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_Tab1 | supporting | Table 1, col Never Treated; Treated, Post, row Customer Satisfaction (NPS) | Descriptive means | 3523 | 78 |  | 1636 | 80 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Customer Satisfaction (NPS) \| 79 \| 78 \| 80 \| 80” |  |
| est_E6_Tab3_4 | main | Table 3, col (4) NPS, row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 79.58 |  |  |  |  | 12578 | _0.128 | -0.128 | difference_in_differences | score | 0.66 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128* \| _0.128” | p. 15 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |

*Why est_E6_Tab3_4 is the main estimate:* Main table column containing preferred specification

### E7 — In T1, T1 versus C on Log(Average handle time), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_Tab3_5 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  |  |  |  |  |  | 21885 | _0.0851*** | -0.0851 | difference_in_differences | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128* \| _0.128 \| _0.0851***” |  |

*Why est_E7_Tab3_5 is the main estimate:* Main table column containing preferred specification

### E8 — In T1, T1 versus C on Log(Chats per hour), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_Tab3_6 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | difference_in_differences | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128* \| _0.128 \| _0.0851*** \| 0.149***” |  |

*Why est_E8_Tab3_6 is the main estimate:* Main table column containing preferred specification

### E9 — In T1, T1 versus C on Log(Resolution rate), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_Tab3_7 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | difference_in_differences | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128* \| _0.128 \| _0.0851*** \| 0.149*** \| 0.00973*” |  |

*Why est_E9_Tab3_7 is the main estimate:* Main table column containing preferred specification

### E10 — In T1, T1 versus C on Log(Customer satisfaction (NPS)), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_Tab3_8 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  |  |  |  |  |  | 12188 | _0.000406 | -0.000406 | difference_in_differences | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| _3.750*** \| 0.366*** \| 0.0128* \| _0.128 \| _0.0851*** \| 0.149*** \| 0.00973* \| _0.000406” |  |

*Why est_E10_Tab3_8 is the main estimate:* Main table column containing preferred specification

### E11 — In T1, T1 versus C on Mean customer sentiment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_Tab4_1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | sentiment score | 0.0133 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177***” | p. 25 ✓ “This effect is economically large: according to Column 1 of Table4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why est_E11_Tab4_1 is the main estimate:* Main table column containing preferred specification

### E12 — In T1, T1 versus C on Mean agent sentiment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_Tab4_2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | Agent, agent tenure, location, and year-month FE |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | sentiment score | 0.00315 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 25 ✓ “Column 2 of Table4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why est_E12_Tab4_2 is the main estimate:* Main table column containing preferred specification

### E13 — In T1, T1 versus C on Resolutions per hour, for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E14 — In T1, T1 versus C on Log(Resolutions per hour), for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E15 — In T1, T1 versus C on Log(Average handle time), for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E16 — In T1, T1 versus C on Log(Chats per hour), for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E17 — In T1, T1 versus C on Log(Resolution rate), for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E18 — In T1, T1 versus C on Log(Customer satisfaction (NPS)), for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E19 — In T1, T1 versus C on Log(Resolutions per hour), for Agent Skill at AI Deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_text | main | text | Lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | difference_in_differences | log points |  |  |  |  |  |  | p. 15 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why est_E19_text is the main estimate:* Estimate reported in the text for this estimand's lowest skill subgroup

### E20 — In T1, T1 versus C on Log(Resolutions per hour), for Agent Tenure at AI Deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_text | main | text | Less than 1 month tenure |  |  |  |  |  |  |  | .38 | 0.38 | difference_in_differences | log points |  |  |  |  |  |  | p. 16 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why est_E20_text is the main estimate:* Estimate reported in the text for this estimand's lowest tenure subgroup

### E21 — In T1, T1 versus C on Log(Average handle time), for Agent Skill at AI Deployment

*No estimate mapped.*

### E22 — In T1, T1 versus C on Log(Chats per hour), for Agent Skill at AI Deployment

*No estimate mapped.*

### E23 — In T1, T1 versus C on Log(Resolution rate), for Agent Skill at AI Deployment

*No estimate mapped.*

### E24 — In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Agent Skill at AI Deployment

*No estimate mapped.*

### E25 — In T1, T1 versus C on Log(Average handle time), for Agent Tenure at AI Deployment

*No estimate mapped.*

### E26 — In T1, T1 versus C on Log(Chats per hour), for Agent Tenure at AI Deployment

*No estimate mapped.*

### E27 — In T1, T1 versus C on Log(Resolution rate), for Agent Tenure at AI Deployment

*No estimate mapped.*

### E28 — In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Agent Tenure at AI Deployment

*No estimate mapped.*

### E29 — In T1, T1 versus C on Resolutions per hour, for Deployment Cohort, at Agent Tenure, Months

*No estimate mapped.*

### E30 — In T1, T1 versus C on Average handle time, for Deployment Cohort, at Agent Tenure, Months

*No estimate mapped.*

### E31 — In T1, T1 versus C on Chats per hour, for Deployment Cohort, at Agent Tenure, Months

*No estimate mapped.*

### E32 — In T1, T1 versus C on Resolution rate, for Deployment Cohort, at Agent Tenure, Months

*No estimate mapped.*

### E33 — In T1, T1 versus C on Customer satisfaction (NPS), for Deployment Cohort, at Agent Tenure, Months

*No estimate mapped.*

### E34 — In T1, T1 versus C on Log(Resolutions per hour), for Initial Adherence at AI Deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_text_1 | supporting | text | Lowest quintile adherence |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |
| est_E34_text_2 | main | text | Highest quintile adherence |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why est_E34_text_2 is the main estimate:* Estimate reported in the text for this estimand's highest adherence subgroup

### E35 — In T1, T1 versus C on Log(Average handle time), for Initial Adherence at AI Deployment

*No estimate mapped.*

### E36 — In T1, T1 versus C on Log(Chats per hour), for Initial Adherence at AI Deployment

*No estimate mapped.*

### E37 — In T1, T1 versus C on Log(Resolution rate), for Initial Adherence at AI Deployment

*No estimate mapped.*

### E38 — In T1, T1 versus C on Log(Customer satisfaction (NPS)), for Initial Adherence at AI Deployment

*No estimate mapped.*

### E39 — In T1, T1 versus C on AI adherence, for Adherence at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E40 — In T1, T1 versus C on AI adherence, for Agent Tenure at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E41 — In T1, T1 versus C on AI adherence, for Agent Skill at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E42 — In T1, T1 versus C on Residualized AI adherence, for Adherence at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E43 — In T1, T1 versus C on Residualized AI adherence, for Agent Tenure at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E44 — In T1, T1 versus C on Residualized AI adherence, for Agent Skill at AI Model Deployment, at Months Since AI Deployment

*No estimate mapped.*

### E45 — In T1, T1 versus C on Within-person textual similarity to pre-AI window, for full sample, at Event Time (Weeks)

*No estimate mapped.*

### E46 — In T1, T1 versus C on Text difference, pre vs post AI, for Agent Skill at AI Deployment

*No estimate mapped.*

### E47 — In T1, T1 versus C on Text similarity between high- and low-skill workers, for full sample, at Chat Date

*No estimate mapped.*

### E48 — In T1, T1 versus C on Mean customer sentiment, for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E49 — In T1, T1 versus C on Mean agent sentiment, for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E50 — In T1, T1 versus C on Mean customer sentiment, for Agent Tenure at AI Deployment

*No estimate mapped.*

### E51 — In T1, T1 versus C on Mean customer sentiment, for Agent Skill at AI Deployment

*No estimate mapped.*

### E52 — In T1, T1 versus C on Requests for manager assistance, for full sample, at Months to/from AI Deployment

*No estimate mapped.*

### E53 — In T1, T1 versus C on Requests for manager assistance, for Agent Skill at AI Deployment

*No estimate mapped.*

### E54 — In T1, T1 versus C on Requests for manager assistance, for Agent Tenure at AI Deployment

*No estimate mapped.*

### E55 — In T1, T1 versus C on Attrition likelihood, for Agent Tenure at AI Deployment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_text | main | text | Newer agents (<6 months tenure) |  |  |  |  |  |  |  | 10 | 10 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 26 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why est_E55_text is the main estimate:* Estimate reported in the text for attrition

### E56 — In T1, T1 versus C on Attrition likelihood, for Agent Skill at AI Deployment

*No estimate mapped.*

### E57 — In T1, T1 versus C on Log(Call duration), for full sample, at Weeks to/from AI Deployment

*No estimate mapped.*

### Estimands without a number

- E13: Event study plotted in Figure 3 without numerical point estimates
- E14: Event study plotted in Figure 3 and A.3 without numerical point estimates
- E15: Event study plotted in Figure 4 without numerical point estimates
- E16: Event study plotted in Figure 4 without numerical point estimates
- E17: Event study plotted in Figure 4 without numerical point estimates
- E18: Event study plotted in Figure 4 without numerical point estimates
- E21: Plotted in Figure 6 without numerical point estimates
- E22: Plotted in Figure 6 without numerical point estimates
- E23: Plotted in Figure 6 without numerical point estimates
- E24: Plotted in Figure 6 without numerical point estimates
- E25: Plotted in Figure 7 without numerical point estimates
- E26: Plotted in Figure 7 without numerical point estimates
- E27: Plotted in Figure 7 without numerical point estimates
- E28: Plotted in Figure 7 without numerical point estimates
- E29: Plotted in Figure 8 without numerical point estimates
- E30: Plotted in Figure A.4 without numerical point estimates
- E31: Plotted in Figure A.4 without numerical point estimates
- E32: Plotted in Figure A.4 without numerical point estimates
- E33: Plotted in Figure A.4 without numerical point estimates
- E35: Plotted in Figure A.5 without numerical point estimates
- E36: Plotted in Figure A.5 without numerical point estimates
- E37: Plotted in Figure A.5 without numerical point estimates
- E38: Plotted in Figure A.5 without numerical point estimates
- E39: Plotted in Figure 10 without numerical point estimates
- E40: Plotted in Figure 10 without numerical point estimates
- E41: Plotted in Figure 10 without numerical point estimates
- E42: Plotted in Figure A.6 without numerical point estimates
- E43: Plotted in Figure A.6 without numerical point estimates
- E44: Plotted in Figure A.6 without numerical point estimates
- E45: Plotted in Figure 13 without numerical point estimates
- E46: Plotted in Figure 13 without numerical point estimates
- E47: Plotted in Figure 14 without numerical point estimates
- E48: Plotted in Figure 15 without numerical point estimates
- E49: Plotted in Figure 15 without numerical point estimates
- E50: Plotted in Figure A.8 without numerical point estimates
- E51: Plotted in Figure A.8 without numerical point estimates
- E52: Event study plotted in Figure 16 without numerical point estimates
- E53: Plotted in Figure A.9 without numerical point estimates
- E54: Plotted in Figure A.9 without numerical point estimates
- E56: Plotted in Figure 17 without numerical point estimates
- E57: Event study plotted in Figure 11 without numerical point estimates

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row 'Ever Treated', columns (1) and (2): Baseline difference in RPH between treated and never treated

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 11 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["private_admin_data"] (p. 37 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5179 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Data period start and end dates are only presented in graphs (e.g. October 2020 - May 2021) and not explicitly stated in text." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chats" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Outage periods are also used as a natural test to measure performance without AI after prior exposure." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 3523 (p. 53 ✓) |
| arm_description | "Working without the generative AI assistant (includes concurrent never-treated agents and the pre-treatment baseline for those eventually treated)." (p. 11 ✓) |
| arm_notes | "Sample size matches the 3,523 'Never Treated' agents from Table 1." |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI access" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 11 ✓) |
| arm_description | "Access to the generative AI tool that monitors customer chats and provides real-time suggestions and technical documentation links." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT)" (p. 4 ✓) |
| ai_role | "human_review" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 46 result row(s) (16 reference-arm rows, 28 marked main). Quotes found: 116/116.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour | full sample |  | reference |  | 3523 | 1.7 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Resolutions Per Hour |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  | 1636 | 2.5 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Resolutions Per Hour |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolutions per hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Log(Resolutions per hour) | full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average handle time | full sample |  | reference |  | 3523 | 43 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Average Handle Time (Min) |
| T1 | T1 | C | Average handle time | full sample |  | supporting |  | 1636 | 35 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Average Handle Time (Min) |
| T1 | T1 | C | Average handle time | full sample |  | main | ✓ |  |  |  | _3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | C |  | Chats per hour | full sample |  | reference | ✓ |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats per hour | full sample |  | main | ✓ |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | C |  | Resolution rate | full sample |  | reference |  | 3523 | 0.78 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Resolution Rate |
| T1 | T1 | C | Resolution rate | full sample |  | supporting |  | 1636 | 0.84 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Resolution Rate |
| T1 | T1 | C | Resolution rate | full sample |  | main | ✓ |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | C |  | Customer satisfaction (NPS) | full sample |  | reference |  | 3523 | 78 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer satisfaction (NPS) | full sample |  | supporting |  | 1636 | 80 |  |  |  |  | Table 1, col Never Treated; Treated, Post, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer satisfaction (NPS) | full sample |  | main | ✓ |  |  |  | _0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | C |  | Log(Average handle time) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Average handle time) | full sample |  | main | ✓ |  |  |  | _0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Log(Chats per hour) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Chats per hour) | full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolution rate) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Resolution rate) | full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Log(Customer satisfaction (NPS)) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | T1 | C | Log(Customer satisfaction (NPS)) | full sample |  | main | ✓ |  |  |  | _0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Mean customer sentiment | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean customer sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Mean agent sentiment | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean agent sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Log(Resolutions per hour) | Agent Skill at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions per hour) | Agent Skill at AI Deployment |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Log(Resolutions per hour) | Agent Tenure at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions per hour) | Agent Tenure at AI Deployment |  | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | T1 | C | Log(Resolutions per hour) | Initial Adherence at AI Deployment |  | supporting |  |  |  |  | 10% |  |  | text |
| T1 | C |  | Log(Resolutions per hour) | Initial Adherence at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Log(Resolutions per hour) | Initial Adherence at AI Deployment |  | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | C |  | Attrition likelihood | Agent Tenure at AI Deployment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Attrition likelihood | Agent Tenure at AI Deployment |  | main | ✓ |  |  |  | 10 |  |  | text |

### Checks: 8 failing, 56 warnings

- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.476 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[18].effect:se` number_not_in_quote: se = 0.0363 does not appear in its quote
- **fail** `tasks[0].results[21].effect:se` number_not_in_quote: se = 0.00717 does not appear in its quote
- **fail** `tasks[0].results[24].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` n_not_in_quote: n = 3523 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 13225 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0542 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 12776 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0211 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0188 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 3523 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 21885 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 3523 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 12328 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 3523 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[est_E1_Tab2_1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_Tab2_2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_Tab2_3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E3_Tab3_1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E4_Tab3_2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E5_Tab3_3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E6_Tab3_4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E11_Tab4_1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E12_Tab4_2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Share US Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct Locations” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Average Chats per Month” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “St. Average Handle Time (Min)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, Pre” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Treated, Post” of Table 1 is never cited although the panel is in use
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 12 of 20
- estimands: 26 in both runs, 31 only here, 25 only in r2
- estimates: 18 stable, 9 with a differing field, 3 without a counterpart in r2, 0 extra in r2 (14 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_Tab1: run r2 gives role=robustness
- `tasks[0].results[8]`: estimate est_E2_Tab2_6: run r2 gives role=supporting
- `tasks[0].results[15]`: estimate est_E3_Tab1: run r2 gives role=robustness
- `tasks[0].results[20]`: estimate est_E5_Tab1: run r2 gives role=robustness
- `tasks[0].results[23]`: estimate est_E6_Tab1: run r2 gives role=robustness
- `tasks[0].results[26]`: estimate est_E7_Tab3_5: run r2 gives role=supporting
- `tasks[0].results[28]`: estimate est_E8_Tab3_6: run r2 gives role=supporting
- `tasks[0].results[30]`: estimate est_E9_Tab3_7: run r2 gives role=supporting
- `tasks[0].results[32]`: estimate est_E10_Tab3_8: run r2 gives role=supporting
- `study.period_start_year`: None by 2 of 3 readings; also 2020 (1)
- `study.period_end_year`: None by 2 of 3 readings; also 2021 (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('entry_level', 'inequality') (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also human_review (1)
