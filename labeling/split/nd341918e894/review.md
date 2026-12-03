# Split extraction, a trial — Coding Alone? AI-Assisted Software Work and the Decoupling of Productivity from Public Knowledge-Infrastructure Participation (nd341918e894)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 126,739 input and 107,010 output tokens, about $1.54. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Panel analysis of freelance developers | Observational panel study analyzing the activity of roughly 38,000 freelance developers on GitHub between 2019 and 2025, tracking their productivity and social connectivity. | freelance developers on GitHub | p. 2 ✓ “Using roughly 38,000 freelance developers observed quarterly on GitHub from 2019 to 2025, we estimate within-person changes in the association between a Productivity Index... and a Social Connectivity Index” |
| T2 | Survey subsample of developers | A survey of a subsample of the developers from the main panel, capturing self-reported AI adoption dates, usage intensity, and changes in help-seeking behavior. | survey respondents from the freelance developer panel | p. 17 ✓ “We draw a stratified random sample from the identified panel rather than from social media... 237 developers completed the survey and provided valid GitHub usernames” |
| T3 | Employee comparison | A supplementary analysis comparing the productivity-infrastructure decoupling among organizationally embedded developers (employees) rather than freelancers. | organizationally embedded developers | p. 22 ✓ “A supplementary employee comparison yields β2 = −0.072 (SE = 0.006): negative and significant, but roughly half the freelancer magnitude.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-AI baseline | Behavior prior to the general availability of AI coding tools | freelance developers on GitHub | 38000 | p. 2 ✓ “Using roughly 38,000 freelance developers observed quarterly on GitHub from 2019 to 2025” | p. 12 ✓ “The descriptive pre/post table uses the local 2021-Q1–2022-Q1 period as the immediate pre-AI baseline” |
| T1 | T1 |  |  | Post-AI availability | Availability of generative AI coding tools (Copilot GA and subsequent models) | freelance developers on GitHub | 38000 | p. 15 ✓ “Unique developers ~38,000” | p. 11 ✓ “Postt is a binary indicator equal to one from 2022-Q2 onward” |
| C2 | T2 | yes | no_ai_prior | Pre-adoption baseline | Behavior prior to each individual's self-reported adoption of AI coding tools | survey respondents from the freelance developer panel | 237 | p. 17 ✓ “237 developers completed the survey and provided valid GitHub usernames that matched the panel” | p. 18 ✓ “Pre-adoption coefficients cluster near zero; post-adoption coefficients turn negative and strengthen over subsequent quarters.” |
| T2 | T2 |  |  | Post-adoption | Behavior after the individual's self-reported adoption quarter of AI tools | survey respondents from the freelance developer panel | 237 | p. 17 ✓ “237 developers completed the survey and provided valid GitHub usernames” | p. 10 ✓ “Postindividual,it... Binary: 1 if ≥ developer i’s self-reported AI adoption quarter” |
| C3 | T3 | yes | no_ai_prior | Employee Pre-AI baseline | Behavior of employees prior to AI tool availability | organizationally embedded developers |  |  | p. 22 ✓ “Organizational settings form the natural boundary case.” |
| T3 | T3 |  |  | Employee Post-AI availability | Behavior of employees after AI tool availability | organizationally embedded developers |  |  | p. 22 ✓ “A supplementary employee comparison yields β2 = −0.072 (SE = 0.006): negative and significant” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | standard deviations | down | behaviour |  | other | worker | Estimated within-person changes in the association between standard deviations of a Productivity Index and a Social Connectivity Index | p. 9 ✗ “The primary measure, SCIoutgoing, is a within-person z-scored composite of three outgoing interaction types: @-mentions sent to other developers, code reviews given on others’ pull requests, and issue comments” |
| O2 | Regression interaction coefficient using PImerged | standard deviations | down | behaviour |  | other | worker | Estimated using PImerged, which retains only merged pull requests, interacting with the Post indicator | p. 9 ✓ “A secondary specification, PImerged, retains only merged pull requests, a measure that requires human review and is therefore more resistant to inflation by AI-generated code.” |
| O3 | Regression interaction coefficient using SCIfull | standard deviations | down | behaviour |  | other | worker | Estimated using SCIfull, which includes incoming interactions and network structure variables | p. 10 ✓ “A robustness specification, SCIfull, adds incoming interactions and network structure variables (unique interaction partners, reciprocal ties).” |
| O4 | Regression interaction coefficient for Question-bearing comments | standard deviations | down | behaviour |  | other | worker | Estimated regression interaction on issue comments with question or help-seeking markers | p. 6 ✓ “Question-bearing comments are issue comments with question or help-seeking markers” |
| O5 | Regression interaction coefficient for Troubleshooting @-mentions | standard deviations | down | behaviour |  | other | worker | Estimated regression interaction on @-mentions in threads containing bug or error language | p. 6 ✓ “troubleshooting mentions are @-mentions in issue or pull-request threads containing bug, error, failure, or fix language” |
| O6 | Regression interaction coefficient for Code reviews given | standard deviations | down | behaviour |  | other | worker | Estimated regression interaction on code reviews given on others' pull requests | p. 5 ✓ “Code reviews given on others’ PRs... Captures participation in distributed evaluation; covers both routine and substantive judgment” |
| O7 | Regression interaction coefficient for Cross-domain contributions | standard deviations | down | behaviour |  | other | worker | Estimated regression interaction on contributions outside established language profile | p. 6 ✓ “cross-domain contributions are contributions outside a developer’s established repository or language profile” |
| O8 | Regression interaction coefficient for First-contact engagements | standard deviations | down | behaviour |  | other | worker | Estimated regression interaction on first-observed outgoing interactions with a previously unseen account | p. 6 ✓ “first-contact engagements are first-observed outgoing interactions with a previously unseen account in the public work graph” |
| O9 | Share of respondents reporting less help-seeking | percentage | down | subjective |  | secondary_outcome | worker | Self-reported survey response on a categorical scale | p. 18 ✓ “When asked whether their frequency of “asking other developers for help” had changed since adopting AI coding tools, 58.2 percent of respondents chose “somewhat less” or “much less.”” |
| O10 | Quarterly mean number of commits | count | up | performance | output_count | productivity_time | worker | Count of commits per person-quarter extracted from GitHub trace data | p. 15 ✓ “commits rise from a quarterly mean of 89.3 to 118.7, and merged pull requests from 12.1 to 14.9” |
| O11 | Quarterly mean number of merged pull requests | count | up | performance | output_count | productivity_time | worker | Count of merged pull requests per person-quarter | p. 15 ✓ “Merged PRs per quarter” |
| O12 | Quarterly mean number of code reviews given | count | down | behaviour |  | other | worker | Count of reviews given on others' pull requests per person-quarter | p. 15 ✓ “reviews given fall from 6.3 to 4.7 per quarter, issue comments on others’ repositories from 4.8 to 3.2” |
| O13 | Quarterly mean number of issue comments | count | down | behaviour |  | other | worker | Count of issue comments on others' repositories per person-quarter | p. 15 ✓ “Issue comments (others’ repos)” |
| O14 | Quarterly mean number of @-mentions sent | count | down | behaviour |  | other | worker | Count of @-mentions sent per person-quarter | p. 15 ✓ “and @-mentions sent from 8.1 to 5.9. The number of unique interaction partners per quarter drops from 7.4 to 5.6” |
| O15 | Quarterly mean number of unique interaction partners | count | down | behaviour |  | other | worker | Count of distinct accounts interacted with per person-quarter | p. 15 ✓ “Unique interaction partners” |
| O16 | Quarterly mean number of active days | days | up | behaviour |  | other | worker | Count of days with activity on GitHub per person-quarter | p. 15 ✓ “Active days per quarter” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 7, Figure 2 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index. | p. 15 ✓ “Table 7: Primary regression results: productivity–infrastructure decoupling.” |
| E_T1_O2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 7 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between merged PR Productivity Index and SCIoutgoing. | p. 9 ✓ “A secondary specification, PImerged, retains only merged pull requests, a measure that requires human review and is therefore more resistant to inflation” |
| E_T1_O3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 7 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and full Social Connectivity Index. | p. 10 ✓ “A robustness specification, SCIfull, adds incoming interactions and network structure variables” |
| E_T1_O4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 10 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Question-bearing comments. | p. 19 ✓ “Table 10: Decomposition of productivity–infrastructure decoupling by public exchange function.” |
| E_T1_O5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 10 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Troubleshooting @-mentions. | p. 19 ✓ “Troubleshooting @-mentions Attention routing for diagnosis Direct private support” |
| E_T1_O6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 10 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Code reviews given. | p. 19 ✓ “Code reviews given Public evaluation and quality governance Partial private support” |
| E_T1_O7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 10 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Cross-domain contributions. | p. 19 ✓ “Cross-domain contributions Boundary-crossing across problem spaces Socially contextual” |
| E_T1_O8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and First-contact engagements. | p. 19 ✓ “First-contact engagements New-tie formation Socially contextual” |
| E_T1_O1_Intensive | T1 | T1 vs C | O1 | intensive margin |  | ai_vs_no_ai |  | Table 7 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, for intensive margin. | p. 16 ✓ “Column 5 applies the Tier 2 activity decomposition and attributes about sixty-eight percent of the overall effect to the intensive margin.” |
| E_T1_O1_W1 | T1 | T1 vs C | O1 | full sample | 2022-Q2 to 2023-Q1 | ai_vs_no_ai |  | Figure 3 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2022-Q2 to 2023-Q1. | p. 14 ✓ “Figure 3: Sub-window robustness checks.” |
| E_T1_O1_W2 | T1 | T1 vs C | O1 | full sample | 2023-Q1 to 2024-Q1 | ai_vs_no_ai |  | Figure 3 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2023-Q1 to 2024-Q1. | p. 14 ✓ “Panel (b) reports within-person interaction estimates (β2) from three post-AI sub-windows: 2022-Q2–2023-Q1, 2023-Q1–2024-Q1, and 2024-Q1–2025-Q4.” |
| E_T1_O1_W3 | T1 | T1 vs C | O1 | full sample | 2024-Q1 to 2025-Q4 | ai_vs_no_ai |  | Figure 3 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2024-Q1 to 2025-Q4. | p. 14 ✓ “Points show estimates; horizontal bars show 95% confidence intervals.” |
| E_T1_O1_W4 | T1 | T1 vs C | O1 | full sample | window ending at 2025-Q2 | ai_vs_no_ai |  |  | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at window ending at 2025-Q2. | p. 9 ✓ “restricting the observation window to end at 2025-Q2, before any agentic AI tool reached general availability, yields substantively identical results” |
| E_T1_O1_km4 | T1 | T1 vs C | O1 | full sample | k = -4 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4. | p. 17 ✓ “Table 8: Event study coefficients around Copilot general availability (2022-Q2).” |
| E_T1_O1_km3 | T1 | T1 vs C | O1 | full sample | k = -3 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3. | p. 17 ✓ “Event study estimates of the PI–SCI coupling by relative quarter. The omitted reference period is k = −1.” |
| E_T1_O1_km2 | T1 | T1 vs C | O1 | full sample | k = -2 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2. | p. 12 ✓ “The event-time coefficients δk capture how the PI–SCI slope differs from the reference quarter at each relative quarter” |
| E_T1_O1_k0 | T1 | T1 vs C | O1 | full sample | k = 0 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0. | p. 16 ✓ “The onset at k = 0 is muted, with the effect becoming statistically significant only at k = +2 and substantively large by k = +4.” |
| E_T1_O1_kp1 | T1 | T1 vs C | O1 | full sample | k = +1 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +1. | p. 17 ✓ “Asterisks, where shown in the figure and accompanying event-study table, indicate significance levels” |
| E_T1_O1_kp2 | T1 | T1 vs C | O1 | full sample | k = +2 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +2. | p. 16 ✓ “with the effect becoming statistically significant only at k = +2 and substantively large by k = +4” |
| E_T1_O1_kp3 | T1 | T1 vs C | O1 | full sample | k = +3 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +3. | p. 17 ✓ “The orange shaded band in Panel (a) highlights the post-GA diffusion/adaptation path” |
| E_T1_O1_kp4 | T1 | T1 vs C | O1 | full sample | k = +4 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +4. | p. 16 ✓ “and substantively large by k = +4.” |
| E_T1_O1_kp5 | T1 | T1 vs C | O1 | full sample | k = +5 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +5. | p. 17 ✓ “and the green shaded band in Panel (b) marks the post-Claude 3.5 window.” |
| E_T1_O1_kp6 | T1 | T1 vs C | O1 | full sample | k = +6 | ai_vs_no_ai |  | Table 8, Figure 4 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +6. | p. 14 ✓ “Plots event study coefficients around Copilot general availability.” |
| E_T1_O10 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Commits per quarter. | p. 15 ✓ “Table 6: Descriptive statistics: Analytic window, pre- and post-AI periods.” |
| E_T1_O11 | T1 | T1 vs C | O11 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Merged PRs per quarter. | p. 15 ✓ “Pre-AI Mean (2021Q1–2022Q1) \| Pre-AI SD \| Post-AI Mean (2022Q2–2025Q4)” |
| E_T1_O12 | T1 | T1 vs C | O12 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Reviews given per quarter. | p. 15 ✓ “Reviews given per quarter” |
| E_T1_O13 | T1 | T1 vs C | O13 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Issue comments on others' repositories. | p. 15 ✓ “Issue comments (others’ repos)” |
| E_T1_O14 | T1 | T1 vs C | O14 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on @-mentions sent per quarter. | p. 15 ✓ “@-mentions sent per quarter” |
| E_T1_O15 | T1 | T1 vs C | O15 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Unique interaction partners. | p. 15 ✓ “Unique interaction partners” |
| E_T1_O16 | T1 | T1 vs C | O16 | full sample |  | pre_vs_post |  | Table 6 | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Active days per quarter. | p. 15 ✓ “Active days per quarter” |
| E_T2_O1 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  |  | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index. | p. 17 ✓ “In the survey subsample, individual AI adoption timing is aligned with the population pattern at a larger magnitude: β2 = −0.168” |
| E_T2_O1_dose | T2 | T2 vs C2 | O1 | heavy users vs light users |  | interaction |  |  | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, for heavy users vs light users. | p. 18 ✓ “The dose–response test adds a second triangulation check: the triple interaction is β3 = −0.057” |
| E_T2_O9 | T2 | T2 vs C2 | O9 | full sample |  | pre_vs_post |  |  | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Self-reported change in help-seeking frequency. | p. 18 ✓ “When asked whether their frequency of “asking other developers for help” had changed since adopting AI coding tools” |
| E_T2_O1_km4 | T2 | T2 vs C2 | O1 | full sample | k = -4 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4. | p. 18 ✓ “Table 9: Staggered event study: individual adoption dates (survey subsample, n = 237).” |
| E_T2_O1_km3 | T2 | T2 vs C2 | O1 | full sample | k = -3 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3. | p. 18 ✓ “Staggered event study estimates using individual AI adoption dates (survey subsample, n = 237).” |
| E_T2_O1_km2 | T2 | T2 vs C2 | O1 | full sample | k = -2 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2. | p. 18 ✓ “Pre-adoption coefficients cluster near zero; post-adoption coefficients turn negative and strengthen over subsequent quarters.” |
| E_T2_O1_k0 | T2 | T2 vs C2 | O1 | full sample | k = 0 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0. | p. 18 ✓ “The gray ribbon denotes IPW-corrected estimates; the pale-yellow pre-adoption shaded zone marks the ±0.10 SD TOST equivalence region.” |
| E_T2_O1_kp1 | T2 | T2 vs C2 | O1 | full sample | k = +1 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +1. | p. 18 ✓ “SD. Figure 5. Staggered event study estimates using individual AI adoption dates” |
| E_T2_O1_kp2 | T2 | T2 vs C2 | O1 | full sample | k = +2 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +2. | p. 18 ✓ “Relative Quarter \| δk \| SE \| 95% CI \| Pre-Trend TOST” |
| E_T2_O1_kp3 | T2 | T2 vs C2 | O1 | full sample | k = +3 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +3. | p. 18 ✓ “k = −4; k = −3; k = −2; k = −1 (ref.); k = 0; k = +1; k = +2; k = +3; k = +4; k = +5; k = +6” |
| E_T2_O1_kp4 | T2 | T2 vs C2 | O1 | full sample | k = +4 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +4. | p. 18 ✓ “Treatment onset is each developer’s self-reported AI adoption quarter.” |
| E_T2_O1_kp5 | T2 | T2 vs C2 | O1 | full sample | k = +5 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +5. | p. 18 ✓ “Pre-trend TOST equivalence bounds set at ±0.10 SD.” |
| E_T2_O1_kp6 | T2 | T2 vs C2 | O1 | full sample | k = +6 | ai_vs_no_ai |  | Table 9, Figure 5 | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +6. | p. 18 ✓ “k = +6 −0.183 *** 0.056 [−0.293, −0.073]” |
| E_T3_O1 | T3 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  |  | In Employee comparison, Employee Post-AI availability versus Employee Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index. | p. 22 ✓ “A supplementary employee comparison yields β2 = −0.072 (SE = 0.006): negative and significant” |

