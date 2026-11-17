# Split extraction, a trial — Use of Generative Artificial Intelligence (75479789327d)

Four passes run 2026-11-17 08:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 120,397 input and 55,457 output tokens, about $0.91. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer support chat | Agents assist U.S.-based small business owners with technical support inquiries via chat. The study also investigates skill retention during periods when the AI tool is disabled due to software outages. | 5,172 customer support agents for a Fortune 500 software firm | p. 6 ✓ “Our dataset includes approximately 3 million customer interactions from 5,172 agents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Without AI assistance | Normal workflow without generative AI suggestions. | Never-treated agents and eventually-treated agents prior to access | 5172 | p. 6 ✓ “Our dataset includes approximately 3 million customer interactions from 5,172 agents.” | p. 6 ✓ “observations before AI access for agents who eventually adopted it (“treated, pre”), and observations after AI access (“treated, post”).” |
| T1 | T1 |  |  | AI assistance | Access to a generative AI conversational assistant providing real-time response suggestions and technical documentation links. | Agents with access to the AI tool | 1636 | p. 6 ✓ “Of these, 1.2 million chats were handled by 1,636 agents during the post-AI adoption period.” | p. 5 ✓ “The AI provides agents with suggested replies based on the context of the conversation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Resolutions per hour | chats per hour | up | performance | throughput | productivity_time | worker | Count of successfully resolved customer issues per hour. | p. 6 ✓ “resolutions per hour (RPH), which represents the number of chats an agent successfully resolves per hour.” |
| O2 | Average Handle Time (AHT) | minutes | down | performance | duration | productivity_time | worker | The average duration required for an agent to complete a customer chat. | p. 5 ✓ “Average Handle Time (AHT): The average duration required for an agent to complete a customer chat.” |
| O3 | Chats Per Hour (CPH) | chats per hour | up | performance | throughput | productivity_time | worker | The number of chats an agent manages per hour. | p. 6 ✓ “Chats Per Hour (CPH): The number of chats an agent manages per hour, accounting for multitasking.” |
| O4 | Resolution Rate (RR) | percentage | up | performance | pass_rate | productivity_quality | worker | The proportion of chats successfully resolved by the agent. | p. 5 ✓ “Resolution Rate: The percentage of conversations where the agent successfully resolves the customer's issue.” |
| O5 | Net Promoter Score (NPS) | score | up | performance | rating | productivity_quality | recipient | Percentage of customers who would recommend the agent minus those who would not. | p. 5 ✓ “Net Promoter Score (NPS): A customer satisfaction metric derived from post-chat surveys” |
| O6 | Escalation requests | frequency | down | performance | error_count | productivity_quality | worker | Frequency of customers requesting to escalate their concerns to a supervisor. | p. 11 ✓ “frequency of customers requesting to speak to a manager.” |
| O7 | Chat duration | minutes | down | performance | duration | productivity_time | worker | Duration of an individual chat. | p. 16 ✓ “yitc is the duration of chat c assigned to agent i in year-month t.” |
| O8 | Attrition | indicator | down | labour_market |  | employment_hiring | worker | Indicator equal to 1 if an agent leaves their position in a given year-month. | p. 17 ✓ “attritit is equal to 1 if agent i leaves in year-month t.” |
| O9 | Comprehensibility score | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated by an LLM on whether the text is cogent and easy to understand. | p. 9 ✓ “The comprehensibility score assesses whether the agent produces text that is cogent and easy to understand” |
| O10 | Native fluency score | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated by an LLM based on functionally native proficiency standard. | p. 9 ✓ “Our native fluency focuses on whether the text was likely to have been produced by a native speaker of American English.” |
| O11 | Customer sentiment | -1 to 1 score | up | performance | rating | productivity_quality | output | Sentiment scores calculated using the SiEBERT language model on customer responses. | p. 10 ✓ “calculate separate sentiment scores for customer and agent responses in each conversation” |
| O12 | Agent sentiment | -1 to 1 score | up | subjective |  | secondary_outcome | worker | Sentiment scores calculated using the SiEBERT language model on agent responses. | p. 10 ✓ “calculate separate sentiment scores for customer and agent responses in each conversation” |
| O13 | Textual convergence | similarity | neutral | performance | dispersion | performance_dispersion | output | Analyzing changes in text patterns and stylistic structure before and after AI adoption. | p. 9 ✓ “By analyzing changes in text patterns before and after AI adoption, we can understand how AI shapes communication styles over time.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Full sample | p. 6 ✓ “Our outcome variables, yit, is performance measures for agent i in year-month t, with resolutions per hour as our main measure of productivity.” |
| E2 | T1 | T1 vs C | O1 | Full sample | Event study (months relative to adoption) | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Full sample, at Event study (months relative to adoption) | p. 6 ✓ “We study the dynamics of treatment effects using the interaction weighted (IW) estimator proposed in Sun and Abraham (2021).” |
| E3 | T1 | T1 vs C | O1 | Adoption cohorts |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Adoption cohorts | p. 7 ✓ “shows similar treatment effects across adoption cohorts (e.g. those that received AI access earlier or later” |
| E4 | T1 | T1 vs C | O1 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Skill quintiles | p. 14 ✓ “Our worker skill specification allows us to estimate how the impact of assistance varies by agent skill when they receive access to AI assistance.” |
| E5 | T1 | T1 vs C | O1 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Experience categories | p. 15 ✓ “Our tenure specification allows us to estimate how the impact of assistance varies by agent experience when they receive access to AI assistance.” |
| E6 | T1 | T1 vs C | O1 | Adherence quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Adherence quintiles | p. 16 ✓ “This specification allows us to estimate how the impact of AI assistance varies by treated agents’ adherence in their first month of AI access.” |
| E7 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Full sample | p. 6 ✓ “Our outcome variables, yit, is performance measures for agent i in year-month t” |
| E8 | T1 | T1 vs C | O2 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Skill quintiles | p. 15 ✓ “which include our main measure of productivity... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, calls handled per hour” |
| E9 | T1 | T1 vs C | O2 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Experience categories | p. 15 ✓ “estimate how the impact of assistance varies by agent experience... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E10 | T1 | T1 vs C | O2 | Adherence quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Adherence quintiles | p. 7 ✓ “The strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH)” |
| E11 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Full sample | p. 6 ✓ “Our outcome variables, yit, is performance measures for agent i in year-month t” |
| E12 | T1 | T1 vs C | O3 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Skill quintiles | p. 15 ✓ “which include our main measure of productivity... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, calls handled per hour” |
| E13 | T1 | T1 vs C | O3 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Experience categories | p. 15 ✓ “estimate how the impact of assistance varies by agent experience... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E14 | T1 | T1 vs C | O3 | Adherence quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Adherence quintiles | p. 7 ✓ “The strongest productivity improvements were observed in metrics such as average handle time (AHT) and chats per hour (CPH)” |
| E15 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Full sample | p. 6 ✓ “Our outcome variables, yit, is performance measures for agent i in year-month t” |
| E16 | T1 | T1 vs C | O4 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Skill quintiles | p. 15 ✓ “which include our main measure of productivity... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, calls handled per hour” |
| E17 | T1 | T1 vs C | O4 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Experience categories | p. 15 ✓ “estimate how the impact of assistance varies by agent experience... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E18 | T1 | T1 vs C | O4 | Adherence quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Adherence quintiles | p. 7 ✓ “while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E19 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Full sample | p. 6 ✓ “Our outcome variables, yit, is performance measures for agent i in year-month t” |
| E20 | T1 | T1 vs C | O5 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Skill quintiles | p. 15 ✓ “which include our main measure of productivity... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, calls handled per hour” |
| E21 | T1 | T1 vs C | O5 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Experience categories | p. 15 ✓ “estimate how the impact of assistance varies by agent experience... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, and calls handled per hour.” |
| E22 | T1 | T1 vs C | O5 | Adherence quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Adherence quintiles | p. 7 ✓ “while the effects on resolution rate (RR) and customer satisfaction (NPS) were more variable.” |
| E23 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Full sample | p. 11 ✓ “The introduction of AI assistance has a notable impact on the frequency of customers requesting to speak to a manager.” |
| E24 | T1 | T1 vs C | O6 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Skill quintiles | p. 15 ✓ “which include our main measure of productivity... resolutions per hour, as well as call resolution rate, customer satisfaction score, average call duration, calls handled per hour and requests to speak to the manager.” |
| E25 | T1 | T1 vs C | O6 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Experience categories | p. 11 ✓ “AI’s impact on escalation requests is particularly pronounced among less-experienced and lower-skilled agents.” |
| E26 | T1 | T1 vs C | O7 | Topic frequency category |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Chat duration, for Topic frequency category | p. 16 ✓ “This topic-based specification allows us to estimate how the impact of AI assistance varies by the routine nature of customers’ problems.” |
| E27 | T1 | T1 vs C | O7 | Agent-specific topic frequency |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Chat duration, for Agent-specific topic frequency | p. 16 ✓ “We also estimate a separate specification on the agent-specific frequency of the technical support issue.” |
| E28 | T1 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Full sample | p. 17 ✓ “This specification allows us to look at how AI assistance impacts agent attrition.” |
| E29 | T1 | T1 vs C | O8 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Skill quintiles | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment” |
| E30 | T1 | T1 vs C | O8 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Experience categories | p. 17 ✓ “We also estimate specifications where we estimate the attrition effects by agent tenure and skill at AI deployment” |
| E31 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Comprehensibility score, for Full sample | p. 9 ✓ “We measure the proficiency of text in two ways: its comprehensibl ity and its native fluency” |
| E32 | T1 | T1 vs C | O9 | Initial fluency level |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Comprehensibility score, for Initial fluency level | p. 9 ✓ “greatest improvements observed among those with lower initial fluency.” |
| E33 | T1 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Native fluency score, for Full sample | p. 9 ✓ “We measure the proficiency of text in two ways: its comprehensibl ity and its native fluency” |
| E34 | T1 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Full sample | p. 11 ✓ “The introduction of AI assistance brings a noticeable and lasting improvement in customer sentiment.” |
| E35 | T1 | T1 vs C | O11 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Skill quintiles | p. 11 ✓ “While AI improves customer sentiment across the board, the greatest benefits are seen among agents with lower skill levels or less experience.” |
| E36 | T1 | T1 vs C | O11 | Experience categories |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Experience categories | p. 11 ✓ “While AI improves customer sentiment across the board, the greatest benefits are seen among agents with lower skill levels or less experience.” |
| E37 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Agent sentiment, for Full sample | p. 11 ✓ “Interestingly, while customer sentiment improves, agent sentiment remains largely unchanged.” |
| E38 | T1 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Textual convergence, for Full sample | p. 9 ✓ “By analyzing changes in text patterns before and after AI adoption, we can understand how AI shapes communication styles over time.” |
| E39 | T1 | T1 vs C | O13 | Skill quintiles |  | ai_vs_no_ai |  |  | In Customer support chat, AI assistance versus Without AI assistance on Textual convergence, for Skill quintiles | p. 10 ✓ “The transformation is particularly pronounced among lower-skill agents, who modify their communication patterns more than their higher-skilled counterparts.” |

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

