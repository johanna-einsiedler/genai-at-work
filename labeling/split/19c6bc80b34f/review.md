# Split extraction, a trial — Generative AI at Work (19c6bc80b34f)

Four passes run 2026-11-17 07:22 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 181,117 input and 95,814 output tokens, about $1.51. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chats | Agents answering technical support chat messages from customers of a business-process software firm. | 5,172 customer-support agents | p. 2 ✓ “We study the adoption of a generative AI tool that provides conversational support to customer-service agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Untreated agents | No AI access (either never treated or prior to treatment). | Customer-support agents |  |  | p. 14 ✓ “agents who never have access to the AI tool during our sample period (Never treated); pre-AI observations for those who eventually get access (Treated, pre)” |
| T1 | T1 |  |  | AI-assisted agents | Access to a generative AI chat assistant providing real-time suggestions and technical documentation links. | Customer-support agents post-AI deployment | 1636 | p. 14 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” | p. 13 ✓ “agents gained access to the AI tool after completing a three-hour online session conducted by the AI ﬁrm.” |
| T2 | T1 |  |  | AI-exposed agents during outage | Prior exposure and access to the AI tool, but currently unavailable due to a technical outage. | Customer-support agents during an AI system outage |  |  | p. 32 ✓ “We examine how workers perform during periods in which they are not able to access AI recommendations due to technical issues at the AI ﬁrm.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions per hour (RPH) | chats per hour | up | performance | throughput | productivity_time | worker | firm software systems | p. 15 ✓ “Our primary productivity measure is resolutions per hour (RPH), which reﬂects the number of chats a worker successfully handles per hour” |
| O2 | Average handle time (AHT) | minutes | down | performance | duration | productivity_time | worker | firm software systems | p. 12 ✓ “average handle time (AHT), the average time an agent takes to ﬁnish a chat” |
| O3 | Chats per hour (CPH) | chats per hour | up | performance | throughput | productivity_time | worker | firm software systems | p. 15 ✓ “the number of chats an agent handles per hour, which accounts for multitasking (CPH)” |
| O4 | Resolution rate (RR) | share | up | performance | pass_rate | productivity_quality | worker | firm software systems | p. 12 ✓ “resolution rate (RR), the share of conversations successfully resolved” |
| O5 | Net promoter score (NPS) | score | up | performance | rating | productivity_quality | recipient | post-chat survey | p. 12 ✓ “net promoter score (NPS), based on a random post-chat survey that measures customer satisfaction” |
| O6 | Mean customer sentiment | index (-1 to 1) | up | subjective |  | secondary_outcome | recipient | SiEBERT sentiment analysis of chat transcripts | p. 43 ✓ “In a given conversation, we compute separate sentiment scores for both agent and customer text. We aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O7 | Mean agent sentiment | index (-1 to 1) | up | subjective |  | secondary_outcome | worker | SiEBERT sentiment analysis of chat transcripts | p. 43 ✓ “In a given conversation, we compute separate sentiment scores for both agent and customer text. We aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O8 | Share of chats requesting manager | share | down | behaviour |  | productivity_quality | recipient | chat logs | p. 45 ✓ “The outcome variable we focus on is the share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O9 | Chat duration | minutes | down | performance | duration | productivity_time | worker | firm software systems | p. 33 ✓ “Because we do not have information on chat resolution at this level of granularity, our main outcome measure is chat duration.” |
| O10 | Agent comprehensibility | score (1-5) | up | performance | rating | productivity_quality | output | Gemini LLM grading of text | p. 39 ✓ “The comprehensibility score assesses whether the agent produces text that is cogent and easy to understand, using a scale of 1–5” |
| O11 | Native fluency | score (1-5) | up | performance | rating | productivity_quality | output | Gemini LLM grading of text | p. 39 ✓ “native ﬂuency focuses on whether the text was likely to have been produced by a native speaker of American English.” |
| O12 | Attrition | rate | down | labour_market |  | employment_hiring | worker | firm HR records | p. 46 ✓ “we can analyze turnover patterns as a broad measure of how workers respond to AI implementation. We compare attrition rates between AI-assisted agents and untreated agents” |
| O13 | Within-agent textual similarity | cosine similarity | neutral | behaviour |  | performance_dispersion | output | text embeddings | p. 41 ✓ “We compute the cosine similarity of agents’ text in each given event-time week to their own chats from the month before AI deployment” |
| O14 | Across-agent textual similarity | cosine similarity | neutral | behaviour |  | performance_dispersion | output | text embeddings | p. 42 ✓ “Without AI, high- and low-productivity workers show a moderate level of similarity in their language use... After AI adoption, text similarity between high- and low-skill workers begins increasing” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table II, Figure I, Figure II | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for full sample | p. 19 ✓ “Table II examines the impact of the deployment of the AI model on our primary measure of productivity, RPH” |
| E2 | T1 | T1 vs C | O1 | skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 1 | p. 23 ✓ “Figure III , Panel A shows how our productivity effects vary across workers in each quintile of our skill index, measured in the month before AI access.” |
| E3 | T1 | T1 vs C | O1 | skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 2 | p. 23 ✓ “Figure III , Panel A shows how our productivity effects vary across workers in each quintile of our skill index, measured in the month before AI access.” |
| E4 | T1 | T1 vs C | O1 | skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 3 | p. 23 ✓ “Figure III , Panel A shows how our productivity effects vary across workers in each quintile of our skill index, measured in the month before AI access.” |
| E5 | T1 | T1 vs C | O1 | skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 4 | p. 23 ✓ “Figure III , Panel A shows how our productivity effects vary across workers in each quintile of our skill index, measured in the month before AI access.” |
| E6 | T1 | T1 vs C | O1 | skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 5 | p. 23 ✓ “Figure III , Panel A shows how our productivity effects vary across workers in each quintile of our skill index, measured in the month before AI access.” |
| E7 | T1 | T1 vs C | O1 | tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 1 | p. 26 ✓ “In Figure IV , Panel A, we see a clear monotonic pattern in which the least experienced agents see the greatest gains in RPH.” |
| E8 | T1 | T1 vs C | O1 | tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 2 | p. 26 ✓ “In Figure IV , Panel A, we see a clear monotonic pattern in which the least experienced agents see the greatest gains in RPH.” |
| E9 | T1 | T1 vs C | O1 | tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 3 | p. 26 ✓ “In Figure IV , Panel A, we see a clear monotonic pattern in which the least experienced agents see the greatest gains in RPH.” |
| E10 | T1 | T1 vs C | O1 | tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 4 | p. 26 ✓ “In Figure IV , Panel A, we see a clear monotonic pattern in which the least experienced agents see the greatest gains in RPH.” |
| E11 | T1 | T1 vs C | O1 | tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 5 | p. 26 ✓ “In Figure IV , Panel A, we see a clear monotonic pattern in which the least experienced agents see the greatest gains in RPH.” |
| E12 | T1 | T1 vs C | O1 | always-treated cohort |  | ai_vs_no_ai |  | Figure V | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for always-treated cohort | p. 27 ✓ “In Figure V , we plot productivity variables by agent tenure for three distinct groups: agents who never receive access to the AI model (“never treated”), those who have access from the time they join the ﬁrm (“always treated”), Downloaded from academic.oup.com/qje/article/140/2/889/7990658 by guest on 22 October” |
| E13 | T1 | T1 vs C | O1 | mid-tenure treated cohort |  | ai_vs_no_ai |  | Figure V | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for mid-tenure treated cohort | p. 27 ✓ “In Figure V , we plot productivity variables by agent tenure for three distinct groups: agents who never receive access to the AI model (“never treated”), those who have access from the time they join the ﬁrm (“always treated”), Downloaded from academic.oup.com/qje/article/140/2/889/7990658 by guest on 22 October” |
| E14 | T1 | T1 vs C | O1 | adherence quintile 1 |  | ai_vs_no_ai |  | Figure VI | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 1 | p. 29 ✓ “Figure VI , Panel B shows that returns to AI model deployment are higher when agents follow recommendations.” |
| E15 | T1 | T1 vs C | O1 | adherence quintile 2 |  | ai_vs_no_ai |  | Figure VI | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 2 | p. 29 ✓ “Figure VI , Panel B shows that returns to AI model deployment are higher when agents follow recommendations.” |
| E16 | T1 | T1 vs C | O1 | adherence quintile 3 |  | ai_vs_no_ai |  | Figure VI | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 3 | p. 29 ✓ “Figure VI , Panel B shows that returns to AI model deployment are higher when agents follow recommendations.” |
| E17 | T1 | T1 vs C | O1 | adherence quintile 4 |  | ai_vs_no_ai |  | Figure VI | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 4 | p. 29 ✓ “Figure VI , Panel B shows that returns to AI model deployment are higher when agents follow recommendations.” |
| E18 | T1 | T1 vs C | O1 | adherence quintile 5 |  | ai_vs_no_ai |  | Figure VI | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 5 | p. 29 ✓ “Figure VI , Panel B shows that returns to AI model deployment are higher when agents follow recommendations.” |
| E19 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for full sample | p. 20 ✓ “In Table III , we report additional results... documents a 3.7-minute decrease in the average duration of customer chats” |
| E20 | T1 | T1 vs C | O2 | skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 1 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E21 | T1 | T1 vs C | O2 | skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 2 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E22 | T1 | T1 vs C | O2 | skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 3 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E23 | T1 | T1 vs C | O2 | skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 4 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E24 | T1 | T1 vs C | O2 | skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 5 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E25 | T1 | T1 vs C | O2 | tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 1 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E26 | T1 | T1 vs C | O2 | tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 2 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E27 | T1 | T1 vs C | O2 | tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 3 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E28 | T1 | T1 vs C | O2 | tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 4 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E29 | T1 | T1 vs C | O2 | tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 5 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E30 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for full sample | p. 20 ✓ “indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| E31 | T1 | T1 vs C | O3 | skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 1 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E32 | T1 | T1 vs C | O3 | skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 2 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E33 | T1 | T1 vs C | O3 | skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 3 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E34 | T1 | T1 vs C | O3 | skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 4 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E35 | T1 | T1 vs C | O3 | skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 5 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E36 | T1 | T1 vs C | O3 | tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 1 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E37 | T1 | T1 vs C | O3 | tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 2 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E38 | T1 | T1 vs C | O3 | tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 3 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E39 | T1 | T1 vs C | O3 | tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 4 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E40 | T1 | T1 vs C | O3 | tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 5 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E41 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for full sample | p. 20 ✓ “small, 1.3 percentage point increase in chat RRs.” |
| E42 | T1 | T1 vs C | O4 | skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 1 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E43 | T1 | T1 vs C | O4 | skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 2 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E44 | T1 | T1 vs C | O4 | skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 3 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E45 | T1 | T1 vs C | O4 | skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 4 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E46 | T1 | T1 vs C | O4 | skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 5 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E47 | T1 | T1 vs C | O4 | tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 1 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E48 | T1 | T1 vs C | O4 | tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 2 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E49 | T1 | T1 vs C | O4 | tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 3 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E50 | T1 | T1 vs C | O4 | tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 4 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E51 | T1 | T1 vs C | O4 | tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 5 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E52 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table III, Figure I | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for full sample | p. 21 ✓ “finds no economically signiﬁcant change in customer satisfaction” |
| E53 | T1 | T1 vs C | O5 | skill quintile 1 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 1 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E54 | T1 | T1 vs C | O5 | skill quintile 2 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 2 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E55 | T1 | T1 vs C | O5 | skill quintile 3 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 3 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E56 | T1 | T1 vs C | O5 | skill quintile 4 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 4 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E57 | T1 | T1 vs C | O5 | skill quintile 5 |  | ai_vs_no_ai |  | Figure III | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 5 | p. 23 ✓ “In Figure III , Panels B–E we show that less skilled agents consistently see the largest gains across our other outcomes as well.” |
| E58 | T1 | T1 vs C | O5 | tenure group 1 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 1 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E59 | T1 | T1 vs C | O5 | tenure group 2 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 2 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E60 | T1 | T1 vs C | O5 | tenure group 3 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 3 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E61 | T1 | T1 vs C | O5 | tenure group 4 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 4 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E62 | T1 | T1 vs C | O5 | tenure group 5 |  | ai_vs_no_ai |  | Figure IV | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 5 | p. 26 ✓ “In Figure IV , Panels B–E, we report results for other outcomes. In Panels B and C, we see that AI assistance generates large gains in call-handling efﬁciency” |
| E63 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Customer Support Chats, AI-assisted agents versus Untreated agents on Mean customer sentiment, for full sample | p. 43 ✓ “Table IV , column (1), access to AI improves the mean customer sentiments” |
| E64 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Customer Support Chats, AI-assisted agents versus Untreated agents on Mean agent sentiment, for full sample | p. 43 ✓ “agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |
| E65 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table IV, Figure X | In Customer Support Chats, AI-assisted agents versus Untreated agents on Share of chats requesting manager, for full sample | p. 45 ✓ “AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |
| E66 | T1 | T1 vs C | O9 | non-outage periods |  | ai_vs_no_ai |  | Figure VII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for non-outage periods | p. 33 ✓ “Panel A considers the effect of AI assistance using only post-adoption periods in which the AI system is not affected by a softw are outage.” |
| E67 | T1 | T2 vs C | O9 | outage periods |  | ai_vs_no_ai |  | Figure VII | In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for outage periods | p. 33 ✓ “In Panel B, we use the same pretreatment observations, but now restrict to post-adoption periods that are affected by large outages.” |
| E68 | T1 | T2 vs C | O9 | high initial adherence |  | ai_vs_no_ai |  | Figure VII | In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for high initial adherence | p. 35 ✓ “Panel C reveals that workers with high initial adherence to AI recommendations experience signiﬁcant and rapid declines in chat processing times , even during outages” |
| E69 | T1 | T2 vs C | O9 | low initial adherence |  | ai_vs_no_ai |  | Figure VII | In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for low initial adherence | p. 35 ✓ “Panel D shows no such improvement for workers who frequently deviate from AI suggestions” |
| E70 | T1 | T1 vs C | O9 | topic frequency quartile 1 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 1 | p. 36 ✓ “Figure VIII , Panel A shows the average treatment effect of AI assistance based on how common the inquiry is.” |
| E71 | T1 | T1 vs C | O9 | topic frequency quartile 2 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 2 | p. 36 ✓ “Figure VIII , Panel A shows the average treatment effect of AI assistance based on how common the inquiry is.” |
| E72 | T1 | T1 vs C | O9 | topic frequency quartile 3 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 3 | p. 36 ✓ “Figure VIII , Panel A shows the average treatment effect of AI assistance based on how common the inquiry is.” |
| E73 | T1 | T1 vs C | O9 | topic frequency quartile 4 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 4 | p. 36 ✓ “Figure VIII , Panel A shows the average treatment effect of AI assistance based on how common the inquiry is.” |
| E74 | T1 | T1 vs C | O9 | agent-specific topic frequency quartile 1 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 1 | p. 38 ✓ “Figure VIII , Panel B plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E75 | T1 | T1 vs C | O9 | agent-specific topic frequency quartile 2 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 2 | p. 38 ✓ “Figure VIII , Panel B plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E76 | T1 | T1 vs C | O9 | agent-specific topic frequency quartile 3 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 3 | p. 38 ✓ “Figure VIII , Panel B plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E77 | T1 | T1 vs C | O9 | agent-specific topic frequency quartile 4 |  | ai_vs_no_ai |  | Figure VIII | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 4 | p. 38 ✓ “Figure VIII , Panel B plots the effect of AI assistance on chat duration by quartiles of topic frequency with respect to an individual agent” |
| E78 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for full sample | p. 40 ✓ “In Figure IX , Panels A and B we report the accompanying event studies, which show that AI access leads to large improvements in both comprehensibility and native ﬂuency.” |
| E79 | T1 | T1 vs C | O10 | U.S.-based workers |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for U.S.-based workers | p. 41 ✓ “F inally, in F igure IX , P anels C and D , we report separate coefﬁcients for U.S.- and Philippines-based workers.” |
| E80 | T1 | T1 vs C | O10 | Philippines-based workers |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for Philippines-based workers | p. 41 ✓ “F inally, in F igure IX , P anels C and D , we report separate coefﬁcients for U.S.- and Philippines-based workers.” |
| E81 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for full sample | p. 40 ✓ “In Figure IX , Panels A and B we report the accompanying event studies, which show that AI access leads to large improvements in both comprehensibility and native ﬂuency.” |
| E82 | T1 | T1 vs C | O11 | U.S.-based workers |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for U.S.-based workers | p. 41 ✓ “F inally, in F igure IX , P anels C and D , we report separate coefﬁcients for U.S.- and Philippines-based workers.” |
| E83 | T1 | T1 vs C | O11 | Philippines-based workers |  | ai_vs_no_ai |  | Figure IX | In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for Philippines-based workers | p. 41 ✓ “F inally, in F igure IX , P anels C and D , we report separate coefﬁcients for U.S.- and Philippines-based workers.” |
| E84 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Attrition, for full sample | p. 46 ✓ “We compare attrition rates between AI-assisted agents and untreated agents with equal tenure.” |
| E85 | T1 | T1 vs C | O12 | less than six months of experience |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Attrition, for less than six months of experience | p. 46 ✓ “access to AI assistance is associated with the strongest reductions in attrition among newer agents, those with less than six months of experience.” |
| E86 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for full sample | p. 41 ✓ “After AI deployment, the similarity of agents’ text drops. ... consistent with the idea that AI assistance changes the content of agents’ messages” |
| E87 | T1 | T1 vs C | O13 | lower-skill agents |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for lower-skill agents | p. 41 ✓ “Lower-skill agents experience greater textual change after AI adoption, relative to top performers.” |
| E88 | T1 | T1 vs C | O13 | top performers |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for top performers | p. 41 ✓ “Lower-skill agents experience greater textual change after AI adoption, relative to top performers.” |
| E89 | T1 | T1 vs C | O14 | high- and low-skill workers |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Across-agent textual similarity, for high- and low-skill workers | p. 42 ✓ “Without AI, high- and low-productivity workers show a moderate level of similarity... After AI adoption, text similarity between high- and low-skill workers begins increasing” |
| E90 | T1 | T1 vs C | O2 | always-treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for always-treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E91 | T1 | T1 vs C | O2 | mid-tenure treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for mid-tenure treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E92 | T1 | T1 vs C | O3 | always-treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for always-treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E93 | T1 | T1 vs C | O3 | mid-tenure treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for mid-tenure treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E94 | T1 | T1 vs C | O4 | always-treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for always-treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E95 | T1 | T1 vs C | O4 | mid-tenure treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for mid-tenure treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E96 | T1 | T1 vs C | O5 | always-treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for always-treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |
| E97 | T1 | T1 vs C | O5 | mid-tenure treated cohort |  | ai_vs_no_ai |  |  | In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for mid-tenure treated cohort | p. 27 ✓ “In Online Appendix Figure A.VI, we plot these curves for other outcomes. We see clear evidence that the experience curve for always-treated agents is steeper for handle time, chats per hour, and resolution rates (Panels A–C).” |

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
- p. 39 ✓ “AI AT WORK 927 duces conversation times by 15% for the least common problems compared with 10% for the most common” — Comparison of conversation time reductions by problem rarity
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