## b. The exhibits as printed

### Table 1 (p. 5) — Behavioral traces of public knowledge-infrastructure participation.

Cells found on the page: 0/0 (empty).

| GitHub Behavioral Trace | Knowledge-Infrastructure Function | Possible Cognitive-Social Role | Alternative Functions | Inferential Boundary |
|---|---|---|---|---|
| Question-bearing issue comments | Public problem articulation and knowledge seeking | Information retrieval, help-seeking | Coordination, community participation, status updating | Captures visible routing of a knowledge gap to peers; the private reason for asking is not observed |
| Code reviews given on others’ PRs | Public evaluation and quality governance | Evaluative judgment, mentoring | Signaling, relationship maintenance, project governance | Captures participation in distributed evaluation; covers both routine and substantive judgment |
| Troubleshooting @-mentions | Attention routing to relevant expertise | Diagnostic support, escalation | Accountability, coordination, notification | Captures recruitment of peer attention to a problem; cognitive dependence is not directly inferred |
| Cross-domain contributions | Boundary-crossing across problem spaces | Exposure to unfamiliar domains | Career building, opportunistic work, portfolio diversification | Captures public movement across domains; indicates potential exposure to unfamiliar problem spaces |
| First-contact engagements | New-tie formation in the public work graph | Network expansion, nonredundant exposure | Reputation building, client search, community onboarding | Captures creation of a new visible tie; durable relationship quality is not assessed |

### Table 2 (p. 8) — Freelancer classification: behavioral features and expected directions.

Cells found on the page: 14/14 (table_cells).

