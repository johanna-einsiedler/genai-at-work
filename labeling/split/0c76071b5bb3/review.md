# Split extraction, a trial — Generative AI at Work (0c76071b5bb3)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 158,102 input and 94,859 output tokens, about $1.45. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer Support Chat | Agents provide technical support for business process software via text-based chat to US-based small business owners. | 5,179 customer support agents, primarily in the Philippines | p. 4 ✓ “We examine the staggered deployment of a chat assistant using data from 5,000 agents working for a Fortune 500 software firm that provides business process software.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Never Treated / Pre-AI Baseline | No access to the AI tool. | Customer support agents | 5179 | p. 13 ✓ “we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” | p. 13 ✓ “we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” |
| T1 | T1 |  |  | Post-AI (Treated) | Access to a generative AI chat assistant providing real-time suggested responses. | Customer support agents | 1636 | p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” | p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” |
| C2 | T1 | yes | no_ai_after | Outage Period | AI system is temporarily unavailable due to an outage after initial access. | Treated customer support agents |  |  | p. 22 ✓ “we examine how workers perform during periods in which they are not able to access AI-recommendations due to technical issues” |
| C3 | T1 | yes | none | Descriptive / No Comparison | Used as a dummy reference for descriptive analysis over time. | Customer support agents |  |  | p. 20 ✓ “agents frequently ignore recommendations. In fact, the share of recommendations followed is similar to the share of other publicly reported numbers” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | System logs of chats resolved over time | p. 14 ✓ “Our primary measure of productivity is resolutions per hour (RPH), the number of chats a worker is able to successfully resolve per hour.” |
| O2 | Average Handle Time | minutes | down | performance | duration | productivity_time | worker | System logs of chat durations | p. 14 ✓ “the average time it takes an agent to complete a conversation... We measure these individually as, respectively, average handle time (AHT)” |
| O3 | Chats Per Hour | chats per hour | up | performance | throughput | productivity_time | worker | System logs | p. 14 ✓ “the number of conversations they are able to handle per hour... chats per hour (CPH)” |
| O4 | Resolution Rate | share | up | performance | pass_rate | productivity_quality | worker | System logs | p. 14 ✓ “the share of conversations that are successfully resolved... resolution rate (RR)” |
| O5 | Customer Satisfaction (NPS) | score | up | subjective |  | productivity_quality | recipient | Post-chat customer surveys | p. 14 ✓ “customer satisfaction through an agent’s net promoter score (NPS), which is collected by the firm from post-call customer surveys.” |
| O6 | Mean Customer Sentiment | index (-1 to 1) | up | behaviour |  | secondary_outcome | recipient | SiEBERT LLM sentiment analysis of customer text | p. 27 ✓ “aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O7 | Mean Agent Sentiment | index (-1 to 1) | up | behaviour |  | secondary_outcome | worker | SiEBERT LLM sentiment analysis of agent text | p. 27 ✓ “aggregate these chat-level variables into a measure of average agent sentiment and average customer sentiment” |
| O8 | Share Req. Manager | share | down | behaviour |  | secondary_outcome | recipient | System logs of chat escalation requests | p. 27 ✓ “share of an agent’s chats in which a customer requests to speak to a manager or supervisor” |
| O9 | Attrition Likelihood | probability | down | labour_market |  | employment_hiring | worker | Employment records | p. 28 ✓ “compare attrition rates among treated agents to those of untreated agents with the same tenure.” |
| O10 | AI Percent Adherence | share | up | behaviour |  | adoption_usage | worker | System logs tracking text copies or similar text inputs | p. 20 ✓ “measure “adherence” starting at the chat level, using the share of AI recommendations that each agent follows.” |
| O11 | Within Agent Similarity to Pre AI Window | cosine similarity | neutral | behaviour |  | other | worker | all-MiniLM-L6-v2 text embeddings | p. 24 ✓ “comparing the similarity of their chats in each given event-time week to their chats from the month before AI deployment” |
| O12 | Text Similarity, High vs. Low Skill Workers | cosine similarity | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | worker | all-MiniLM-L6-v2 text embeddings | p. 25 ✓ “average textual similarity between high- and low-productivity workers is 0.55 among workers who do not have access” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 2, Table A.1 | In T1, T1 versus C1 on O1, for Full sample | p. 16 ✓ “Table 2 examines the impact of the deployment of the AI model on our primary measure of productivity, resolutions per hour” |
| E2 | T1 | T1 vs C | O1 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 3, Figure A.3 | In T1, T1 versus C1 on O1, for Full sample, at Event time -10 to 5 months | p. 16 ✓ “Figure 3 shows the accompanying IW event study estimates of Sun and Abraham (2021) for the impact of AI assistance on RPH, in levels and logs.” |
| E3 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O2, for Full sample | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E4 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O3, for Full sample | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E5 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O4, for Full sample | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E6 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O5, for Full sample | p. 16 ✓ “In Table 3, we report additional results using our preferred specification with year-month, agent, and agent tenure fixed effects.” |
| E7 | T1 | T1 vs C | O2 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O2, for Full sample, at Event time -10 to 5 months | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E8 | T1 | T1 vs C | O3 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O3, for Full sample, at Event time -10 to 5 months | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E9 | T1 | T1 vs C | O4 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O4, for Full sample, at Event time -10 to 5 months | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E10 | T1 | T1 vs C | O5 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O5, for Full sample, at Event time -10 to 5 months | p. 17 ✓ “Figure 4 presents the accompanying event studies for additional outcomes. We see immediate impacts on average handle time” |
| E11 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O6, for Full sample | p. 27 ✓ “according to Column 1 of Table 4, access to AI improves the mean customer sentiments” |
| E12 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O7, for Full sample | p. 27 ✓ “according to Column 1 of Table 4, access to AI improves the mean customer sentiments” |
| E13 | T1 | T1 vs C | O6 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 15 | In T1, T1 versus C1 on O6, for Full sample, at Event time -10 to 5 months | p. 27 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment... In Panel D, we see no detectable effect for agent sentiment” |
| E14 | T1 | T1 vs C | O7 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 15 | In T1, T1 versus C1 on O7, for Full sample, at Event time -10 to 5 months | p. 27 ✓ “In Panel C, we see an immediate and persistent improvement in customer sentiment... In Panel D, we see no detectable effect for agent sentiment” |
| E15 | T1 | T1 vs C | O8 | Full sample | Event time -10 to 5 months | ai_vs_no_ai |  | Figure 16 | In T1, T1 versus C1 on O8, for Full sample, at Event time -10 to 5 months | p. 27 ✓ “In Figure 16, consider the impact of access to AI-assistance on the frequency of chat escalation.” |
| E16 | T1 | T1 vs C | O1 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O1, for Agent skill at AI deployment (Q1 to Q5) | p. 17 ✓ “In Panel A of Figure 5, we consider how our estimated productivity effects differ by an agent’s pre-AI productivity.” |
| E17 | T1 | T1 vs C | O2 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O2, for Agent skill at AI deployment (Q1 to Q5) | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E18 | T1 | T1 vs C | O3 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O3, for Agent skill at AI deployment (Q1 to Q5) | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E19 | T1 | T1 vs C | O4 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O4, for Agent skill at AI deployment (Q1 to Q5) | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E20 | T1 | T1 vs C | O5 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O5, for Agent skill at AI deployment (Q1 to Q5) | p. 17 ✓ “In Figure 6 we show that less-skilled agents consistently see the largest gains across our other outcomes.” |
| E21 | T1 | T1 vs C | O6 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1 versus C1 on O6, for Agent skill at AI deployment (Q1 to Q5) | p. 27 ✓ “Focusing on customer sentiment, Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E22 | T1 | T1 vs C | O8 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1 versus C1 on O8, for Agent skill at AI deployment (Q1 to Q5) | p. 28 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E23 | T1 | T1 vs C | O9 | Agent skill at AI deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 17 | In T1, T1 versus C1 on O9, for Agent skill at AI deployment (Q1 to Q5) | p. 28 ✓ “In Panel B, we examine attrition by worker skill. Here, we find a significant decrease in attrition for all skill groups” |
| E24 | T1 | T1 vs C | O1 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O1, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 18 ✓ “In Panel B of Figure 5, we see a clear, monotonic pattern in which the least experienced agents see the greatest gains” |
| E25 | T1 | T1 vs C | O2 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C1 on O2, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E26 | T1 | T1 vs C | O3 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C1 on O3, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E27 | T1 | T1 vs C | O4 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C1 on O4, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E28 | T1 | T1 vs C | O5 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C1 on O5, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 18 ✓ “In Figure 7, we show the same patterns for other outcomes. In Panels A and B, we see that AI assistance generates large gains” |
| E29 | T1 | T1 vs C | O6 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T1 versus C1 on O6, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 27 ✓ “Focusing on customer sentiment, Appendix Figure A.8 examines whether access to AI has different impacts for across agents.” |
| E30 | T1 | T1 vs C | O8 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure A.9 | In T1, T1 versus C1 on O8, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 28 ✓ “In Appendix Figure A.9, we consider how these patterns change by the skill and experience of the worker.” |
| E31 | T1 | T1 vs C | O9 | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | ai_vs_no_ai |  | Figure 17 | In T1, T1 versus C1 on O9, for Agent tenure at AI deployment (0 Mos to >12 Mos) | p. 28 ✓ “Panel A shows that access to AI assistance is associated with the strongest reductions in attrition among newer agents” |
| E32 | T1 | T1 vs C | O1 | Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated) | Agent Tenure 0 to 10 months | ai_vs_no_ai |  | Figure 8 | In T1, T1 versus C1 on O1, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months | p. 18 ✓ “In Figure8, we plot productivity variables by agent tenure for three distinct 15We avoid” |
| E33 | T1 | T1 vs C | O2 | Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated) | Agent Tenure 0 to 10 months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C1 on O2, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months | p. 19 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes. We see clear evidence that the experience curve” |
| E34 | T1 | T1 vs C | O3 | Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated) | Agent Tenure 0 to 10 months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C1 on O3, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months | p. 19 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes. We see clear evidence that the experience curve” |
| E35 | T1 | T1 vs C | O4 | Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated) | Agent Tenure 0 to 10 months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C1 on O4, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months | p. 19 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes. We see clear evidence that the experience curve” |
| E36 | T1 | T1 vs C | O5 | Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated) | Agent Tenure 0 to 10 months | ai_vs_no_ai |  | Figure A.4 | In T1, T1 versus C1 on O5, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months | p. 19 ✓ “In Appendix Figure A.4, we plot these curves for other outcomes. We see clear evidence that the experience curve” |
| E37 | T1 | T1 vs C | O1 | Initial Adherence at AI Deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure 9 | In T1, T1 versus C1 on O1, for Initial Adherence at AI Deployment (Q1 to Q5) | p. 20 ✓ “Panel B of Figure 9 shows that returns to AI model deployment are higher when agents actually follow recommendations.” |
| E38 | T1 | T1 vs C | O2 | Initial Adherence at AI Deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C1 on O2, for Initial Adherence at AI Deployment (Q1 to Q5) | p. 21 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures.” |
| E39 | T1 | T1 vs C | O3 | Initial Adherence at AI Deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C1 on O3, for Initial Adherence at AI Deployment (Q1 to Q5) | p. 21 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures.” |
| E40 | T1 | T1 vs C | O4 | Initial Adherence at AI Deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C1 on O4, for Initial Adherence at AI Deployment (Q1 to Q5) | p. 21 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures.” |
| E41 | T1 | T1 vs C | O5 | Initial Adherence at AI Deployment (Q1 to Q5) |  | ai_vs_no_ai |  | Figure A.5 | In T1, T1 versus C1 on O5, for Initial Adherence at AI Deployment (Q1 to Q5) | p. 21 ✓ “Appendix Figure A.5 shows the results for our other four outcome measures.” |
| E42 | T1 | T1 vs C3 | O10 | Initial Adherence (Terciles: Low, Med, High) | Months 0 to 5 since deployment | other |  | Figure 10, Figure A.6 | In T1, T1 versus C3 on O10, for Initial Adherence (Terciles: Low, Med, High), at Months 0 to 5 since deployment | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E43 | T1 | T1 vs C3 | O10 | Agent Tenure (<3 Mos, 3-12 Mos, >12 Mos) | Months 0 to 5 since deployment | other |  | Figure 10, Figure A.6 | In T1, T1 versus C3 on O10, for Agent Tenure (<3 Mos, 3-12 Mos, >12 Mos), at Months 0 to 5 since deployment | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E44 | T1 | T1 vs C3 | O10 | Agent Skill (Terciles: Low, Med, High) | Months 0 to 5 since deployment | other |  | Figure 10, Figure A.6 | In T1, T1 versus C3 on O10, for Agent Skill (Terciles: Low, Med, High), at Months 0 to 5 since deployment | p. 21 ✓ “Figure 10 plots the evolution of AI adherence over time, for various categories of agents.” |
| E45 | T1 | T1 vs C | O2 | Full sample | Event time -20 to 20 weeks | ai_vs_no_ai |  | Figure 11 | In T1, T1 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E46 | T1 | C2 vs C | O2 | Full sample | Event time -20 to 20 weeks | pre_vs_post |  | Figure 11 | In T1, C2 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks | p. 22 ✓ “Figure 11 examines the impact of access to the AI system for chats that occur during and outside these outage periods.” |
| E47 | T1 | C2 vs C | O2 | Initial Adherence (High vs Low) | Event time -30 to 20 weeks | pre_vs_post |  | Figure 12 | In T1, C2 versus C1 on O2, for Initial Adherence (High vs Low), at Event time -30 to 20 weeks | p. 23 ✓ “In Figure 12, we split our main outage event studies by worker’s initial AI adherence, as described in Section 5.1.” |
| E48 | T1 | T1 vs C3 | O11 | Full sample | Event time -10 to 10 weeks | other |  | Figure 13 | In T1, T1 versus C3 on O11, for Full sample, at Event time -10 to 10 weeks | p. 24 ✓ “Panel A of Figure 13 plots the cosine similarity associated with these comparisons, We find that textual similarity to the pre-AI window” |
| E49 | T1 | T1 vs C | O11 | Agent Skill (High vs Low) |  | pre_vs_post |  | Figure 13 | In T1, T1 versus C1 on O11, for Agent Skill (High vs Low) | p. 25 ✓ “Next, Panel B of Figure 13 compares the magnitude of this pre- versus post-deployment change in textual content varies by pre-AI worker skill.” |
| E50 | T1 | T1 vs C | O12 | Full sample | Calendar time | ai_vs_no_ai |  | Figure 14 | In T1, T1 versus C1 on O12, for Full sample, at Calendar time | p. 25 ✓ “Figure 14 considers whether individual level changes in communication lead low- and high-skill workers to sound more alike.” |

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

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on our main measure of productivity, resolutions per hour, the number of technical support problems resolved by an agent per hour (res/hour). Columns 1 and 4 include agent geographic location and year-by-month fixed effects. Columns 2 and 5 include agent-level fixed effects, and columns 3 and 6, our preferred specification, also control for agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of productivity and agent performance. Post AI X Treated measures the impact of AI model deployment after deployment on treated agents for average handle time or average call duration, chats per hour, the number of chats an agent handles per hour, resolution rate, the share of technical support problems they can resolve and net promoter score (NPS), an estimate of customer satisfaction, and each metrics corresponding natural log equivalents. All specifications include agent fixed effects and chat year and month fixed effects, as well as controls for agent location and agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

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

