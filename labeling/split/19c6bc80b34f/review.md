# Split extraction, a trial — Generative AI at Work (19c6bc80b34f)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,480 input and 78,503 output tokens, about $1.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chats | Customer-support agents answer technical support questions via chat from U.S.-based small business owners. Productivity, quality, and conversational text are measured over a period of time, including during outages (which act as later unaided work). | 5,172 customer-support agents at a Fortune 500 firm | p. 11 ✓ “answering technical support questions from U.S.-based small business owners.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Untreated / Pre-AI | Work without AI assistance. | customer-support agents before they receive AI access | 1340 | p. 15 ✓ “1,340” | p. 14 ✓ “pre-AI observations for those who eventually get access” |
| C2 | T1 | yes | no_ai_concurrent | Never treated | Work without AI assistance for the entire sample period. | agents who never receive access | 3517 | p. 15 ✓ “3,517” | p. 14 ✓ “agents who never have access to the AI tool during our sample period” |
| T1 | T1 |  |  | AI Assisted | Access to an AI system that monitors chats and provides real-time suggestions and links to technical documentation. | treated agents after AI model deployment | 1636 | p. 15 ✓ “1,636” | p. 3 ✓ “The AI system monitors customer chats and provides agents with real-time suggestions for how to respond.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_RPH | Resolutions per hour | chats per hour | up | performance | throughput | productivity_time | worker | the number of customer issues they are able to resolve per hour | p. 2 ✓ “the number of customer issues they are able to resolve per hour.” |
| O_AHT | Average handle time | minutes | down | performance | duration | productivity_time | worker | the average time an agent takes to ﬁnish a chat | p. 15 ✓ “the average time an agent takes to ﬁnish a chat” |
| O_CPH | Chats per hour | chats per hour | up | performance | throughput | productivity_time | worker | the number of chats an agent handles per hour, which accounts for multitasking | p. 15 ✓ “the number of chats an agent handles per hour, which accounts for multitasking” |
| O_RR | Resolution rate | share | up | performance | pass_rate | productivity_quality | worker | the share of chats that are successfully resolved | p. 3 ✓ “the share of chats that are successfully resolved.” |
| O_NPS | Net promoter score | percentage points | up | performance | rating | productivity_quality | recipient | subtracting the percentage of clients who would not recommend an agent from the percentage who would | p. 15 ✓ “subtracting the percentage of clients who would not recommend an agent from the percentage who would.” |
| O_CUST_SENT | Customer sentiment | score | up | performance | rating | productivity_quality | output | compute separate sentiment scores for both agent and customer text | p. 43 ✓ “compute separate sentiment scores for both agent and customer text.” |
| O_AGENT_SENT | Agent sentiment | score | up | performance | rating | productivity_quality | output | sentiment scores for both agent and customer text ... average agent sentiment | p. 43 ✓ “aggregate these chat-level variables into a measure of average agent sentiment” |
| O_MGR_REQ | Requests for manager assistance | share of chats | down | performance | error_count | productivity_quality | recipient | the share of an agent’s chats in which a customer requests to speak to a manager or supervisor | p. 45 ✓ “share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O_DURATION | Chat duration | minutes | down | performance | duration | productivity_time | worker | chat duration at the individual-chat level | p. 33 ✓ “chat duration at the individual-chat level” |
| O_COMPREHEND | Comprehensibility | score (1-5) | up | performance | rating | productivity_quality | output | assesses whether the agent produces text that is cogent and easy to understand, using a scale of 1–5 | p. 39 ✓ “assesses whether the agent produces text that is cogent and easy to understand, using a scale of 1–5” |
| O_FLUENCY | Native fluency | score (1-5) | up | performance | rating | productivity_quality | output | focuses on whether the text was likely to have been produced by a native speaker of American English | p. 39 ✓ “focuses on whether the text was likely to have been produced by a native speaker of American English.” |
| O_ATTR | Attrition | percentage points | down | labour_market |  | employment_hiring | worker | compare attrition rates between AI-assisted agents and untreated agents with equal tenure | p. 46 ✓ “compare attrition rates between AI-assisted agents and untreated agents with equal tenure.” |
| O_SIMILAR | Textual similarity | cosine similarity | neutral | performance | dispersion | performance_dispersion | output | compute the cosine similarity of agents’ text in each given event-time week to their own chats | p. 41 ✓ “compute the cosine similarity of agents’ text in each given event-time week to their own chats” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_RPH | full sample |  | ai_vs_no_ai |  | Table II, Figure I, Figure II | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for full sample. | p. 2 ✓ “access to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to resolve per hour.” |
| E2 | T1 | T1 vs C | O_AHT | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Task 1, AI Assisted versus Untreated on Average handle time, for full sample. | p. 20 ✓ “Column (1) documents a 3.7-minute decrease in the average duration of customer chats” |
| E3 | T1 | T1 vs C | O_CPH | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Task 1, AI Assisted versus Untreated on Chats per hour, for full sample. | p. 20 ✓ “Column (2) indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E4 | T1 | T1 vs C | O_RR | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Task 1, AI Assisted versus Untreated on Resolution rate, for full sample. | p. 20 ✓ “column (3) indicates a small, 1.3 percentage point increase in chat RRs.” |
| E5 | T1 | T1 vs C | O_NPS | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Task 1, AI Assisted versus Untreated on Net promoter score, for full sample. | p. 21 ✓ “column (4) ﬁnds no economically signiﬁcant change in customer satisfaction” |
| E6 | T1 | T1 vs C | O_CUST_SENT | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Task 1, AI Assisted versus Untreated on Customer sentiment, for full sample. | p. 43 ✓ “access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points” |
| E7 | T1 | T1 vs C | O_AGENT_SENT | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Task 1, AI Assisted versus Untreated on Agent sentiment, for full sample. | p. 43 ✓ “agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |
| E8 | T1 | T1 vs C | O_MGR_REQ | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Task 1, AI Assisted versus Untreated on Requests for manager assistance, for full sample. | p. 45 ✓ “AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |
| E9 | T1 | T1 vs C | O_RPH | Skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 1. | p. 23 ✓ “productivity effect of AI assistance is most pronounced for workers in the lowest skill quintile” |
| E10 | T1 | T1 vs C | O_AHT | Skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 1. | p. 23 ✓ “less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E11 | T1 | T1 vs C | O_CPH | Skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 1. | p. 23 ✓ “less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E12 | T1 | T1 vs C | O_RR | Skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 1. | p. 23 ✓ “less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E13 | T1 | T1 vs C | O_NPS | Skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 1. | p. 23 ✓ “less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E14 | T1 | T1 vs C | O_RPH | Skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 2. | p. 24 ✓ “agents are grouped into quintiles” |
| E15 | T1 | T1 vs C | O_AHT | Skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 2. | p. 24 ✓ “agents are grouped into quintiles” |
| E16 | T1 | T1 vs C | O_CPH | Skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 2. | p. 24 ✓ “agents are grouped into quintiles” |
| E17 | T1 | T1 vs C | O_RR | Skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 2. | p. 24 ✓ “agents are grouped into quintiles” |
| E18 | T1 | T1 vs C | O_NPS | Skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 2. | p. 24 ✓ “agents are grouped into quintiles” |
| E19 | T1 | T1 vs C | O_RPH | Skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 3. | p. 24 ✓ “agents are grouped into quintiles” |
| E20 | T1 | T1 vs C | O_AHT | Skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 3. | p. 24 ✓ “agents are grouped into quintiles” |
| E21 | T1 | T1 vs C | O_CPH | Skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 3. | p. 24 ✓ “agents are grouped into quintiles” |
| E22 | T1 | T1 vs C | O_RR | Skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 3. | p. 24 ✓ “agents are grouped into quintiles” |
| E23 | T1 | T1 vs C | O_NPS | Skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 3. | p. 24 ✓ “agents are grouped into quintiles” |
| E24 | T1 | T1 vs C | O_RPH | Skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 4. | p. 24 ✓ “agents are grouped into quintiles” |
| E25 | T1 | T1 vs C | O_AHT | Skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 4. | p. 24 ✓ “agents are grouped into quintiles” |
| E26 | T1 | T1 vs C | O_CPH | Skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 4. | p. 24 ✓ “agents are grouped into quintiles” |
| E27 | T1 | T1 vs C | O_RR | Skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 4. | p. 24 ✓ “agents are grouped into quintiles” |
| E28 | T1 | T1 vs C | O_NPS | Skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 4. | p. 24 ✓ “agents are grouped into quintiles” |
| E29 | T1 | T1 vs C | O_RPH | Skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 5. | p. 23 ✓ “AI assistance does not lead to any signiﬁcant change in productivity for the most skilled workers” |
| E30 | T1 | T1 vs C | O_AHT | Skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 5. | p. 23 ✓ “For the highest-skilled workers, we ﬁnd mixed results: a zero effect on AHT” |
| E31 | T1 | T1 vs C | O_CPH | Skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 5. | p. 23 ✓ “a small but positive effect for CPH” |
| E32 | T1 | T1 vs C | O_RR | Skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 5. | p. 23 ✓ “small but statistically signiﬁcant decreases in RRs” |
| E33 | T1 | T1 vs C | O_NPS | Skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 5. | p. 23 ✓ “small but statistically signiﬁcant decreases in RRs and customer satisfaction” |
| E34 | T1 | T1 vs C | O_RPH | Tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 1. | p. 26 ✓ “Agents with less than one month of tenure improve by 0.7 RPH” |
| E35 | T1 | T1 vs C | O_AHT | Tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 1. | p. 26 ✓ “we see that AI assistance generates large gains in call-handling efﬁciency, measured by AHTs” |
| E36 | T1 | T1 vs C | O_CPH | Tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 1. | p. 26 ✓ “we see that AI assistance generates large gains in call-handling efﬁciency, measured by AHTs and CPH, respectively, among the newest workers.” |
| E37 | T1 | T1 vs C | O_RR | Tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 1. | p. 26 ✓ “we ﬁnd positive effects of AI assistance on chat quality, as measured by RRs” |
| E38 | T1 | T1 vs C | O_NPS | Tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 1. | p. 26 ✓ “we ﬁnd positive effects of AI assistance on chat quality, as measured by RRs and customer satisfaction” |
| E39 | T1 | T1 vs C | O_RPH | Tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 2. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E40 | T1 | T1 vs C | O_AHT | Tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 2. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E41 | T1 | T1 vs C | O_CPH | Tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 2. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E42 | T1 | T1 vs C | O_RR | Tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 2. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E43 | T1 | T1 vs C | O_NPS | Tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 2. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E44 | T1 | T1 vs C | O_RPH | Tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 3. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E45 | T1 | T1 vs C | O_AHT | Tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 3. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E46 | T1 | T1 vs C | O_CPH | Tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 3. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E47 | T1 | T1 vs C | O_RR | Tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 3. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E48 | T1 | T1 vs C | O_NPS | Tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 3. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E49 | T1 | T1 vs C | O_RPH | Tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 4. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E50 | T1 | T1 vs C | O_AHT | Tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 4. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E51 | T1 | T1 vs C | O_CPH | Tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 4. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E52 | T1 | T1 vs C | O_RR | Tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 4. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E53 | T1 | T1 vs C | O_NPS | Tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 4. | p. 26 ✓ “ﬁve groups based on their months of tenure at the time the AI model is introduced.” |
| E54 | T1 | T1 vs C | O_RPH | Tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 5. | p. 26 ✓ “we see no effect for agents with more than a year of tenure.” |
| E55 | T1 | T1 vs C | O_AHT | Tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 5. | p. 26 ✓ “For the most experienced workers, we see modest positive effects for AHT” |
| E56 | T1 | T1 vs C | O_CPH | Tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 5. | p. 26 ✓ “positive but statistically insigniﬁcant effects on CPH” |
| E57 | T1 | T1 vs C | O_RR | Tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 5. | p. 27 ✓ “small but statistically signiﬁcant negative effects for measures of call quality” |
| E58 | T1 | T1 vs C | O_NPS | Tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 5. | p. 27 ✓ “small but statistically signiﬁcant negative effects for measures of call quality and customer satisfaction” |
| E59 | T1 | T1 vs C | O_RPH | Adherence quintile 1 |  | ai_vs_no_ai |  | Figure VI | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 1. | p. 31 ✓ “Among agents in the lowest quintile, we still see a 10% gain in productivity” |
| E60 | T1 | T1 vs C | O_RPH | Adherence quintile 2 |  | ai_vs_no_ai |  | Figure VI | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 2. | p. 29 ✓ “quintiles based on the share of AI recommendations they follow in the ﬁrst month of AI access.” |
| E61 | T1 | T1 vs C | O_RPH | Adherence quintile 3 |  | ai_vs_no_ai |  | Figure VI | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 3. | p. 29 ✓ “quintiles based on the share of AI recommendations they follow in the ﬁrst month of AI access.” |
| E62 | T1 | T1 vs C | O_RPH | Adherence quintile 4 |  | ai_vs_no_ai |  | Figure VI | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 4. | p. 29 ✓ “quintiles based on the share of AI recommendations they follow in the ﬁrst month of AI access.” |
| E63 | T1 | T1 vs C | O_RPH | Adherence quintile 5 |  | ai_vs_no_ai |  | Figure VI | In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 5. | p. 31 ✓ “for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |
| E64 | T1 | T1 vs C | O_DURATION | full sample |  | ai_vs_no_ai |  | Figure VII | In Task 1, AI Assisted versus Untreated on Chat duration, for full sample. | p. 33 ✓ “we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” |
| E65 | T1 | T1 vs C | O_DURATION | Topic frequency group 1 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 1. | p. 36 ✓ “Workers with access to AI assistance handle the most routine problems—payroll and account management—about four to ﬁve minutes faster” |
| E66 | T1 | T1 vs C | O_DURATION | Topic frequency group 2 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 2. | p. 36 ✓ “The next 25% of chats covers ﬁve categories, including those dealing with bank transfers” |
| E67 | T1 | T1 vs C | O_DURATION | Topic frequency group 3 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 3. | p. 36 ✓ “We see the largest decline, ﬁve to six minutes, for issues that are in the 75th–90th percentiles of topic rarity” |
| E68 | T1 | T1 vs C | O_DURATION | Topic frequency group 4 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 4. | p. 38 ✓ “we see a smaller four-minute or 11% decrease for the most rare problems.” |
| E69 | T1 | T1 vs C | O_DURATION | Agent-specific topic frequency quartile 1 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 1. | p. 38 ✓ “plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E70 | T1 | T1 vs C | O_DURATION | Agent-specific topic frequency quartile 2 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 2. | p. 38 ✓ “plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E71 | T1 | T1 vs C | O_DURATION | Agent-specific topic frequency quartile 3 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 3. | p. 38 ✓ “plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E72 | T1 | T1 vs C | O_DURATION | Agent-specific topic frequency quartile 4 |  | ai_vs_no_ai |  | Figure VIII | In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 4. | p. 39 ✓ “AI AT WORK 927 duces conversation times by 15% for the least common problems” |
| E73 | T1 | T1 vs C | O_COMPREHEND | full sample |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Comprehensibility, for full sample. | p. 40 ✓ “AI access leads to large improvements in both comprehensibility and native ﬂuency.” |
| E74 | T1 | T1 vs C | O_FLUENCY | full sample |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Native fluency, for full sample. | p. 40 ✓ “AI access leads to large improvements in both comprehensibility and native ﬂuency.” |
| E75 | T1 | T1 vs C | O_COMPREHEND | U.S.-based workers |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Comprehensibility, for U.S.-based workers. | p. 41 ✓ “separate coefﬁcients for U.S.- and Philippines-based workers. We see a positive effect for all workers” |
| E76 | T1 | T1 vs C | O_COMPREHEND | Philippines-based workers |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Comprehensibility, for Philippines-based workers. | p. 41 ✓ “a larger improvement for workers based in the Philippines.” |
| E77 | T1 | T1 vs C | O_FLUENCY | U.S.-based workers |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Native fluency, for U.S.-based workers. | p. 41 ✓ “separate coefﬁcients for U.S.- and Philippines-based workers. We see a positive effect for all workers” |
| E78 | T1 | T1 vs C | O_FLUENCY | Philippines-based workers |  | ai_vs_no_ai |  | Figure IX | In Task 1, AI Assisted versus Untreated on Native fluency, for Philippines-based workers. | p. 41 ✓ “a larger improvement for workers based in the Philippines.” |
| E79 | T1 | T1 vs C | O_SIMILAR | full sample |  | ai_vs_no_ai |  |  | In Task 1, AI Assisted versus Untreated on Textual similarity, for full sample. | p. 42 ✓ “After AI adoption, text similarity between high- and low-skill workers begins increasing” |
| E80 | T1 | T1 vs C | O_ATTR | full sample |  | ai_vs_no_ai |  |  | In Task 1, AI Assisted versus Untreated on Attrition, for full sample. | p. 46 ✓ “turnover patterns as a broad measure of how workers respond to AI implementation.” |
| E81 | T1 | T1 vs C | O_ATTR | Agents with less than six months of experience |  | ai_vs_no_ai |  |  | In Task 1, AI Assisted versus Untreated on Attrition, for Agents with less than six months of experience. | p. 46 ✓ “access to AI assistance is associated with the strongest reductions in attrition among newer agents” |