| Dimension | Feature | Description | Expected Direction |
|---|---|---|---|
| Temporal | A1: Work hour entropy | Shannon entropy of commit hour distribution | Higher for freelancers |
| Temporal | A2: Weekend ratio | Proportion of commits on weekends | Higher for freelancers |
| Temporal | A3: Timezone drift count | Number of distinct timezone shifts per year | Higher for freelancers |
| Temporal | A4: Timezone drift magnitude | Average hours shifted per drift event | Higher for freelancers |
| Temporal | A5: Session regularity CV | Coefficient of variation in inter-session intervals | Higher for freelancers |
| Project | B1: Median repo tenure | Median months contributing to each repository | Lower for freelancers |
| Project | B2: Repo tenure CV | Variability in repository engagement duration | Higher for freelancers |
| Project | B3: Tech stack breadth | Number of distinct primary languages across repos | Higher for freelancers |
| Project | B4: Burstiness | Goh–Barabasi index (Goh & Barabasi, 2008) of commit timing | Higher for freelancers |
| Project | B5: Multi-project day ratio | Proportion of active days with commits to 2+ repos | Higher for freelancers |
| Identity | D1: Profile completeness | Composite of bio, location, website, company fields | Higher for freelancers |
| Identity | D2: Has portfolio | Binary indicator for portfolio/personal site link | Higher for freelancers |

### Table 3 (p. 8) — Freelancer classifier: validation criteria and observed diagnostics.

Cells found on the page: 7/7 (table_cells).

| Diagnostic | Planned Criterion | Observed Diagnostic |
|---|---|---|
| Hold-out supervised performance | AUC > 0.85; F1 > 0.75; precision and recall examined | AUC = 0.893; F1 = 0.791; precision = 0.812; recall = 0.772; accuracy = 0.843 on a stratified 20% hold-out split of seed-labeled accounts |
| Enterprise false-positive check | False-positive rate below five percent among known corporate accounts | Observed false-positive rate = 3.1% among 18,425 held-out corporate accounts |
| Upwork/Fiverr cross-reference | Recall above 0.80 among externally matched freelance profiles | Among 1487 GitHub accounts matched to public Upwork or Fiverr profiles, 82.6% were classified as freelancers at Pr(freelancer) ≥ 0.5 |
| Stack Overflow self-report cross-check | Agreement with available self-reported employment status | Among 2341 Stack Overflow accounts linkable to GitHub through user-supplied profile URLs and carrying Developer Survey employment self-reports, classifier–self-report agreement = 82.4% (Cohen’s κ = 0.68) |
| Threshold sensitivity | Main result should not depend on one classification cutoff | β2 = −0.131 at Pr(freelancer) ≥ 0.3, −0.138 at Pr(freelancer) ≥ 0.5, and −0.144 at Pr(freelancer) ≥ 0.7; all exceed the SESOI |

*Notes:* Note. These diagnostics indicate that the classifier met the planned validation thresholds, but classification error remains an explicit limitation. The Stack Overflow cross-check uses only users who voluntarily exposed a GitHub URL or username in their public Stack Overflow profile, so it functions as an external validation subset rather than a population frame. The classifier is therefore treated as a transparent sampling device with threshold sensitivity, not as error-free ground truth. Threshold variants address dependence on a single cutoff; they do not rule out systematic or time-varying misclassification, such as post-2022 changes in how employee, contractor, or freelancer identities are presented on GitHub.

### Table 4 (p. 10) — Variable definitions and analytical specifications.

Cells found on the page: 2/2 (table_cells).

| Variable | Specification | Components | Analytical Role |
|---|---|---|---|
| PIfull | Primary | Commits, merged PRs, code volume, repos contributed to (within-person z-scored, equal weight) | Primary DV interaction term |
| PImerged | Robustness | Merged PRs only (within-person z-scored) | AI inflation check |
| SCIoutgoing | Primary | @-mentions sent, reviews given, issue comments to others’ repos (within-person z-scored) | Primary DV |
| SCIfull | Robustness | SCIoutgoing + incoming interactions + network structure | Broader construct check |
| Postt | Primary | Binary: 1 if ≥ 2022-Q2 (Copilot GA) | Time indicator |
| Postindividual,it | Survey subsample | Binary: 1 if ≥ developer i’s self-reported AI adoption quarter | Staggered adoption indicator |
| Active days | Control | log(active_daysit) | Activity-level confound |
| AIExposuret | Continuous variant | Industry-level AI coding tool penetration rate | Gradual treatment |

### Table 5 (p. 13) — Specification curve dimensions and analytical variants.

Cells found on the page: 11/11 (table_cells).

| Dimension | Variations | No. of Variants |
|---|---|---|
| Productivity measure | PIfull, PImerged | 2 |
| Social connectivity measure | SCIoutgoing, SCIfull | 2 |
| Activity confound approach | Tier 1 (explicit control), Tier 2 (margin decomposition) | 2 |
| Classifier threshold | Pr (freelancer) ≥ 0.3, Pr(freelancer) ≥ 0.5, Pr(freelancer) ≥ 0.7 | 3 |
| Time window | Analytic (2021–2025), Full (2019–2025) | 2 |
| Post definition | Binary Copilot GA, Binary ChatGPT, Continuous AIExposure | 3 |
| Panel structure | Balanced, Full (unbalanced) | 2 |
| Total unique specifications |  | 288 |

### Table 6 (p. 15) — Descriptive statistics: Analytic window, pre- and post-AI periods.

Cells found on the page: 50/50 (table_cells).

| Variable | Pre-AI Mean (2021Q1–2022Q1) | Pre-AI SD | Post-AI Mean (2022Q2–2025Q4) | Post-AI SD |
|---|---|---|---|---|
| PIfull(within-personz) | 0.000 | 1.000 | 0.187 | 1.084 |
| PImerged(within-personz) | 0.000 | 1.000 | 0.098 | 1.031 |
| SCIoutgoing(within-personz) | 0.000 | 1.000 | −0.142 | 0.962 |
| SCIfull(within-personz) | 0.000 | 1.000 | −0.091 | 0.978 |
| Active days per quarter | 28.4 | 18.7 | 31.2 | 19.3 |
| Commits per quarter | 89.3 | 112.6 | 118.7 | 141.2 |
| Merged PRs per quarter | 12.1 | 16.8 | 14.9 | 19.4 |
| Reviews given per quarter | 6.3 | 9.1 | 4.7 | 7.8 |
| Issue comments (others’ repos) | 4.8 | 7.2 | 3.2 | 5.9 |
| @-mentions sent per quarter | 8.1 | 11.4 | 5.9 | 9.6 |
| Unique interaction partners | 7.4 | 6.8 | 5.6 | 5.9 |
| ρ(PIfull, SCIoutgoing) | 0.34 | — | 0.19 | — |
| Observations (person-quarters) | ∼190,000 |  | ∼570,000 |  |
| Unique developers | ∼38,000 |  | ∼38,000 |  |

### Table 7 (p. 15) — Primary regression results: productivity–infrastructure decoupling.

Cells found on the page: 38/38 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Baseline | PI full×Post | PI merged×Post | SCI full | Tier 2 Intensive |
| PIit | 0.247 *** | 0.312 *** | 0.284 *** | 0.273 *** | 0.298 *** |
| PIit (SE) | (0.007) | (0.009) | (0.010) | (0.008) | (0.010) |
| PIit ×Postt | — | −0.138 *** | −0.091 *** | −0.112 *** | −0.094 *** |
| PIit ×Postt (SE) |  | (0.009) | (0.011) | (0.010) | (0.012) |
| log(active_daysit) | 0.184 *** | 0.179 *** | 0.181 *** | 0.193 *** | — |
| log(active_daysit) (SE) | (0.005) | (0.005) | (0.005) | (0.005) |  |
| Developer FE | Yes | Yes | Yes | Yes | Yes |
| Quarter FE | Yes | Yes | Yes | Yes | Yes |
| Observations | ∼1,080,000 | ∼1,080,000 | ∼1,080,000 | ∼1,080,000 | ∼764,000 |
| R2 (within) | 0.089 | 0.094 | 0.087 | 0.091 | 0.082 |
| DV | SCI-out | SCI-out | SCI-out | SCI-full | SCI-out |
| PI measure | PI full | PIfull | PImerged | PIfull | PIfull |

*Notes:* Note. *** p < 0.001. Standard errors clustered at the developer level in parentheses. All specifications include developer and quarter fixed effects.

### Table 8 (p. 17) — Event study coefficients around Copilot general availability (2022-Q2).

Cells found on the page: 41/41 (table_cells).

| Relative Quarter | δk | SE | 95% CI | TOST Equivalence |
|---|---|---|---|---|
| k = −4 | 0.008 | 0.013 | [−0.017, 0.033 ] | Equivalent |
| k = −3 | −0.011 | 0.012 | [−0.035, 0.013 ] | Equivalent |
| k = −2 | 0.018 | 0.013 | [−0.007, 0.043 ] | Equivalent |
| k = −1 (ref.) | — | — | — |  |
| k = 0 | −0.014 | 0.012 | [−0.037, 0.009 ] | — |
| k = +1 | −0.031 ** | 0.014 | [−0.058, −0.004] | — |
| k = +2 | −0.058 *** | 0.016 | [−0.089, −0.027] | — |
| k = +3 | −0.087 *** | 0.018 | [−0.122, −0.052] | — |
| k = +4 | −0.104 *** | 0.020 | [−0.143, −0.065] | — |
| k = +5 | −0.119 *** | 0.022 | [−0.162, −0.076] | — |
| k = +6 | −0.131 *** | 0.024 | [−0.178, −0.084] | — |