*Notes:* Robust standard errors in parentheses
*** p<0.01, ** p<0.05, * p<0.10
Notes: This table presents the results of difference-in-difference regressions estimating the impact of AI model deployment on measures of conversation sentiment. All specifications include agent fixed effects and chat year and month fixed effects, as well as agent location and agent tenure, which account for differing likelihood of attrition by agent tenure. All standard errors are clustered at the agent location level. All data come from the firm’s internal software systems.

### Table A.1 (p. 67) — Main Effects: Productivity (Log(Resolutions per Hour)), Alternative Difference-in-Difference Estimators

Cells found on the page: 20/20 (table_cells).

|  | Point Estimate | Standard Error | Lower Bound 95% Confidence Interval | Upper Bound 95% Confidence Interval |
|---|---|---|---|---|
| TWFE-OLS | 0.137 | 0.014 | 0.108 | 0.165 |
| Borusyak-Jaravel-Spiess | 0.257 | 0.028 | 0.203 | 0.311 |
| Callaway-Sant’Anna | 0.239 | 0.025 | 0.189 | 0.289 |
| DeChaisemartin-D’Haultfoeuille | 0.116 | 0.021 | 0.075 | 0.156 |
| Sun-Abraham | 0.237 | 0.037 | 0.165 | 0.308 |