### E1 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | robustness | Table II, col Resolutions/hour (1), row Post AI × Ever treated | Year month FE and Location FE |  | 2.123 |  |  |  |  | 13192 | 0.469*** | 0.469 | mean_difference | chats per hour | 0.0325 |  |  | *** |  | agent | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” | p. 19 ✓ “In column (1), we show that, controlling for time and location fixed effects, access to AI recommendations increases RPH by 0.47 chats, up 23.9% from their pretreatment mean of 1.97.” |
| est_2 | supporting | Table II, col Resolutions/hour (2), row Post AI × Ever treated | Year month FE, Location FE, and Agent FE |  | 2.176 |  |  |  |  | 12295 | 0.371*** | 0.371 | mean_difference | chats per hour | 0.0318 |  |  | *** |  | agent | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” |  |
| est_3 | main | Table II, col Resolutions/hour (3), row Post AI × Ever treated | Year month FE, Location FE, Agent FE, and Agent tenure FE |  | 2.176 |  |  |  |  | 12295 | 0.301*** | 0.301 | mean_difference | chats per hour | 0.0329 |  |  | *** |  | agent | p. 21 ✓ “Post AI × Ever treated −3.746 ∗∗∗ 0.365 ∗∗∗ 0.0132” | p. 19 ✓ “As we add controls, our effects fall slightly, so that with agent and tenure fixed effects, we find that the AI deployment increases RPH by 0.30 chats or 15.2%.” |
| est_4 | robustness | text | Instrumental variable specification |  |  |  |  |  |  |  | 0.55 | 0.55 | mean_difference | chats per hour |  |  |  |  |  |  | p. 22 ✓ “However, resolutions increase by 0.55 CPH, compared with 0.30 in our main finding.” |  |
| est_5 | robustness | Table I, col Treated, post, row Resolutions per hour | Raw descriptive means |  | 2 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Resolutions per hour \| 2.1 \| 1.7 \| 2 \| 2.5” |  |