*Notes:* Note. ** p < 0.01; *** p < 0.001. Pre-trend TOST equivalence bounds set at±0.10 SD. k = −1 is the reference period.

### Table 9 (p. 18) — Staggered event study: individual adoption dates (survey subsample, n = 237).

Cells found on the page: 41/41 (table_cells).

| Relative Quarter | δk | SE | 95% CI | Pre-Trend TOST |
|---|---|---|---|---|
| k = −4 | 0.019 | 0.034 | [−0.048, 0.086 ] | Equivalent |
| k = −3 | −0.024 | 0.031 | [−0.085, 0.037 ] | Equivalent |
| k = −2 | 0.038 | 0.033 | [−0.027, 0.103 ] | Equivalent |
| k = −1 (ref.) | — | — | — |  |
| k = 0 | −0.028 | 0.032 | [−0.091, 0.035 ] | — |
| k = +1 | −0.064 † | 0.035 | [−0.133, 0.005 ] | — |
| k = +2 | −0.103 ** | 0.038 | [−0.178, −0.028] | — |
| k = +3 | −0.139 *** | 0.041 | [−0.219, −0.059] | — |
| k = +4 | −0.161 *** | 0.046 | [−0.251, −0.071] | — |
| k = +5 | −0.174 *** | 0.051 | [−0.274, −0.074] | — |
| k = +6 | −0.183 *** | 0.056 | [−0.293, −0.073] | — |

*Notes:* Note. † p < 0.10; ** p < 0.01; *** p < 0.001. Treatment onset is each developer’s self-reported AI adoption quarter. Pre-trend TOST equivalence bounds set at ±0.10 SD.

### Table 10 (p. 19) — Decomposition of productivity–infrastructure decoupling by public exchange function.

Cells found on the page: 20/20 (table_cells).

| Interaction Type | Public Exchange Function | AI Support Pathway | Pre-AI | Post-AI | ∆% | β2 |
|---|---|---|---|---|---|---|
| Question-bearing comments | Public knowledge seeking | Direct private support | 2.14 | 1.22 | −43.0% | −0.098 |
| Troubleshooting @-mentions | Attention routing for diagnosis | Direct private support | 3.47 | 2.18 | −37.2% | −0.091 |
| Code reviews given | Public evaluation and quality governance | Partial private support | 6.31 | 4.68 | −25.8% | −0.083 |
| Cross-domain contributions | Boundary-crossing across problem spaces | Socially contextual | 1.83 | 1.51 | −17.5% | −0.042 |
| First-contact engagements | New-tie formation | Socially contextual | 2.87 | 2.34 | −18.5% | −0.047 |

*Notes:* Note. Public exchange function labels follow the mapping established in Section 2.4. “Direct private support” indicates functions for which generative AI provides a relatively direct private-support pathway; “socially contextual” indicates functions that depend more heavily on contextual judgment, novel perspective, relationship formation, or serendipitous exposure. Among rows with β2 estimates, the mean absolute coefficient is 0.091 for direct/partial private-support interaction types and 0.045 for socially contextual interaction types. A separate external-platform diagnostic indicated a 14.5% decline in out-of-ecosystem interactions, but that measure lacks comparable pre/post GitHub component counts and β2 estimates, so it is treated as a diagnostic rather than as a decomposition row.

### Figure 1 (p. 13) — Three-layer analytical architecture. Layer 1 establishes the large-scale panel pattern through the primary specification, specification curve, and event study on the full panel (approximately 38,000 developers; 1.08M person-quarters). A bridge test assesses consistency between the full sample and the survey subsample. Layer 2 triangulates the interpretation with individual-level adoption evidence through staggered event study, dose–response gradient, and survey self-report (n = 237). Layer 3 decomposes the decline by interaction type and organizational context.

Shows the three-layer analytical architecture from large-scale panel to individual-level evidence to decomposition.

| label | value |
|---|---|
| developers in full panel | 38,000 |
| person-quarters in full panel | 1.08M |
| survey self-report (n) | 237 |

Numbers found on the page: 3/3.

### Figure 2 (p. 14) — Quarterly Pearson correlation between the Productivity Index and Social Connectivity Index, 2019-Q1 through 2025-Q4. SCI operationalizes visible participation in GitHub’s public-facing knowledge infrastructure. The vertical dashed line marks GitHub Copilot General Availability (2022-Q2); the shaded band indicates the pre-AI baseline range; the horizontal dotted line projects the pre-Copilot average for visual reference.

Shows the quarterly Pearson correlation between PI and SCI over time, highlighting Copilot General Availability.

### Figure 3 (p. 16) — Sub-window robustness checks. Panel ( a) reproduces the quarterly PI–SCI correlation trajectory for orientation. Panel (b) reports within-person interaction estimates (β2) from three post-AI sub-windows: 2022-Q2–2023-Q1, 2023-Q1–2024-Q1, and 2024-Q1–2025-Q4. Points show estimates; horizontal bars show 95% confidence intervals.

Shows correlation trajectory and within-person interaction estimates from three post-AI sub-windows.

### Figure 4 (p. 17) — Event study estimates of the PI–SCI coupling by relative quarter. The omitted reference period is k = −1. Pre-release coefficients remain near zero; post-release coefficients become increasingly negative over subsequent quarters. Asterisks, where shown in the figure and accompanying event-study table, indicate significance levels (* p < 0.05; ** p < 0.01), and n.s. indicates not significant. The orange shaded band in Panel (a) highlights the post-GA diffusion/adaptation path, and the green shaded band in Panel (b) marks the post-Claude 3.5 window.

Plots event study coefficients around Copilot general availability.

### Figure 5 (p. 18) — Staggered event study estimates using individual AI adoption dates (survey subsample, n = 237). Pre-adoption coefficients cluster near zero; post-adoption coefficients turn negative and strengthen over subsequent quarters. The gray ribbon denotes IPW-corrected estimates; the pale-yellow pre-adoption shaded zone marks the ±0.10 SD TOST equivalence region.

Shows staggered event study estimates using individual AI adoption dates.

| label | value |
|---|---|
| survey subsample (n) | 237 |

Numbers found on the page: 1/1.

### Numbers stated in the text