*Notes:* Notes: This table shows the impact of AI model deployment on the log of our main productivity outcome, resolutions per hour, using robust difference-in-differences estimators introduced in Borusyak et al.(2022), Callaway and Sant’Anna(2021), de Chaisemartin and D’Haultfœuille(2020) and Sun and Abraham(2021). All regressions include agent level, chat-year fixed effects and controls for agent tenure. The standard errors are clustered at the agent level.

### Figure 1 (p. 36) — Sample AI Output

A sample illustration of AI-generated responses in a chat interface

### Figure 2 (p. 37) — Raw Productivity Distributions, by AI Treatment

Kernel density plots of productivity outcomes by AI treatment group

### Figure 3 (p. 38) — Event Studies, Resolutions Per Hour

Event study coefficients and confidence intervals for resolutions per hour over event time

### Figure 4 (p. 39) — Event Studies, Additional Outcomes

Event study coefficients and confidence intervals for additional outcomes over event time

### Figure 5 (p. 40) — Heterogeneity of AI Impact, by Skill and Tenure

Point estimates of the AI impact on resolutions per hour across different skill and tenure groups

### Figure 6 (p. 41) — Heterogeneity of AI Impact by pre-AI Worker Skill and Controlling for Tenure, Additional Outcomes

Point estimates for additional outcomes across different agent skill quintiles

### Figure 7 (p. 42) — Heterogeneity of AI Impact by pre-AI Worker Tenure Controlling for Skill, Additional Outcomes

Point estimates for additional outcomes across different agent tenure bins

### Figure 8 (p. 43) — Experience Curves by Deployment Cohort

Resolutions per hour plotted over job tenure for different deployment cohorts

### Figure 9 (p. 44) — Heterogeneity of AI Impact, by AI Adherence

Distribution of AI adherence and AI impact estimates by initial adherence quintile

### Figure 10 (p. 45) — AI Adherence over Time

Share of AI recommendations followed over time, categorized by initial adherence, tenure, and skill

### Figure 11 (p. 46) — Productivity during AI System Outages

Event study plots of chat duration during outage and non-outage periods

### Figure 12 (p. 47) — Productivity during AI system Outages, by Initial AI Adherence

Event study plots for the impact of AI outages on call duration by initial AI adherence subgroups

### Figure 13 (p. 48) — Within Agent Textual Analysis

Within-person text similarity over event time and textual difference by skill group

### Figure 14 (p. 49) — Text Similarity Between Low-Skill and High-Skill Workers, Pre and Post AI

Average text similarity between the top and bottom skill quintiles over calendar time

### Figure 15 (p. 50) — Conversation Sentiment

Distributions and event studies of customer and agent sentiments

### Figure 16 (p. 51) — Impact of AI on Chat Escalation

Event study coefficients and confidence intervals for requests for manager assistance

### Figure 17 (p. 52) — Impact of AI Model Deployment on Worker Attrition

Point estimates of AI impact on worker attrition likelihood across tenure and skill groups

### Figure A.1 (p. 58) — Sample AI Technical Suggestion

Sample AI-generated technical link visible to agents

### Figure A.2 (p. 59) — Deployment Timeline

Share of agents onboarded onto the AI system over the study period

### Figure A.3 (p. 60) — Event Studies, Resolutions Per Hour

Event studies using robust difference-in-differences estimators for resolutions per hour

### Figure A.4 (p. 61) — Experience Curves by Deployment Cohort, Additional Outcomes

Performance over tenure for different cohorts across additional productivity metrics

### Figure A.5 (p. 62) — Heterogeneity of AI Impact by Initial AI Adherence, Additional Outcomes

Estimates for additional performance metrics by quintile of initial AI adherence

### Figure A.6 (p. 63) — Within-agent AI Adherence over Time

Residualized percentage of AI suggestions followed over time by different subgroups

### Figure A.7 (p. 64) — Sample AI Outage

Share of post-treatment chats with no AI suggestions during an outage period

### Figure A.8 (p. 65) — Heterogeneity in Customer Sentiment

Impact of AI on customer sentiment by agent tenure and ex-ante productivity

### Figure A.9 (p. 66) — Escalation, Heterogeneity by Worker Tenure and Skill

Impact of AI on customer requests for manager assistance by skill and tenure

### Numbers stated in the text