*Why est_3 is the main estimate:* Authors state 'column (3), our preferred specification'

### E2 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | By pre-deployment worker skill controlling for agent tenure |  |  |  |  |  |  |  | 0.5 | 0.5 | mean_difference | chats per hour |  |  |  |  |  |  | p. 23 ✓ “We find that the productivity effect of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see an increase of 0.5 in RPH, or 36%.” |  |

*Why est_16 is the main estimate:* Reported in text for skill subgroup

### E3 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 2

*No estimate mapped.*

### E4 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 3

*No estimate mapped.*

### E5 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 4

*No estimate mapped.*

### E6 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for skill quintile 5

*No estimate mapped.*

### E7 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | By pre-AI worker tenure |  |  |  |  |  |  |  | 0.7 | 0.7 | mean_difference | chats per hour |  |  |  |  |  |  | p. 26 ✓ “Agents with less than one month of tenure improve by 0.7 RPH, with larger effects for less experienced workers.” |  |

*Why est_17 is the main estimate:* Reported in text for tenure subgroup

### E8 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 2

*No estimate mapped.*

### E9 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 3

*No estimate mapped.*

### E10 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 4

*No estimate mapped.*

### E11 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for tenure group 5

*No estimate mapped.*

### E12 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for always-treated cohort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Cohort experience curve comparison |  | 2.5 |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 28 ✓ “Never-treated workers (long-dashed blue line; color version available online) slowly improve their productivity with experience, reaching approximately 2.5 RPH 8–10 months later. ... In contrast, workers who always have access to AI assistance (short-dashed red line) increase their productivity to 2.5 RPH after only two months and continue to improve until they are resolving more than 3 CPH after five months of tenure.” |  |