## b. The exhibits as printed

### Table I (p. 15) — SUMMARY STATISTICS FOR THE SAMPLE OF CUSTOMER-SERVICE AGENTS

Cells found on the page: 44/44 (table_cells).

| Variable | All | Never treated | Treated, pre | Treated, post |
|---|---|---|---|---|
| Chats | 3,006,395 | 944,848 | 881,101 | 1,180,446 |
| Agents | 5,172 | 3,517 | 1,340 | 1,636 |
| Number of teams | 133 | 111 | 80 | 81 |
| Share U.S. agents | 0.11 | 0.15 | 0.081 | 0.072 |
| Distinct locations | 25 | 25 | 18 | 17 |
| Average chats per month | 128 | 83 | 147 | 188 |
| Average handle time (min.) | 41 | 43 | 43 | 35 |
| St. average handle time (min.) | 23 | 24 | 24 | 22 |
| Resolution rate | 0.82 | 0.78 | 0.82 | 0.84 |
| Resolutions per hour | 2.1 | 1.7 | 2 | 2.5 |
| Customer satisfaction (NPS) | 79 | 78 | 80 | 80 |

*Notes:* Notes. This table shows summary statistics of conversations, agent characteristics, and issue resolution rates, customer satisfaction and average call duration. The first column consists of all agents in our sample, the second column includes control agents who never receive AI access. The third column presents statistics for treated agents before they receive AI access, and the fourth column includes treated agents after AI model deployment.