### E1 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | Main specification |  |  |  |  |  |  |  | 15% | 15 | percent_change | percent |  |  |  |  |  |  | p. 1 ✓ “We find that ac cess to AI assistance increases the productivity of agents by 15%, as measured by the number of customer issues they are able to re solve per hour.” |  |
| E1_est2 | supporting | Table 1, panel Panel A | Raw difference in means |  | 1.7 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Focusing on our main productivity measure, Panel A of Figure 1 and Table 1 show that nevertreated agents resolve an average o f 1.7 chats per hour, whereas posttreatment agents resolve 2.5 chats per hour.” | p. 6 ✓ “Focusing on our main productivity measure, Panel A of Figure 1 and Table 1 show that nevertreated agents resolve an average o f 1.7 chats per hour, whereas posttreatment agents resolve 2.5 chats per hour.” |

*Why E1_est1 is the main estimate:* This is the primary finding stated repeatedly in the abstract and introduction.

### E2 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Full sample, at Event study (months relative to adoption)

*No estimate mapped.*

### E3 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Adoption cohorts

*No estimate mapped.*

### E4 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Skill quintiles

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | text | Main specification for subgroups |  |  |  |  |  |  |  | 30% | 30 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “We find that less -skilled and less-experienced workers improve significantly across all productivity measures we consider, including approximate in crease of 30% in the number of issues they are able to resolve per hour.” |  |

