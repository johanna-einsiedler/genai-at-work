# Split extraction, a trial — Use of Generative Artificial Intelligence (75479789327d)

Four passes run 2026-11-30 23:30 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 42,419 input and 10,650 output tokens, about $0.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chat Handling | Customer support agents handle technical support chats for U.S.-based small business owners. The study measures their performance, conversation quality, and behavior with and without the assistance of a generative AI tool that provides real-time response suggestions and technical documentation. The study also tests retention of skills during AI software outages (measured without AI). | 5,172 customer support agents from a Fortune 500 business process software firm | p. 1 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Without AI assistance | Agents resolve customer issues without access to the generative AI tool (includes pre-adoption periods and never-treated agents). | Customer support agents |  |  | p. 6 ✓ “those who never received access to the AI tool during the study period (“never treated”), observations before AI access for agents who eventually adopted it (“treated, pre”)” |
| T1 | T1 |  |  | With AI assistance | Access to an AI system that monitors chats and provides real-time response suggestions and links to technical documentation. | Treated customer support agents | 1636 | p. 6 ✓ “Of these, 1.2 million chats were handled by 1,636 agents during the post-AI adoption period.” | p. 1 ✓ “It monitors customer chats and provides agents with realtime suggestions for how to respond.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_RPH | Resolutions Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | The number of customer issues an agent successfully resolves per hour, aggregated at the agent-month level. | p. 6 ✓ “resolutions per hour (RPH), which represents the number of chats an agent successfully resolves per hour.” |
| O_AHT | Average Handle Time | minutes | down | performance | duration | productivity_time | worker | The average duration required for an agent to complete a customer chat. | p. 5 ✓ “Average Handle Time (AHT): The average duration required for an agent to complete a customer chat.” |
| O_CPH | Chats Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | The number of chats an agent manages per hour, accounting for multitasking. | p. 6 ✓ “Chats Per Hour (CPH): The number of chats an agent manages per hour, accounting for multitasking.” |
| O_RR | Resolution Rate | percentage | up | performance | pass_rate | productivity_quality | worker | The proportion of conversations where the agent successfully resolves the customer's issue. | p. 6 ✓ “Resolution Rate (RR): The proportion of chats successfully resolved.” |
| O_NPS | Net Promoter Score | score | up | performance | rating | productivity_quality | recipient | A customer satisfaction metric derived from post-chat surveys, representing the percentage of customers who would recommend the agent minus those who would not. | p. 6 ✓ “Net Promoter Score (NPS): A customer satisfaction metric derived from post-chat surveys” |
| O_Cust_Sent | Customer Sentiment | index (-1 to 1) | up | behaviour |  | secondary_outcome | recipient | Sentiment analysis using the SiEBERT language model on customer responses in each conversation, aggregated at a monthly level. | p. 10 ✓ “We calculate separate sentiment scores for customer and agent responses in each conversation, then aggregate these scores at a monthly level” |
| O_Agent_Sent | Agent Sentiment | index (-1 to 1) | neutral | behaviour |  | secondary_outcome | worker | Sentiment analysis using the SiEBERT language model on agent responses in each conversation, aggregated at a monthly level. | p. 10 ✓ “agent sentiment remains consistently high, as agents are trained to be courteous” |
| O_Escalation | Managerial Escalation | frequency | down | behaviour |  | productivity_quality | recipient | The frequency of customers requesting to speak to a manager during the chat. | p. 11 ✓ “the frequency of customers requesting to speak to a manager.” |
| O_Attrition | Attrition | indicator | down | labour_market |  | employment_hiring | worker | An indicator variable equal to 1 if the agent leaves the job in a given year-month. | p. 17 ✓ “attritit is equal to 1 if agent i leaves in year-month t.” |
| O_Comprehensibility | Comprehensibility | score (1 to 5) | up | performance | rating | productivity_quality | output | Assessed by an LLM on whether the agent produces text that is cogent and easy to understand. | p. 9 ✓ “The comprehensibility score assesses whether the agent produces text that is cogent and easy to understand” |
| O_Native_Fluency | Native Fluency | score (1 to 5) | up | performance | rating | productivity_quality | output | Assessed by an LLM on whether the text was likely to have been produced by a native speaker of American English. | p. 9 ✓ “native fluency focuses on whether the text was likely to have been produced by a native speaker” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_RPH | full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for full sample | p. 1 ✓ “access to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to resolve per hour.” |
| E2 | T1 | T1 vs C | O_AHT | full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for full sample | p. 2 ✓ “decline in the time it takes an agent to handle an individual chat” |
| E3 | T1 | T1 vs C | O_CPH | full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for full sample | p. 2 ✓ “increase in the number of chats that an agent handles per hour” |
| E4 | T1 | T1 vs C | O_RR | full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for full sample | p. 2 ✓ “small increase in the share of chats that are successfully resolved.” |
| E5 | T1 | T1 vs C | O_NPS | full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for full sample | p. 6 ✓ “Panel E indicates no significant differences in customer satisfaction (NPS) between AI-enabled and non-AI agents.” |
| E6 | T1 | T1 vs C | O_Cust_Sent | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for full sample | p. 11 ✓ “The introduction of AI assistance brings a noticeable and lasting improvement in customer sentiment.” |
| E7 | T1 | T1 vs C | O_Agent_Sent | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Agent Sentiment, for full sample | p. 11 ✓ “while customer sentiment improves, agent sentiment remains largely unchanged.” |
| E8 | T1 | T1 vs C | O_Escalation | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for full sample | p. 11 ✓ “customers are less likely to feel the need to escalate their concerns, leading to a measurable decline in such requests.” |
| E9 | T1 | T1 vs C | O_Attrition | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for full sample | p. 12 ✓ “AI assistance is associated with a significant reduction in attrition” |
| E10 | T1 | T1 vs C | O_Comprehensibility | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Comprehensibility, for full sample | p. 9 ✓ “AI assistance improves overall language fluency.” |
| E11 | T1 | T1 vs C | O_Native_Fluency | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Native Fluency, for full sample | p. 7 ✓ “AI support helps enhance agents’ English language proficiency” |
| E12 | T1 | T1 vs C | O_RPH | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E13 | T1 | T1 vs C | O_RR | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E14 | T1 | T1 vs C | O_NPS | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E15 | T1 | T1 vs C | O_AHT | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E16 | T1 | T1 vs C | O_CPH | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E17 | T1 | T1 vs C | O_Escalation | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 1 (lowest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E18 | T1 | T1 vs C | O_Cust_Sent | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 1 (lowest) | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E19 | T1 | T1 vs C | O_Attrition | skill quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 1 (lowest) | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E20 | T1 | T1 vs C | O_RPH | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E21 | T1 | T1 vs C | O_RR | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E22 | T1 | T1 vs C | O_NPS | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E23 | T1 | T1 vs C | O_AHT | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E24 | T1 | T1 vs C | O_CPH | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E25 | T1 | T1 vs C | O_Escalation | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 2 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E26 | T1 | T1 vs C | O_Cust_Sent | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 2 | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E27 | T1 | T1 vs C | O_Attrition | skill quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 2 | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E28 | T1 | T1 vs C | O_RPH | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E29 | T1 | T1 vs C | O_RR | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E30 | T1 | T1 vs C | O_NPS | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E31 | T1 | T1 vs C | O_AHT | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E32 | T1 | T1 vs C | O_CPH | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E33 | T1 | T1 vs C | O_Escalation | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 3 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E34 | T1 | T1 vs C | O_Cust_Sent | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 3 | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E35 | T1 | T1 vs C | O_Attrition | skill quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 3 | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E36 | T1 | T1 vs C | O_RPH | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E37 | T1 | T1 vs C | O_RR | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E38 | T1 | T1 vs C | O_NPS | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E39 | T1 | T1 vs C | O_AHT | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E40 | T1 | T1 vs C | O_CPH | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E41 | T1 | T1 vs C | O_Escalation | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 4 | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E42 | T1 | T1 vs C | O_Cust_Sent | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 4 | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E43 | T1 | T1 vs C | O_Attrition | skill quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 4 | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E44 | T1 | T1 vs C | O_RPH | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E45 | T1 | T1 vs C | O_RR | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E46 | T1 | T1 vs C | O_NPS | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E47 | T1 | T1 vs C | O_AHT | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E48 | T1 | T1 vs C | O_CPH | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E49 | T1 | T1 vs C | O_Escalation | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 5 (highest) | p. 15 ✓ “We estimate this equation separately for each of our outcome variables... resolutions per hour... call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E50 | T1 | T1 vs C | O_Cust_Sent | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 5 (highest) | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E51 | T1 | T1 vs C | O_Attrition | skill quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 5 (highest) | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E52 | T1 | T1 vs C | O_RPH | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 0 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E53 | T1 | T1 vs C | O_RR | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 0 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E54 | T1 | T1 vs C | O_NPS | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 0 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E55 | T1 | T1 vs C | O_AHT | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 0 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E56 | T1 | T1 vs C | O_CPH | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 0 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E57 | T1 | T1 vs C | O_Escalation | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 0 months tenure | p. 11 ✗ “decline in escalation requests is more significant for these agents [less-experienced and lower-skilled agents].” |
| E58 | T1 | T1 vs C | O_Cust_Sent | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 0 months tenure | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E59 | T1 | T1 vs C | O_Attrition | 0 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 0 months tenure | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E60 | T1 | T1 vs C | O_RPH | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 1-2 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E61 | T1 | T1 vs C | O_RR | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 1-2 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E62 | T1 | T1 vs C | O_NPS | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 1-2 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E63 | T1 | T1 vs C | O_AHT | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 1-2 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E64 | T1 | T1 vs C | O_CPH | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 1-2 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E65 | T1 | T1 vs C | O_Escalation | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 1-2 months tenure | p. 11 ✗ “decline in escalation requests is more significant for these agents [less-experienced and lower-skilled agents].” |
| E66 | T1 | T1 vs C | O_Cust_Sent | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 1-2 months tenure | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E67 | T1 | T1 vs C | O_Attrition | 1-2 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 1-2 months tenure | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E68 | T1 | T1 vs C | O_RPH | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 3-6 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E69 | T1 | T1 vs C | O_RR | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 3-6 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E70 | T1 | T1 vs C | O_NPS | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 3-6 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E71 | T1 | T1 vs C | O_AHT | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 3-6 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E72 | T1 | T1 vs C | O_CPH | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 3-6 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E73 | T1 | T1 vs C | O_Escalation | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 3-6 months tenure | p. 11 ✗ “decline in escalation requests is more significant for these agents [less-experienced and lower-skilled agents].” |
| E74 | T1 | T1 vs C | O_Cust_Sent | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 3-6 months tenure | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E75 | T1 | T1 vs C | O_Attrition | 3-6 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 3-6 months tenure | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E76 | T1 | T1 vs C | O_RPH | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 7-12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E77 | T1 | T1 vs C | O_RR | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 7-12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E78 | T1 | T1 vs C | O_NPS | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 7-12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E79 | T1 | T1 vs C | O_AHT | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 7-12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E80 | T1 | T1 vs C | O_CPH | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 7-12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E81 | T1 | T1 vs C | O_Escalation | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 7-12 months tenure | p. 11 ✗ “decline in escalation requests is more significant for these agents [less-experienced and lower-skilled agents].” |
| E82 | T1 | T1 vs C | O_Cust_Sent | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 7-12 months tenure | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E83 | T1 | T1 vs C | O_Attrition | 7-12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 7-12 months tenure | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E84 | T1 | T1 vs C | O_RPH | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for >12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E85 | T1 | T1 vs C | O_RR | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for >12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E86 | T1 | T1 vs C | O_NPS | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for >12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E87 | T1 | T1 vs C | O_AHT | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for >12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E88 | T1 | T1 vs C | O_CPH | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for >12 months tenure | p. 15 ✓ “include our main measure of productivity for agent i in year-month t (resolutions per hour), as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E89 | T1 | T1 vs C | O_Escalation | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for >12 months tenure | p. 11 ✗ “decline in escalation requests is more significant for these agents [less-experienced and lower-skilled agents].” |
| E90 | T1 | T1 vs C | O_Cust_Sent | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for >12 months tenure | p. 11 ✓ “greatest benefits are seen among agents with lower skill levels or less experience.” |
| E91 | T1 | T1 vs C | O_Attrition | >12 months tenure |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for >12 months tenure | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment.” |
| E92 | T1 | T1 vs C | O_RPH | adherence quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 1 (lowest) | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence... yit is the resolutions per hour” |
| E93 | T1 | T1 vs C | O_AHT | adherence quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 1 (lowest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E94 | T1 | T1 vs C | O_CPH | adherence quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 1 (lowest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E95 | T1 | T1 vs C | O_RR | adherence quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 1 (lowest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E96 | T1 | T1 vs C | O_NPS | adherence quintile 1 (lowest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 1 (lowest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E97 | T1 | T1 vs C | O_RPH | adherence quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 2 | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence... yit is the resolutions per hour” |
| E98 | T1 | T1 vs C | O_AHT | adherence quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 2 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E99 | T1 | T1 vs C | O_CPH | adherence quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 2 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E100 | T1 | T1 vs C | O_RR | adherence quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 2 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E101 | T1 | T1 vs C | O_NPS | adherence quintile 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 2 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E102 | T1 | T1 vs C | O_RPH | adherence quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 3 | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence... yit is the resolutions per hour” |
| E103 | T1 | T1 vs C | O_AHT | adherence quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 3 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E104 | T1 | T1 vs C | O_CPH | adherence quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 3 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E105 | T1 | T1 vs C | O_RR | adherence quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 3 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E106 | T1 | T1 vs C | O_NPS | adherence quintile 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 3 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E107 | T1 | T1 vs C | O_RPH | adherence quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 4 | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence... yit is the resolutions per hour” |
| E108 | T1 | T1 vs C | O_AHT | adherence quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 4 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E109 | T1 | T1 vs C | O_CPH | adherence quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 4 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E110 | T1 | T1 vs C | O_RR | adherence quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 4 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E111 | T1 | T1 vs C | O_NPS | adherence quintile 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 4 | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E112 | T1 | T1 vs C | O_RPH | adherence quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 5 (highest) | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence... yit is the resolutions per hour” |
| E113 | T1 | T1 vs C | O_AHT | adherence quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 5 (highest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E114 | T1 | T1 vs C | O_CPH | adherence quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 5 (highest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E115 | T1 | T1 vs C | O_RR | adherence quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 5 (highest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E116 | T1 | T1 vs C | O_NPS | adherence quintile 5 (highest) |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 5 (highest) | p. 7 ✓ “strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH), while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E117 | T1 | T1 vs C | O_AHT | topic frequency category 1 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 1 | p. 16 ✓ “estimates the impact of AI assistance on chat duration for chats in the topic frequency category r” |
| E118 | T1 | T1 vs C | O_AHT | topic frequency category 2 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 2 | p. 16 ✓ “estimates the impact of AI assistance on chat duration for chats in the topic frequency category r” |
| E119 | T1 | T1 vs C | O_AHT | topic frequency category 3 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 3 | p. 16 ✓ “estimates the impact of AI assistance on chat duration for chats in the topic frequency category r” |
| E120 | T1 | T1 vs C | O_AHT | topic frequency category 4 |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 4 | p. 16 ✓ “estimates the impact of AI assistance on chat duration for chats in the topic frequency category r” |
| E121 | T1 | T1 vs C | O_Comprehensibility | lower initial fluency |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Comprehensibility, for lower initial fluency | p. 9 ✓ “AI assistance improves overall language fluency.” |
| E122 | T1 | T1 vs C | O_Native_Fluency | lower initial fluency |  | ai_vs_no_ai |  |  | In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Native Fluency, for lower initial fluency | p. 7 ✓ “AI support helps enhance agents’ English language proficiency” |

## b. The exhibits as printed

### Figure 1 (p. 14) — Figure 1: Raw Productivity Distributions, by AI Treatment A. Resolutions Per Hour

The figure is mentioned but contains no data or chart in the provided text.

### Numbers stated in the text

- p. 1 ✓ “We find that ac cess to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to re solve per hour.” — Increase in agent productivity due to AI assistance.
- p. 1 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” — Sample size of customer support agents.
- p. 2 ✓ “First, AI assistance increases worker productivity, resulting in a 15% increase in the number of chats that an agent successfully resolves per hour.” — Increase in chats successfully resolved per hour.
- p. 2 ✓ “We find that less -skilled and less-experienced workers improve significantly across all productivity measures we consider, including approximate in crease of 30% in the number of issues they are able to resolve per hour.” — Productivity increase for less-skilled and less-experienced workers.
- p. 2 ✓ “Access to the AI tool helps newer agents move more quickly dow n the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” — Comparison of tenure performance between treated and untreated agents.
- p. 4 ✓ “Our dataset includes approximately 3 million customer interactions from 5,172 agents.” — Total sample size of interactions and agents.
- p. 4 ✓ “Of these, 1.2 million chats were handled by 1,636 agents during the post -AI adoption period.” — Sample size of chats and agents post-AI adoption.
- p. 4 ✓ “A majority of the agents in our dataset —89%—are based outside the United States, primarily in the Philippines.” — Percentage of agents based outside the United States.
- p. 5 ✓ “Support sessions were relatively lengthy, averaging about 40 minutes, as a significant portion of the conversation was dedicated to diagnosing the core technical issue.” — Average duration of customer support sessions.
- p. 5 ✓ “While specific salary data is unavailable, interviews with managers suggest that performance bonuses make up approximately 20% to 40% of an agent's total earnings.” — Share of total earnings from performance bonuses.
- p. 5 ✓ “Agents could access the AI tool only after completing a structured three-hour online training session, conducted by the AI firm.” — Duration of the AI tool training session.
- p. 6 ✓ “In October 2020, only around 5% of active team members had access to AI assistance, but this figure increased to approximately 70% by January 2021.” — Percentage of active team members with AI access over time.
- p. 6 ✓ “Our dataset includes approximately 3 million customer interactions from 5,172 agents.” — Total sample size of interactions and agents.
- p. 6 ✓ “Of these, 1.2 million chats were handled by 1,636 agents during the post -AI adoption period.” — Sample size of chats and agents post-AI adoption.
- p. 6 ✓ “A majority of the agents in our dataset —89%—are based outside the United States, primarily in the Philippines.” — Percentage of agents based outside the United States.
- p. 6 ✓ “Focusing on our main productivity measure, Panel A of Figure 1 and Table 1 show that nevertreated agents resolve an average o f 1.7 chats per hour, whereas posttreatment agents resolve 2.5 chats per hour.” — Average chats resolved per hour for never-treated vs post-treatment agents.
- p. 6 ✓ “Some of this difference may be due to initial selection: treated agents have higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never treated agents (1.7).” — Pre-treatment resolutions per hour for treated vs never-treated agents.
- p. 6 ✓ “Looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents have a lower average handle time of 35 minutes.” — Average handle times for pre-treatment, never-treated, and post-treatment agents.
- p. 7 ✓ “On average, agents incorporate AI recommendations 35% of the time, demonstrating a selective approach to AI guidance.” — Average rate at which agents incorporate AI recommendations.
- p. 7 ✓ “On average, agents incorporate 38% of AI suggestions, with adherence rates ranging betwee n 23% and 50%.” — Average and range of AI suggestion adherence rates.
- p. 7 ✓ “Even agents with the lowest adherence levels still experienced around a 10% increase in productivity after AI adoption.” — Productivity increase for agents with the lowest AI adherence.
- p. 7 ✓ “Agents who followed AI recommendations the most —falling in the highest adherence category — saw productivity gains of nearly 25%, more than twice the improvement observed in the lowest adherence group.” — Productivity increase for agents in the highest AI adherence category.
- p. 8 ✓ “For example, those in the bottom adherence group initially follow AI recommendations less than 20% of t he time but, within five months, their adherence increases by over 50%, reaching a compliance rate of just over half.” — Adherence growth over time for the bottom adherence group.
- p. 8 ✓ “More experienced workers are initially less likely to follow AI recommendations, with adherence rates around 30% for those with over a year of experience compared to 37% for those with less than three months.” — Initial AI adherence rates based on worker experience.
- p. 9 ✓ “In our data, 80% of the agents are based in the Philippines, where many residents are fluent English speakers.” — Percentage of agents based in the Philippines.
- p. 12 ✓ “The result is a notable decrease in turnover rates—approximately 40% lower than the baseline attrition rate for this group.” — Decrease in turnover rates for newer agents.
- p. 12 ✓ “Our findings reveal that AI -generated recommendations enhance overall worker productivity by 15%, with the most significant improvements seen among less -experienced and lower -skilled agents.” — Overall productivity enhancement from AI recommendations.
- p. 12 ✓ “A preliminary estimate suggests that the company could handle the same number of customer support cases with 12% fewer working hours.” — Estimated reduction in working hours needed due to AI efficiency.

## c. The estimates mapped to the estimands

### E1 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Difference-in-differences, percentage change from baseline |  |  |  |  |  |  |  | 15% | 15.0 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “First, AI assistance increases worker productivity, resulting in a 15% increase in the number of chats that an agent successfully resolves per hour.” |  |
| E1_raw | supporting | text | Descriptive comparison of post-treatment to never-treated agents |  | 1.7 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Focusing on our main productivity measure, Panel A of Figure 1 and Table 1 show that nevertreated agents resolve an average o f 1.7 chats per hour, whereas posttreatment agents resolve 2.5 chats per hour.” |  |

*Why E1_main is the main estimate:* This is the primary causal effect estimate stated in the text.

### E2 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_raw | main | text | Descriptive comparison of post-treatment to never-treated and pre-treatment agents |  | 40.0 |  |  | 35.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents have a lower average handle time of 35 minutes.” |  |

*Why E2_raw is the main estimate:* The only numerical estimate provided for this outcome.

### E3 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for full sample

*No estimate mapped.*

### E4 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for full sample

*No estimate mapped.*

### E5 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for full sample

*No estimate mapped.*

### E6 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for full sample

*No estimate mapped.*

### E7 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Agent Sentiment, for full sample

*No estimate mapped.*

### E8 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for full sample

*No estimate mapped.*

### E9 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for full sample

*No estimate mapped.*

### E10 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Comprehensibility, for full sample

*No estimate mapped.*

### E11 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Native Fluency, for full sample

*No estimate mapped.*

### E12 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 1 (lowest)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | text | Difference-in-differences, percentage change from baseline |  |  |  |  |  |  |  | 30% | 30.0 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “We find that less -skilled and less-experienced workers improve significantly across all productivity measures we consider, including approximate in crease of 30% in the number of issues they are able to resolve per hour.” |  |

*Why E12_main is the main estimate:* This is the primary causal effect estimate for this subgroup stated in the text.

### E13 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 1 (lowest)

*No estimate mapped.*

### E14 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 1 (lowest)

*No estimate mapped.*

### E15 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 1 (lowest)

*No estimate mapped.*

### E16 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 1 (lowest)

*No estimate mapped.*

### E17 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 1 (lowest)

*No estimate mapped.*

### E18 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 1 (lowest)

*No estimate mapped.*

### E19 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 1 (lowest)

*No estimate mapped.*

### E20 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 2

*No estimate mapped.*

### E21 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 2

*No estimate mapped.*

### E22 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 2

*No estimate mapped.*

### E23 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 2

*No estimate mapped.*

### E24 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 2

*No estimate mapped.*

### E25 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 2

*No estimate mapped.*

### E26 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 2

*No estimate mapped.*

### E27 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 2

*No estimate mapped.*

### E28 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 3

*No estimate mapped.*

### E29 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 3

*No estimate mapped.*

### E30 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 3

*No estimate mapped.*

### E31 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 3

*No estimate mapped.*

### E32 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 3

*No estimate mapped.*

### E33 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 3

*No estimate mapped.*

### E34 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 3

*No estimate mapped.*

### E35 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 3

*No estimate mapped.*

### E36 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 4

*No estimate mapped.*

### E37 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 4

*No estimate mapped.*

### E38 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 4

*No estimate mapped.*

### E39 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 4

*No estimate mapped.*

### E40 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 4

*No estimate mapped.*

### E41 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 4

*No estimate mapped.*

### E42 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 4

*No estimate mapped.*

### E43 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 4

*No estimate mapped.*

### E44 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for skill quintile 5 (highest)

*No estimate mapped.*

### E45 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for skill quintile 5 (highest)

*No estimate mapped.*

### E46 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for skill quintile 5 (highest)

*No estimate mapped.*

### E47 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for skill quintile 5 (highest)

*No estimate mapped.*

### E48 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for skill quintile 5 (highest)

*No estimate mapped.*

### E49 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for skill quintile 5 (highest)

*No estimate mapped.*

### E50 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for skill quintile 5 (highest)

*No estimate mapped.*

### E51 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for skill quintile 5 (highest)

*No estimate mapped.*

### E52 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 0 months tenure

*No estimate mapped.*

### E53 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 0 months tenure

*No estimate mapped.*

### E54 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 0 months tenure

*No estimate mapped.*

### E55 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 0 months tenure

*No estimate mapped.*

### E56 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 0 months tenure

*No estimate mapped.*

### E57 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 0 months tenure

*No estimate mapped.*

### E58 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 0 months tenure

*No estimate mapped.*

### E59 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 0 months tenure

*No estimate mapped.*

### E60 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 1-2 months tenure

*No estimate mapped.*

### E61 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 1-2 months tenure

*No estimate mapped.*

### E62 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 1-2 months tenure

*No estimate mapped.*

### E63 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 1-2 months tenure

*No estimate mapped.*

### E64 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 1-2 months tenure

*No estimate mapped.*

### E65 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 1-2 months tenure

*No estimate mapped.*

### E66 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 1-2 months tenure

*No estimate mapped.*

### E67 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 1-2 months tenure

*No estimate mapped.*

### E68 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 3-6 months tenure

*No estimate mapped.*

### E69 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 3-6 months tenure

*No estimate mapped.*

### E70 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 3-6 months tenure

*No estimate mapped.*

### E71 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 3-6 months tenure

*No estimate mapped.*

### E72 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 3-6 months tenure

*No estimate mapped.*

### E73 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 3-6 months tenure

*No estimate mapped.*

### E74 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 3-6 months tenure

*No estimate mapped.*

### E75 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 3-6 months tenure

*No estimate mapped.*

### E76 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for 7-12 months tenure

*No estimate mapped.*

### E77 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for 7-12 months tenure

*No estimate mapped.*

### E78 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for 7-12 months tenure

*No estimate mapped.*

### E79 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for 7-12 months tenure

*No estimate mapped.*

### E80 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for 7-12 months tenure

*No estimate mapped.*

### E81 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for 7-12 months tenure

*No estimate mapped.*

### E82 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for 7-12 months tenure

*No estimate mapped.*

### E83 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for 7-12 months tenure

*No estimate mapped.*

### E84 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for >12 months tenure

*No estimate mapped.*

### E85 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for >12 months tenure

*No estimate mapped.*

### E86 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for >12 months tenure

*No estimate mapped.*

### E87 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for >12 months tenure

*No estimate mapped.*

### E88 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for >12 months tenure

*No estimate mapped.*

### E89 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Managerial Escalation, for >12 months tenure

*No estimate mapped.*

### E90 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Customer Sentiment, for >12 months tenure

*No estimate mapped.*

### E91 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Attrition, for >12 months tenure

*No estimate mapped.*

### E92 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 1 (lowest)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_text | main | text | Difference in productivity for agents with the lowest adherence levels |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Even agents with the lowest adherence levels still experienced around a 10% increase in productivity after AI adoption.” |  |

*Why E92_text is the main estimate:* Stated in the main text as a key finding for the lowest adherence subgroup.

### E93 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 1 (lowest)

*No estimate mapped.*

### E94 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 1 (lowest)

*No estimate mapped.*

### E95 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 1 (lowest)

*No estimate mapped.*

### E96 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 1 (lowest)

*No estimate mapped.*

### E97 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 2

*No estimate mapped.*

### E98 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 2

*No estimate mapped.*

### E99 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 2

*No estimate mapped.*

### E100 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 2

*No estimate mapped.*

### E101 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 2

*No estimate mapped.*

### E102 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 3

*No estimate mapped.*

### E103 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 3

*No estimate mapped.*

### E104 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 3

*No estimate mapped.*

### E105 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 3

*No estimate mapped.*

### E106 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 3

*No estimate mapped.*

### E107 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 4

*No estimate mapped.*

### E108 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 4

*No estimate mapped.*

### E109 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 4

*No estimate mapped.*

### E110 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 4

*No estimate mapped.*

### E111 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 4

*No estimate mapped.*

### E112 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolutions Per Hour, for adherence quintile 5 (highest)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_text | main | text | Difference in productivity for agents with the highest adherence levels |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Agents who followed AI recommendations the most —falling in the highest adherence category — saw productivity gains of nearly 25%, more than twice the improvement observed in the lowest adherence group.” |  |

*Why E112_text is the main estimate:* Stated in the main text as a key finding for the highest adherence subgroup.

### E113 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for adherence quintile 5 (highest)

*No estimate mapped.*

### E114 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Chats Per Hour, for adherence quintile 5 (highest)

*No estimate mapped.*

### E115 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Resolution Rate, for adherence quintile 5 (highest)

*No estimate mapped.*

### E116 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Net Promoter Score, for adherence quintile 5 (highest)

*No estimate mapped.*

### E117 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 1

*No estimate mapped.*

### E118 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 2

*No estimate mapped.*

### E119 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 3

*No estimate mapped.*

### E120 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Average Handle Time, for topic frequency category 4

*No estimate mapped.*

### E121 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Comprehensibility, for lower initial fluency

*No estimate mapped.*

### E122 — In Customer Support Chat Handling, With AI assistance versus Without AI assistance on Native Fluency, for lower initial fluency

*No estimate mapped.*

### Estimands without a number

- E3: The text states that chats per hour follows a similar pattern but prints no effect size or mean for it.
- E4: The text states an improvement in resolution rate but prints no numbers for it.
- E5: The text states there is no significant difference in NPS but prints no numerical estimates for it.
- E6: The text describes customer sentiment increasing by a significant margin but prints no numerical effect.
- E7: The text describes agent sentiment as largely unchanged but prints no numerical estimates.
- E8: The text mentions a measurable decline in escalation requests but prints no numerical estimates.
- E9: The text mentions lowered turnover rates across all skill levels but prints no specific number for the full sample.
- E10: The text mentions improvements in comprehensibility and fluency but prints no numerical effect.
- E11: The text states an improvement in native language fluency but prints no numerical estimates.
- E13: The text states improvements across all productivity measures for less-skilled workers but prints no specific number for resolution rate.
- E14: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E15: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E16: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E17: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E18: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E19: The text states significant improvements for lower-skilled workers but prints no specific numbers for this outcome.
- E20: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E21: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E22: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E23: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E24: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E25: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E26: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E27: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E28: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E29: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E30: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E31: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E32: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E33: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E34: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E35: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E36: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E37: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E38: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E39: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E40: The text mentions minimal impacts for more-skilled workers but prints no specific numbers for this skill quintile.
- E41: The text discusses the impact on escalation for different skill levels qualitatively but provides no specific point estimate for skill quintile 4.
- E42: The text discusses the impact on customer sentiment for different skill levels qualitatively but provides no specific point estimate for skill quintile 4.
- E43: The text discusses the impact on attrition for different skill levels qualitatively but provides no specific point estimate for skill quintile 4.
- E44: The text mentions minimal impacts on productivity for more-skilled workers but provides no specific point estimate for skill quintile 5.
- E45: No specific point estimate is provided for resolution rate for skill quintile 5.
- E46: No specific point estimate is provided for NPS for skill quintile 5.
- E47: No specific point estimate is provided for average handle time for skill quintile 5.
- E48: No specific point estimate is provided for chats per hour for skill quintile 5.
- E49: No specific point estimate is provided for managerial escalation for skill quintile 5.
- E50: No specific point estimate is provided for customer sentiment for skill quintile 5.
- E51: No specific point estimate is provided for attrition for skill quintile 5.
- E52: The text describes estimating effects by tenure months but provides no point estimate for resolutions per hour for 0 months tenure.
- E53: The text describes estimating effects by tenure months but provides no point estimate for resolution rate for 0 months tenure.
- E54: The text describes estimating effects by tenure months but provides no point estimate for NPS for 0 months tenure.
- E55: The text describes estimating effects by tenure months but provides no point estimate for average handle time for 0 months tenure.
- E56: The text describes estimating effects by tenure months but provides no point estimate for chats per hour for 0 months tenure.
- E57: No point estimate is provided for managerial escalation for 0 months tenure.
- E58: No point estimate is provided for customer sentiment for 0 months tenure.
- E59: No point estimate is provided for attrition for 0 months tenure.
- E60: No point estimate is provided for resolutions per hour for 1-2 months tenure.
- E61: No point estimate is provided for resolution rate for 1-2 months tenure.
- E62: No point estimate is provided for NPS for 1-2 months tenure.
- E63: No point estimate is provided for average handle time for 1-2 months tenure.
- E64: No point estimate is provided for chats per hour for 1-2 months tenure.
- E65: No point estimate is provided for managerial escalation for 1-2 months tenure.
- E66: No point estimate is provided for customer sentiment for 1-2 months tenure.
- E67: No point estimate is provided for attrition for 1-2 months tenure.
- E68: No point estimate is provided for resolutions per hour for 3-6 months tenure.
- E69: No point estimate is provided for resolution rate for 3-6 months tenure.
- E70: No point estimate is provided for NPS for 3-6 months tenure.
- E71: No point estimate is provided for average handle time for 3-6 months tenure.
- E72: No point estimate is provided for chats per hour for 3-6 months tenure.
- E73: No point estimate is provided for managerial escalation for 3-6 months tenure.
- E74: No point estimate is provided for customer sentiment for 3-6 months tenure.
- E75: No point estimate is provided for attrition for 3-6 months tenure.
- E76: No point estimate is provided for resolutions per hour for 7-12 months tenure.
- E77: No point estimate is provided for resolution rate for 7-12 months tenure.
- E78: No point estimate is provided for NPS for 7-12 months tenure.
- E79: No point estimate is provided for average handle time for 7-12 months tenure.
- E80: No point estimate is provided for chats per hour for 7-12 months tenure.
- E81: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E82: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E83: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E84: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E85: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E86: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E87: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E88: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E89: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E90: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E91: The text indicates these tenure subgroups were analyzed (e.g., tenure categories in the empirical strategy), but no numerical estimates are provided in the main text.
- E93: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E94: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E95: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E96: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E97: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E98: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E99: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E100: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E101: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E102: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E103: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E104: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E105: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E106: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E107: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E108: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E109: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E110: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E111: The paper likely reports estimates for all adherence quintiles in an appendix table, but only mentions the lowest and highest quintiles in the main text.
- E113: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E114: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E115: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E116: The text discusses productivity improvements in AHT, CPH, RR, and NPS across adherence levels qualitatively, but gives no numerical estimates for this specific outcome in this subgroup.
- E117: The paper qualitatively discusses the impact on average handle time across topic frequency categories (from routine to rare) but provides no specific numbers.
- E118: The paper qualitatively discusses the impact on average handle time across topic frequency categories (from routine to rare) but provides no specific numbers.
- E119: The paper qualitatively discusses the impact on average handle time across topic frequency categories (from routine to rare) but provides no specific numbers.
- E120: The paper qualitatively discusses the impact on average handle time across topic frequency categories (from routine to rare) but provides no specific numbers.
- E121: The text describes an improvement in English language proficiency, noting that the greatest improvements are observed among those with lower initial fluency, but it does not report a numerical estimate for comprehensibility.
- E122: The text describes an improvement in English language proficiency, noting that the greatest improvements are observed among those with lower initial fluency, but it does not report a numerical estimate for native fluency.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 12: O_Attrition, subgroup: newer agents with less than six months of experience (approximately 40% lower)

*Pass c was asked in 4 request(s) of 40, 40, 40, 2 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "natural_experiment" (p. 5 ✓) |
| identification_strategy | "difference_in_differences" (p. 6 ✓) |
| experimental_design | "within_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["private_admin_data"] (p. 1 ✓) |
| period_start_year | 2020 (p. 5 ✓) |
| period_start_month | null |
| period_end_year | 2021 (p. 5 ✓) |
| period_end_month | null |
| sample_size | 5172 (p. 6 ✓) |
| preregistered | "not_stated" (p. 6 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | ["inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study analyzes a staggered rollout of an AI assistant at a Fortune 500 company. While managers assigned agents based on limited training capacity (resembling a quasi-experiment), the deployment constraints and staggered nature driven by external operational factors map well to a natural rollout." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer Support Chat Handling" |
| task_label | "customer_interaction" (p. 5 ✓) |
| soc_major_group | "43" (p. 1 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The primary outcome metrics span both pure throughput (handle time, resolutions per hour) and qualitative aspects (NPS, chat sentiment)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "agents working for a Fortune 500 software firm that provides business process software." (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Philippines", "United States"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Agents resolve customer issues without access to the generative AI tool (includes pre-adoption periods and never-treated agents)." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With AI assistance" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "agents working for a Fortune 500 software firm that provides business process software." (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Philippines", "United States"] (p. 4 ✓) |
| n_arm | 1636 (p. 6 ✓) |
| arm_description | "Access to an AI system that monitors chats and provides real-time response suggestions and links to technical documentation." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT)" (p. 1 ✓) |
| ai_role | "human_review" (p. 5 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "adoption" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 11 result row(s) (5 reference-arm rows, 10 marked main). Quotes found: 61/61.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions Per Hour | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | full sample |  | supporting |  |  | 2.5 |  |  |  |  | text |
| T1 | C |  | Average Handle Time | full sample |  | reference | ✓ |  | 40.0 |  |  |  |  | text |
| T1 | T1 | C | Average Handle Time | full sample |  | main | ✓ |  | 35.0 |  |  |  |  | text |
| T1 | C |  | Resolutions Per Hour | skill quintile 1 (lowest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | skill quintile 1 (lowest) |  | main | ✓ |  |  |  | 30% |  |  | text |
| T1 | C |  | Resolutions Per Hour | adherence quintile 1 (lowest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | adherence quintile 1 (lowest) |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Resolutions Per Hour | adherence quintile 5 (highest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | adherence quintile 5 (highest) |  | main | ✓ |  |  |  | 25% |  |  | text |

### Checks: 0 failing, 2 warnings

- **info** `estimates[E92_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E112_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