*Why est_30 is the main estimate:* Reported in text

### E13 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for mid-tenure treated cohort

*No estimate mapped.*

### E14 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Grouped by initial adherence quintile |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 31 ✓ “Among agents in the lowest quintile, we still see a 10% gain in productivity...” |  |

*Why est_18 is the main estimate:* Reported in text for adherence subgroup

### E15 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 2

*No estimate mapped.*

### E16 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 3

*No estimate mapped.*

### E17 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 4

*No estimate mapped.*

### E18 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolutions per hour (RPH), for adherence quintile 5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Grouped by initial adherence quintile |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 31 ✓ “...but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why est_19 is the main estimate:* Reported in text for adherence subgroup

### E19 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table III, col AHT (1), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 40.64 |  |  |  |  | 21839 | −3.746*** | -3.746 | mean_difference | minutes | 0.369 |  |  | *** |  | agent | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119” | p. 21 ✓ “Column (1) documents a 3.7-minute decrease in the average duration of customer chats, an 8.5% decline from the baseline mean of 43 minutes” |
| est_7 | robustness | Table I, col Treated, post, row Average handle time (min.) | Raw descriptive means |  | 43 |  |  | 35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Average handle time (min.) \| 41 \| 43 \| 43 \| 35” |  |

*Why est_6 is the main estimate:* Main specification in text