### Table II (p. 19) — MAIN EFFECTS: PRODUCTIVITY (RESOLUTIONS PER HOUR)

Cells found on the page: 17/17 (table_cells).

| Variables | Resolutions/hour (1) | Resolutions/hour (2) | Resolutions/hour (3) |
|---|---|---|---|
| Post AI × Ever treated | 0.469*** | 0.371*** | 0.301*** |
| Post AI × Ever treated (SE) | (0.0325) | (0.0318) | (0.0329) |
| Ever treated | 0.110** |  |  |
| Ever treated (SE) | (0.0440) |  |  |
| Observations | 13,192 | 12,295 | 12,295 |
| R-squared | 0.249 | 0.562 | 0.575 |
| Year month FE | Yes | Yes | Yes |
| Location FE | Yes | Yes | Yes |
| Agent FE | — | Yes | Yes |
| Agent tenure FE | — | — | Yes |
| DV mean | 2.123 | 2.176 | 2.176 |

*Notes:* Notes. This table presents the results of difference-in-difference regressions estimating the effect of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (resolutions/hour). Post AI × Ever treated captures the impact of AI model deployment on resolutions per hour. Column (1) includes agent geographic location and year-by-month fixed effects. Columns (2) and (3) include agent-level fixed effects, and column (3), our preferred specification described by equation (1) , also includes fixed effects that control for months of agent tenure. Observations for this regression are at the agent-month level and all standard errors are clustered at the agent level. Section IV.A describes the AI rollout procedure. Robust standard errors are in parentheses. * p < .10, ** p < .05, *** p < .01.

### Table III (p. 21) — MAIN EFFECTS: ADDITIONAL OUTCOMES

Cells found on the page: 20/20 (table_cells).

| Variables | AHT (1) | Chats/hour (2) | Res. rate (3) | NPS (4) |
|---|---|---|---|---|
| Post AI × Ever treated | −3.746*** | 0.365*** | 0.0132 | −0.119 |
| Post AI × Ever treated (SE) | (0.369) | (0.0345) | (0.00882) | (0.524) |
| Observations | 21,839 | 21,839 | 12,295 | 12,541 |
| R-squared | 0.591 | 0.563 | 0.371 | 0.526 |
| Year month FE | Yes | Yes | Yes | Yes |
| Agent FE | Yes | Yes | Yes | Yes |
| Agent tenure FE | Yes | Yes | Yes | Yes |
| DV mean | 40.64 | 2.559 | 0.822 | 79.59 |

*Notes:* Notes. This table presents the results of difference-in-difference regressions estimating the effect of AI model deployment on additional measures of productivity and agent performance. Post AI × Ever treated measures the impact of AI model deployment after deployment on treated agents for average handle time (AHT) in column (1); chats per hour, the number of chats an agent handles per hour in column (2); resolution rate, the share of technical support problems they can resolve in column (3); and net promoter score (NPS), an estimate of customer satisfaction in column (4). Our regression specification, equation (1) , includes fixed effects for each agent, chat year-month, and agent months of tenure. Observations for this regression are at the agent-month level and all standard errors are clustered at the agent level. Section IV.A describes the AI rollout procedure. Robust standard errors are in parentheses. * p < .10, ** p < .05, *** p < .01.

### Table IV (p. 43) — EXPERIENCE OF WORK

Cells found on the page: 15/15 (table_cells).

