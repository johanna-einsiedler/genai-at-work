# Split extraction, a trial — Generative AI and Idea Implementation: An Attention-Based View (fe4646de830c)

Four passes run 2026-11-17 23:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 146,922 input and 73,328 output tokens, about $1.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Idea implementation and communication at an IT service company | Employees generated and implemented innovation ideas over a 5-month period, interacting with colleagues and being evaluated on their innovation implementation and generation performance. | 262 knowledge workers at a US-based IT service company | p. 14 ✓ “The data for this study were collected through a field experiment with a longitudinal survey design at a US-based IT service company” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Did not use ChatGPT Enterprise | Knowledge workers in the control group | 127 | p. 17 ✓ “obtained responses from 135 treatment-group members (of 138) and 127 control-group members (of 136).” | p. 16 ✓ “140 were randomly assigned to the treatment group and granted access to ChatGPT Enterprise, while the remaining 147 employees formed the control group.” |
| T1 | T1 |  |  | Treatment group | Access to and use of ChatGPT Enterprise for communication purposes | Knowledge workers in the treatment group | 135 | p. 17 ✓ “obtained responses from 135 treatment-group members (of 138) and 127 control-group members (of 136).” | p. 16 ✓ “140 were randomly assigned to the treatment group and granted access to ChatGPT Enterprise, while the remaining 147 employees formed the control group.” |
| C2 | T1 | yes | no_ai_prior | Control group in the pre-treatment period | Baseline period with no ChatGPT Enterprise | Knowledge workers in the control group | 127 | p. 29 ✓ “For the control group (left panel), there was no significant change in attention between the pre- and treatment periods (t = 0.114, df = 126, p = 0.907).” | p. 17 ✓ “The first wave yielded responses from 138 treatment-group members and 136 control-group members, corresponding to response rates of 98.6% and 92.5%.” |
| C3 | T1 | yes | no_ai_prior | Treatment group in the pre-treatment period | Baseline period with no ChatGPT Enterprise | Knowledge workers in the treatment group | 135 | p. 29 ✓ “the treatment group (right panel) exhibited a significant increase in attention received following adoption of ChatGPT Enterprise (t = 2.328, df = 134, p = 0.008).” | p. 17 ✓ “The first wave yielded responses from 138 treatment-group members and 136 control-group members, corresponding to response rates of 98.6% and 92.5%.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Change in Idea Implementation Performance | 10-point scale | up | performance | rating | productivity_quality | worker | Evaluated by a review committee based on direct observations and documentation | p. 26 ✓ “we operationalized the dependent variable as the change in each employee’s idea implementation performance score, calculated as the mean score for innovations implemented during the treatment period” |
| O2 | Change in Attention from Colleagues (AFC) | Normalized 7-point scale score | up | subjective |  | other | recipient | Average of the attention ratings the employee received from their communication partners | p. 26 ✓ “To test H2, we operationalized the mediator as the change in AFCi between the first and second survey waves.” |
| O3 | Attention from Colleagues (AFC) | Normalized 7-point scale score | up | subjective |  | other | recipient | Average of the attention ratings the employee received from their communication partners | p. 29 ✓ “the orange bars represent the average AFC score from the second survey (capturing attention received during the five-month treatment period).” |
| O4 | Change in Perception of Relevance (POR) | 7-point scale score | up | subjective |  | other | recipient | Average of the perceived relevance ratings each partner assigned to the employee's information | p. 35 ✓ “We used a difference-in-differences regression model, with the dependent variable as the change in the score of POR from the first to the second survey.” |
| O5 | Change in Idea Performance | 10-point scale | up | performance | rating | productivity_quality | worker | Evaluated by a review committee as an independent measure of idea performance | p. 38 ✓ “As reported in Model 5 of Table 7, where the dependent variable is the change in each employee’s idea performance score, the coefficient on the treatment indicator is not statistically significant.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 1 | In T1, T1 versus C on Change in Idea Implementation Performance, for full sample. | p. 28 ✓ “This result indicates that employees who used ChatGPT Enterprise were evaluated as making greater contributions to idea implementation than those in the control group.” |
| E2 | T1 | T1 vs C | O1 | by network constraint |  | interaction |  | Table 5, Figure 3 | In T1, T1 versus C on Change in Idea Implementation Performance, by network constraint. | p. 32 ✓ “using ChatGPT Enterprise is stronger as focal employees function as a network broker (i.e., as their network constraint score decreases” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 1, Table 7 | In T1, T1 versus C on Change in Attention from Colleagues (AFC), for full sample. | p. 30 ✓ “Specifically, holding constant all other covariates, the use of ChatGPT Enterprise is associated with a 0.092 increase in AFC scores compared to the control group.” |
| E4 | T1 | T1 vs C3 | O3 | full sample |  | pre_vs_post |  | Figure 2 | In T1, T1 versus T1_pre on Attention from Colleagues (AFC), for full sample. | p. 29 ✓ “In contrast, the treatment group (right panel) exhibited a significant increase in attention received following adoption of ChatGPT Enterprise (t = 2.328, df = 134, p = 0.008).” |
| E5 | T1 | C vs C2 | O3 | full sample |  | pre_vs_post |  | Figure 2 | In T1, C versus C_pre on Attention from Colleagues (AFC), for full sample. | p. 29 ✓ “For the control group (left panel), there was no significant change in attention between the pre- and treatment periods (t = 0.114, df = 126, p = 0.907).” |
| E6 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Change in Perception of Relevance (POR), for full sample. | p. 35 ✓ “This result indicates that employees using ChatGPT Enterprise experienced a significantly greater increase in the perceived relevance of their communications, as evaluated by their colleagues, than employees in the control group.” |
| E7 | T1 | T1 vs C | O4 | more versus less frequent users |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Change in Perception of Relevance (POR), for more versus less frequent users. | p. 36 ✓ “These results indicate that employees who used the tool more frequently experienced greater improvements in the perceived relevance of their communications and attracted more attention from colleagues than those who used it less often.” |
| E8 | T1 | T1 vs C | O2 | more versus less frequent users |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Change in Attention from Colleagues (AFC), for more versus less frequent users. | p. 36 ✓ “These results indicate that employees who used the tool more frequently experienced greater improvements in the perceived relevance of their communications and attracted more attention from colleagues than those who used it less often.” |
| E9 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Change in Idea Performance, for full sample. | p. 38 ✓ “As reported in Model 5 of Table 7, where the dependent variable is the change in each employee’s idea performance score, the coefficient on the treatment indicator is not statistically significant.” |
| E10 | T1 | T1 vs C | O2 | other AI tool users versus non-users |  | association |  | Table 7 | In T1, T1 versus C on Change in Attention from Colleagues (AFC), for other AI tool users versus non-users. | p. 37 ✓ “As reported in Model 4 of Table 7, the coefficient on this variable is not statistically significant, indicating that the use of additional AI tools does not explain variation in employees’ ability to attract colleagues’ attention.” |

## b. The exhibits as printed

### Table 1 (p. 48) — Survey Question Items

Cells found on the page: 40/40 (table_cells).

**Panel Attention (4 Items)**

**Attention (4 Items)**
| Items | Mean | SD | Min | Max |
|---|---|---|---|---|
| I noticed the knowledge this person had while I performed my tasks. (Noticing) | 4.75 | 1.72 | 1 | 7 |
| I thought about how the knowledge provided by this person could be linked to my work. (Encoding) | 4.61 | 1.83 | 1 | 7 |
| I interpreted what this person actually meant by his or her knowledge to apply it during task performance. (Interpreting) | 4.92 | 1.75 | 1 | 7 |
| I focused my time and effort on obtaining additional details about the knowledge this person provided. (Focusing) | 4.88 | 1.90 | 1 | 7 |

**Panel Perceived Relevance (2 Items)**

**Perceived Relevance (2 Items)**
| Items | Mean | SD | Min | Max |
|---|---|---|---|---|
| This person’s knowledge was relevant to my work. | 4.97 | 1.46 | 1 | 7 |
| The content of my communications with this person was relevant to my task domain. | 5.09 | 1.55 | 1 | 7 |

**Panel Frequency of Generative AI Use for Communication Purposes (4 Items)**

**Frequency of Generative AI Use for Communication Purposes (4 Items)**
| Items | Mean | SD | Min | Max |
|---|---|---|---|---|
| How often did you use ChatGPT Enterprise to assist with email communication with work colleagues in the past five months? | 5.42 | 1.61 | 4 | 7 |
| How often did you use ChatGPT Enterprise to help prepare slides for presentations to work colleagues in the past five months? | 4.87 | 1.83 | 3 | 7 |
| How often did you use ChatGPT Enterprise to help draft or refine documents shared with work colleagues in the past five months? | 5.13 | 1.59 | 4 | 7 |
| How often did you use ChatGPT Enterprise to assist with informal or workplace chat conversations with colleagues in the past five months? | 4.69 | 1.87 | 3 | 7 |

*Notes:* The Attention and Perceived Relevance items were measured using a 7-point Likert scale, ranging from 1 (strongly disagree) to 7 (strongly agree). The Frequency of GenAI Use for Communication items were measured on a 7-point scale with the following categories: Never (1 – e.g., 0 times during the period), Rarely (2 – e.g., once per month or less), Occasionally (3 – e.g., a few times per month), Sometimes (4 – e.g., once per week), Frequently (5 – e.g., several times per week), Very Frequently (6 – e.g., every day), and Almost Always (7 – e.g., every hour).

### Table 2 (p. 49) — Innovations Implemented During the Treatment Period

Cells found on the page: 23/23 (table_cells).

| # | Innovation | Implementation Outcome |
|---|---|---|
| 1 | AI-assisted workflow drafting (beta) | Feature released internally and piloted with clients |
| 2 | Real-time process monitoring dashboard | Dashboard deployed to production and used by teams |
| 3 | Pre-built workflow template library | Templates added to product and used in deployments |
| 4 | Role-based UI for project managers | New UI rolled out to all internal users |
| 5 | API integration with ServiceNow | Integration used in at least one client project |
| 6 | Improved permissions/access module | Compliance-related feature implemented for client |
| 7 | Mobile usability improvements | Updates released to clients |
| 8 | Automated regression testing tool | Adopted by QA for new releases |
| 9 | Redesign of client onboarding workflow | New onboarding adopted across projects |
| 10 | Cross-functional project kickoff protocol | Used by sales, consulting, engineering |
| 11 | Structured post-project review process | Formal reviews conducted for completed projects |
| 12 | Internal AI-use governance workflow | Organization-wide policy and approval process adopted |
| 13 | Shared internal knowledge base | Knowledge repository launched and actively used |
| 14 | Standardized proposal scoping workflow | New workflow adopted by sales and delivery |
| 15 | Redesign of support escalation process | New escalation procedure documented and used |
| 16 | Product backlog prioritization workflow | Adopted by product leadership |
| 17 | AI-enhanced process redesign service (pilot) | Delivered to 1–2 paying clients |
| 18 | Packaged offering for small-business clients | Sold to first clients |
| 19 | Rapid-deployment implementation package | Used in multiple new engagements |
| 20 | Client-facing analytics reporting service | Adopted by existing clients |
| 21 | Organization-wide OKR adoption | Used in goal-setting and evaluations |
| 22 | Structured client feedback integration | Feedback systematically incorporated into decisions |

### Table 3 (p. 50) — Random Assignment to Treatment and Control Groups

Cells found on the page: 27/27 (table_cells).

| Variables | Treatment (N=135) | Control (N=127) | t | p-value |
|---|---|---|---|---|
| Alter Firm Tenure | 4.315 | 4.348 | -1.255 | Non-sig |
| Alter Job Ranks | 2.405 | 2.429 | -0.739 | Non-sig |
| Alter Education Level | 1.167 | 1.145 | 1.374 | Marginal |
| Firm Tenure | 4.129 | 4.120 | 0.916 | Non-sig |
| Job Ranks | 2.367 | 2.364 | 0.328 | Non-sig |
| Education Level | 1.136 | 1.119 | 1.027 | Non-sig |
| Number of Work Colleagues | 9.903 | 9.953 | -0.956 | Non-sig |
| Functional Diversity | 0.621 | 0.611 | 1.478 | Non-sig |
| Network Constraint | 0.364 | 0.358 | 0.587 | Non-sig |

*Notes:* Table 3 presents all the covariates used to test the hypotheses. As reported in this table, the t-test reveals insignificant t statistics for all the variables, indicating that there is no significant difference in the mean of each variable between treatment and control groups, except for Alter Education Level. The average of the treatment group members in the level of alters’ education was marginally higher than that of the control group members. To further assess random assignment, we have conducted a Hotelling’s test of joint differences on both groups. The insignificant test statistic of 1.328 (p = 0.429) suggests that the vectors of the means of the covariates are not statistically different between both groups.

### Table 4 (p. 51) — Descriptive Statistics and Correlations

Cells found on the page: 60/60 (table_cells).

| Variables | Mean | S. D. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. AFC | 0.421 | 0.325 | 1.000 |  |  |  |  |  |  |  |  |  |  |  |  |
| 2. Treatment Group | 0.515 | 0.499 | 0.557 | 1.000 |  |  |  |  |  |  |  |  |  |  |  |
| 3. POR | 0.381 | 0.337 | 0.402 | 0.529 | 1.000 |  |  |  |  |  |  |  |  |  |  |
| 4. Functional Diversity | 0.617 | 0.275 | -0.112 | 0.009 | -0.167 | 1.000 |  |  |  |  |  |  |  |  |  |
| 5. Network Constraint | 0.362 | 0.309 | 0.308 | 0.011 | 0.339 | -0.277 | 1.000 |  |  |  |  |  |  |  |  |
| 6. Firm Tenure | 4.125 | 3.757 | 0.237 | 0.002 | 0.201 | 0.281 | -0.075 | 1.000 |  |  |  |  |  |  |  |
| 7. Education Level | 1.129 | 0.358 | 0.150 | 0.003 | 0.265 | 0.193 | 0.006 | 0.064 | 1.000 |  |  |  |  |  |  |
| 8. Job Ranks | 2.366 | 0.939 | 0.211 | 0.002 | 0.302 | 0.295 | -0.114 | 0.186 | 0.125 | 1.000 |  |  |  |  |  |
| 9. Number of Work Colleagues | 9.927 | 7.293 | -0.145 | 0.010 | -0.236 | 0.311 | -0.384 | 0.235 | 0.173 | 0.287 | 1.000 |  |  |  |  |
| 10. Alter Firm Tenure | 4.336 | 3.716 | 0.253 | 0.017 | 0.271 | 0.272 | -0.021 | 0.107 | 0.086 | 0.263 | 0.077 | 1.000 |  |  |  |
| 11. Alter Education Level | 1.155 | 0.361 | 0.176 | 0.012 | 0.182 | 0.168 | 0.088 | 0.119 | 0.251 | 0.087 | 0.061 | 0.247 | 1.000 |  |  |
| 12. Alter Job Ranks | 2.419 | 0.954 | 0.209 | 0.011 | 0.211 | 0.234 | -0.079 | 0.222 | 0.193 | 0.329 | 0.114 | 0.088 | 0.179 | 1.000 |  |
| 13. Idea Implementation Performance | 6.214 | 4.071 | 0.346 | 0.488 | 0.372 | -0.241 | 0.194 | 0.156 | 0.114 | 0.206 | -0.137 | 0.045 | 0.083 | 0.105 | 1.000 |

*Notes:* N = 262; * Correlations >= |0.33| are significant at p < 0.05; In this table, I report the raw scores for the variables AFC and POR from the second survey. Please note that in regression analyses, the difference in both variables from the first to the second survey is used as variables. Idea implementation performance in this table reflects each employee’s score for innovations involved during the treatment period. To test H1 and H2, the difference in this variable for innovations involved preceding and during the treatment period is used as a dependent variable.

### Table 5 (p. 52) — Difference-in-Differences Analysis of Changes in Idea Implementation and Attention Between Pre- and Treatment Periods

Cells found on the page: 60/60 (table_cells).

| Variables | Model 1 | Model 2 | Model 3 | Model 4 | Model 5 | Model 6 |
|---|---|---|---|---|---|---|
| Alter Firm Tenure | 0.001 | 0.001 | 0.002 | 0.000 | 0.000 | 0.001 |
| Alter Firm Tenure (SE) | (0.003) | (0.003) | (0.003) | (0.001) | (0.001) | (0.003) |
| Alter Job Ranks | 0.007 | 0.005 | 0.006 | 0.000 | 0.000 | 0.006 |
| Alter Job Ranks (SE) | (0.004) | (0.004) | (0.004) | (0.002) | (0.002) | (0.004) |
| Alter Education Level | 0.001 | 0.000 | 0.000 | 0.001 | 0.001 | 0.000 |
| Alter Education Level (SE) | (0.001) | (0.001) | (0.001) | (0.003) | (0.003) | (0.001) |
| Firm Tenure | 0.025 | 0.013 | 0.018 | 0.009 | 0.009 | 0.014 |
| Firm Tenure (SE) | (0.013) | (0.009) | (0.010) | (0.011) | (0.011) | (0.010) |
| Job Ranks | 0.005 | 0.002 | 0.002 | 0.005 | 0.005 | 0.002 |
| Job Ranks (SE) | (0.004) | (0.004) | (0.004) | (0.004) | (0.004) | (0.004) |
| Education Level | 0.002 | 0.001 | 0.001 | 0.003 | 0.003 | 0.001 |
| Education Level (SE) | (0.009) | (0.007) | (0.008) | (0.002) | (0.002) | (0.007) |
| Number of Work Colleagues | 0.011 | 0.007 | 0.014 | -0.001 | -0.001 | 0.0010 |
| Number of Work Colleagues (SE) | (0.007) | (0.006) | (0.008) | (0.001) | (0.001) | (0.007) |
| Functional Diversity | 0.009 | 0.004 | 0.006 | 0.009 | 0.009 | 0.004 |
| Functional Diversity (SE) | (0.006) | (0.005) | (0.005) | (0.007) | (0.007) | (0.005) |
| Network Constraint | 0.008 | 0.011 | 0.009 | 0.015 | 0.015 | 0.010 |
| Network Constraint (SE) | (0.007) | (0.008) | (0.007) | (0.010) | (0.010) | (0.007) |
| Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |  | 0.841* | 0.328* |  | 0.092*** | 0.518* |
| Treatment Group (1 = GenAI Adoption; 0 = No GenAI) (SE) |  | (0.415) | (0.152) |  | (0.021) | (0.220) |
| Change in AFC |  |  | 7.125*** |  |  |  |
| Change in AFC (SE) |  |  | (0.814) |  |  |  |
| Treatment Group × Network Constraint |  |  |  |  |  | -1.135** |
| Treatment Group × Network Constraint (SE) |  |  |  |  |  | (0.496) |
| R2 | 0.215 | 0.274 | 0.288 | 0.125 | 0.142 | 0.279 |
| N | 262 | 262 | 262 | 262 | 262 | 262 |

*Notes:* * p <0.05, ** p < 0.01, *** p < 0.001. Huber-White robust standard errors (in parentheses) are used to consider the potential problem of heteroskedasticity.

### Table 6 (p. 53) — An Illustration of Generative AI Tactics for Enhancing Idea Implementation

Cells found on the page: 0/0 (empty).

**Panel (a) Clarifying**

**(a) Clarifying**
| Interview Transcripts | Communication Channel | Idea Implementation Score Group |
|---|---|---|
| I used ChatGPT to condense our weekly development progress into shorter emails for the product team, a task that typically took me at least an hour. This tool tremendously improved efficiency by saving significant time. | Email | Low-Score |
| I used ChatGPT to summarize a market trend report into concise bullet points for my presentation, which proved highly beneficial in preparing for the summary pitch. | Presentation | Low-Score |
| For client reports, I used ChatGPT to summarize technical logs into shorter updates. However, I did not significantly simplify the technical language or explicitly connect the summaries to their business impact for the client. | Document | Medium-Score |

**Panel (b) Polishing**

**(b) Polishing**
| Interview Transcripts | Communication Channel | Idea Implementation Score Group |
|---|---|---|
| I used ChatGPT to streamline troubleshooting steps before discussing them with customer teams. They liked the easy-to-read handout, and the tool was particularly useful in that regard. | Conversation | Medium-Score |

**Panel (c) Paraphrasing**

**(c) Paraphrasing**
| Interview Transcripts | Communication Channel | Idea Implementation Score Group |
|---|---|---|
| I used ChatGPT to paraphrase our feature specs so the marketing team could understand them without all the technical jargon. I didn’t really change how I presented the importance of the features, though. | Email | Medium-Score |
| For a presentation to leadership, I had to make our product roadmap less technical than usual. ChatGPT in that regard was obviously helpful in simplifying the content. | Presentation | Medium-Score |
| I simplified error reports for the client’s IT department, translating the technical details into a more understandable format. Cross-domain communication is always challenging, and this tool helped streamline the translation part. | Document | High-Score |
| When explaining new updates to the marketing teams, changing technical terms into simpler explanations is always a tedious but essential task. While I didn’t connect those updates to their impact on client business outcomes, ChatGPT was pretty effective in helping me avoid domain-specific jargon. | Conversation | High-Score |

**Panel (d) Framing**

**(d) Framing**
| Interview Transcripts | Communication Channel | Idea Implementation Score Group |
|---|---|---|
| When coordinating with our UX team, I used ChatGPT to simplify highly technical specs from our developers into more user-centric language, as well as highlighting how these changes would improve user engagement metrics. I previously found the latter part challenging, but ChatGPT’s real strength lies in this capability, in my opinion. | Email | High-Score |
| For a presentation to the executive team, I used ChatGPT to brainstorm how my market research related to ROI projections and competitive positioning, as these were key areas of interest for leadership. | Presentation | Medium-Score |
| In a report for the marketing team, I used ChatGPT to replace backend system issues with plain English. But more importantly, I refined the report to better align with their priorities, by using ChatGPT-generated insights to connect the updates to minimizing downtime and safeguarding client data. | Document | High-Score |
| For client meetings, I used ChatGPT to create hypothetical use case scenarios, demonstrating how our technical solutions could address the client’s pain points, like reducing processing time or improving system reliability. | Conversation | High-Score |

### Table 7 (p. 54) — Supplementary Analyses

Cells found on the page: 60/60 (table_cells).

| Variables | Model 1 | Model 2 | Model 3 | Model 4 | Model 5 |
|---|---|---|---|---|---|
| Alter Firm Tenure | 0.000 | 0.001 | 0.002 | 0.000 | 0.004 |
| Alter Firm Tenure (SE) | (0.001) | (0.002) | (0.002) | (0.001) | (0.004) |
| Alter Job Ranks | 0.000 | 0.001 | 0.001 | 0.000 | 0.002 |
| Alter Job Ranks (SE) | (0.003) | (0.001) | (0.001) | (0.002) | (0.003) |
| Alter Education Level | 0.005 | 0.001 | 0.000 | 0.002 | 0.001 |
| Alter Education Level (SE) | (0.005) | (0.002) | (0.002) | (0.003) | (0.002) |
| Firm Tenure | 0.014 | 0.006 | 0.007 | 0.009 | 0.008 |
| Firm Tenure (SE) | (0.010) | (0.008) | (0.010) | (0.011) | (0.007) |
| Job Ranks | 0.006 | 0.003 | 0.004 | 0.005 | 0.001 |
| Job Ranks (SE) | (0.004) | (0.004) | (0.003) | (0.004) | (0.002) |
| Education Level | 0.003 | 0.002 | 0.002 | 0.003 | 0.002 |
| Education Level (SE) | (0.002) | (0.002) | (0.002) | (0.002) | (0.006) |
| Number of Work Colleagues | -0.005 | 0.009 | 0.012* | -0.001 | 0.008 |
| Number of Work Colleagues (SE) | (0.003) | (0.008) | (0.005) | (0.001) | (0.007) |
| Functional Diversity | 0.016 | 0.011** | 0.008* | 0.009 | 0.009 |
| Functional Diversity (SE) | (0.011) | (0.004) | (0.004) | (0.007) | (0.010) |
| Network Constraint | 0.009 | -0.024* | -0.041* | 0.014 | 0.004 |
| Network Constraint (SE) | (0.008) | (0.010) | (0.018) | (0.010) | (0.019) |
| Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | 0.043*** |  |  | 0.090*** | 0.097 |
| Treatment Group (1 = GenAI Adoption; 0 = No GenAI) (SE) | (0.011) |  |  | (0.024) | (0.101) |
| Frequency of Generative AI Use for Communication |  | 0.133** | 0.126* |  |  |
| Frequency of Generative AI Use for Communication (SE) |  | (0.051) | (0.057) |  |  |
| Other AI Tool Use |  |  |  | 0.006 |  |
| Other AI Tool Use (SE) |  |  |  | (0.008) |  |
| R2 | 0.096 | 0.354 | 0.329 | 0.144 | 0.245 |
| N | 262 | 135 | 135 | 262 | 262 |

*Notes:* * p <0.05, ** p < 0.01, *** p < 0.001. Huber-White robust standard errors (in parentheses) are used to consider the potential problem of heteroskedasticity. Model 2 and Model 3 use the treatment group sample only, as the variable Frequency of Generative AI Use for Communication does not capture the control group.

### Figure 1 (p. 55) — Bootstrapping Analysis Showing Attention as a Partial Mediator

Shows the direct effect of generative AI adoption on collaborative performance and the indirect effect mediated by AFC.

| label | value |
|---|---|
| Direct Effect (X -> Y) | 0.198* |
| Indirect Effect (X -> M) | 0.097** |
| Indirect Effect (M -> Y) | 0.702* |

Numbers found on the page: 3/3.

### Figure 2 (p. 55) — Change in Attention Gained from Colleagues Over Time Due to the Use of Generative AI

Bar chart comparing AFC scores for the control group and the treatment group in pre- and treatment periods.

### Figure 3 (p. 56) — The Moderating Role of Network Constraint (with 95% confidence intervals)

Interaction plot demonstrating the moderating role of network constraint on idea implementation for treatment and control groups.

| label | value |
|---|---|
| Change in Idea Implementation | 0 |
| Change in Idea Implementation | .5 |
| Change in Idea Implementation | 1 |
| Network Constraint | 0 |
| Network Constraint | .1 |
| Network Constraint | .2 |
| Network Constraint | .3 |
| Network Constraint | .4 |
| Network Constraint | .5 |
| Network Constraint | .6 |
| Network Constraint | .7 |
| Network Constraint | .8 |
| Network Constraint | .9 |
| Network Constraint | 1 |

Numbers found on the page: 14/14.

### Numbers stated in the text

- p. 4 ✓ “Of 287 knowledge workers, 140 were randomly assigned access to ChatGPT Enterprise, while 147 served as a control group.” — Sample size and treatment group assignment.
- p. 4 ✓ “We collected two waves of survey and performance data, before adoption and five months after adoption, and combined these data with organizational records.” — Timing of data collection and waves.
- p. 4 ✓ “We also find evidence consistent with the proposed attention mechanism: employees using generative AI attracted approximately 23.5% more attention from colleagues for their communications.” — Percentage increase in attention for AI users.
- p. 8 ✓ “Burt (2004: 393) shows that only 16% of ideas proposed by supply chain managers that were evaluated as valuable by senior managers received mobilized support from others.” — Percentage of valuable ideas that received support in prior research.
- p. 17 ✓ “Of the 287 eligible employees (all employees who were eligible and motivated to participate in producing innovations, except those in accounting, legal, administrative support, and the top management team), 140 were randomly assigned to the treatment group and granted access to ChatGPT Enterprise, while the remaining 147 employees formed the control group.” — Detailed sample breakdown and randomization assignment.
- p. 18 ✓ “In the first survey wave, administered immediately prior to the start of the pilot, we distributed questionnaires to all 287 eligible employees to collect baseline information about their communication patterns” — Number of eligible employees distributed initial survey.
- p. 18 ✓ “The first wave yielded responses from 138 treatment-group members and 136 control-group members, corresponding to response rates of 98.6% and 92.5%.” — Survey response counts and response rates for the first wave.
- p. 18 ✓ “We recontacted all participants who had completed the first survey and obtained responses from 135 treatment-group members (of 138) and 127 control-group members (of 136).” — Second survey response counts for both groups.
- p. 18 ✓ “The final sample therefore consists of 262 individuals observed across both waves.” — Total final sample size for the study.
- p. 19 ✓ “On average, participants added 1.3 contacts and removed 0.7 contacts between waves, resulting in an average of 9.35 communication partners (2,561 dyads in total) in the first survey and 9.93 partners (2,601 dyads) in the second.” — Average contact changes and total dyads across waves.
- p. 20 ✓ “In the final sample, treatment group members nominated an average of 9.90 partners (1,337 dyads), while control group members nominated an average of 9.95 partners (1,264 dyads), indicating no statistically meaningful difference between the groups.” — Average number of communication partners and total dyads per group.
- p. 20 ✓ “The first principal component accounted for 73.5% and 72.6% of the variance, respectively.” — Variance explained by the first principal component.
- p. 20 ✓ “Consistent with prior work (Rhee and Leonardi, 2018, 2024), the four items loaded onto a single factor in our data, with Cronbach’s alpha values of 0.84 and 0.78 across the two survey waves.” — Cronbach's alpha reliability scores for survey waves.
- p. 21 ✓ “In both waves, the two items loaded onto a single factor, with a Cronbach’s alpha of 0.76 and the first principal component explaining 71.6% of the variance.” — Reliability and variance explained for perceived relevance items.
- p. 23 ✓ “During the treatment period, the company identified 22 innovations as significant changes to current products or processes, as well as launches of new products or adoption of new processes (for the list of innovations, see Table 2).” — Number of innovations identified during the treatment period.
- p. 23 ✓ “Across these 22 innovations, the average time from idea inception to final outcome was approximately 6.6 months.” — Average duration from idea inception to final outcome.
- p. 28 ✓ “In our sample, employees had an average organizational tenure of 4.13 years and reported an average of 9.93 work colleagues in the second survey, of whom 5.53 were from the same department and 4.40 were from other departments.” — Average organizational tenure and network sizes in the sample.
- p. 28 ✓ “This distribution corresponds to an average functional diversity score of 0.617.” — Average functional diversity score in the sample.
- p. 28 ✓ “Multicollinearity does not appear to be a concern, as the variance inflation factor (VIF) is 1.35.” — Variance inflation factor measure for multicollinearity.
- p. 29 ✓ “coefficient on Treatment Group is positive and statistically significant (b = 0.841; SE = 0.415; pvalue = 0.043; CI95[0.028, 1.654” — Effect of the treatment group on idea implementation performance.
- p. 29 ✓ “Substantively, holding all covariates constant, access to ChatGPT Enterprise is associated with an average increase of 0.841 points (on a 10-point scale) in idea implementation performance relative to the control group.” — Point estimate of improvement in idea implementation.
- p. 29 ✓ “The direct effect of Treatment Group on the change (Δ) in idea implementation performance remained positive and significant (β = 0.198, SE = 0.079, p = 0.012, 95% CI[0.043, 0.353]).” — Direct effect path coefficient from Treatment Group to idea implementation performance.
- p. 29 ✓ “The indirect pathway was also significant: assignment to the treatment group was positively associated with change (Δ) in AFC (β = 0.097, SE = 0.035, p = 0.006, 95% CI[0.028, 0.166]), and change (Δ) in AFC was positively associated with change (Δ) in idea implementation performance (β = 0.702, SE = 0.323, p = 0.030, 95% CI[0.069, 1.335]).” — Indirect effect path coefficients mediating through attention.
- p. 29 ✓ “The resulting indirect effect was 0.068 (= 0.097 × 0.702), which is positive and statistically significant.” — Overall computed indirect effect size.
- p. 30 ✓ “For the control group (left panel), there was no significant change in attention between the pre- and treatment periods (t = 0.114, df = 126, p = 0.907).” — T-test results for attention change in the control group.
- p. 30 ✓ “In contrast, the treatment group (right panel) exhibited a significant increase in attention received following adoption of ChatGPT Enterprise (t = 2.328, df = 134, p = 0.008).” — T-test results for attention change in the treatment group.
- p. 36 ✓ “in Model 1 of Table 7, the coefficient for Treatment Group is positive and highly significant (b = 0.043; SE = 0.011; p < 0.001; 95% CI [0.021, 0” — Regression coefficient predicting change in AFC for the treatment group.
- p. 31 ✓ “Specifically, holding constant all other covariates, the use of ChatGPT Enterprise is associated with a 0.092 increase in AFC scores compared to the control group.” — Point estimate increase in AFC scores.
- p. 31 ✓ “Whereas the control group exhibited no meaningful change in AFC in the post-treatment period (captured by the second survey), the treatment group experienced a 23.5% increase in AFC (0.092 / 0.392).” — Percentage increase in AFC scores for the treatment group.
- p. 31 ✓ “The coefficient for Change in AFC is positive and highly significant (b = 7.125; SE = 0.814; p < 0.001; 95% CI[5.530, 8.720]).” — Regression coefficient predicting idea implementation scores from change in AFC.
- p. 31 ✓ “Specifically, holding constant all other covariates, the increase in AFC by 0.1 is associated with a 0.713 increase in idea implementation scores compared to the control group.” — Point estimate of idea implementation increase given a 0.1 unit increase in AFC.
- p. 31 ✓ “The coefficient for this interaction term is negative and significant (b = –1.135; SE = 0.496; p-value = 0.022; CI95[–2.107, –0.163]).” — Coefficient for the interaction between treatment group and network constraint.
- p. 32 ✓ “Specifically, a one standard deviation (SD) decrease in Network Constraint corresponds to a 0.351 (= 1.135 × 0.309) increase in the idea implementation score.” — Interpretation of the interaction term effect size for network constraint.
- p. 32 ✓ “In the same model, the use of ChatGPT Enterprise is associated with a 0.518 increase in the score compared to the control group, as indicated by the coefficient for Treatment Group.” — Effect size of the treatment group in the moderation model.
- p. 32 ✓ “Using stratified random sampling, we selected 25 employees for in-depth interviews: 10 from the high-score group, 8 from the medium, and 7 from the low.” — Sample breakdown for qualitative interviews.
- p. 36 ✓ “As reported in Model 1 of Table 7, the coefficient for Treatment Group is positive and highly significant (b = 0.043; SE = 0.011; p < 0.001; 95% CI [0.021, 0.065]).” — Effect of the treatment group on perceived relevance score.
- p. 37 ✓ “Among the treatment-group employees, 116 respondents (85.9%) reported that they did not use any generative AI tools other than ChatGPT Enterprise for work during the treatment period.” — Proportion of the treatment group not using other AI tools.
- p. 38 ✓ “37 the control group (81.1%) reported not using any AI tools at all over the same period” — Proportion of the control group not using any AI tools.

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Change in Idea Implementation Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T5_M2 | main | Table 5, col Model 2, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences with controls. |  |  |  |  |  |  | 262 | 0.841* | 0.841 | regression_coefficient |  | 0.415 | [0.028, 1.654] | 0.043 | * |  |  | p. 52 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| \| 0.841* \| 0.328* \| \| 0.092*** \| 0.518*” | p. 29 ✓ “coefficient on Treatment Group is positive and statistically significant (b = 0.841; SE = 0.415; pvalue = 0.043; CI95[0.028, 1.654” |
| E1_T5_M3 | supporting | Table 5, col Model 3, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences with controls and mediator. |  |  |  |  |  |  | 262 | 0.328* | 0.328 | regression_coefficient |  | 0.152 |  |  | * |  |  | p. 52 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| \| 0.841* \| 0.328* \| \| 0.092*** \| 0.518*” |  |
| E1_F1_Direct | robustness | Figure 1, row Direct Effect (X -> Y) | Bootstrapping analysis direct effect. |  |  |  |  |  |  |  | 0.198* | 0.198 | regression_coefficient |  | 0.079 | [0.043, 0.353] | 0.012 | * |  |  | p. 29 ✓ “Direct Effect (X -> Y): 0.198*” | p. 29 ✓ “The direct effect of Treatment Group on the change (Δ) in idea implementation performance remained positive and significant (β = 0.198, SE = 0.079, p = 0.012, 95% CI[0.043, 0.353]).” |

*Why E1_T5_M2 is the main estimate:* Main diff-in-diff specification testing H1.

### E2 — In T1, T1 versus C on Change in Idea Implementation Performance, by network constraint.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T5_M6 | main | Table 5, col Model 6, row Treatment Group × Network Constraint | Difference-in-differences with interaction term. |  |  |  |  |  |  | 262 | -1.135** | -1.135 | interaction |  | 0.496 | [-2.107, -0.163] | 0.022 | ** |  |  | p. 52 ✓ “Treatment Group × Network Constraint \| \| \| \| \| \| -1.135**” | p. 31 ✓ “The coefficient for this interaction term is negative and significant (b = –1.135; SE = 0.496; p-value = 0.022; CI95[–2.107, –0.163]).” |

*Why E2_T5_M6 is the main estimate:* Main test of H3 interaction.

### E3 — In T1, T1 versus C on Change in Attention from Colleagues (AFC), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T5_M5 | main | Table 5, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences with controls. |  |  |  |  |  |  | 262 | 0.092*** | 0.092 | regression_coefficient |  | 0.021 |  |  | *** |  |  | p. 52 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| \| 0.841* \| 0.328* \| \| 0.092*** \| 0.518*” | p. 31 ✓ “Specifically, holding constant all other covariates, the use of ChatGPT Enterprise is associated with a 0.092 increase in AFC scores compared to the control group.” |
| E3_F1_Indirect | robustness | Figure 1, row Indirect Effect (X -> M) | Bootstrapping analysis. |  |  |  |  |  |  |  | 0.097** | 0.097 | regression_coefficient |  | 0.035 | [0.028, 0.166] | 0.006 | ** |  |  | p. 29 ✓ “indirect effect was 0.068 (= 0.097” | p. 29 ✓ “assignment to the treatment group was positively associated with change (Δ) in AFC (β = 0.097, SE = 0.035, p = 0.006, 95% CI[0.028, 0.166])” |
| E3_T7_M4 | robustness | Table 7, col Model 4, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences controlling for other AI tools. |  |  |  |  |  |  | 262 | 0.090*** | 0.09 | regression_coefficient |  | 0.024 |  |  | *** |  |  | p. 54 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| 0.043*** \| \| \| 0.090*** \| 0.097” |  |

*Why E3_T5_M5 is the main estimate:* Main test of the first stage of mediation.

### E4 — In T1, T1 versus T1_pre on Attention from Colleagues (AFC), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_text | main | text | Paired t-test. |  |  |  |  |  |  | 135 |  |  | mean_difference |  |  |  | 0.008 |  | t = 2.328 |  | p. 30 ✓ “In contrast, the treatment group (right panel) exhibited a significant increase in attention received following adoption of ChatGPT Enterprise (t = 2.328, df = 134, p = 0.008).” |  |

*Why E4_text is the main estimate:* T-test of pre-post difference in treatment group.

### E5 — In T1, C versus C_pre on Attention from Colleagues (AFC), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_text | main | text | Paired t-test. |  |  |  |  |  |  | 127 |  |  | mean_difference |  |  |  | 0.907 |  | t = 0.114 |  | p. 30 ✓ “For the control group (left panel), there was no significant change in attention between the pre- and treatment periods (t = 0.114, df = 126, p = 0.907).” |  |

*Why E5_text is the main estimate:* T-test of pre-post difference in control group.

### E6 — In T1, T1 versus C on Change in Perception of Relevance (POR), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T7_M1 | main | Table 7, col Model 1, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences with controls. |  |  |  |  |  |  | 262 | 0.043*** | 0.043 | regression_coefficient |  | 0.011 | [0.021, 0.065] |  | *** |  |  | p. 54 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| 0.043*** \| \| \| 0.090*** \| 0.097” | p. 36 ✓ “As reported in Model 1 of Table 7, the coefficient for Treatment Group is positive and highly significant (b = 0.043; SE = 0.011; p < 0.001; 95% CI [0.021, 0.065]).” |

*Why E6_T7_M1 is the main estimate:* Main test of treatment effect on perceived relevance.

### E7 — In T1, T1 versus C on Change in Perception of Relevance (POR), for more versus less frequent users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T7_M2 | main | Table 7, col Model 2, row Frequency of Generative AI Use for Communication | Regression within treatment group. |  |  |  |  |  |  | 135 | 0.133** | 0.133 | regression_coefficient |  | 0.051 |  |  | ** |  |  | p. 54 ✓ “Frequency of Generative AI Use for Communication \| \| 0.133** \| 0.126* \| \|” |  |

*Why E7_T7_M2 is the main estimate:* Test of frequency of use on relevance.

### E8 — In T1, T1 versus C on Change in Attention from Colleagues (AFC), for more versus less frequent users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T7_M3 | main | Table 7, col Model 3, row Frequency of Generative AI Use for Communication | Regression within treatment group. |  |  |  |  |  |  | 135 | 0.126* | 0.126 | regression_coefficient |  | 0.057 |  |  | * |  |  | p. 54 ✓ “Frequency of Generative AI Use for Communication \| \| 0.133** \| 0.126* \| \|” |  |

*Why E8_T7_M3 is the main estimate:* Test of frequency of use on attention.

### E9 — In T1, T1 versus C on Change in Idea Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T7_M5 | main | Table 7, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) | Difference-in-differences with controls. |  |  |  |  |  |  | 262 | 0.097 | 0.097 | regression_coefficient |  | 0.101 |  |  |  |  |  | p. 54 ✓ “Treatment Group (1 = GenAI Adoption; 0 = No GenAI) \| 0.043*** \| \| \| 0.090*** \| 0.097” |  |

*Why E9_T7_M5 is the main estimate:* Falsification test on idea generation.

### E10 — In T1, T1 versus C on Change in Attention from Colleagues (AFC), for other AI tool users versus non-users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T7_M4 | main | Table 7, col Model 4, row Other AI Tool Use | Difference-in-differences controlling for other AI tools. |  |  |  |  |  |  | 262 | 0.006 | 0.006 | regression_coefficient |  | 0.008 |  |  |  |  |  | p. 54 ✓ “Other AI Tool Use \| \| \| \| 0.006 \|” |  |

*Why E10_T7_M4 is the main estimate:* Control check for other AI tools.

### Effect estimates in the exhibits that belong to no estimand

- Figure 1, Indirect Effect (M -> Y): 0.702*: Effect of the mediator (attention) on the outcome (idea implementation performance).
- Table 5, Model 3, row Change in AFC (coefficient 7.125***): Effect of change in attention on change in idea implementation.
- Table 5, Model 6, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) (coefficient 0.518*): Main effect of treatment when network constraint is zero.
- text, p. 31: 23.5% increase in AFC: Percentage effect of treatment on attention.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data", "worker_household_survey", "private_admin_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 16 ✓) |
| period_start_month | 4 |
| period_end_year | 2024 (p. 18 ✓) |
| period_end_month | 9 |
| sample_size | 262 (p. 18 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 22 ✓) |
| focus_topic | "other" [proposed: idea implementation] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study evaluates a firm-wide field experiment using a difference-in-differences approach to assess whether generative AI assists in implementing innovation ideas by gaining coworkers' attention." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Implementing ideas into products, services, or processes" |
| task_label | "persuasion_negotiation" (p. 23 ✓) |
| soc_major_group | "not_applicable" (p. 22 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Employees generated and implemented innovations. The AI tool was used to help them communicate and secure buy-in for their implementation efforts." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "knowledge workers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 127 (p. 17 ✓) |
| arm_description | "Did not use ChatGPT Enterprise" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "knowledge workers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 135 (p. 17 ✓) |
| arm_description | "Access to and use of ChatGPT Enterprise for communication purposes" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Enterprise" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group in the pre-treatment period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 17 ✓) |
| sample_population | "knowledge workers" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 127 (p. 29 ✓) |
| arm_description | "Baseline period with no ChatGPT Enterprise" (p. 17 ✓) |
| arm_notes | "Number matches the final observed panel members in the control group." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Treatment group in the pre-treatment period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 17 ✓) |
| sample_population | "knowledge workers" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 135 (p. 29 ✓) |
| arm_description | "Baseline period with no ChatGPT Enterprise" (p. 17 ✓) |
| arm_notes | "Number matches the final observed panel members in the treatment group." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 24 result row(s) (10 reference-arm rows, 20 marked main). Quotes found: 97/97.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Change in Idea Implementation Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 2, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Idea Implementation Performance | full sample |  | main | ✓ |  |  |  | 0.841* | 0.415 | * | Table 5, col Model 2, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Idea Implementation Performance | full sample |  | supporting |  |  |  |  | 0.328* | 0.152 | * | Table 5, col Model 3, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Idea Implementation Performance | full sample |  | robustness |  |  |  |  | 0.198* | 0.079 | * | Figure 1, row Direct Effect (X -> Y) |
| T1 | C |  | Change in Idea Implementation Performance | by network constraint |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 6, row Treatment Group × Network Constraint |
| T1 | T1 | C | Change in Idea Implementation Performance | by network constraint |  | main | ✓ |  |  |  | -1.135** | 0.496 | ** | Table 5, col Model 6, row Treatment Group × Network Constraint |
| T1 | C |  | Change in Attention from Colleagues (AFC) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Attention from Colleagues (AFC) | full sample |  | main | ✓ |  |  |  | 0.092*** | 0.021 | *** | Table 5, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Attention from Colleagues (AFC) | full sample |  | robustness |  |  |  |  | 0.097** | 0.035 | ** | Figure 1, row Indirect Effect (X -> M) |
| T1 | T1 | C | Change in Attention from Colleagues (AFC) | full sample |  | robustness |  |  |  |  | 0.090*** | 0.024 | *** | Table 7, col Model 4, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | C3 |  | Attention from Colleagues (AFC) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Attention from Colleagues (AFC) | full sample |  | main | ✓ |  |  |  |  |  | 0.008 | text |
| T1 | C2 |  | Attention from Colleagues (AFC) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C | C2 | Attention from Colleagues (AFC) | full sample |  | main | ✓ |  |  |  |  |  | 0.907 | text |
| T1 | C |  | Change in Perception of Relevance (POR) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Model 1, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Perception of Relevance (POR) | full sample |  | main | ✓ |  |  |  | 0.043*** | 0.011 | *** | Table 7, col Model 1, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | C |  | Change in Perception of Relevance (POR) | more versus less frequent users |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Model 2, row Frequency of Generative AI Use for Communication |
| T1 | T1 | C | Change in Perception of Relevance (POR) | more versus less frequent users |  | main | ✓ |  |  |  | 0.133** | 0.051 | ** | Table 7, col Model 2, row Frequency of Generative AI Use for Communication |
| T1 | C |  | Change in Attention from Colleagues (AFC) | more versus less frequent users |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Model 3, row Frequency of Generative AI Use for Communication |
| T1 | T1 | C | Change in Attention from Colleagues (AFC) | more versus less frequent users |  | main | ✓ |  |  |  | 0.126* | 0.057 | * | Table 7, col Model 3, row Frequency of Generative AI Use for Communication |
| T1 | C |  | Change in Idea Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | T1 | C | Change in Idea Performance | full sample |  | main | ✓ |  |  |  | 0.097 | 0.101 |  | Table 7, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI) |
| T1 | C |  | Change in Attention from Colleagues (AFC) | other AI tool users versus non-users |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Model 4, row Other AI Tool Use |
| T1 | T1 | C | Change in Attention from Colleagues (AFC) | other AI tool users versus non-users |  | main | ✓ |  |  |  | 0.006 | 0.008 |  | Table 7, col Model 4, row Other AI Tool Use |

### Checks: 4 failing, 59 warnings

- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 127 does not appear in its quote
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 135 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 524 exceeds sample_size 262
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 262 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 127 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.101 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 262 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `estimates[E1_T5_M2]` number_not_in_source_row: ci_low = 0.028 is not in the cited row “Treatment Group (1 = GenAI Adoption; 0 = No GenAI)” nor its SE row
- **warn** `estimates[E1_T5_M2]` number_not_in_source_row: ci_high = 1.654 is not in the cited row “Treatment Group (1 = GenAI Adoption; 0 = No GenAI)” nor its SE row
- **warn** `estimates[E1_T5_M2]` number_not_in_source_row: p_value = 0.043 is not in the cited row “Treatment Group (1 = GenAI Adoption; 0 = No GenAI)” nor its SE row
- **warn** `estimates[E2_T5_M6]` number_not_in_source_row: ci_low = -2.107 is not in the cited row “Treatment Group × Network Constraint” nor its SE row
- **warn** `estimates[E2_T5_M6]` number_not_in_source_row: ci_high = -0.163 is not in the cited row “Treatment Group × Network Constraint” nor its SE row
- **warn** `estimates[E2_T5_M6]` number_not_in_source_row: p_value = 0.022 is not in the cited row “Treatment Group × Network Constraint” nor its SE row
- **warn** `estimates[E6_T7_M1]` number_not_in_source_row: ci_low = 0.021 is not in the cited row “Treatment Group (1 = GenAI Adoption; 0 = No GenAI)” nor its SE row
- **warn** `estimates[E6_T7_M1]` number_not_in_source_row: ci_high = 0.065 is not in the cited row “Treatment Group (1 = GenAI Adoption; 0 = No GenAI)” nor its SE row
- **warn** `exhibits[Table 5].panels[0].rows[0]` exhibit_row_unreferenced: row “Alter Firm Tenure” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Alter Job Ranks” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “Alter Education Level” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “Firm Tenure” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “Job Ranks” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[10]` exhibit_row_unreferenced: row “Education Level” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[12]` exhibit_row_unreferenced: row “Number of Work Colleagues” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[14]` exhibit_row_unreferenced: row “Functional Diversity” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[16]` exhibit_row_unreferenced: row “Network Constraint” of Table 5 carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[20]` exhibit_row_unreferenced: row “Change in AFC” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Model 1” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[4]` exhibit_column_unreferenced: column “Model 4” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].rows[0]` exhibit_row_unreferenced: row “Alter Firm Tenure” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Alter Job Ranks” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[4]` exhibit_row_unreferenced: row “Alter Education Level” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[6]` exhibit_row_unreferenced: row “Firm Tenure” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[8]` exhibit_row_unreferenced: row “Job Ranks” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[10]` exhibit_row_unreferenced: row “Education Level” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[12]` exhibit_row_unreferenced: row “Number of Work Colleagues” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[14]` exhibit_row_unreferenced: row “Functional Diversity” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[16]` exhibit_row_unreferenced: row “Network Constraint” of Table 7 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **warn** `estimates[E2_T5_M6]` stars_se_inconsistent: ** (p < 0.01) but effect/se implies p between 0.0227 and 0.0231

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 5 of 5
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 14 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data', 'private_admin_data', 'worker_household_survey') (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].soc_major_group`: '15' by 2 of 3 readings; also not_applicable (1)