- p. 2 ✓ “Using roughly 38,000 freelance developers observed quarterly on GitHub from 2019 to 2025, we estimate within-person changes in the association between a Productivity Index (a within-person composite of commits, merged pull requests, code volume, and distinct repositories) and a Social Connectivity Index (an analogous composite of outgoing @-mentions, reviews given, and issue comments on others’ repositories).” — Sample size of freelance developers
- p. 2 ✓ “the productivity–infrastructure link weakens sharply after mid-2022; the timing coincides with major AI tool releases, and in a survey-linked subsample of 237 developers, it tracks each person’s self-reported adoption quarter rather than a shared calendar cutoff.” — Survey subsample size
- p. 8 ✓ “AUC = 0.893; F1 = 0.791; precision = 0.812; recall = 0.772; accuracy = 0.843 on a stratified 20% hold-out split of seed-labeled accounts” — Classifier hold-out performance metrics
- p. 8 ✓ “Observed false-positive rate = 3.1% among 18,425 held-out corporate accounts” — Classifier false-positive rate
- p. 8 ✓ “Among 1487 GitHub accounts matched to public Upwork or Fiverr profiles, 82.6% were classified as freelancers at Pr(freelancer) ≥ 0.5” — Classifier recall on external profiles
- p. 8 ✓ “Among 2341 Stack Overflow accounts linkable to GitHub through user-supplied profile URLs and carrying Developer Survey employment self-reports, classifier–self-report agreement = 82.4% (Cohen’s κ = 0.68)” — Classifier agreement with self-reports
- p. 8 ✓ “β2 = −0.131 at Pr(freelancer) ≥ 0.3, −0.138 at Pr(freelancer) ≥ 0.5, and −0.144 at Pr(freelancer) ≥ 0.7; all exceed the SESOI” — Sensitivity analysis of the main effect across classification thresholds
- p. 9 ✓ “As an additional robustness check, restricting the observation window to end at 2025-Q2, before any agentic AI tool reached general availability, yields substantively identical results (β2 = −0.134, SE = 0.010).” — Main effect size excluding agentic AI period
- p. 11 ✓ “In practical terms, the SESOI of 0.05 SD corresponds to approximately one to two fewer cross-repository interactions per developer per month: roughly the difference between publicly asking one additional question, reviewing one contribution, or routing one issue to a peer, and handling the same problem outside the public infrastructure.” — Interpretation of the Smallest Effect Size of Interest
- p. 14 ✓ “The quarterly Pearson correlation between PIfull and SCIoutgoing, computed across all freelance developers with at least ten active days in a given quarter, is stable between 2019 and early 2022, fluctuating in a narrow band between 0.31 and 0.36.” — Pre-AI baseline correlation between productivity and social connectivity
- p. 14 ✓ “Beginning in 2022-Q2, the correlation drops steeply, reaching 0.24 by 2024-Q4 and 0.14 by 2025-Q4—a decline of approximately 0.20 correlation units, or more than half of the pre-AI baseline.” — Post-AI drop in correlation
- p. 15 ✓ “Productive output increases across both periods (commits rise from a quarterly mean of 89.3 to 118.7, and merged pull requests from 12.1 to 14.9), while all three components of SCI decline: reviews given fall from 6.3 to 4.7 per quarter, issue comments on others’ repositories from 4.8 to 3.2, and @-mentions sent from 8.1 to 5.9.” — Descriptive changes in productivity and connectivity metrics
- p. 15 ✓ “The number of unique interaction partners per quarter drops from 7.4 to 5.6, a decline of roughly twenty-four percent.” — Decline in unique interaction partners
- p. 15 ✓ “The regression in Table 7 turns this descriptive pattern into a within-person estimate: the productivity–infrastructure coupling weakens by β2 = −0.138 standard deviations (SE = 0.009, p < 0.001) after Copilot’s general availability, reducing the pre-AI slope by about forty-four percent, well above the pre-specified SESOI of 0.05 SD.” — Primary interaction effect estimate
- p. 15 ✓ “Column 1 reports the baseline specification without the interaction term, confirming the expected positive PI–SCI association: a one-standard-deviation rise in within-person productivity is associated with a 0.247 SD rise in outgoing public infrastructure participation (β1), conditional on individual and quarter fixed effects plus the activity-level control.” — Baseline association between productivity and connectivity
- p. 16 ✓ “Column 3 replaces PIfull with PImerged, shrinking the interaction to β2 = −0.091 (SE = 0.011).” — Interaction effect using merged PRs only
- p. 16 ✓ “Column 4 swaps SCIfull in for SCIoutgoing and yields β2 = −0.112 (SE = 0.010).” — Interaction effect using full SCI
- p. 16 ✓ “Column 5 applies the Tier 2 activity decomposition and attributes about sixty-eight percent of the overall effect to the intensive margin.” — Proportion of effect attributed to intensive margin
- p. 16 ✓ “The specification curve analysis, spanning all 288 variants defined in Table 5, shows that 91.3% of specifications produce |β2| > SESOI, comfortably exceeding the eighty percent threshold.” — Robustness across specification curve variants
- p. 17 ✓ “In the survey subsample, individual AI adoption timing is aligned with the population pattern at a larger magnitude: β2 = −0.168 (SE = 0.038) on PI × Postindividual.” — Staggered event study effect size in survey subsample
- p. 17 ✓ “Of 2743 invitations sent, 237 developers completed the survey and provided valid GitHub usernames that matched the panel for a response rate of 8.6 percent, within the anticipated range.” — Survey response rate and subsample size
- p. 17 ✓ “The IPW-weighted primary specification on the 237 respondents yields β2 = −0.131 (SE = 0.041), statistically indistinguishable from the full-sample estimate.” — Bridge test effect size on the survey subsample
- p. 18 ✓ “The dose–response test adds a second triangulation check: the triple interaction is β3 = −0.057 (SE = 0.018, p < 0.01), meaning that respondents reporting more than an hour of daily AI use show a PI–SCI weakening roughly forty percent larger than those reporting under thirty minutes.” — Dose-response effect of heavy AI usage
- p. 18 ✓ “When asked whether their frequency of “asking other developers for help” had changed since adopting AI coding tools, 58.2 percent of respondents chose “somewhat less” or “much less.”” — Self-reported change in help-seeking frequency
- p. 19 ✓ “across the five interaction types we resolve, the mean absolute β2 is 0.091 for the direct/partial private-support group and 0.045 for the socially contextual group.” — Mean absolute effect sizes by interaction context
- p. 19 ✓ “Averaged across the direct and partial private-support rows,|β2| = 0.091; averaged across the socially contextual rows, |β2| = 0.045.” — Repeated metric for mean absolute effect sizes
- p. 22 ✓ “A supplementary employee comparison yields β2 = −0.072 (SE = 0.006): negative and significant, but roughly half the freelancer magnitude.” — Interaction effect size for organizationally embedded developers

## c. The estimates mapped to the estimands

### E_T1_O1 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_main | main | Table 7, col (2), row PIit ×Postt | Primary specification with developer and quarter fixed effects, and activity control |  | 0.0 |  |  |  |  | 1080000 | −0.138 *** | -0.138 | interaction | SDs | 0.009 |  |  | *** |  | developer level | p. 15 ✓ “PIit ×Postt \| — \| −0.138 *** \| −0.091 *** \| −0.112 *** \| −0.094 *** \|” | p. 15 ✓ “The regression in Table 7 turns this descriptive pattern into a within-person estimate: the productivity–infrastructure coupling weakens by β2 = −0.138 standard deviations (SE = 0.009, p < 0.001) after Copilot’s general availability” |
| est_T1_O1_rob1 | robustness | Table 3, col Observed Diagnostic, row Threshold sensitivity | Classifier threshold Pr(freelancer) ≥ 0.3 |  |  |  |  |  |  |  | −0.131 | -0.131 | interaction | SDs |  |  |  |  |  |  | p. 8 ✓ “β2 = −0.131 at Pr(freelancer) ≥ 0.3” | p. 8 ✓ “β2 = −0.131 at Pr(freelancer) ≥ 0.3, −0.138 at Pr(freelancer) ≥ 0.5, and −0.144 at Pr(freelancer) ≥ 0.7; all exceed the SESOI” |
| est_T1_O1_rob2 | robustness | Table 3, col Observed Diagnostic, row Threshold sensitivity | Classifier threshold Pr(freelancer) ≥ 0.7 |  |  |  |  |  |  |  | −0.144 | -0.144 | interaction | SDs |  |  |  |  |  |  | p. 8 ✓ “−0.144 at Pr(freelancer) ≥ 0.7” | p. 8 ✓ “β2 = −0.131 at Pr(freelancer) ≥ 0.3, −0.138 at Pr(freelancer) ≥ 0.5, and −0.144 at Pr(freelancer) ≥ 0.7; all exceed the SESOI” |

*Why est_T1_O1_main is the main estimate:* Primary specification reported in the main results table, highlighted in text as the main within-person estimate.

### E_T1_O2 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between merged PR Productivity Index and SCIoutgoing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O2 | main | Table 7, col (3), row PIit ×Postt | Using PI merged only |  | 0.0 |  |  |  |  | 1080000 | −0.091 *** | -0.091 | interaction | SDs | 0.011 |  |  | *** |  | developer level | p. 15 ✓ “PIit ×Postt \| — \| −0.138 *** \| −0.091 *** \| −0.112 *** \| −0.094 *** \|” | p. 16 ✓ “Column 3 replaces PIfull with PImerged, shrinking the interaction to β2 = −0.091 (SE = 0.011).” |

*Why est_T1_O2 is the main estimate:* Alternative productivity measure check.

### E_T1_O3 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and full Social Connectivity Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O3 | main | Table 7, col (4), row PIit ×Postt | Using SCI full instead of outgoing |  | 0.0 |  |  |  |  | 1080000 | −0.112 *** | -0.112 | interaction | SDs | 0.01 |  |  | *** |  | developer level | p. 15 ✓ “PIit ×Postt \| — \| −0.138 *** \| −0.091 *** \| −0.112 *** \| −0.094 *** \|” | p. 16 ✓ “Column 4 swaps SCIfull in for SCIoutgoing and yields β2 = −0.112 (SE = 0.010).” |

*Why est_T1_O3 is the main estimate:* Broader connectivity measure check.

### E_T1_O4 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Question-bearing comments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O4 | main | Table 10, col β2, row Question-bearing comments | Regression interaction on Question-bearing comments |  | 2.14 |  |  | 1.22 |  |  | −0.098 | -0.098 | interaction | SDs |  |  |  |  |  |  | p. 19 ✓ “Question-bearing comments \| Public knowledge seeking \| Direct private support \| 2.14 \| 1.22 \| −43.0% \| −0.098 \|” |  |

*Why est_T1_O4 is the main estimate:* Decomposition analysis by interaction type.

### E_T1_O5 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Troubleshooting @-mentions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O5 | main | Table 10, col β2, row Troubleshooting @-mentions | Regression interaction on Troubleshooting @-mentions |  | 3.47 |  |  | 2.18 |  |  | −0.091 | -0.091 | interaction | SDs |  |  |  |  |  |  | p. 19 ✓ “Troubleshooting @-mentions \| Attention routing for diagnosis \| Direct private support \| 3.47 \| 2.18 \| −37.2% \| −0.091 \|” |  |

*Why est_T1_O5 is the main estimate:* Decomposition analysis by interaction type.

### E_T1_O6 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Code reviews given.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O6 | main | Table 10, col β2, row Code reviews given | Regression interaction on Code reviews given |  | 6.31 |  |  | 4.68 |  |  | −0.083 | -0.083 | interaction | SDs |  |  |  |  |  |  | p. 19 ✓ “Code reviews given \| Public evaluation and quality governance \| Partial private support \| 6.31 \| 4.68 \| −25.8% \| −0.083 \|” |  |

*Why est_T1_O6 is the main estimate:* Decomposition analysis by interaction type.

### E_T1_O7 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and Cross-domain contributions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O7 | main | Table 10, col β2, row Cross-domain contributions | Regression interaction on Cross-domain contributions |  | 1.83 |  |  | 1.51 |  |  | −0.042 | -0.042 | interaction | SDs |  |  |  |  |  |  | p. 19 ✓ “Cross-domain contributions \| Boundary-crossing across problem spaces \| Socially contextual \| 1.83 \| 1.51 \| −17.5% \| −0.042 \|” |  |

*Why est_T1_O7 is the main estimate:* Decomposition analysis by interaction type.

### E_T1_O8 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and First-contact engagements.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O8 | main | Table 10, col β2, row First-contact engagements | Regression interaction on First-contact engagements |  | 2.87 |  |  | 2.34 |  |  | −0.047 | -0.047 | interaction | SDs |  |  |  |  |  |  | p. 19 ✓ “First-contact engagements \| New-tie formation \| Socially contextual \| 2.87 \| 2.34 \| −18.5% \| −0.047 \|” |  |