*Why E4_est1 is the main estimate:* Only estimate reported for the skill subgroup.

### E5 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Experience categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | text | Main specification for subgroups |  |  |  |  |  |  |  | 30% | 30 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “We find that less -skilled and less-experienced workers improve significantly across all productivity measures we consider, including approximate in crease of 30% in the number of issues they are able to resolve per hour.” |  |

*Why E5_est1 is the main estimate:* Only estimate reported for the experience subgroup.

### E6 — In Customer support chat, AI assistance versus Without AI assistance on Resolutions per hour, for Adherence quintiles

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | text | Main specification for adherence subgroups |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Agents who followed AI recommendations the most —falling in the highest adherence category — saw productivity gains of nearly 25%, more than twice the improvement observed in the lowest adherence group.” |  |
| E6_est2 | supporting | text | Main specification for adherence subgroups |  |  |  |  |  |  |  | 10% | 10 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Even agents with the lowest adherence levels still experienced around a 10% increase in productivity after AI adoption.” |  |

*Why E6_est1 is the main estimate:* Reports the upper bound for the adherence subgroup effect, treated as the key result for this factor.

### E7 — In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | text | Raw difference in means |  | 40 |  |  | 35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Looking instead at average handle times (Panel B), we see a starker pattern: pre-treatment and never-treated agents have similar distributions of average handle times, centered at 40 minutes, but post-treatment agents have a lower average handle time of 35 minutes.” |  |