- p. 3 ✓ “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” — Increase in agent productivity due to AI assistance
- p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” — Percentage increase in resolved chats per hour from AI assistance
- p. 4 ✓ “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” — Productivity increase for less-skilled workers
- p. 7 ✓ “The GPT-3 model included 175 billion parameters, was trained on 300 billion tokens, and generated approximately $5 million dollars in computing costs alone; the GPT-4 model, meanwhile, is estimated to include 1.8 trillion parameters, trained on 13 trillion tokens, at a rumored computing-only cost of $ 65 million (Li,2020; Brown et al., 2020; Patel and Wong,2023)” — Specifications and costs of GPT-3 and GPT-4 models
- p. 10 ✓ “At the same time, turnover is high: industry estimates suggest that 60% of agents in contact centers leave each year, costing firms $10,000 to $20,000 dollars per agent (Buesing et al.,2020; Gretz and Jacobson,2018).” — Turnover rates and costs per agent in contact centers
- p. 10 ✓ “To address these workforce challenges, the average supervisor spends at least 20 hours per week coaching agents with lower performance (Berg et al.,2018).” — Time spent coaching agents by supervisors
- p. 11 ✓ “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.” — Average length of customer support sessions
- p. 13 ✓ “The AI assistant we study was gradually rolled out at the agent level after an initial seven-week randomized pilot featuring 50 agents.” — Length and size of the initial randomized pilot
- p. 13 ✓ “In total, we observe the conversation text and outcomes associated with 3 million chats by 5,179 agents.” — Total sample size of chats and agents
- p. 13 ✓ “Within this, we observe 1.2 million chats by 1,636 agents in the post-AI period.” — Sample size in the post-AI period
- p. 13 ✓ “Most agents in our sample, 89%, are located outside of the United States, primarily in the Philippines.” — Percentage of agents located outside the US
- p. 14 ✓ “Panel A of Figure 2 and Table 1 show that never-treated agents resolve an average of 1.7 chats per hour, whereas post-treatment agents resolve 2.5 chats per hour.” — Average resolutions per hour for never-treated vs post-treatment agents
- p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” — Effect of AI access on resolutions per hour without agent FE
- p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” — Effect of AI access on resolutions per hour with full controls
- p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” — Decrease in average duration of customer chats due to AI
- p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” — Increase in chats an agent handles per hour
- p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” — Percentage increase in chats handled per hour
- p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” — Increase in chat resolution rates
- p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” — Effect of AI on customer satisfaction (Net Promoter Score)
- p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” — Productivity increase for workers in the lowest skill quintile
- p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” — Productivity increase for least experienced agents
- p. 19 ✓ “We see that all agents begin with around 2.0 resolutions per hour.” — Baseline resolutions per hour for starting agents
- p. 19 ✓ “Workers who are never treated (blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions per hour 8 to 10 months later.” — Productivity of never treated agents after 8-10 months
- p. 19 ✓ “In contrast, workers who always have access to AI assistance (red line) increase their productivity to 2.5 resolutions per hour after only two months and continue to improve until they are resolving more than 3 chats per hour after five months of tenure.” — Productivity of always-treated agents over time
- p. 19 ✓ “We show that workers are selective about the recommendations they adopt, following the recommendations 35% on average.” — Average adherence rate to AI recommendations
- p. 20 ✓ “The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently ignore recommendations.” — Summary statistics of agent adherence to AI recommendations
- p. 21 ✓ “We find a steady and monotonic increase in returns by agent adherence: among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” — Productivity gains across different adherence quintiles
- p. 21 ✓ “The most initially compliant agents continue to comply at the same rates (just above 50%).” — Compliance rate over time for most initially compliant agents
- p. 21 ✓ “Less initially compliant agents increase their compliance over time: those in the bottom tercile initially follow recommendations less than 20% of the time but, by month five, their compliance rates have increased by over 50%, to just over half of the time.” — Change in adherence over time for less initially compliant agents
- p. 21 ✓ “More senior workers are initially less likely to follow AI recommendations: 30% for those with more than a year of tenure compared to 37% for those with less than three months of tenure.” — Initial adherence rates by worker tenure
- p. 22 ✓ “During non-outage periods, the share of chats without AI recommendations is typically 30-40%.” — Typical share of chats without AI recommendations during normal function
- p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” — Decline in individual chat duration in non-outage periods
- p. 23 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” — Estimated chat duration decline during AI outage periods
- p. 24 ✓ “For context, the sentences “Can you help me with logging in?” and “Why is my login not working?” have a cosine similarity of 0.68 in our model.” — Example of cosine similarity score between two sentences
- p. 25 ✓ “On average, customer sentiments in our data are mildly positive and normally distributed around a mean of 0.14, except for a mass of very positive and very negative scores.” — Distribution and mean of customer sentiments
- p. 25 ✓ “Panel B shows the distribution of sentiments associated with agents: agents are unfailingly positive, with a mean sentiment score of 0.89.” — Mean sentiment score for agents
- p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” — Impact of AI access on customer sentiment
- p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” — Impact of AI access on agent sentiment
- p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” — Reduction in customer requests for manager escalation due to AI
- p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” — Reduction in attrition for newer agents due to AI access

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_table1 | robustness | Table 1, col Treated, Post, row Resolutions Per Hour | Unadjusted means | 3523 | 1.7 |  | 1636 | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolutions Per Hour \| 2.1 \| 1.7 \| 2 \| 2.5” |  |
| est_E1_table2_col1 | supporting | Table 2, col (1) Res./Hr, row Post AI X Ever Treated | OLS with Year Month FE and Location FE |  | 2.121 |  |  |  |  | 13225 | 0.468*** | 0.468 | regression_coefficient | chats per hour | 0.0542 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 16 ✓ “In Column 1, we show that, controlling for time and location fixed effects, access to AI recommendations increases resolutions per hour by 0.47 chats, up 22.2% from an average of 2.12.” |
| est_E1_table2_col2 | supporting | Table 2, col (2) Res./Hr, row Post AI X Ever Treated | OLS with Agent FE |  | 2.174 |  |  |  |  | 12328 | 0.371*** | 0.371 | regression_coefficient | chats per hour | 0.052 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| est_E1_table2_col3 | supporting | Table 2, col (3) Res./Hr, row Post AI X Ever Treated | OLS with Agent and Tenure FE |  | 2.174 |  |  |  |  | 12328 | 0.301*** | 0.301 | regression_coefficient | chats per hour | 0.0498 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 16 ✓ “As we add controls, our effects fall slightly, so that, with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats or 13.8%.” |
| est_E1_table2_col4 | supporting | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated | OLS Log with Year Month FE and Location FE |  |  |  |  |  |  | 12776 | 0.221*** | 0.221 | regression_coefficient | log points | 0.0211 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| est_E1_table2_col5 | supporting | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated | OLS Log with Agent FE |  |  |  |  |  |  | 11904 | 0.180*** | 0.18 | regression_coefficient | log points | 0.0188 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” |  |
| est_E1_table2_col6 | main | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated | OLS Log with Agent and Tenure FE |  |  |  |  |  |  | 11904 | 0.138*** | 0.138 | regression_coefficient | log points | 0.0199 |  |  | *** |  | agent location | p. 54 ✓ “Post AI X Ever Treated \| 0.468*** \| 0.371*** \| 0.301*** \| 0.221*** \| 0.180*** \| 0.138***” | p. 4 ✓ “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” |
| est_E1_tableA1_twfe | robustness | Table A.1, col Point Estimate, row TWFE-OLS | TWFE-OLS |  |  |  |  |  |  |  | 0.137 | 0.137 | regression_coefficient | log points | 0.014 | [0.108, 0.165] |  |  |  | agent | p. 67 ✓ “TWFE-OLS \| 0.137 \| 0.014 \| 0.108 \| 0.165” |  |
| est_E1_tableA1_bjs | robustness | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess | Borusyak-Jaravel-Spiess |  |  |  |  |  |  |  | 0.257 | 0.257 | difference_in_differences | log points | 0.028 | [0.203, 0.311] |  |  |  | agent | p. 67 ✓ “Borusyak-Jaravel-Spiess \| 0.257 \| 0.028 \| 0.203 \| 0.311” |  |
| est_E1_tableA1_csa | robustness | Table A.1, col Point Estimate, row Callaway-Sant’Anna | Callaway-Sant'Anna |  |  |  |  |  |  |  | 0.239 | 0.239 | difference_in_differences | log points | 0.025 | [0.189, 0.289] |  |  |  | agent | p. 67 ✓ “Callaway-Sant’Anna \| 0.239 \| 0.025 \| 0.189 \| 0.289” |  |
| est_E1_tableA1_dcd | robustness | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille | DeChaisemartin-D'Haultfoeuille |  |  |  |  |  |  |  | 0.116 | 0.116 | difference_in_differences | log points | 0.021 | [0.075, 0.156] |  |  |  | agent | p. 67 ✓ “DeChaisemartin-D’Haultfoeuille \| 0.116 \| 0.021 \| 0.075 \| 0.156” |  |
| est_E1_tableA1_sa | robustness | Table A.1, col Point Estimate, row Sun-Abraham | Sun-Abraham |  |  |  |  |  |  |  | 0.237 | 0.237 | difference_in_differences | log points | 0.037 | [0.165, 0.308] |  |  |  | agent | p. 67 ✓ “Sun-Abraham \| 0.237 \| 0.037 \| 0.165 \| 0.308” |  |

*Why est_E1_table2_col6 is the main estimate:* Authors state columns 3 and 6 are their preferred specification, and text leads with the 14% estimate which maps to the 0.138 log point increase.

### E2 — In T1, T1 versus C1 on O1, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E3 — In T1, T1 versus C1 on O2, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_table1 | robustness | Table 1, col Treated, Post, row Average Handle Time (Min) | Unadjusted means |  | 43.0 |  |  | 35.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Average Handle Time (Min) \| 41 \| 43 \| 43 \| 35” |  |
| est_E3_table3_col1 | supporting | Table 3, col (1) AHT, row Post AI X Ever Treated | TWFE with Agent and Tenure FE |  | 40.65 |  |  |  |  | 21885 | -3.750*** | -3.75 | regression_coefficient | minutes | 0.476 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Column 1 documents a 3.8 minute decrease in the average duration of customer chats, a 9% decline from the baseline mean (shorter handle times are generally considered better).” |
| est_E3_table3_col5 | main | Table 3, col (5) Log(AHT), row Post AI X Ever Treated | TWFE log outcome |  |  |  |  |  |  | 21885 | -0.0851*** | -0.0851 | regression_coefficient | log points | 0.011 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why est_E3_table3_col5 is the main estimate:* Log outcome specification for the authors' preferred fully controlled regression.

### E4 — In T1, T1 versus C1 on O3, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_table3_col2 | supporting | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated | TWFE level outcome |  | 2.557 |  |  |  |  | 21885 | 0.366*** | 0.366 | regression_coefficient | chats per hour | 0.0363 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Next, Column 2 indicates a 0.37 unit increase in the number of chats that an agent can handle per hour.” |
| est_E4_table3_col6 | main | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated | TWFE log outcome |  |  |  |  |  |  | 21885 | 0.149*** | 0.149 | regression_coefficient | log points | 0.0142 |  |  | *** |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Relative to a baseline mean of 2.6, this represents an increase of roughly 14%.” |

*Why est_E4_table3_col6 is the main estimate:* Preferred log outcome specification.

### E5 — In T1, T1 versus C1 on O4, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_table1 | robustness | Table 1, col Treated, Post, row Resolution Rate | Unadjusted means |  | 0.78 |  |  | 0.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Resolution Rate \| .82 \| .78 \| .82 \| .84” |  |
| est_E5_table3_col3 | supporting | Table 3, col (3) Res. Rate, row Post AI X Ever Treated | TWFE level outcome |  | 0.821 |  |  |  |  | 12328 | 0.0128* | 0.0128 | regression_coefficient | share | 0.00717 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 16 ✓ “Column 3 of Table 3 indicates a small 1.3 percentage point increase in chat resolution rates, significant at the 10% level.” |
| est_E5_table3_col7 | main | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated | TWFE log outcome |  |  |  |  |  |  | 11904 | 0.00973* | 0.00973 | regression_coefficient | log points | 0.00529 |  |  | * |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why est_E5_table3_col7 is the main estimate:* Preferred log outcome specification.

### E6 — In T1, T1 versus C1 on O5, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_table1 | robustness | Table 1, col Treated, Post, row Customer Satisfaction (NPS) | Unadjusted means |  | 78.0 |  |  | 80.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Customer Satisfaction (NPS) \| 79 \| 78 \| 80 \| 80” |  |
| est_E6_table3_col4 | supporting | Table 3, col (4) NPS, row Post AI X Ever Treated | TWFE level outcome |  | 79.58 |  |  |  |  | 12578 | -0.128 | -0.128 | regression_coefficient | score | 0.66 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” | p. 17 ✓ “Finally, Column 4 finds no economically significant change in customer satisfaction, as measured by net promoter scores: the coefficient is -0.13 percentage points and the mean is 79.6%.” |
| est_E6_table3_col8 | main | Table 3, col (8) Log(NPS), row Post AI X Ever Treated | TWFE log outcome |  |  |  |  |  |  | 12188 | -0.000406 | -0.000406 | regression_coefficient | log points | 0.00915 |  |  |  |  | agent location | p. 55 ✓ “Post AI X Ever Treated \| -3.750*** \| 0.366*** \| 0.0128* \| -0.128 \| -0.0851*** \| 0.149*** \| 0.00973* \| -0.000406” |  |

*Why est_E6_table3_col8 is the main estimate:* Preferred log outcome specification.

### E7 — In T1, T1 versus C1 on O2, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E8 — In T1, T1 versus C1 on O3, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E9 — In T1, T1 versus C1 on O4, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E10 — In T1, T1 versus C1 on O5, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E11 — In T1, T1 versus C1 on O6, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_table4_col1 | main | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated | TWFE |  | 0.141 |  |  |  |  | 21218 | 0.177*** | 0.177 | regression_coefficient | index (-1 to 1) | 0.0133 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 25 ✓ “This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard deviation.” |

*Why est_E11_table4_col1 is the main estimate:* Main text table preferred fully controlled specification.

### E12 — In T1, T1 versus C1 on O7, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_table4_col2 | main | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated | TWFE |  | 0.896 |  |  |  |  | 21218 | 0.0198*** | 0.0198 | regression_coefficient | index (-1 to 1) | 0.00315 |  |  | *** |  | agent location | p. 56 ✓ “Post AI X Ever Treated \| 0.177*** \| 0.0198***” | p. 25 ✓ “Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or about 1% of a standard deviation.” |

*Why est_E12_table4_col2 is the main estimate:* Main text table preferred fully controlled specification.

### E13 — In T1, T1 versus C1 on O6, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E14 — In T1, T1 versus C1 on O7, for Full sample, at Event time -10 to 5 months

*No estimate mapped.*

### E15 — In T1, T1 versus C1 on O8, for Full sample, at Event time -10 to 5 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_text | main | text | Event study overall average |  | 0.06 |  |  |  |  |  | -25% | -25.0 | percent_change | percent |  |  |  |  |  |  | p. 28 ✓ “Relative to a baseline rate of approximately 6 percentage points, these coefficients suggest that AI assistance generates an almost 25% decline in customer requests to speak to a manager.” |  |

*Why est_E15_text is the main estimate:* Stated in text to summarize the main effect of AI on chat escalation over the event period.

### E16 — In T1, T1 versus C1 on O1, for Agent skill at AI deployment (Q1 to Q5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_text_q1 | main | text | Lowest skill quintile |  |  |  |  |  |  |  | .29 | 0.29 | regression_coefficient | log points |  |  |  |  |  |  | p. 17 ✓ “In Panel A, we show that the productivity impact of AI assistance is most pronounced for workers in the lowest skill quintile (leftmost side), who see a .29 log point or 34% increase in resolutions per hour.” |  |

*Why est_E16_text_q1 is the main estimate:* Stated in text for the lowest skill quintile subgroup.

### E17 — In T1, T1 versus C1 on O2, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E18 — In T1, T1 versus C1 on O3, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E19 — In T1, T1 versus C1 on O4, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E20 — In T1, T1 versus C1 on O5, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E21 — In T1, T1 versus C1 on O6, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E22 — In T1, T1 versus C1 on O8, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E23 — In T1, T1 versus C1 on O9, for Agent skill at AI deployment (Q1 to Q5)

*No estimate mapped.*

### E24 — In T1, T1 versus C1 on O1, for Agent tenure at AI deployment (0 Mos to >12 Mos)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_text_q1 | main | text | Tenure < 1 month |  |  |  |  |  |  |  | .38 | 0.38 | regression_coefficient | log points |  |  |  |  |  |  | p. 18 ✓ “Agents with less than 1 month of tenure improve their resolutions per hour by .38 log points or 46% improvement (relative to agents of the same tenure who do not have access to AI assistance).” |  |

*Why est_E24_text_q1 is the main estimate:* Stated in text for the least experienced agents subgroup.

### E25 — In T1, T1 versus C1 on O2, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E26 — In T1, T1 versus C1 on O3, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E27 — In T1, T1 versus C1 on O4, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E28 — In T1, T1 versus C1 on O5, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E29 — In T1, T1 versus C1 on O6, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E30 — In T1, T1 versus C1 on O8, for Agent tenure at AI deployment (0 Mos to >12 Mos)

*No estimate mapped.*

### E31 — In T1, T1 versus C1 on O9, for Agent tenure at AI deployment (0 Mos to >12 Mos)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_text | main | text | Agents with < 6 months of experience |  | 0.25 |  |  |  |  |  | 10 | -10.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 28 ✓ “The magnitude of this coefficient, around 10 percentage points, translates into a 40% decrease relative to a baseline attrition rate in this group of 25%.” |  |

*Why est_E31_text is the main estimate:* Stated in text for the newest agents subgroup.

### E32 — In T1, T1 versus C1 on O1, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months

*No estimate mapped.*

### E33 — In T1, T1 versus C1 on O2, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months

*No estimate mapped.*

### E34 — In T1, T1 versus C1 on O3, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months

*No estimate mapped.*

### E35 — In T1, T1 versus C1 on O4, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months

*No estimate mapped.*

### E36 — In T1, T1 versus C1 on O5, for Deployment Cohort (Always Treated, Treated 5-6 Mo. vs Never Treated), at Agent Tenure 0 to 10 months

*No estimate mapped.*

### E37 — In T1, T1 versus C1 on O1, for Initial Adherence at AI Deployment (Q1 to Q5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_text_q1 | main | text | Lowest quintile of initial adherence |  |  |  |  |  |  |  | 10% | 10.0 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |
| est_E37_text_q5 | supporting | text | Highest quintile of initial adherence |  |  |  |  |  |  |  | 25% | 25.0 | percent_change | percent |  |  |  |  |  |  | p. 21 ✓ “among agents in the lowest quintile, we still see a 10% gain in productivity, but for agents in the highest quintile, the estimated impact is over twice as high, close to 25%.” |  |

*Why est_E37_text_q1 is the main estimate:* Stated in text for the lowest initial adherence quintile.

### E38 — In T1, T1 versus C1 on O2, for Initial Adherence at AI Deployment (Q1 to Q5)

*No estimate mapped.*

### E39 — In T1, T1 versus C1 on O3, for Initial Adherence at AI Deployment (Q1 to Q5)

*No estimate mapped.*

### E40 — In T1, T1 versus C1 on O4, for Initial Adherence at AI Deployment (Q1 to Q5)

*No estimate mapped.*

### E41 — In T1, T1 versus C1 on O5, for Initial Adherence at AI Deployment (Q1 to Q5)

*No estimate mapped.*

### E42 — In T1, T1 versus C3 on O10, for Initial Adherence (Terciles: Low, Med, High), at Months 0 to 5 since deployment

*No estimate mapped.*

### E43 — In T1, T1 versus C3 on O10, for Agent Tenure (<3 Mos, 3-12 Mos, >12 Mos), at Months 0 to 5 since deployment

*No estimate mapped.*

### E44 — In T1, T1 versus C3 on O10, for Agent Skill (Terciles: Low, Med, High), at Months 0 to 5 since deployment

*No estimate mapped.*

### E45 — In T1, T1 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_text | main | text | Event study post-treatment non-outage periods |  |  |  |  |  |  |  | 10% to 15% |  | percent_change | percent |  |  |  |  |  |  | p. 23 ✓ “Consistent with our main results, we see an immediate decline in the duration of individual chats by approximately 10% to 15%.” |  |

*Why est_E45_text is the main estimate:* Text provides a summary range of the effect size from the event study.

### E46 — In T1, C2 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_text | main | text | Event study post-treatment outage periods |  |  |  |  |  |  |  | 15% to 25% |  | percent_change | percent |  |  |  |  |  |  | p. 23 ✓ “We first note that our estimates are noisy and their magnitude appears larger than for non-outage periods (15% to 25% declines in chat duration).” |  |

*Why est_E46_text is the main estimate:* Text provides a summary range of the effect size from the event study during outage periods.

### E47 — In T1, C2 versus C1 on O2, for Initial Adherence (High vs Low), at Event time -30 to 20 weeks

*No estimate mapped.*

### E48 — In T1, T1 versus C3 on O11, for Full sample, at Event time -10 to 10 weeks

*No estimate mapped.*

### E49 — In T1, T1 versus C1 on O11, for Agent Skill (High vs Low)

*No estimate mapped.*

### E50 — In T1, T1 versus C1 on O12, for Full sample, at Calendar time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_text | main | text | Descriptive comparison Pre vs Post AI |  | 0.55 |  |  | 0.61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 25 ✓ “moving from 0.55 similarity to 0.61 similarity” |  |

*Why est_E50_text is the main estimate:* Stated in text to summarize the pre- and post-AI textual similarity descriptive result.

### Estimands without a number

- E2: Figure 3 plots the event study coefficients but does not print the numerical values.
- E7: Figure 4 plots the event study coefficients but does not print the numerical values.
- E8: Figure 4 plots the event study coefficients but does not print the numerical values.
- E9: Figure 4 plots the event study coefficients but does not print the numerical values.
- E10: Figure 4 plots the event study coefficients but does not print the numerical values.
- E13: Figure 15 plots the event study coefficients but does not print the numerical values.
- E14: Figure 15 plots the event study coefficients but does not print the numerical values.
- E17: Figure 6 plots point estimates across subgroups but does not print the numerical values.
- E18: Figure 6 plots point estimates across subgroups but does not print the numerical values.
- E19: Figure 6 plots point estimates across subgroups but does not print the numerical values.
- E20: Figure 6 plots point estimates across subgroups but does not print the numerical values.
- E21: Figure A.8 plots point estimates across subgroups but does not print the numerical values.
- E22: Figure A.9 plots point estimates across subgroups but does not print the numerical values.
- E23: Figure 17 plots point estimates across subgroups but does not print the numerical values.
- E25: Figure 7 plots point estimates across subgroups but does not print the numerical values.
- E26: Figure 7 plots point estimates across subgroups but does not print the numerical values.
- E27: Figure 7 plots point estimates across subgroups but does not print the numerical values.
- E28: Figure 7 plots point estimates across subgroups but does not print the numerical values.
- E29: Figure A.8 plots point estimates across subgroups but does not print the numerical values.
- E30: Figure A.9 plots point estimates across subgroups but does not print the numerical values.
- E32: Figure 8 plots experience curves over time without numbers, and the text describes approximate levels achieved by cohorts rather than specific contrast estimates.
- E33: Figure A.4 plots experience curves without printing numerical values.
- E34: Figure A.4 plots experience curves without printing numerical values.
- E35: Figure A.4 plots experience curves without printing numerical values.
- E36: Figure A.4 plots experience curves without printing numerical values.
- E38: Figure A.5 plots point estimates across subgroups but does not print the numerical values.
- E39: Figure A.5 plots point estimates across subgroups but does not print the numerical values.
- E40: Figure A.5 plots point estimates across subgroups but does not print the numerical values.
- E41: Figure A.5 plots point estimates across subgroups but does not print the numerical values.
- E42: Figure 10 and Figure A.6 plot adherence curves without numbers, and text descriptions are loose approximations of levels rather than effect estimates.
- E43: Figure 10 and Figure A.6 plot adherence curves without numbers, and text descriptions are loose approximations of levels rather than effect estimates.
- E44: Figure 10 and Figure A.6 plot adherence curves without numbers, and text descriptions are loose approximations of levels rather than effect estimates.
- E47: Figure 12 plots event study coefficients without printing the numerical values.
- E48: Figure 13 plots similarity trends without printing numerical values for the effect sizes.
- E49: Figure 13 plots textual differences across subgroups without printing numerical values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "within_person" (p. 15 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["private_admin_data"] (p. 34 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 5179 (p. 11 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality", "entry_level"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "answering technical support questions" |
| task_label | "customer_interaction" (p. 9 ✓) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Never Treated / Pre-AI Baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 5179 (p. 13 ✓) |
| arm_description | "No access to the AI tool." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-AI (Treated)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | 1636 (p. 13 ✓) |
| arm_description | "Access to a generative AI chat assistant providing real-time suggested responses." (p. 13 ✓) |
| arm_notes | null |
| ai_model | "recent version of the Generative Pre-trained Transformer (GPT) family of large language models developed by OpenAI" (p. 4 ✓) |
| ai_role | "other" [proposed: real-time suggested responses] (p. 10 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Outage Period" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 22 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | null (p. 22 ✓) |
| arm_description | "AI system is temporarily unavailable due to an outage after initial access." (p. 22 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Descriptive / No Comparison" |
| is_baseline | true |
| control_type | "none" (p. 20 ✓) |
| sample_population | "chat-based technical support agents" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines", "United States"] (p. 9 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Used as a dummy reference for descriptive analysis over time." (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 48 result row(s) (14 reference-arm rows, 24 marked main). Quotes found: 139/140.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions Per Hour | Full sample |  | reference |  | 3523 | 1.7 |  |  |  |  | Table 1, col Treated, Post, row Resolutions Per Hour |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  | 1636 | 2.5 |  |  |  |  | Table 1, col Treated, Post, row Resolutions Per Hour |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.468*** | 0.0542 | *** | Table 2, col (1) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.371*** | 0.052 | *** | Table 2, col (2) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.301*** | 0.0498 | *** | Table 2, col (3) Res./Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.221*** | 0.0211 | *** | Table 2, col (4) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | supporting |  |  |  |  | 0.180*** | 0.0188 | *** | Table 2, col (5) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | main | ✓ |  |  |  | 0.138*** | 0.0199 | *** | Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.137 | 0.014 |  | Table A.1, col Point Estimate, row TWFE-OLS |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.257 | 0.028 |  | Table A.1, col Point Estimate, row Borusyak-Jaravel-Spiess |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.239 | 0.025 |  | Table A.1, col Point Estimate, row Callaway-Sant’Anna |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.116 | 0.021 |  | Table A.1, col Point Estimate, row DeChaisemartin-D’Haultfoeuille |
| T1 | T1 | C | Resolutions Per Hour | Full sample |  | robustness |  |  |  |  | 0.237 | 0.037 |  | Table A.1, col Point Estimate, row Sun-Abraham |
| T1 | C |  | Average Handle Time | Full sample |  | reference |  |  | 43.0 |  |  |  |  | Table 1, col Treated, Post, row Average Handle Time (Min) |
| T1 | T1 | C | Average Handle Time | Full sample |  | robustness |  |  | 35.0 |  |  |  |  | Table 1, col Treated, Post, row Average Handle Time (Min) |
| T1 | T1 | C | Average Handle Time | Full sample |  | supporting |  |  |  |  | -3.750*** | 0.476 | *** | Table 3, col (1) AHT, row Post AI X Ever Treated |
| T1 | T1 | C | Average Handle Time | Full sample |  | main | ✓ |  |  |  | -0.0851*** | 0.011 | *** | Table 3, col (5) Log(AHT), row Post AI X Ever Treated |
| T1 | C |  | Chats Per Hour | Full sample |  | reference |  |  | 2.557 |  |  |  |  | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | supporting |  |  |  |  | 0.366*** | 0.0363 | *** | Table 3, col (2) Calls/Hr, row Post AI X Ever Treated |
| T1 | T1 | C | Chats Per Hour | Full sample |  | main | ✓ |  |  |  | 0.149*** | 0.0142 | *** | Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated |
| T1 | C |  | Resolution Rate | Full sample |  | reference |  |  | 0.78 |  |  |  |  | Table 1, col Treated, Post, row Resolution Rate |
| T1 | T1 | C | Resolution Rate | Full sample |  | robustness |  |  | 0.84 |  |  |  |  | Table 1, col Treated, Post, row Resolution Rate |
| T1 | T1 | C | Resolution Rate | Full sample |  | supporting |  |  |  |  | 0.0128* | 0.00717 | * | Table 3, col (3) Res. Rate, row Post AI X Ever Treated |
| T1 | T1 | C | Resolution Rate | Full sample |  | main | ✓ |  |  |  | 0.00973* | 0.00529 | * | Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated |
| T1 | C |  | Customer Satisfaction (NPS) | Full sample |  | reference |  |  | 78.0 |  |  |  |  | Table 1, col Treated, Post, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | robustness |  |  | 80.0 |  |  |  |  | Table 1, col Treated, Post, row Customer Satisfaction (NPS) |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | supporting |  |  |  |  | -0.128 | 0.66 |  | Table 3, col (4) NPS, row Post AI X Ever Treated |
| T1 | T1 | C | Customer Satisfaction (NPS) | Full sample |  | main | ✓ |  |  |  | -0.000406 | 0.00915 |  | Table 3, col (8) Log(NPS), row Post AI X Ever Treated |
| T1 | C |  | Mean Customer Sentiment | Full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean Customer Sentiment | Full sample |  | main | ✓ |  |  |  | 0.177*** | 0.0133 | *** | Table 4, col (1) Mean(Customer Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Mean Agent Sentiment | Full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | T1 | C | Mean Agent Sentiment | Full sample |  | main | ✓ |  |  |  | 0.0198*** | 0.00315 | *** | Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated |
| T1 | C |  | Share Req. Manager | Full sample | Event time -10 to 5 months | reference | ✓ |  | 0.06 |  |  |  |  | text |
| T1 | T1 | C | Share Req. Manager | Full sample | Event time -10 to 5 months | main | ✓ |  |  |  | -25% |  |  | text |
| T1 | C |  | Resolutions Per Hour | Agent skill at AI deployment (Q1 to Q5) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Agent skill at AI deployment (Q1 to Q5) |  | main | ✓ |  |  |  | .29 |  |  | text |
| T1 | C |  | Resolutions Per Hour | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | main | ✓ |  |  |  | .38 |  |  | text |
| T1 | C |  | Attrition Likelihood | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | reference | ✓ |  | 0.25 |  |  |  |  | text |
| T1 | T1 | C | Attrition Likelihood | Agent tenure at AI deployment (0 Mos to >12 Mos) |  | main | ✓ |  |  |  | 10 |  |  | text |
| T1 | C |  | Resolutions Per Hour | Initial Adherence at AI Deployment (Q1 to Q5) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Initial Adherence at AI Deployment (Q1 to Q5) |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | T1 | C | Resolutions Per Hour | Initial Adherence at AI Deployment (Q1 to Q5) |  | supporting |  |  |  |  | 25% |  |  | text |
| T1 | C |  | Average Handle Time | Full sample | Event time -20 to 20 weeks | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average Handle Time | Full sample | Event time -20 to 20 weeks | main | ✓ |  |  |  | 10% to 15% |  |  | text |
| T1 | C2 | C | Average Handle Time | Full sample | Event time -20 to 20 weeks | main | ✓ |  |  |  | 15% to 25% |  |  | text |
| T1 | C |  | Text Similarity, High vs. Low Skill Workers | Full sample | Calendar time | reference | ✓ |  | 0.55 |  |  |  |  | text |
| T1 | T1 | C | Text Similarity, High vs. Low Skill Workers | Full sample | Calendar time | main | ✓ |  | 0.61 |  |  |  |  | text |

### Checks: 6 failing, 76 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 9): "diagnose the underlying technical problem. The job requires a combination of detailed product knowledge, problem solving"
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.557 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.66 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.141 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 3523 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0199 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.476 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 21885 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 12328 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.00717 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 11904 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.00529 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 12578 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 12188 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.00915 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0133 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 21218 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00315 is on the cited page but not in the quote
- **warn** `estimates[est_E1_table2_col1]` number_not_in_source_row: mean_ref = 2.121 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_table2_col2]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E1_table2_col3]` number_not_in_source_row: mean_ref = 2.174 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E3_table3_col1]` number_not_in_source_row: mean_ref = 40.65 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E4_table3_col2]` number_not_in_source_row: mean_ref = 2.557 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E5_table3_col3]` number_not_in_source_row: mean_ref = 0.821 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E6_table3_col4]` number_not_in_source_row: mean_ref = 79.58 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E11_table4_col1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `estimates[est_E12_table4_col2]` number_not_in_source_row: mean_ref = 0.896 is not in the cited row “Post AI X Ever Treated” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Chats” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Share US Agents” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Distinct Locations” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Average Chats per Month” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “St. Average Handle Time (Min)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “All” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Never Treated” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “Treated, Pre” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Ever Treated” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table A.1].panels[0].header[3]` exhibit_column_unreferenced: column “Lower Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **warn** `exhibits[Table A.1].panels[0].header[4]` exhibit_column_unreferenced: column “Upper Bound 95% Confidence Interval” of Table A.1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 4; outcomes 12 of 12
- estimands: 44 in both runs, 6 only here, 8 only in r2
- estimates: 13 stable, 17 with a differing field, 4 without a counterpart in r2, 3 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 22/24
- design cells over 0 runs and the primary: 46 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_table1: run r2 gives n_ref=None, n_treat=None, role=supporting
- `tasks[0].results[3]`: estimate est_E1_table2_col2: run r2 gives mean_ref=None
- `tasks[0].results[4]`: estimate est_E1_table2_col3: run r2 gives role=main
- `tasks[0].results[7]`: estimate est_E1_table2_col6: run r2 gives mean_ref=2.174, role=supporting
- `tasks[0].results[14]`: estimate est_E3_table1: run r2 gives mean_ref=43, mean_treat=35, role=supporting
- `tasks[0].results[15]`: estimate est_E3_table3_col1: run r2 gives role=main
- `tasks[0].results[16]`: estimate est_E3_table3_col5: run r2 gives role=supporting
- `tasks[0].results[18]`: estimate est_E4_table3_col2: run r2 gives role=main
- `tasks[0].results[19]`: estimate est_E4_table3_col6: run r2 gives role=supporting
- `tasks[0].results[21]`: estimate est_E5_table1: run r2 gives role=supporting
- `tasks[0].results[22]`: estimate est_E5_table3_col3: run r2 gives role=main
- `tasks[0].results[23]`: estimate est_E5_table3_col7: run r2 gives role=supporting
- `tasks[0].results[25]`: estimate est_E6_table1: run r2 gives mean_ref=78, mean_treat=80, role=supporting
- `tasks[0].results[26]`: estimate est_E6_table3_col4: run r2 gives role=main
- `tasks[0].results[27]`: estimate est_E6_table3_col8: run r2 gives role=supporting
- `tasks[0].results[33]`: estimate est_E15_text: run r2 gives effect_value=-0.25
- `tasks[0].results[41]`: estimate est_E37_text_q1: run r2 gives effect_value=0.1
- `study.period_start_year`: 2020 by 2 of 3 readings; also None (1)
- `study.period_end_year`: 2021 by 2 of 3 readings; also None (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('entry_level', 'inequality') (1)
- `tasks[0].arms[0].control_type`: 'no_ai_prior' by 2 of 3 readings; also no_ai_concurrent (1)