*Why est_T1_O8 is the main estimate:* Decomposition analysis by interaction type.

### E_T1_O1_Intensive — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, for intensive margin.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_Intensive | main | Table 7, col (5), row PIit ×Postt | Tier 2 Intensive margin specification |  | 0.0 |  |  |  |  | 764000 | −0.094 *** | -0.094 | interaction | SDs | 0.012 |  |  | *** |  | developer level | p. 15 ✓ “PIit ×Postt \| — \| −0.138 *** \| −0.091 *** \| −0.112 *** \| −0.094 *** \|” |  |

*Why est_T1_O1_Intensive is the main estimate:* Intensive margin decomposition.

### E_T1_O1_W1 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2022-Q2 to 2023-Q1.

*No estimate mapped.*

### E_T1_O1_W2 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2023-Q1 to 2024-Q1.

*No estimate mapped.*

### E_T1_O1_W3 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at 2024-Q1 to 2025-Q4.

*No estimate mapped.*

### E_T1_O1_W4 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at window ending at 2025-Q2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_W4 | main | text | Restricting observation window to end at 2025-Q2 |  |  |  |  |  |  |  | −0.134 | -0.134 | interaction | SDs | 0.01 |  |  |  |  |  | p. 9 ✓ “restricting the observation window to end at 2025-Q2, before any agentic AI tool reached general availability, yields substantively identical results (β2 = −0.134, SE = 0.010).” |  |

*Why est_T1_O1_W4 is the main estimate:* Robustness check restricting observation window.

### E_T1_O1_km4 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_km4 | main | Table 8, col δk, row k = −4 | Event study around Copilot GA |  |  |  |  |  |  |  | 0.008 | 0.008 | interaction | SDs | 0.013 | [-0.017, 0.033] |  |  |  |  | p. 17 ✓ “k = −4” |  |

*Why est_T1_O1_km4 is the main estimate:* Event study trajectory.

### E_T1_O1_km3 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_km3 | main | Table 8, col δk, row k = −3 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.011 | -0.011 | interaction | SDs | 0.012 | [-0.035, 0.013] |  |  |  |  | p. 17 ✓ “k = −3” |  |

*Why est_T1_O1_km3 is the main estimate:* Event study trajectory.

### E_T1_O1_km2 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_km2 | main | Table 8, col δk, row k = −2 | Event study around Copilot GA |  |  |  |  |  |  |  | 0.018 | 0.018 | interaction | SDs | 0.013 | [-0.007, 0.043] |  |  |  |  | p. 17 ✓ “k = −2” |  |

*Why est_T1_O1_km2 is the main estimate:* Event study trajectory.

### E_T1_O1_k0 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_k0 | main | Table 8, col δk, row k = 0 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.014 | -0.014 | interaction | SDs | 0.012 | [-0.037, 0.009] |  |  |  |  | p. 17 ✓ “k = 0” |  |

*Why est_T1_O1_k0 is the main estimate:* Event study trajectory.

### E_T1_O1_kp1 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp1 | main | Table 8, col δk, row k = +1 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.031 ** | -0.031 | interaction | SDs | 0.014 | [-0.058, -0.004] |  | ** |  |  | p. 17 ✓ “k = +1” |  |

*Why est_T1_O1_kp1 is the main estimate:* Event study trajectory.

### E_T1_O1_kp2 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp2 | main | Table 8, col δk, row k = +2 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.058 *** | -0.058 | interaction | SDs | 0.016 | [-0.089, -0.027] |  | *** |  |  | p. 17 ✓ “k = +2” |  |

*Why est_T1_O1_kp2 is the main estimate:* Event study trajectory.

### E_T1_O1_kp3 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp3 | main | Table 8, col δk, row k = +3 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.087 *** | -0.087 | interaction | SDs | 0.018 | [-0.122, -0.052] |  | *** |  |  | p. 17 ✓ “k = +3” |  |

*Why est_T1_O1_kp3 is the main estimate:* Event study trajectory.

### E_T1_O1_kp4 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp4 | main | Table 8, col δk, row k = +4 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.104 *** | -0.104 | interaction | SDs | 0.02 | [-0.143, -0.065] |  | *** |  |  | p. 17 ✓ “k = +4” |  |

*Why est_T1_O1_kp4 is the main estimate:* Event study trajectory.

### E_T1_O1_kp5 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp5 | main | Table 8, col δk, row k = +5 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.119 *** | -0.119 | interaction | SDs | 0.022 | [-0.162, -0.076] |  | *** |  |  | p. 17 ✓ “k = +5” |  |

*Why est_T1_O1_kp5 is the main estimate:* Event study trajectory.

### E_T1_O1_kp6 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O1_kp6 | main | Table 8, col δk, row k = +6 | Event study around Copilot GA |  |  |  |  |  |  |  | −0.131 *** | -0.131 | interaction | SDs | 0.024 | [-0.178, -0.084] |  | *** |  |  | p. 17 ✓ “k = +6” |  |

*Why est_T1_O1_kp6 is the main estimate:* Event study trajectory.

### E_T1_O10 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Commits per quarter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O10 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Commits per quarter | Quarterly mean count | 190000 | 89.3 | 112.6 | 570000 | 118.7 | 141.2 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Commits per quarter” | p. 15 ✓ “commits rise from a quarterly mean of 89.3 to 118.7” |

*Why est_T1_O10 is the main estimate:* Descriptive statistics.

### E_T1_O11 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Merged PRs per quarter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O11 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Merged PRs per quarter | Quarterly mean count | 190000 | 12.1 | 16.8 | 570000 | 14.9 | 19.4 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Merged PRs per quarter” | p. 15 ✓ “and merged pull requests from 12.1 to 14.9” |

*Why est_T1_O11 is the main estimate:* Descriptive statistics.

### E_T1_O12 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Reviews given per quarter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O12 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Reviews given per quarter | Quarterly mean count | 190000 | 6.3 | 9.1 | 570000 | 4.7 | 7.8 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Reviews given per quarter” | p. 15 ✓ “reviews given fall from 6.3 to 4.7 per quarter” |

*Why est_T1_O12 is the main estimate:* Descriptive statistics.

### E_T1_O13 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Issue comments on others' repositories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O13 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Issue comments (others’ repos) | Quarterly mean count | 190000 | 4.8 | 7.2 | 570000 | 3.2 | 5.9 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Issue comments (others’ repos)” | p. 15 ✓ “issue comments on others’ repositories from 4.8 to 3.2” |

*Why est_T1_O13 is the main estimate:* Descriptive statistics.

### E_T1_O14 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on @-mentions sent per quarter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O14 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row @-mentions sent per quarter | Quarterly mean count | 190000 | 8.1 | 11.4 | 570000 | 5.9 | 9.6 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “@-mentions sent per quarter” | p. 15 ✓ “and @-mentions sent from 8.1 to 5.9” |

*Why est_T1_O14 is the main estimate:* Descriptive statistics.

### E_T1_O15 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Unique interaction partners.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O15 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Unique interaction partners | Quarterly mean count | 190000 | 7.4 | 6.8 | 570000 | 5.6 | 5.9 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Unique interaction partners” | p. 15 ✓ “The number of unique interaction partners per quarter drops from 7.4 to 5.6” |

*Why est_T1_O15 is the main estimate:* Descriptive statistics.

### E_T1_O16 — In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Active days per quarter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_O16 | main | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Active days per quarter | Quarterly mean count | 190000 | 28.4 | 18.7 | 570000 | 31.2 | 19.3 |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Active days per quarter” |  |

*Why est_T1_O16 is the main estimate:* Descriptive statistics.

### E_T2_O1 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_main | main | text | Staggered event study interaction on PI x Postindividual |  |  |  |  |  |  |  | −0.168 | -0.168 | interaction | SDs | 0.038 |  |  |  |  |  | p. 17 ✓ “In the survey subsample, individual AI adoption timing is aligned with the population pattern at a larger magnitude: β2 = −0.168 (SE = 0.038) on PI × Postindividual.” |  |
| est_T2_O1_rob | robustness | text | IPW-weighted primary specification |  |  |  |  |  |  |  | −0.131 | -0.131 | interaction | SDs | 0.041 |  |  |  |  |  | p. 17 ✓ “The IPW-weighted primary specification on the 237 respondents yields β2 = −0.131 (SE = 0.041), statistically indistinguishable from the full-sample estimate.” |  |

*Why est_T2_O1_main is the main estimate:* Primary estimate for the survey subsample based on individual adoption timing.

### E_T2_O1_dose — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, for heavy users vs light users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_dose | main | text | Triple interaction on usage intensity |  |  |  |  |  |  |  | −0.057 | -0.057 | interaction | SDs | 0.018 |  |  | < 0.01 |  |  | p. 18 ✓ “the triple interaction is β3 = −0.057 (SE = 0.018, p < 0.01)” |  |

*Why est_T2_O1_dose is the main estimate:* Dose-response test of heavy versus light usage.

### E_T2_O9 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Self-reported change in help-seeking frequency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O9 | main | text | Share reporting less help-seeking |  |  |  |  |  |  |  | 58.2 | 58.2 | other | percent |  |  |  |  |  |  | p. 18 ✓ “When asked whether their frequency of “asking other developers for help” had changed since adopting AI coding tools, 58.2 percent of respondents chose “somewhat less” or “much less.”” |  |

*Why est_T2_O9 is the main estimate:* Self-reported change in help-seeking frequency.