| Variables | Mean customer sentiment (1) | Mean agent sentiment (2) | Share req. manager (3) |
|---|---|---|---|
| Post AI × Ever treated | 0.177*** | 0.0198*** | −0.00875*** |
| Post AI × Ever treated (SE) | (0.0116) | (0.00599) | (0.00201) |
| Observations | 21,218 | 21,218 | 21,839 |
| R-squared | 0.485 | 0.596 | 0.482 |
| Year month FE | Yes | Yes | Yes |
| Agent FE | Yes | Yes | Yes |
| Agent tenure FE | Yes | Yes | Yes |
| DV mean | 0.141 | 0.896 | 0.0377 |

*Notes:* Notes. This table presents the results of difference-in-difference regressions estimating the effect of AI model deployment on measures of conversation sentiment and requests to speak to a manager (Share req. manager). Our regression specification, equation (1) , includes fixed effects for each agent, chat year-month, and months of agent tenure. Observations for these regressions are at the agent-month level and all standard errors are clustered at the agent level. Measures of customer sentiment are created from conversation transcripts using SiBERT and are aggregated to the agent-month level. Online Appendix J.B elaborates on sentiment construction and Section IV.A describes the AI rollout procedure. Robust standard errors are in parentheses. * p < .10, ** p < .05, *** p < .01.

### Figure I (p. 17) — Raw Productivity Distributions, by AI Treatment

Plots the raw distribution of various outcome measures (resolutions per hour, average handle time, chats per hour, resolution rate, and net promoter score) before deployment, after deployment, and for agents who never receive access.

### Figure II (p. 20) — Event Studies, Productivity

Plots the coefficients and 95% confidence intervals from event-study regressions of AI model deployment on resolutions per hour.

### Figure III (p. 24) — Heterogeneity of AI Impact, by Skill at Deployment

Plots the effects of AI model deployment on five measures of productivity and performance, by pre-deployment worker skill controlling for agent tenure.

### Figure IV (p. 25) — Heterogeneity of AI Impact, by Tenure at Deployment

Plots the effects of AI model deployment on five measures of productivity and performance by pre-AI worker tenure.

### Figure V (p. 27) — Experience Curves by Deployment Cohort

Plots the relationship between productivity and job tenure for always-treated, never-treated, and mid-tenure treated agents.

### Figure VI (p. 30) — Heterogeneity of AI Impact, by AI Adherence

Plots the distribution of AI adherence and the effect of AI assistance on resolutions per hour grouped by initial adherence.

### Figure VII (p. 34) — Chat Duration during AI System Outages

Plots event studies for the effect of AI system rollout of chat duration at the individual-chat level comparing outage and non-outage periods.

### Figure VIII (p. 37) — AI Impact by Chat Topic

Shows the impact of AI assistance on chat duration based on overall and agent-specific topic frequency.

### Figure IX (p. 40) — The Impact of AI on Language Skills

Shows the impact of AI access on scores of agent comprehensibility and native fluency.

### Figure X (p. 44) — Experience of Work

Plots the effect of AI model deployment on customer sentiment, agent sentiment, and customer requests for manager assistance.

### Numbers stated in the text

- p. 2 ✓ “We find that access to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity due to AI assistance
- p. 2 ✗ “We examine the staggered deployment of a chat assistant, using data from 5,172 customer-support agents working for a Fortune 500 firm that sells business-process software.” — Number of agents in the sample
- p. 3 ✓ “First, AI assistance increases worker productivity, resulting in a 15% increase in the number of chats that an agent successfully resolves per hour.” — Percentage increase in successfully resolved chats per hour
- p. 3 ✓ “Less skilled and less experienced workers improve significantly across all productivity measures, including a 30% increase in the number of issues resolved per hour.” — Productivity increase for less skilled workers
- p. 3 ✓ “The AI tool also helps newer agents to move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” — Performance comparison by tenure for treated and untreated agents
- p. 11 ✓ “The questions are often complex and support sessions average 40 minutes, with the majority of the chat spent trying to diagnose the underlying technical problem.” — Average support session duration
- p. 12 ✓ “Although we lack data on individual pay, the managers we interviewed estimated that performance bonuses accounted for 20% to 40% of a typical agent’s total take-home pay.” — Estimated share of typical agent's take-home pay from performance bonuses
- p. 14 ✓ “In October 2020, in a team, the average share of active workers with access to AI assistance was only 5%, growing to 70% in January 2021.” — Growth of AI assistance access share over time
- p. 14 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,172 agents.” — Total observed chats and unique agents
- p. 14 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Observed chats and agents in the post-AI period
- p. 14 ✓ “Most of the agents in our sample (89%) are located outside the United States, mainly in the Philippines.” — Percentage of agents located outside the US
- p. 16 ✓ “Focusing on our main productivity measure, Figure I, Panel A and Table I show never-treated agents resolve an average of 1.7 CPH, whereas posttreatment agents resolve 2.5 CPH.” — Average resolutions per hour for never-treated vs posttreatment agents
- p. 16 ✓ “Some of this difference may be due to initial selection: treated agents already had higher resolutions per hour prior to AI model deployment (2.0 chats) relative to never-treated agents (1.7).” — Baseline resolutions per hour for treated agents compared to never-treated agents
- p. 16 ✓ “Looking instead at AHTs (Panel B), we see a starker pattern: pretreatment and never-treated agents have similar distributions of AHTs, centered at 40 minutes, but posttreatment agents have a lower average handle time of 35 minutes.” — Average handle times before and after AI deployment
- p. 19 ✓ “In column (1), we show that, controlling for time and location fixed effects, access to AI recommendations increases RPH by 0.47 chats, up 23.9% from their pretreatment mean of 1.97.” — Initial estimate of RPH increase due to AI assistance
- p. 19 ✓ “As we add controls, our effects fall slightly, so that with agent and tenure fixed effects, we find that the AI deployment increases RPH by 0.30 chats or 15.2%.” — Controlled estimate of RPH increase due to AI assistance
- p. 21 ✓ “Column (1) documents a 3.7-minute decrease in the average duration of customer chats, an 8.5% decline from the baseline mean of 43 minutes (shorter handle times are considered better).” — Decrease in average chat duration due to AI
- p. 21 ✓ “Column (2) indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in average chats handled per hour
- p. 21 ✓ “Relative to a baseline mean of 2.4, this represents an increase of roughly 15%.” — Percentage increase in chats handled per hour
- p. 21 ✓ “Table III, column (3) indicates a small, 1.3 percentage point increase in chat RRs.” — Increase in chat resolution rates
- p. 21 ✓ “This effect is economically modest and insignificant given a high baseline RR of 82%.” — Baseline resolution rate
- p. 21 ✓ “Finally, column (4) finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is −0.12 percentage points and the mean is 80%.” — Effect of AI on customer satisfaction (net promoter scores)
- p. 21 ✓ “In August 2020, our data firm conducted a pilot analysis involving approximately 50 workers, with about half randomized into treatment.” — RCT pilot sample size
- p. 22 ✓ “However, resolutions increase by 0.55 CPH, compared with 0.30 in our main finding.” — IV estimate for increase in resolutions per hour
- p. 23 ✓ “We find that the productivity effect of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see an increase of 0.5 in RPH, or 36%.” — Productivity increase for lowest skill quintile
- p. 26 ✓ “Agents with less than one month of tenure improve by 0.7 RPH, with larger effects for less experienced workers.” — Productivity increase for newest agents
- p. 28 ✓ “We see that all agents begin at around 1.8 RPH.” — Baseline resolutions per hour for starting agents
- p. 28 ✓ “Never-treated workers (long-dashed blue line; color version available online) slowly improve their productivity with experience, reaching approximately 2.5 RPH 8–10 months later.” — Productivity plateau of never-treated workers based on tenure
- p. 28 ✓ “In contrast, workers who always have access to AI assistance (short-dashed red line) increase their productivity to 2.5 RPH after only two months and continue to improve until they are resolving more than 3 CPH after five months of tenure.” — Productivity improvement over tenure for always-treated workers
- p. 29 ✓ “The average adherence rate is 38%, with an interquartile range of 23%–50%: agents frequently disregard recommendations.” — Average adherence rate to AI recommendations
- p. 31 ✓ “Among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gain comparison by AI adherence quintiles
- p. 31 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared with 37% for those with less than three months of tenure.” — Initial adherence rates by worker tenure
- p. 33 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30% to 40%, reflecting that the AI system does not normally generate recommendations in response to all messages.” — Share of chats without recommendations during normal operation
- p. 33 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Percentage decline in chat duration
- p. 33 ✓ “We find that even during outage periods when the AI system is not working, AI-exposed agents continue to handle calls faster (equivalent to 15%–25% declines in chat duration).” — Handling speed improvement during AI outage periods
- p. 36 ✓ “Specifically, the two most prevalent topics—payroll and taxes, and account access and management—make up half of all conversations, and the top 16 topics represent over 90% of all chats.” — Frequency distribution of conversation topics
- p. 36 ✓ “The Payroll/Account category, comprising 50% of all chats, includes inquiries related to payroll, taxes, and account access and management.” — Share of chats in the most routine category
- p. 36 ✓ “The next 25% of chats covers five categories, including those dealing with bank transfers or managing subscriptions.” — Share of chats in the second category grouping
- p. 36 ✓ “The following 15% of chats encompass nine topics, and the final 10% of chats consists of all the remaining topics.” — Share of chats in the third and fourth topic categories
- p. 36 ✓ “Workers with access to AI assistance handle the most routine problems—payroll and account management—about four to five minutes faster, which corresponds to an approximately 10% decrease from the pretreatment mean duration for these topics.” — Decrease in handle time for routine problems
- p. 36 ✓ “We see the largest decline, ﬁve to six minutes, for issues that are in the 75th–90th percentiles of topic rarity, corresponding to a Downloaded from academic.oup.com/qje/article” — Decrease in handle time for moderately rare problems
- p. 38 ✓ “Finally, we see a smaller four-minute or 11% decrease for the most rare problems.” — Decrease in handle time for the most rare problems
- p. 38 ✓ “AI assistance reduces conversation times by 15% for the least common problems compared with 10% for the most common.” — Comparison of conversation time reductions by problem rarity
- p. 39 ✓ “In our data, 80% of the agents are based in the Philippines, where many residents are fluent English speakers for various cultural and historical reasons.” — Percentage of agents based in the Philippines
- p. 40 ✓ “Before having AI access, the interquartile range of comprehensibility scores was 4.28–4.67; for native fluency it was 4.26–4.65.” — Baseline comprehensibility and native fluency scores
- p. 41 ✓ “Before deploying AI, the similarity between a worker’s own text from month to month is stable at 0.67, which reflects consistency in an individual agent’s language use, while also capturing differences in the topics and customers that she faces.” — Pre-AI baseline text similarity for agents
- p. 41 ✓ “Without AI, high- and low-productivity workers show a moderate level of similarity in their language use, with an average cosine similarity between high and low workers of 0.55.” — Baseline text similarity between high- and low-productivity workers
- p. 42 ✓ “After AI adoption, text similarity between high- and low-skill workers begins increasing, from 0.55 to 0.61.” — Increase in text similarity between high- and low-skill workers post-AI
- p. 43 ✓ “This effect is large: according to Table IV, column (1), access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Improvement in mean customer sentiments due to AI
- p. 43 ✓ “Table IV, column (2) indicates agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Improvement in mean agent sentiments due to AI
- p. 45 ✓ “Relative to a baseline rate of approximately 6%, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Decline in customer requests to speak to a manager due to AI
- p. 46 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Reduction in attrition rate among newer agents
- p. 46 ✓ “In our setting, we find that access to AI-generated recommendations increases overall worker productivity by 15%, with even larger effects for lower-skill and novice agents.” — Overall worker productivity increase due to AI assistance
- p. 47 ✓ “A back-of-the-envelope calculation suggests the firm could field the same number of customer-support issues with 12% fewer worker-hours.” — Estimated reduction in required worker-hours