*Why E7_est1 is the main estimate:* Only estimate reported for AHT.

### E8 — In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Skill quintiles

*No estimate mapped.*

### E9 — In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Experience categories

*No estimate mapped.*

### E10 — In Customer support chat, AI assistance versus Without AI assistance on Average Handle Time (AHT), for Adherence quintiles

*No estimate mapped.*

### E11 — In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Full sample

*No estimate mapped.*

### E12 — In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Skill quintiles

*No estimate mapped.*

### E13 — In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Experience categories

*No estimate mapped.*

### E14 — In Customer support chat, AI assistance versus Without AI assistance on Chats Per Hour (CPH), for Adherence quintiles

*No estimate mapped.*

### E15 — In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Full sample

*No estimate mapped.*

### E16 — In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Skill quintiles

*No estimate mapped.*

### E17 — In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Experience categories

*No estimate mapped.*

### E18 — In Customer support chat, AI assistance versus Without AI assistance on Resolution Rate (RR), for Adherence quintiles

*No estimate mapped.*

### E19 — In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Full sample

*No estimate mapped.*

### E20 — In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Skill quintiles

*No estimate mapped.*

### E21 — In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Experience categories

*No estimate mapped.*

### E22 — In Customer support chat, AI assistance versus Without AI assistance on Net Promoter Score (NPS), for Adherence quintiles

*No estimate mapped.*

### E23 — In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Full sample

*No estimate mapped.*

### E24 — In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Skill quintiles

*No estimate mapped.*

### E25 — In Customer support chat, AI assistance versus Without AI assistance on Escalation requests, for Experience categories

*No estimate mapped.*

### E26 — In Customer support chat, AI assistance versus Without AI assistance on Chat duration, for Topic frequency category

*No estimate mapped.*

### E27 — In Customer support chat, AI assistance versus Without AI assistance on Chat duration, for Agent-specific topic frequency

*No estimate mapped.*

### E28 — In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Full sample

*No estimate mapped.*

### E29 — In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Skill quintiles

*No estimate mapped.*

### E30 — In Customer support chat, AI assistance versus Without AI assistance on Attrition, for Experience categories

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_est1 | main | text | Main specification for experience subgroup |  |  |  |  |  |  |  | -40% | -40 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “The result is a notable decrease in turnover rates—approximately 40% lower than the baseline attrition rate for this group.” |  |

*Why E30_est1 is the main estimate:* Only estimate reported for attrition among newer agents.

### E31 — In Customer support chat, AI assistance versus Without AI assistance on Comprehensibility score, for Full sample

*No estimate mapped.*

### E32 — In Customer support chat, AI assistance versus Without AI assistance on Comprehensibility score, for Initial fluency level

*No estimate mapped.*

### E33 — In Customer support chat, AI assistance versus Without AI assistance on Native fluency score, for Full sample

*No estimate mapped.*

### E34 — In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Full sample

*No estimate mapped.*

### E35 — In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Skill quintiles

*No estimate mapped.*

### E36 — In Customer support chat, AI assistance versus Without AI assistance on Customer sentiment, for Experience categories

*No estimate mapped.*

### E37 — In Customer support chat, AI assistance versus Without AI assistance on Agent sentiment, for Full sample

*No estimate mapped.*

### E38 — In Customer support chat, AI assistance versus Without AI assistance on Textual convergence, for Full sample

*No estimate mapped.*

### E39 — In Customer support chat, AI assistance versus Without AI assistance on Textual convergence, for Skill quintiles

*No estimate mapped.*

### Estimands without a number