### E_T2_O1_km4 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_km4 | main | Table 9, col δk, row k = −4 | Staggered event study around individual adoption |  |  |  |  |  |  |  | 0.019 | 0.019 | interaction | SDs | 0.034 | [-0.048, 0.086] |  |  |  |  | p. 18 ✓ “k = −4” |  |

*Why est_T2_O1_km4 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_km3 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_km3 | main | Table 9, col δk, row k = −3 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.024 | -0.024 | interaction | SDs | 0.031 | [-0.085, 0.037] |  |  |  |  | p. 18 ✓ “k = −3” |  |

*Why est_T2_O1_km3 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_km2 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_km2 | main | Table 9, col δk, row k = −2 | Staggered event study around individual adoption |  |  |  |  |  |  |  | 0.038 | 0.038 | interaction | SDs | 0.033 | [-0.027, 0.103] |  |  |  |  | p. 18 ✓ “k = −2” |  |

*Why est_T2_O1_km2 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_k0 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_k0 | main | Table 9, col δk, row k = 0 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.028 | -0.028 | interaction | SDs | 0.032 | [-0.091, 0.035] |  |  |  |  | p. 18 ✓ “k = 0” |  |

*Why est_T2_O1_k0 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp1 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp1 | main | Table 9, col δk, row k = +1 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.064 † | -0.064 | interaction | SDs | 0.035 | [-0.133, 0.005] |  | † |  |  | p. 18 ✓ “k = +1” |  |

*Why est_T2_O1_kp1 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp2 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp2 | main | Table 9, col δk, row k = +2 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.103 ** | -0.103 | interaction | SDs | 0.038 | [-0.178, -0.028] |  | ** |  |  | p. 18 ✓ “k = +2” |  |

*Why est_T2_O1_kp2 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp3 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp3 | main | Table 9, col δk, row k = +3 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.139 *** | -0.139 | interaction | SDs | 0.041 | [-0.219, -0.059] |  | *** |  |  | p. 18 ✓ “k = +3” |  |

*Why est_T2_O1_kp3 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp4 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp4 | main | Table 9, col δk, row k = +4 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.161 *** | -0.161 | interaction | SDs | 0.046 | [-0.251, -0.071] |  | *** |  |  | p. 18 ✓ “k = +4” |  |

*Why est_T2_O1_kp4 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp5 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp5 | main | Table 9, col δk, row k = +5 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.174 *** | -0.174 | interaction | SDs | 0.051 | [-0.274, -0.074] |  | *** |  |  | p. 18 ✓ “k = +5” |  |

*Why est_T2_O1_kp5 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T2_O1_kp6 — In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +6.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_O1_kp6 | main | Table 9, col δk, row k = +6 | Staggered event study around individual adoption |  |  |  |  |  |  |  | −0.183 *** | -0.183 | interaction | SDs | 0.056 | [-0.293, -0.073] |  | *** |  |  | p. 18 ✓ “k = +6” |  |

*Why est_T2_O1_kp6 is the main estimate:* Staggered event study trajectory for survey subsample.

### E_T3_O1 — In Employee comparison, Employee Post-AI availability versus Employee Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_O1 | main | text | Organizationally embedded developers (employee comparison) |  |  |  |  |  |  |  | −0.072 | -0.072 | interaction | SDs | 0.006 |  |  |  |  |  | p. 22 ✓ “A supplementary employee comparison yields β2 = −0.072 (SE = 0.006): negative and significant, but roughly half the freelancer magnitude.” |  |

*Why est_T3_O1 is the main estimate:* Supplementary employee comparison.

### Estimands without a number

- E_T1_O1_W1: Figure 3 presents sub-window estimates graphically but prints no numbers for them.
- E_T1_O1_W2: Figure 3 presents sub-window estimates graphically but prints no numbers for them.
- E_T1_O1_W3: Figure 3 presents sub-window estimates graphically but prints no numbers for them.

### Effect estimates in the exhibits that belong to no estimand