## c. The estimates mapped to the estimands

### E1 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2_C3 | main | Table II, col Resolutions/hour (3), row Post AI × Ever treated | Difference-in-differences with year-month, location, agent, and tenure fixed effects |  | 2.176 |  |  |  |  | 12295 | 0.301*** | 0.301 | difference_in_differences | chats per hour | 0.0329 |  |  | *** |  | agent level | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” | p. 19 ✓ “As we add controls, our effects fall slightly, so that with agent and tenure fixed effects, we find that the AI deployment increases RPH by 0.30 chats or 15.2%.” |
| E1_T2_C1 | supporting | Table II, col Resolutions/hour (1), row Post AI × Ever treated | Difference-in-differences with year-month and location fixed effects |  | 2.123 |  |  |  |  | 13192 | 0.469*** | 0.469 | difference_in_differences | chats per hour | 0.0325 |  |  | *** |  | agent level | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” |  |
| E1_T2_C2 | supporting | Table II, col Resolutions/hour (2), row Post AI × Ever treated | Difference-in-differences with year-month, location, and agent fixed effects |  | 2.176 |  |  |  |  | 12295 | 0.371*** | 0.371 | difference_in_differences | chats per hour | 0.0318 |  |  | *** |  | agent level | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” |  |
| E1_Text_Percent | supporting | text | Preferred difference-in-differences effect expressed as a percentage change |  |  |  |  |  |  |  | 15% | 15 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “We find that access to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to resolve per hour.” |  |
| E1_IV | robustness | text | Instrumental variable estimate from the pilot randomized controlled trial |  |  |  |  |  |  |  | 0.55 | 0.55 | regression_coefficient | chats per hour |  |  |  |  |  |  | p. 22 ✓ “However, resolutions increase by 0.55 CPH, compared with 0.30 in our main finding.” |  |
| E1_Table1 | robustness | Table I, col Treated, post, row Resolutions per hour | Descriptive sample means | 1340 | 2 |  | 1636 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Resolutions per hour” |  |

*Why E1_T2_C3 is the main estimate:* The text identifies this as the preferred specification (equation 1) with full controls.

### E2 — In Task 1, AI Assisted versus Untreated on Average handle time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T3_C1 | main | Table III, col AHT (1), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 40.64 |  |  |  |  | 21839 | −3.746*** | -3.746 | difference_in_differences | minutes | 0.369 |  |  | *** |  | agent level | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119 \|” | p. 21 ✓ “Column (1) documents a 3.7-minute decrease in the average duration of customer chats, an 8.5% decline from the baseline mean of 43 minutes (shorter handle times are considered better).” |
| E2_Table1 | robustness | Table I, col Treated, post, row Average handle time (min.) | Descriptive sample means | 1340 | 43 | 24 | 1636 | 35 | 22 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Average handle time (min.)” |  |

*Why E2_T3_C1 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E3 — In Task 1, AI Assisted versus Untreated on Chats per hour, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T3_C2 | main | Table III, col Chats/hour (2), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 2.559 |  |  |  |  | 21839 | 0.365*** | 0.365 | difference_in_differences | chats per hour | 0.0345 |  |  | *** |  | agent level | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119 \|” | p. 21 ✓ “Column (2) indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |

*Why E3_T3_C2 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E4 — In Task 1, AI Assisted versus Untreated on Resolution rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T3_C3 | main | Table III, col Res. rate (3), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 0.822 |  |  |  |  | 12295 | 0.0132 | 0.0132 | difference_in_differences | share | 0.00882 |  |  |  |  | agent level | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119 \|” | p. 21 ✓ “Table III, column (3) indicates a small, 1.3 percentage point increase in chat RRs.” |
| E4_Table1 | robustness | Table I, col Treated, post, row Resolution rate | Descriptive sample means | 1340 | 0.82 |  | 1636 | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Resolution rate” |  |

*Why E4_T3_C3 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E5 — In Task 1, AI Assisted versus Untreated on Net promoter score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T3_C4 | main | Table III, col NPS (4), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 79.59 |  |  |  |  | 12541 | −0.119 | -0.119 | difference_in_differences | percentage points | 0.524 |  |  |  |  | agent level | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119 \|” | p. 21 ✓ “Finally, column (4) finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is −0.12 percentage points and the mean is 80%.” |
| E5_Table1 | robustness | Table I, col Treated, post, row Customer satisfaction (NPS) | Descriptive sample means | 1340 | 80 |  | 1636 | 80 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Customer satisfaction (NPS)” |  |

*Why E5_T3_C4 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E6 — In Task 1, AI Assisted versus Untreated on Customer sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T4_C1 | main | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | difference_in_differences | score points | 0.0116 |  |  | *** |  | agent level | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875*** \|” | p. 43 ✓ “This effect is large: according to Table IV, column (1), access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why E6_T4_C1 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E7 — In Task 1, AI Assisted versus Untreated on Agent sentiment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T4_C2 | main | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | difference_in_differences | score points | 0.00599 |  |  | *** |  | agent level | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875*** \|” | p. 43 ✓ “Table IV, column (2) indicates agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why E7_T4_C2 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E8 — In Task 1, AI Assisted versus Untreated on Requests for manager assistance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T4_C3 | main | Table IV, col Share req. manager (3), row Post AI × Ever treated | Difference-in-differences with agent, year-month, and tenure fixed effects |  | 0.0377 |  |  |  |  | 21839 | −0.00875*** | -0.00875 | difference_in_differences | share | 0.00201 |  |  | *** |  | agent level | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875*** \|” | p. 45 ✓ “Relative to a baseline rate of approximately 6%, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |

*Why E8_T4_C3 is the main estimate:* The only specification shown in the main exhibits for this outcome.

### E9 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Text | main | text | Difference-in-differences estimate for the specific subgroup |  |  |  |  |  |  |  | 0.5 | 0.5 | difference_in_differences | chats per hour |  |  |  |  |  |  | p. 23 ✓ “We find that the productivity effect of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see an increase of 0.5 in RPH, or 36%.” |  |
| E9_Text_Percent | supporting | text | Percentage equivalent estimate |  |  |  |  |  |  |  | 36% | 36 | percent_change | percent |  |  |  |  |  |  | p. 23 ✓ “We find that the productivity effect of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see an increase of 0.5 in RPH, or 36%.” |  |

*Why E9_Text is the main estimate:* The single number reported for this subgroup in the text.

### E10 — In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 1.

*No estimate mapped.*

### E11 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 1.

*No estimate mapped.*

### E12 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 1.

*No estimate mapped.*

### E13 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 1.

*No estimate mapped.*

### E14 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 2.

*No estimate mapped.*

### E15 — In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 2.

*No estimate mapped.*

### E16 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 2.

*No estimate mapped.*

### E17 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 2.

*No estimate mapped.*

### E18 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 2.

*No estimate mapped.*

### E19 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 3.

*No estimate mapped.*

### E20 — In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 3.

*No estimate mapped.*

### E21 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 3.

*No estimate mapped.*

### E22 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 3.

*No estimate mapped.*

### E23 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 3.

*No estimate mapped.*

### E24 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 4.

*No estimate mapped.*

### E25 — In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 4.

*No estimate mapped.*

### E26 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 4.

*No estimate mapped.*

### E27 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 4.

*No estimate mapped.*

### E28 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 4.

*No estimate mapped.*

### E29 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Skill quintile 5.

*No estimate mapped.*

### E30 — In Task 1, AI Assisted versus Untreated on Average handle time, for Skill quintile 5.

*No estimate mapped.*

### E31 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Skill quintile 5.

*No estimate mapped.*

### E32 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Skill quintile 5.

*No estimate mapped.*

### E33 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Skill quintile 5.

*No estimate mapped.*

### E34 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_Text | main | text | Difference-in-differences estimate for the specific subgroup |  |  |  |  |  |  |  | 0.7 | 0.7 | difference_in_differences | chats per hour |  |  |  |  |  |  | p. 26 ✓ “Agents with less than one month of tenure improve by 0.7 RPH, with larger effects for less experienced workers.” |  |

*Why E34_Text is the main estimate:* The single number reported for this subgroup in the text.

### E35 — In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 1.

*No estimate mapped.*

### E36 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 1.

*No estimate mapped.*

### E37 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 1.

*No estimate mapped.*

### E38 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 1.

*No estimate mapped.*

### E39 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 2.

*No estimate mapped.*

### E40 — In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 2.

*No estimate mapped.*

### E41 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 2.

*No estimate mapped.*

### E42 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 2.

*No estimate mapped.*

### E43 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 2.

*No estimate mapped.*

### E44 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 3.

*No estimate mapped.*

### E45 — In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 3.

*No estimate mapped.*

### E46 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 3.

*No estimate mapped.*

### E47 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 3.

*No estimate mapped.*

### E48 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 3.

*No estimate mapped.*

### E49 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 4.

*No estimate mapped.*

### E50 — In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 4.

*No estimate mapped.*

### E51 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 4.

*No estimate mapped.*

### E52 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 4.

*No estimate mapped.*

### E53 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 4.

*No estimate mapped.*

### E54 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Tenure group 5.

*No estimate mapped.*

### E55 — In Task 1, AI Assisted versus Untreated on Average handle time, for Tenure group 5.

*No estimate mapped.*

### E56 — In Task 1, AI Assisted versus Untreated on Chats per hour, for Tenure group 5.

*No estimate mapped.*

### E57 — In Task 1, AI Assisted versus Untreated on Resolution rate, for Tenure group 5.

*No estimate mapped.*

### E58 — In Task 1, AI Assisted versus Untreated on Net promoter score, for Tenure group 5.

*No estimate mapped.*

### E59 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_Text | main | text | Percentage equivalent estimate of the subgroup |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 31 ✓ “Among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why E59_Text is the main estimate:* The only number reported for this subgroup.

### E60 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 2.

*No estimate mapped.*

### E61 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 3.

*No estimate mapped.*

### E62 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 4.

*No estimate mapped.*

### E63 — In Task 1, AI Assisted versus Untreated on Resolutions per hour, for Adherence quintile 5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_Text | main | text | Percentage equivalent estimate of the subgroup |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 31 ✓ “Among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why E63_Text is the main estimate:* The only number reported for this subgroup.

### E64 — In Task 1, AI Assisted versus Untreated on Chat duration, for full sample.

*No estimate mapped.*