- E2: The exhibits associated with this estimand were not provided in the text transcription.
- E3: The exhibits associated with this estimand were not provided in the text transcription.
- E8: The exhibits associated with this estimand were not provided in the text transcription.
- E9: The exhibits associated with this estimand were not provided in the text transcription.
- E10: The exhibits associated with this estimand were not provided in the text transcription.
- E11: The exhibits associated with this estimand were not provided in the text transcription.
- E12: The exhibits associated with this estimand were not provided in the text transcription.
- E13: The exhibits associated with this estimand were not provided in the text transcription.
- E14: The exhibits associated with this estimand were not provided in the text transcription.
- E15: The exhibits associated with this estimand were not provided in the text transcription.
- E16: The exhibits associated with this estimand were not provided in the text transcription.
- E17: The exhibits associated with this estimand were not provided in the text transcription.
- E18: The exhibits associated with this estimand were not provided in the text transcription.
- E19: The exhibits associated with this estimand were not provided in the text transcription.
- E20: The exhibits associated with this estimand were not provided in the text transcription.
- E21: The exhibits associated with this estimand were not provided in the text transcription.
- E22: The exhibits associated with this estimand were not provided in the text transcription.
- E23: The exhibits associated with this estimand were not provided in the text transcription.
- E24: The exhibits associated with this estimand were not provided in the text transcription.
- E25: The exhibits associated with this estimand were not provided in the text transcription.
- E26: The exhibits associated with this estimand were not provided in the text transcription.
- E27: The exhibits associated with this estimand were not provided in the text transcription.
- E28: The exhibits associated with this estimand were not provided in the text transcription.
- E29: The exhibits associated with this estimand were not provided in the text transcription.
- E31: The exhibits associated with this estimand were not provided in the text transcription.
- E32: The exhibits associated with this estimand were not provided in the text transcription.
- E33: The exhibits associated with this estimand were not provided in the text transcription.
- E34: The exhibits associated with this estimand were not provided in the text transcription.
- E35: The exhibits associated with this estimand were not provided in the text transcription.
- E36: The exhibits associated with this estimand were not provided in the text transcription.
- E37: The exhibits associated with this estimand were not provided in the text transcription.
- E38: The exhibits associated with this estimand were not provided in the text transcription.
- E39: The exhibits associated with this estimand were not provided in the text transcription.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 12: Estimated reduction in working hours needed due to AI efficiency (-12%).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 1 ✓) |
| identification_strategy | "difference_in_differences" (p. 6 ✓) |
| experimental_design | "within_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["private_admin_data"] (p. 1 ✓) |
| period_start_year | 2020 (p. 5 ✓) |
| period_start_month | null |
| period_end_year | 2021 (p. 5 ✓) |
| period_end_month | null |
| sample_size | 5172 (p. 1 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Staggered rollout across teams with AI implementation constraints." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer support chat" |
| task_label | "customer_interaction" (p. 5 ✓) |
| soc_major_group | "43" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "agents working for a Fortune 500 software firm" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Philippines", "United States"] (p. 4 ✓) |
| n_arm | 5172 (p. 6 ✓) |
| arm_description | "Normal workflow without generative AI suggestions." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "agents working for a Fortune 500 software firm" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Philippines", "United States"] (p. 4 ✓) |
| n_arm | 1636 (p. 6 ✓) |
| arm_description | "Access to a generative AI conversational assistant providing real-time response suggestions and technical documentation links." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer (GPT)" (p. 1 ✓) |
| ai_role | "other" [proposed: real-time suggestions] (p. 5 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "adoption" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 14 result row(s) (6 reference-arm rows, 12 marked main). Quotes found: 63/63.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Resolutions per hour | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Full sample |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | T1 | C | Resolutions per hour | Full sample |  | supporting |  |  | 2.5 |  |  |  |  | Table 1, panel Panel A |
| T1 | C |  | Resolutions per hour | Skill quintiles |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Skill quintiles |  | main | ✓ |  |  |  | 30% |  |  | text |
| T1 | C |  | Resolutions per hour | Experience categories |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Experience categories |  | main | ✓ |  |  |  | 30% |  |  | text |
| T1 | C |  | Resolutions per hour | Adherence quintiles |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Resolutions per hour | Adherence quintiles |  | main | ✓ |  |  |  | 25% |  |  | text |
| T1 | T1 | C | Resolutions per hour | Adherence quintiles |  | supporting |  |  |  |  | 10% |  |  | text |
| T1 | C |  | Average Handle Time (AHT) | Full sample |  | reference | ✓ |  | 40 |  |  |  |  | text |
| T1 | T1 | C | Average Handle Time (AHT) | Full sample |  | main | ✓ |  | 35 |  |  |  |  | text |
| T1 | C |  | Attrition | Experience categories |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Attrition | Experience categories |  | main | ✓ |  |  |  | -40% |  |  | text |

### Checks: 1 failing, 0 warnings

- **fail** `estimates[E1_est2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 1', 'panel': 'Panel A', 'column': None, 'row': None, 'page': 6}

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 13 of 13
- estimands: 39 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'natural_experiment' by 2 of 3 readings; also observational (1)
- `study.focus_topic_secondary`: ('entry_level', 'inequality') by 2 of 3 readings; also ('inequality',) (1)