### E20 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 1

*No estimate mapped.*

### E21 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 2

*No estimate mapped.*

### E22 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 3

*No estimate mapped.*

### E23 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 4

*No estimate mapped.*

### E24 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for skill quintile 5

*No estimate mapped.*

### E25 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 1

*No estimate mapped.*

### E26 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 2

*No estimate mapped.*

### E27 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 3

*No estimate mapped.*

### E28 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 4

*No estimate mapped.*

### E29 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for tenure group 5

*No estimate mapped.*

### E30 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table III, col Chats/hour (2), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 2.559 |  |  |  |  | 21839 | 0.365*** | 0.365 | mean_difference | chats per hour | 0.0345 |  |  | *** |  | agent | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119” | p. 21 ✓ “Column (2) indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |

*Why est_8 is the main estimate:* Main specification in text

### E31 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 1

*No estimate mapped.*

### E32 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 2

*No estimate mapped.*

### E33 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 3

*No estimate mapped.*

### E34 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 4

*No estimate mapped.*

### E35 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for skill quintile 5

*No estimate mapped.*

### E36 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 1

*No estimate mapped.*

### E37 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 2

*No estimate mapped.*

### E38 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 3

*No estimate mapped.*

### E39 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 4

*No estimate mapped.*

### E40 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for tenure group 5

*No estimate mapped.*

### E41 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table III, col Res. rate (3), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 0.822 |  |  |  |  | 12295 | 0.0132 | 0.0132 | mean_difference | share | 0.00882 |  |  |  |  | agent | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119” | p. 21 ✓ “Table III, column (3) indicates a small, 1.3 percentage point increase in chat RRs.” |
| est_10 | robustness | Table I, col Treated, post, row Resolution rate | Raw descriptive means |  | 0.82 |  |  | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Resolution rate \| 0.82 \| 0.78 \| 0.82 \| 0.84” |  |

*Why est_9 is the main estimate:* Main specification in text

### E42 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 1

*No estimate mapped.*

### E43 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 2

*No estimate mapped.*

### E44 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 3

*No estimate mapped.*

### E45 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 4

*No estimate mapped.*

### E46 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for skill quintile 5

*No estimate mapped.*

### E47 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 1

*No estimate mapped.*

### E48 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 2

*No estimate mapped.*

### E49 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 3

*No estimate mapped.*

### E50 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 4

*No estimate mapped.*

### E51 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for tenure group 5

*No estimate mapped.*

### E52 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table III, col NPS (4), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 79.59 |  |  |  |  | 12541 | −0.119 | -0.119 | mean_difference | score | 0.524 |  |  |  |  | agent | p. 21 ✓ “Post AI × Ever treated \| −3.746*** \| 0.365*** \| 0.0132 \| −0.119” | p. 21 ✓ “Finally, column (4) finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is −0.12 percentage points and the mean is 80%.” |
| est_12 | robustness | Table I, col Treated, post, row Customer satisfaction (NPS) | Raw descriptive means |  | 80 |  |  | 80 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Customer satisfaction (NPS) \| 79 \| 78 \| 80 \| 80” |  |

*Why est_11 is the main estimate:* Main specification in text

### E53 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 1

*No estimate mapped.*

### E54 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 2

*No estimate mapped.*

### E55 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 3

*No estimate mapped.*

### E56 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 4

*No estimate mapped.*

### E57 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for skill quintile 5

*No estimate mapped.*

### E58 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 1

*No estimate mapped.*

### E59 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 2

*No estimate mapped.*

### E60 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 3

*No estimate mapped.*

### E61 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 4

*No estimate mapped.*

### E62 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for tenure group 5

*No estimate mapped.*

### E63 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Mean customer sentiment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | mean_difference | index | 0.0116 |  |  | *** |  | agent | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875***” | p. 43 ✓ “This effect is large: according to Table IV, column (1), access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why est_13 is the main estimate:* Main specification in text

### E64 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Mean agent sentiment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | mean_difference | index | 0.00599 |  |  | *** |  | agent | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875***” | p. 43 ✓ “Table IV, column (2) indicates agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why est_14 is the main estimate:* Main specification in text

### E65 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Share of chats requesting manager, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table IV, col Share req. manager (3), row Post AI × Ever treated | Year month FE, Agent FE, Agent tenure FE |  | 0.0377 |  |  |  |  | 21839 | −0.00875*** | -0.00875 | mean_difference | share | 0.00201 |  |  | *** |  | agent | p. 43 ✓ “Post AI × Ever treated \| 0.177*** \| 0.0198*** \| −0.00875***” | p. 45 ✓ “Relative to a baseline rate of approximately 6%, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |

*Why est_15 is the main estimate:* Main specification in text

### E66 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for non-outage periods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Non-outage periods event study |  |  |  |  |  |  |  | 10% to 15% |  | percent_change | percent |  |  |  |  |  |  | p. 33 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” |  |

*Why est_20 is the main estimate:* Reported in text

### E67 — In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for outage periods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Outage periods event study |  |  |  |  |  |  |  | 15%–25% |  | percent_change | percent |  |  |  |  |  |  | p. 33 ✓ “We find that even during outage periods when the AI system is not working, AI-exposed agents continue to handle calls faster (equivalent to 15%–25% declines in chat duration).” |  |

*Why est_21 is the main estimate:* Reported in text

### E68 — In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for high initial adherence

*No estimate mapped.*

### E69 — In Customer Support Chats, AI-exposed agents during outage versus Untreated agents on Chat duration, for low initial adherence

*No estimate mapped.*

### E70 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | By overall frequency of problem |  |  |  |  |  |  |  | 11% | -11 | percent_change | percent |  |  |  |  |  |  | p. 38 ✓ “Finally, we see a smaller four-minute or 11% decrease for the most rare problems.” |  |

*Why est_24 is the main estimate:* Reported in text

### E71 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | By overall frequency of problem |  |  |  |  |  |  |  | ﬁve to six minutes |  | mean_difference | minutes |  |  |  |  |  |  | p. 36 ✓ “We see the largest decline, ﬁve to six minutes, for issues that are in the 75th–90th percentiles of topic rarity, corresponding to a Downloaded from academic.oup.com/qje/article” |  |

*Why est_23 is the main estimate:* Reported in text

### E72 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 3

*No estimate mapped.*

### E73 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for topic frequency quartile 4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | By overall frequency of problem |  |  |  |  |  |  |  | 10% | -10 | percent_change | percent |  |  |  |  |  |  | p. 36 ✓ “Workers with access to AI assistance handle the most routine problems—payroll and account management—about four to five minutes faster, which corresponds to an approximately 10% decrease from the pretreatment mean duration for these topics.” |  |

*Why est_22 is the main estimate:* Reported in text for routine problems

### E74 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | By agent-specific exposure |  |  |  |  |  |  |  | 15% | -15 | percent_change | percent |  |  |  |  |  |  | p. 39 ✓ “AI AT WORK 927 duces conversation times by 15% for the least common problems compared with 10% for the most common” |  |

*Why est_25 is the main estimate:* Reported in text

### E75 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 2

*No estimate mapped.*

### E76 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 3

*No estimate mapped.*

### E77 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chat duration, for agent-specific topic frequency quartile 4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | By agent-specific exposure |  |  |  |  |  |  |  | 10% | -10 | percent_change | percent |  |  |  |  |  |  | p. 39 ✓ “AI AT WORK 927 duces conversation times by 15% for the least common problems compared with 10% for the most common” |  |

*Why est_26 is the main estimate:* Reported in text

### E78 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for full sample

*No estimate mapped.*

### E79 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for U.S.-based workers

*No estimate mapped.*

### E80 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Agent comprehensibility, for Philippines-based workers

*No estimate mapped.*

### E81 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for full sample

*No estimate mapped.*

### E82 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for U.S.-based workers

*No estimate mapped.*

### E83 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Native fluency, for Philippines-based workers

*No estimate mapped.*

### E84 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Attrition, for full sample

*No estimate mapped.*

### E85 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Attrition, for less than six months of experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Comparison between AI-assisted and untreated for newer agents |  | 25 |  |  |  |  |  | 10 percentage points | -10 | mean_difference | percentage points |  |  |  |  |  |  | p. 46 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why est_27 is the main estimate:* Reported in text

### E86 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Within-agent textual similarity |  | 0.67 |  |  |  |  |  |  | -0.5 | mean_difference | SDs |  |  |  |  |  |  | p. 41 ✓ “Before deploying AI, the similarity between a worker’s own text from month to month is stable at 0.67... After AI deployment, the similarity of agents’ text drops. The drop is equivalent to about half of a standard deviation of within-agent cosine similarity across the pre-period.” |  |

*Why est_28 is the main estimate:* Reported in text

### E87 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for lower-skill agents

*No estimate mapped.*

### E88 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Within-agent textual similarity, for top performers

*No estimate mapped.*

### E89 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Across-agent textual similarity, for high- and low-skill workers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | text | Across-agent textual similarity |  | 0.55 |  |  | 0.61 |  |  |  | 0.06 | mean_difference | cosine similarity |  |  |  |  |  |  | p. 42 ✓ “After AI adoption, text similarity between high- and low-skill workers begins increasing, from 0.55 to 0.61.” |  |

*Why est_29 is the main estimate:* Reported in text

### E90 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for always-treated cohort

*No estimate mapped.*

### E91 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Average handle time (AHT), for mid-tenure treated cohort

*No estimate mapped.*

### E92 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for always-treated cohort

*No estimate mapped.*

### E93 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Chats per hour (CPH), for mid-tenure treated cohort

*No estimate mapped.*

### E94 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for always-treated cohort

*No estimate mapped.*

### E95 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Resolution rate (RR), for mid-tenure treated cohort

*No estimate mapped.*

### E96 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for always-treated cohort

*No estimate mapped.*

### E97 — In Customer Support Chats, AI-assisted agents versus Untreated agents on Net promoter score (NPS), for mid-tenure treated cohort

*No estimate mapped.*

### Estimands without a number