### E65 — In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_Text | main | text | Percentage equivalent estimate of the chat duration effect |  |  |  |  |  |  |  | 10% | -10 | percent_change | percent |  |  |  |  |  |  | p. 36 ✓ “Workers with access to AI assistance handle the most routine problems—payroll and account management—about four to five minutes faster, which corresponds to an approximately 10% decrease from the pretreatment mean duration for these topics.” |  |

*Why E65_Text is the main estimate:* The text states the explicit relative change.

### E66 — In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_Text | main | text | Percentage equivalent estimate of the chat duration effect |  |  |  |  |  |  |  | 14% | -14 | percent_change | percent |  |  |  |  |  |  | p. 36 ✓ “We see the largest decline, ﬁve to six minutes, for issues that are in the 75th–90th percentiles of topic rarity, corresponding to a Downloaded from academic.oup.com/qje/article” |  |

*Why E66_Text is the main estimate:* The text states the explicit relative change.

### E67 — In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 3.

*No estimate mapped.*

### E68 — In Task 1, AI Assisted versus Untreated on Chat duration, for Topic frequency group 4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_Text | main | text | Percentage equivalent estimate of the chat duration effect |  |  |  |  |  |  |  | 11% | -11 | percent_change | percent |  |  |  |  |  |  | p. 38 ✓ “Finally, we see a smaller four-minute or 11% decrease for the most rare problems.” |  |

*Why E68_Text is the main estimate:* The text states the explicit relative change.

### E69 — In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_Text | main | text | Percentage equivalent estimate of the chat duration effect |  |  |  |  |  |  |  | 10% | -10 | percent_change | percent |  |  |  |  |  |  | p. 38 ✓ “AI assistance reduces conversation times by 15% for the least common problems compared with 10% for the most common.” |  |

*Why E69_Text is the main estimate:* The text states the explicit relative change.

### E70 — In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 2.

*No estimate mapped.*

### E71 — In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 3.

*No estimate mapped.*

### E72 — In Task 1, AI Assisted versus Untreated on Chat duration, for Agent-specific topic frequency quartile 4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_Text | main | text | Percentage equivalent estimate of the chat duration effect |  |  |  |  |  |  |  | 15% | -15 | percent_change | percent |  |  |  |  |  |  | p. 38 ✓ “AI assistance reduces conversation times by 15% for the least common problems compared with 10% for the most common.” |  |

*Why E72_Text is the main estimate:* The text states the explicit relative change.

### E73 — In Task 1, AI Assisted versus Untreated on Comprehensibility, for full sample.

*No estimate mapped.*

### E74 — In Task 1, AI Assisted versus Untreated on Native fluency, for full sample.

*No estimate mapped.*

### E75 — In Task 1, AI Assisted versus Untreated on Comprehensibility, for U.S.-based workers.

*No estimate mapped.*

### E76 — In Task 1, AI Assisted versus Untreated on Comprehensibility, for Philippines-based workers.

*No estimate mapped.*

### E77 — In Task 1, AI Assisted versus Untreated on Native fluency, for U.S.-based workers.

*No estimate mapped.*

### E78 — In Task 1, AI Assisted versus Untreated on Native fluency, for Philippines-based workers.

*No estimate mapped.*

### E79 — In Task 1, AI Assisted versus Untreated on Textual similarity, for full sample.

*No estimate mapped.*

### E80 — In Task 1, AI Assisted versus Untreated on Attrition, for full sample.

*No estimate mapped.*

### E81 — In Task 1, AI Assisted versus Untreated on Attrition, for Agents with less than six months of experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_Text | main | text | Regression on attrition |  | 25 |  |  |  |  |  | 10 | -10 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 46 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why E81_Text is the main estimate:* The only point estimate reported for attrition.

### Estimands without a number

- E10: Figure III prints no numbers for this subgroup.
- E11: Figure III prints no numbers for this subgroup.
- E12: Figure III prints no numbers for this subgroup.
- E13: Figure III prints no numbers for this subgroup.
- E14: Figure III prints no numbers for this subgroup.
- E15: Figure III prints no numbers for this subgroup.
- E16: Figure III prints no numbers for this subgroup.
- E17: Figure III prints no numbers for this subgroup.
- E18: Figure III prints no numbers for this subgroup.
- E19: Figure III prints no numbers for this subgroup.
- E20: Figure III prints no numbers for this subgroup.
- E21: Figure III prints no numbers for this subgroup.
- E22: Figure III prints no numbers for this subgroup.
- E23: Figure III prints no numbers for this subgroup.
- E24: Figure III prints no numbers for this subgroup.
- E25: Figure III prints no numbers for this subgroup.
- E26: Figure III prints no numbers for this subgroup.
- E27: Figure III prints no numbers for this subgroup.
- E28: Figure III prints no numbers for this subgroup.
- E29: Figure III prints no numbers for this subgroup.
- E30: Figure III prints no numbers for this subgroup.
- E31: Figure III prints no numbers for this subgroup.
- E32: Figure III prints no numbers for this subgroup.
- E33: Figure III prints no numbers for this subgroup.
- E35: Figure IV prints no numbers for this subgroup.
- E36: Figure IV prints no numbers for this subgroup.
- E37: Figure IV prints no numbers for this subgroup.
- E38: Figure IV prints no numbers for this subgroup.
- E39: Figure IV prints no numbers for this subgroup.
- E40: Figure IV prints no numbers for this subgroup.
- E41: Figure IV prints no numbers for this subgroup.
- E42: Figure IV prints no numbers for this subgroup.
- E43: Figure IV prints no numbers for this subgroup.
- E44: Figure IV prints no numbers for this subgroup.
- E45: Figure IV prints no numbers for this subgroup.
- E46: Figure IV prints no numbers for this subgroup.
- E47: Figure IV prints no numbers for this subgroup.
- E48: Figure IV prints no numbers for this subgroup.
- E49: Figure IV prints no numbers for this subgroup.
- E50: Figure IV prints no numbers for this subgroup.
- E51: Figure IV prints no numbers for this subgroup.
- E52: Figure IV prints no numbers for this subgroup.
- E53: Figure IV prints no numbers for this subgroup.
- E54: Figure IV prints no numbers for this subgroup.
- E55: Figure IV prints no numbers for this subgroup.
- E56: Figure IV prints no numbers for this subgroup.
- E57: Figure IV prints no numbers for this subgroup.
- E58: Figure IV prints no numbers for this subgroup.
- E60: Figure VI prints no numbers for this subgroup.
- E61: Figure VI prints no numbers for this subgroup.
- E62: Figure VI prints no numbers for this subgroup.
- E64: The text states an approximate range (10% to 15%) without a single point estimate, and Figure VII prints no numbers.
- E67: Figure VIII prints no numbers for this subgroup.
- E70: Figure VIII prints no numbers for this subgroup.
- E71: Figure VIII prints no numbers for this subgroup.
- E73: Figure IX prints no numbers.
- E74: Figure IX prints no numbers.
- E75: Figure IX prints no numbers.
- E76: Figure IX prints no numbers.
- E77: Figure IX prints no numbers.
- E78: Figure IX prints no numbers.
- E79: The text only mentions the change qualitatively (equivalent to half of a standard deviation) without a specific printed point estimate.
- E80: The text does not state the full sample treatment effect point estimate for attrition.

### Effect estimates in the exhibits that belong to no estimand