- text, text page 19: Decline in out-of-ecosystem interactions (external-platform diagnostic)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" (p. 11 ✓) |
| identification_strategy | "difference_in_differences" (p. 11 ✓) |
| experimental_design | "within_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["online_platform_data", "worker_household_survey"] (p. 2 ✓) |
| period_start_year | 2019 (p. 2 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | null |
| sample_size | 38000 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "software development and public platform engagement" |
| task_label | "programming" (p. 9 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Analyzes observational GitHub activity (productivity and social connectivity) of freelance developers pre and post AI general availability." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-AI baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "freelance developers observed quarterly on GitHub" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 38000 (p. 2 ✓) |
| arm_description | "Behavior prior to the general availability of AI coding tools" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-AI availability" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "freelance developers observed quarterly on GitHub" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 38000 (p. 15 ✓) |
| arm_description | "Availability of generative AI coding tools (Copilot GA and subsequent models)" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "generative AI coding tools" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "software development with self-reported AI adoption" |
| task_label | "programming" (p. 9 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Survey subsample linking GitHub trace data to self-reported AI adoption quarters." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-adoption baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "survey respondents" (p. 17 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 237 (p. 17 ✓) |
| arm_description | "Behavior prior to each individual's self-reported adoption of AI coding tools" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Post-adoption" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "survey respondents" (p. 17 ✓) |
| sample_population_type | "professionals_in_domain" (p. 17 ✓) |
| sample_expertise | "expert" (p. 17 ✓) |
| sample_representativeness | "representative_sample" (p. 12 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | 237 (p. 17 ✓) |
| arm_description | "Behavior after the individual's self-reported adoption quarter of AI tools" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "AI coding tools" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 10 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "software development by organizationally embedded developers" |
| task_label | "programming" (p. 9 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "A supplementary employee comparison to contrast with freelance developers." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Employee Pre-AI baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 22 ✓) |
| sample_population | "organizationally embedded developers" (p. 22 ✓) |
| sample_population_type | "professionals_in_domain" (p. 22 ✓) |
| sample_expertise | "expert" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 22 ✓) |
| arm_description | "Behavior of employees prior to AI tool availability" (p. 22 ✓) |
| arm_notes | null |
| ai_model | null (p. 22 ✓) |
| ai_role | "none" (p. 22 ✓) |
| ai_use_required | null (p. 22 ✓) |
| is_agentic | null (p. 22 ✓) |
| ai_measure | null (p. 22 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Employee Post-AI availability" |
| is_baseline | false |
| control_type | null (p. 22 ✓) |
| sample_population | "organizationally embedded developers" (p. 22 ✓) |
| sample_population_type | "professionals_in_domain" (p. 22 ✓) |
| sample_expertise | "expert" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 22 ✓) |
| arm_description | "Behavior of employees after AI tool availability" (p. 22 ✓) |
| arm_notes | null |
| ai_model | "generative AI coding tools" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "not_stated" (p. 22 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 85 result row(s) (41 reference-arm rows, 82 marked main). Quotes found: 242/242.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 7, col (2), row PIit ×Postt |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | main | ✓ |  |  |  | −0.138 *** | 0.009 | *** | Table 7, col (2), row PIit ×Postt |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | robustness |  |  |  |  | −0.131 |  |  | Table 3, col Observed Diagnostic, row Threshold sensitivity |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | robustness |  |  |  |  | −0.144 |  |  | Table 3, col Observed Diagnostic, row Threshold sensitivity |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | window ending at 2025-Q2 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | window ending at 2025-Q2 | main | ✓ |  |  |  | −0.134 | 0.01 |  | text |
| T1 | C |  | Regression interaction coefficient using PImerged | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 7, col (3), row PIit ×Postt |
| T1 | T1 | C | Regression interaction coefficient using PImerged | full sample |  | main | ✓ |  |  |  | −0.091 *** | 0.011 | *** | Table 7, col (3), row PIit ×Postt |
| T1 | C |  | Regression interaction coefficient using SCIfull | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 7, col (4), row PIit ×Postt |
| T1 | T1 | C | Regression interaction coefficient using SCIfull | full sample |  | main | ✓ |  |  |  | −0.112 *** | 0.01 | *** | Table 7, col (4), row PIit ×Postt |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | intensive margin |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 7, col (5), row PIit ×Postt |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | intensive margin |  | main | ✓ |  |  |  | −0.094 *** | 0.012 | *** | Table 7, col (5), row PIit ×Postt |
| T1 | C |  | Regression interaction coefficient for Question-bearing comments | full sample |  | reference | ✓ |  | 2.14 |  |  |  |  | Table 10, col β2, row Question-bearing comments |
| T1 | T1 | C | Regression interaction coefficient for Question-bearing comments | full sample |  | main | ✓ |  | 1.22 |  | −0.098 |  |  | Table 10, col β2, row Question-bearing comments |
| T1 | C |  | Regression interaction coefficient for Troubleshooting @-mentions | full sample |  | reference | ✓ |  | 3.47 |  |  |  |  | Table 10, col β2, row Troubleshooting @-mentions |
| T1 | T1 | C | Regression interaction coefficient for Troubleshooting @-mentions | full sample |  | main | ✓ |  | 2.18 |  | −0.091 |  |  | Table 10, col β2, row Troubleshooting @-mentions |
| T1 | C |  | Regression interaction coefficient for Code reviews given | full sample |  | reference | ✓ |  | 6.31 |  |  |  |  | Table 10, col β2, row Code reviews given |
| T1 | T1 | C | Regression interaction coefficient for Code reviews given | full sample |  | main | ✓ |  | 4.68 |  | −0.083 |  |  | Table 10, col β2, row Code reviews given |
| T1 | C |  | Regression interaction coefficient for Cross-domain contributions | full sample |  | reference | ✓ |  | 1.83 |  |  |  |  | Table 10, col β2, row Cross-domain contributions |
| T1 | T1 | C | Regression interaction coefficient for Cross-domain contributions | full sample |  | main | ✓ |  | 1.51 |  | −0.042 |  |  | Table 10, col β2, row Cross-domain contributions |
| T1 | C |  | Regression interaction coefficient for First-contact engagements | full sample |  | reference | ✓ |  | 2.87 |  |  |  |  | Table 10, col β2, row First-contact engagements |
| T1 | T1 | C | Regression interaction coefficient for First-contact engagements | full sample |  | main | ✓ |  | 2.34 |  | −0.047 |  |  | Table 10, col β2, row First-contact engagements |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -4 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = −4 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -4 | main | ✓ |  |  |  | 0.008 | 0.013 |  | Table 8, col δk, row k = −4 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -3 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = −3 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -3 | main | ✓ |  |  |  | −0.011 | 0.012 |  | Table 8, col δk, row k = −3 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -2 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = −2 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -2 | main | ✓ |  |  |  | 0.018 | 0.013 |  | Table 8, col δk, row k = −2 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = 0 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = 0 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = 0 | main | ✓ |  |  |  | −0.014 | 0.012 |  | Table 8, col δk, row k = 0 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +1 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +1 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +1 | main | ✓ |  |  |  | −0.031 ** | 0.014 | ** | Table 8, col δk, row k = +1 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +2 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +2 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +2 | main | ✓ |  |  |  | −0.058 *** | 0.016 | *** | Table 8, col δk, row k = +2 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +3 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +3 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +3 | main | ✓ |  |  |  | −0.087 *** | 0.018 | *** | Table 8, col δk, row k = +3 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +4 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +4 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +4 | main | ✓ |  |  |  | −0.104 *** | 0.02 | *** | Table 8, col δk, row k = +4 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +5 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +5 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +5 | main | ✓ |  |  |  | −0.119 *** | 0.022 | *** | Table 8, col δk, row k = +5 |
| T1 | C |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +6 | reference | ✓ |  |  |  |  |  |  | Table 8, col δk, row k = +6 |
| T1 | T1 | C | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +6 | main | ✓ |  |  |  | −0.131 *** | 0.024 | *** | Table 8, col δk, row k = +6 |
| T1 | C |  | Quarterly mean number of commits | full sample |  | reference | ✓ | 190000 | 89.3 | 112.6 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Commits per quarter |
| T1 | T1 | C | Quarterly mean number of commits | full sample |  | main | ✓ | 570000 | 118.7 | 141.2 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Commits per quarter |
| T1 | C |  | Quarterly mean number of merged pull requests | full sample |  | reference | ✓ | 190000 | 12.1 | 16.8 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Merged PRs per quarter |
| T1 | T1 | C | Quarterly mean number of merged pull requests | full sample |  | main | ✓ | 570000 | 14.9 | 19.4 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Merged PRs per quarter |
| T1 | C |  | Quarterly mean number of code reviews given | full sample |  | reference | ✓ | 190000 | 6.3 | 9.1 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Reviews given per quarter |
| T1 | T1 | C | Quarterly mean number of code reviews given | full sample |  | main | ✓ | 570000 | 4.7 | 7.8 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Reviews given per quarter |
| T1 | C |  | Quarterly mean number of issue comments | full sample |  | reference | ✓ | 190000 | 4.8 | 7.2 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Issue comments (others’ repos) |
| T1 | T1 | C | Quarterly mean number of issue comments | full sample |  | main | ✓ | 570000 | 3.2 | 5.9 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Issue comments (others’ repos) |
| T1 | C |  | Quarterly mean number of @-mentions sent | full sample |  | reference | ✓ | 190000 | 8.1 | 11.4 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row @-mentions sent per quarter |
| T1 | T1 | C | Quarterly mean number of @-mentions sent | full sample |  | main | ✓ | 570000 | 5.9 | 9.6 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row @-mentions sent per quarter |
| T1 | C |  | Quarterly mean number of unique interaction partners | full sample |  | reference | ✓ | 190000 | 7.4 | 6.8 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Unique interaction partners |
| T1 | T1 | C | Quarterly mean number of unique interaction partners | full sample |  | main | ✓ | 570000 | 5.6 | 5.9 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Unique interaction partners |
| T1 | C |  | Quarterly mean number of active days | full sample |  | reference | ✓ | 190000 | 28.4 | 18.7 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Active days per quarter |
| T1 | T1 | C | Quarterly mean number of active days | full sample |  | main | ✓ | 570000 | 31.2 | 19.3 |  |  |  | Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Active days per quarter |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | main | ✓ |  |  |  | −0.168 | 0.038 |  | text |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | robustness |  |  |  |  | −0.131 | 0.041 |  | text |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | heavy users vs light users |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | heavy users vs light users |  | main | ✓ |  |  |  | −0.057 | 0.018 | < 0.01 | text |
| T2 | C2 |  | Share of respondents reporting less help-seeking | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Share of respondents reporting less help-seeking | full sample |  | main | ✓ |  |  |  | 58.2 |  |  | text |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -4 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = −4 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -4 | main | ✓ |  |  |  | 0.019 | 0.034 |  | Table 9, col δk, row k = −4 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -3 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = −3 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -3 | main | ✓ |  |  |  | −0.024 | 0.031 |  | Table 9, col δk, row k = −3 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -2 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = −2 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = -2 | main | ✓ |  |  |  | 0.038 | 0.033 |  | Table 9, col δk, row k = −2 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = 0 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = 0 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = 0 | main | ✓ |  |  |  | −0.028 | 0.032 |  | Table 9, col δk, row k = 0 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +1 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +1 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +1 | main | ✓ |  |  |  | −0.064 † | 0.035 | † | Table 9, col δk, row k = +1 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +2 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +2 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +2 | main | ✓ |  |  |  | −0.103 ** | 0.038 | ** | Table 9, col δk, row k = +2 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +3 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +3 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +3 | main | ✓ |  |  |  | −0.139 *** | 0.041 | *** | Table 9, col δk, row k = +3 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +4 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +4 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +4 | main | ✓ |  |  |  | −0.161 *** | 0.046 | *** | Table 9, col δk, row k = +4 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +5 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +5 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +5 | main | ✓ |  |  |  | −0.174 *** | 0.051 | *** | Table 9, col δk, row k = +5 |
| T2 | C2 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +6 | reference | ✓ |  |  |  |  |  |  | Table 9, col δk, row k = +6 |
| T2 | T2 | C2 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample | k = +6 | main | ✓ |  |  |  | −0.183 *** | 0.056 | *** | Table 9, col δk, row k = +6 |
| T3 | C3 |  | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C3 | Regression interaction coefficient (beta2) between Productivity Index and Post-AI indicator | full sample |  | main | ✓ |  |  |  | −0.072 | 0.006 |  | text |

### Checks: 36 failing, 120 warnings

- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = 0.008 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = -0.011 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.018 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = -0.014 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = -0.031 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = -0.058 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = -0.087 does not appear in its quote
- **fail** `tasks[0].results[37].effect:effect_value` number_not_in_quote: effect_value = -0.104 does not appear in its quote
- **fail** `tasks[0].results[39].effect:effect_value` number_not_in_quote: effect_value = -0.119 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = -0.131 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 112.6 does not appear in its quote
- **fail** `tasks[0].results[43].stats:sd` number_not_in_quote: sd = 141.2 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 16.8 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 19.4 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 9.1 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 7.8 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 7.2 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 5.9 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 11.4 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 9.6 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 6.8 does not appear in its quote
- **fail** `tasks[0].results[53].stats:sd` number_not_in_quote: sd = 5.9 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 28.4 does not appear in its quote
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 18.7 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 31.2 does not appear in its quote
- **fail** `tasks[0].results[55].stats:sd` number_not_in_quote: sd = 19.3 does not appear in its quote
- **fail** `tasks[1].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.019 does not appear in its quote
- **fail** `tasks[1].results[10].effect:effect_value` number_not_in_quote: effect_value = -0.024 does not appear in its quote
- **fail** `tasks[1].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[1].results[14].effect:effect_value` number_not_in_quote: effect_value = -0.028 does not appear in its quote
- **fail** `tasks[1].results[16].effect:effect_value` number_not_in_quote: effect_value = -0.064 does not appear in its quote
- **fail** `tasks[1].results[18].effect:effect_value` number_not_in_quote: effect_value = -0.103 does not appear in its quote
- **fail** `tasks[1].results[20].effect:effect_value` number_not_in_quote: effect_value = -0.139 does not appear in its quote
- **fail** `tasks[1].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.161 does not appear in its quote
- **fail** `tasks[1].results[24].effect:effect_value` number_not_in_quote: effect_value = -0.174 does not appear in its quote
- **fail** `tasks[1].results[26].effect:effect_value` number_not_in_quote: effect_value = -0.183 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1080000 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1080000 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1080000 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 764000 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.076 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.178 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 190000 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 570000 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.034 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.048 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.086 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.085 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.037 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.027 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.103 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.091 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 16 of 16
- estimands: 44 in both runs, 0 only here, 0 only in r2
- estimates: 44 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 12/12, arms 44/48
- design cells over 0 runs and the primary: 66 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'interrupted_time_series' by 2 of 3 readings; also difference_in_differences (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also other (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[2].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also other (1)