- E3: Printed figure has no numbers
- E4: Printed figure has no numbers
- E5: Printed figure has no numbers
- E6: Printed figure has no numbers
- E8: Printed figure has no numbers
- E9: Printed figure has no numbers
- E10: Printed figure has no numbers
- E11: Printed figure has no numbers
- E13: Printed figure has no numbers
- E15: Printed figure has no numbers
- E16: Printed figure has no numbers
- E17: Printed figure has no numbers
- E20: Printed figure has no numbers
- E21: Printed figure has no numbers
- E22: Printed figure has no numbers
- E23: Printed figure has no numbers
- E24: Printed figure has no numbers
- E25: Printed figure has no numbers
- E26: Printed figure has no numbers
- E27: Printed figure has no numbers
- E28: Printed figure has no numbers
- E29: Printed figure has no numbers
- E31: Printed figure has no numbers
- E32: Printed figure has no numbers
- E33: Printed figure has no numbers
- E34: Printed figure has no numbers
- E35: Printed figure has no numbers
- E36: Printed figure has no numbers
- E37: Printed figure has no numbers
- E38: Printed figure has no numbers
- E39: Printed figure has no numbers
- E40: Printed figure has no numbers
- E42: Printed figure has no numbers
- E43: Printed figure has no numbers
- E44: Printed figure has no numbers
- E45: Printed figure has no numbers
- E46: Printed figure has no numbers
- E47: Printed figure has no numbers
- E48: Printed figure has no numbers
- E49: Printed figure has no numbers
- E50: Printed figure has no numbers
- E51: Printed figure has no numbers
- E53: Printed figure has no numbers
- E54: Printed figure has no numbers
- E55: Printed figure has no numbers
- E56: Printed figure has no numbers
- E57: Printed figure has no numbers
- E58: Printed figure has no numbers
- E59: Printed figure has no numbers
- E60: Printed figure has no numbers
- E61: Printed figure has no numbers
- E62: Printed figure has no numbers
- E68: Text describes comparison without a clear effect number
- E69: Text describes comparison without a clear effect number
- E72: No specific number for this quartile provided in text
- E75: Printed figure has no numbers
- E76: Printed figure has no numbers
- E78: Printed figure has no numbers
- E79: Printed figure has no numbers
- E80: Printed figure has no numbers
- E81: Printed figure has no numbers
- E82: Printed figure has no numbers
- E83: Printed figure has no numbers
- E84: Text mentions attrition overall but gives number for a subgroup only
- E87: Text describes subgroups but provides no numbers
- E88: Text describes subgroups but provides no numbers
- E90: Relevant curves are in the appendix
- E91: Relevant curves are in the appendix
- E92: Relevant curves are in the appendix
- E93: Relevant curves are in the appendix
- E94: Relevant curves are in the appendix
- E95: Relevant curves are in the appendix
- E96: Relevant curves are in the appendix
- E97: Relevant curves are in the appendix

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 16 ✓) |
| experimental_design | "within_person" (p. 18 ✓) |
| unit_of_analysis | "individual" (p. 16 ✓) |
| data_source | ["private_admin_data"] (p. 15 ✓) |
| period_start_year | 2020 (p. 13 ✓) |
| period_start_month | null |
| period_end_year | 2021 (p. 13 ✓) |
| period_end_month | null |
| sample_size | 5172 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Staggered deployment of an AI chat assistant among customer support agents." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer Support Chats" |
| task_label | "customer_interaction" (p. 11 ✓) |
| soc_major_group | "43" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Agents provide technical support via chat." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Untreated agents" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "customer-support agents" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "No AI access (either never treated or prior to treatment)." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted agents" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "customer-support agents" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | 1636 (p. 14 ✓) |
| arm_description | "Access to a generative AI chat assistant providing real-time suggestions and technical documentation links." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-3" (p. 3 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-exposed agents during outage" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "customer-support agents" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Philippines", "United States"] (p. 11 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Prior exposure and access to the AI tool, but currently unavailable due to a technical outage." (p. 32 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 3 arm(s), 53 result row(s) (23 reference-arm rows, 45 marked main). Quotes found: 133/133.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour (RPH) | full sample |  | reference |  |  | 2.123 |  |  |  |  | Table II, col Resolutions/hour (1), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | robustness |  |  |  |  | 0.469*** | 0.0325 | *** | Table II, col Resolutions/hour (1), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | supporting |  |  |  |  | 0.371*** | 0.0318 | *** | Table II, col Resolutions/hour (2), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | main | ✓ |  |  |  | 0.301*** | 0.0329 | *** | Table II, col Resolutions/hour (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | robustness |  |  |  |  | 0.55 |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | full sample |  | robustness |  |  | 2.5 |  |  |  |  | Table I, col Treated, post, row Resolutions per hour |
| T1 | C |  | Average handle time (AHT) | full sample |  | reference | ✓ |  | 40.64 |  |  |  |  | Table III, col AHT (1), row Post AI × Ever treated |
| T1 | T1 | C | Average handle time (AHT) | full sample |  | main | ✓ |  |  |  | −3.746*** | 0.369 | *** | Table III, col AHT (1), row Post AI × Ever treated |
| T1 | T1 | C | Average handle time (AHT) | full sample |  | robustness |  |  | 35 |  |  |  |  | Table I, col Treated, post, row Average handle time (min.) |
| T1 | C |  | Chats per hour (CPH) | full sample |  | reference | ✓ |  | 2.559 |  |  |  |  | Table III, col Chats/hour (2), row Post AI × Ever treated |
| T1 | T1 | C | Chats per hour (CPH) | full sample |  | main | ✓ |  |  |  | 0.365*** | 0.0345 | *** | Table III, col Chats/hour (2), row Post AI × Ever treated |
| T1 | C |  | Resolution rate (RR) | full sample |  | reference | ✓ |  | 0.822 |  |  |  |  | Table III, col Res. rate (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolution rate (RR) | full sample |  | main | ✓ |  |  |  | 0.0132 | 0.00882 |  | Table III, col Res. rate (3), row Post AI × Ever treated |
| T1 | T1 | C | Resolution rate (RR) | full sample |  | robustness |  |  | 0.84 |  |  |  |  | Table I, col Treated, post, row Resolution rate |
| T1 | C |  | Net promoter score (NPS) | full sample |  | reference | ✓ |  | 79.59 |  |  |  |  | Table III, col NPS (4), row Post AI × Ever treated |
| T1 | T1 | C | Net promoter score (NPS) | full sample |  | main | ✓ |  |  |  | −0.119 | 0.524 |  | Table III, col NPS (4), row Post AI × Ever treated |
| T1 | T1 | C | Net promoter score (NPS) | full sample |  | robustness |  |  | 80 |  |  |  |  | Table I, col Treated, post, row Customer satisfaction (NPS) |
| T1 | C |  | Mean customer sentiment | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated |
| T1 | T1 | C | Mean customer sentiment | full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0116 | *** | Table IV, col Mean customer sentiment (1), row Post AI × Ever treated |
| T1 | C |  | Mean agent sentiment | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated |
| T1 | T1 | C | Mean agent sentiment | full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00599 | *** | Table IV, col Mean agent sentiment (2), row Post AI × Ever treated |
| T1 | C |  | Share of chats requesting manager | full sample |  | reference | ✓ |  | 0.0377 |  |  |  |  | Table IV, col Share req. manager (3), row Post AI × Ever treated |
| T1 | T1 | C | Share of chats requesting manager | full sample |  | main | ✓ |  |  |  | −0.00875*** | 0.00201 | *** | Table IV, col Share req. manager (3), row Post AI × Ever treated |
| T1 | C |  | Resolutions per hour (RPH) | skill quintile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | skill quintile 1 |  | main | ✓ |  |  |  | 0.5 |  |  | text |
| T1 | C |  | Resolutions per hour (RPH) | tenure group 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | tenure group 1 |  | main | ✓ |  |  |  | 0.7 |  |  | text |
| T1 | C |  | Resolutions per hour (RPH) | adherence quintile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | adherence quintile 1 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Resolutions per hour (RPH) | adherence quintile 5 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | adherence quintile 5 |  | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | C |  | Chat duration | non-outage periods |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | non-outage periods |  | main | ✓ |  |  |  | 10% to 15% |  |  | text |
| T1 | C |  | Chat duration | outage periods |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Chat duration | outage periods |  | main | ✓ |  |  |  | 15%–25% |  |  | text |
| T1 | C |  | Chat duration | topic frequency quartile 4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | topic frequency quartile 4 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Chat duration | topic frequency quartile 2 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | topic frequency quartile 2 |  | main | ✓ |  |  |  | ﬁve to six minutes |  |  | text |
| T1 | C |  | Chat duration | topic frequency quartile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | topic frequency quartile 1 |  | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | C |  | Chat duration | agent-specific topic frequency quartile 1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | agent-specific topic frequency quartile 1 |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | Chat duration | agent-specific topic frequency quartile 4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Chat duration | agent-specific topic frequency quartile 4 |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Attrition | less than six months of experience |  | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C | Attrition | less than six months of experience |  | main | ✓ |  |  |  | 10 percentage points |  |  | text |
| T1 | C |  | Within-agent textual similarity | full sample |  | reference | ✓ |  | 0.67 |  |  |  |  | text |
| T1 | T1 | C | Within-agent textual similarity | full sample |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Across-agent textual similarity | high- and low-skill workers |  | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Across-agent textual similarity | high- and low-skill workers |  | main | ✓ |  | 0.61 |  |  |  |  | text |
| T1 | C |  | Resolutions per hour (RPH) | always-treated cohort |  | reference | ✓ |  | 2.5 |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour (RPH) | always-treated cohort |  | main | ✓ |  | 3 |  |  |  |  | text |

### Checks: 11 failing, 53 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.123 does not appear in its quote
- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.371 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 40.64 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 2.559 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.822 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 79.59 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.0377 does not appear in its quote
- **fail** `tasks[0].results[48].effect:effect_value` number_not_in_quote: effect_value = -0.5 does not appear in its quote
- **fail** `tasks[0].results[50].effect:effect_value` number_not_in_quote: effect_value = 0.06 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 13192 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0325 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0318 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0329 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.369 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0345 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 12295 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.00882 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 12541 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.524 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 21218 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.00599 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 21839 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.00201 is on the cited page but not in the quote
- **warn** `estimates[est_1]` number_not_in_source_row: mean_ref = 2.123 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_ref = 2.176 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_ref = 2.176 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: mean_ref = 40.64 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_ref = 2.559 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: mean_ref = 0.822 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_11]` number_not_in_source_row: mean_ref = 79.59 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: mean_ref = 0.0377 is not in the cited row “Post AI × Ever treated” nor its SE row
- **warn** `exhibits[Table I].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[3]` exhibit_row_unreferenced: row “Share U.S. agents” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct locations” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[5]` exhibit_row_unreferenced: row “Average chats per month” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].rows[7]` exhibit_row_unreferenced: row “St. average handle time (min.)” of Table I carries coefficients but no estimate cites it
- **warn** `exhibits[Table I].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table I is never cited although the panel is in use
- **warn** `exhibits[Table I].panels[0].header[2]` exhibit_column_unreferenced: column “Never treated” of Table I is never cited although the panel is in use
- **warn** `exhibits[Table I].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, pre” of Table I is never cited although the panel is in use
- **warn** `exhibits[Table II].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever treated” of Table II carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 14 of 14
- estimands: 97 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 19/24
- design cells over 0 runs and the primary: 36 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also natural_experiment (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('entry_level', 'inequality') (1)
- `tasks[0].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also human_review (1)
- `tasks[0].arms[2].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].ai_measure`: 'adoption' by 2 of 3 readings; also None (1)