- Table II, Row Ever treated: The baseline difference in productivity between ever-treated agents and never-treated agents

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "natural_experiment" (p. 14 ✓) |
| identification_strategy | "difference_in_differences" (p. 16 ✓) |
| experimental_design | "within_person" (p. 17 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["private_admin_data"] (p. 17 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5172 (p. 15 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chats" |
| task_label | "customer_interaction" (p. 11 ✓) |
| soc_major_group | "43" (p. 11 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Untreated / Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 14 ✓) |
| sample_population | "treated agents before they receive AI access" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1340 (p. 15 ✓) |
| arm_description | "Work without AI assistance." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Never treated" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "agents who never receive access" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 3517 (p. 15 ✓) |
| arm_description | "Work without AI assistance for the entire sample period." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Assisted" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "treated agents after AI model deployment" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1636 (p. 15 ✓) |
| arm_description | "Access to an AI system that monitors chats and provides real-time suggestions and links to technical documentation." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer 3 (GPT-3)" (p. 3 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 14 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 45 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 122/122.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table II, col Resolutions/hour (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0329 | *** | Table II, col Resolutions/hour (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.469*** | 0.0325 | *** | Table II, col Resolutions/hour (1), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 0.371*** | 0.0318 | *** | Table II, col Resolutions/hour (2), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour | full sample |  | supporting |  |  |  |  | 15% |  |  | text |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  |  |  |  | 0.55 |  |  | text |
| T1 | T1 | C | Resolutions per hour | full sample |  | robustness |  | 1636 | 2.5 |  |  |  |  | Table I, col Treated, post, row Resolutions per hour |
| T1 | C |  | Average handle time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table III, col AHT (1), row Post AI × Ever treated |
| T1 | T1 | C | Average handle time | full sample |  | main | ✓ |  |  |  | −3.746*** | 0.369 | *** | Table III, col AHT (1), row Post AI × Ever treated |
| T1 | T1 | C | Average handle time | full sample |  | robustness |  | 1636 | 35 | 22 |  |  |  | Table I, col Treated, post, row Average handle time (min.) |
| T1 | C |  | Chats per hour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table III, col Chats/hour (2), row Post AI × Ever treated |
| T1 | T1 | C | Chats per hour | full sample |  | main | ✓ |  |  |  | 0.365*** | 0.0345 | *** | Table III, col Chats/hour (2), row Post AI × Ever treated |
| T1 | C |  | Resolution rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table III, col Res. rate (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolution rate | full sample |  | main | ✓ |  |  |  | 0.0132 | 0.00882 |  | Table III, col Res. rate (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolution rate | full sample |  | robustness |  | 1636 | 0.84 |  |  |  |  | Table I, col Treated, post, row Resolution rate |
| T1 | C |  | Net promoter score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table III, col NPS (4), row Post AI × Ever treated |
| T1 | T1 | C | Net promoter score | full sample |  | main | ✓ |  |  |  | −0.119 | 0.524 |  | Table III, col NPS (4), row Post AI × Ever treated |
| T1 | T1 | C | Net promoter score | full sample |  | robustness |  | 1636 | 80 |  |  |  |  | Table I, col Treated, post, row Customer satisfaction (NPS) |
| T1 | C |  | Customer sentiment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated |
| T1 | T1 | C | Customer sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0116 | *** | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated |
| T1 | C |  | Agent sentiment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated |
| T1 | T1 | C | Agent sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00599 | *** | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated |
| T1 | C |  | Requests for manager assistance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, col Share req. manager (3), row Post AI × Ever treated |
| T1 | T1 | C | Requests for manager assistance | full sample |  | main | ✓ |  |  |  | −0.00875*** | 0.00201 | *** | Table IV, col Share req. manager (3), row Post AI × Ever treated |
| T1 | C |  | Resolutions per hour | Skill quintile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Skill quintile 1 |  | main | ✓ |  |  |  | 0.5 |  |  | text |
| T1 | T1 | C | Resolutions per hour | Skill quintile 1 |  | supporting |  |  |  |  | 36% |  |  | text |
| T1 | C |  | Resolutions per hour | Tenure group 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Tenure group 1 |  | main | ✓ |  |  |  | 0.7 |  |  | text |
| T1 | C |  | Resolutions per hour | Adherence quintile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Adherence quintile 1 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Resolutions per hour | Adherence quintile 5 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Adherence quintile 5 |  | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | C |  | Chat duration | Topic frequency group 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | Topic frequency group 1 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Chat duration | Topic frequency group 2 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | Topic frequency group 2 |  | main | ✓ |  |  |  | 14% |  |  | text |
| T1 | C |  | Chat duration | Topic frequency group 4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | Topic frequency group 4 |  | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | C |  | Chat duration | Agent-specific topic frequency quartile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | Agent-specific topic frequency quartile 1 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Chat duration | Agent-specific topic frequency quartile 4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | Agent-specific topic frequency quartile 4 |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | Attrition | Agents with less than six months of experience |  | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C | Attrition | Agents with less than six months of experience |  | main | ✓ |  |  |  | 10 |  |  | text |

### Checks: 11 failing, 85 warnings

- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.301 does not appear in its quote
- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.469 does not appear in its quote
- **fail** `tasks[0].results[2].effect:se` number_not_in_quote: se = 0.0325 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.371 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.0318 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 2.5 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 35 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 22 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.84 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 80 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = -14 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0329 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 13192 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.369 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0345 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.00882 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 12541 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.524 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 1636 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.00599 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.00201 is on the cited page but not in the quote
- **warn** `estimates[E1_T2_C3]` number_not_in_source_row: mean_ref = 2.176 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E1_T2_C1]` number_not_in_source_row: mean_ref = 2.123 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E1_T2_C2]` number_not_in_source_row: mean_ref = 2.176 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E2_T3_C1]` number_not_in_source_row: mean_ref = 40.64 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E2_Table1]` number_not_in_source_row: sd_ref = 24 is not in the cited row “Average handle time (min.)” nor its SE row
- **warn** `estimates[E2_Table1]` number_not_in_source_row: sd_treat = 22 is not in the cited row “Average handle time (min.)” nor its SE row
- **warn** `estimates[E3_T3_C2]` number_not_in_source_row: mean_ref = 2.559 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E4_T3_C3]` number_not_in_source_row: mean_ref = 0.822 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E5_T3_C4]` number_not_in_source_row: mean_ref = 79.59 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E6_T4_C1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E7_T4_C2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[E8_T4_C3]` number_not_in_source_row: mean_ref = 0.0377 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `exhibits[Table I].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[3]` exhibit_row_unreferenced: row “Share U.S. agents” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct locations” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[5]` exhibit_row_unreferenced: row “Average chats per month” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[7]` exhibit_row_unreferenced: row “St. average handle time (min.)” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table I is never cited although the panel is in use
- **warn** `exhibits[Table I].panels[0].header[2]` exhibit_column_unreferenced: column “Never treated” of Table I is never cited although the panel is in use
- **warn** `exhibits[Table I].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, pre” of Table I is never cited although the panel is in use
- **info** `exhibits[Table II].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever treated” of Table II carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ATTR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_CUST_SENT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_RR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_RPH
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_DURATION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_FLUENCY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_AGENT_SENT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_SIMILAR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_AHT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_CPH
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_MGR_REQ
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_COMPREHEND
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_NPS
- **info** `estimates[E1_T2_C3]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[E1_T2_C1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[E1_T2_C2]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 13 of 13
- estimands: 81 in both runs, 0 only here, 0 only in r2
- estimates: 27 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 39 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.period_start_year`: None by 2 of 3 readings; also 2020 (1)
- `study.period_end_year`: None by 2 of 3 readings; also 2021 (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('entry_level',) (1)
