# Split extraction, a trial — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Four passes run 2026-11-17 05:34 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 151,677 input and 64,849 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Difference-in-differences analysis of GitHub user activity around the ChatGPT ban | Analyzing the impact of the ChatGPT ban in Italy on GitHub user activity, including collaboration, code quality, and coding efficiency, using a Difference-in-Differences model with German users as the concurrent control group. | Italian and German GitHub users contributing to Python repositories | p. 29 ✓ “In the following analysis, the effect of the introduction of ChatGPT on GitHub is analyzed by means of a quasi-experimental approach, the Difference-in-Differences (DID) analysis.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italian developers during the ChatGPT ban | No access to ChatGPT due to Italy's ban | Italian GitHub users contributing to Python repositories | 10520 | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group)” | p. 22 ✓ “Starting on April 1st, 2023, the one-month ban, which remained in effect until April 28th, 2023, provides a clearly defined timeframe for assessing its impact” |
| T1 | T1 |  |  | Italian developers before the ChatGPT ban | Access to ChatGPT | Italian GitHub users contributing to Python repositories | 10520 | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group)” | p. 34 ✓ “For the purpose of this study the timeframe which will be examined is defined for before the ban took effect (18/03/2023 00:00 – 31/03/2023 23:59)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Collaboration activity | log collaboration activity-level | up | behaviour |  | behaviour | worker | daily GitHub collaboration events (log-transformed) | p. 30 ✓ “For RQ1 for example, it would be the log-transformed collaboration activity-level, defined by its entity (user) and time period.” |
| O2 | Code quality | log error commits | down | performance | error_count | productivity_quality | output | daily GitHub log error commits | p. 45 ✓ “positive change in the parameter, which implies that more errors have been made after the ban, meaning that the code quality decreased” |
| O3 | Code efficiency | log total efficiency events | down | performance | output_count | productivity_time | worker | sum of different event types, including IssueEvents, log-transformed | p. 45 ✓ “With an increase of the total events, we can assume that code efficiency decreased during the ban, if we consider that l_totalEvents is measured by the sum of different event types” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  |  | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Full sample. | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E2 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  |  | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Full sample. | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E3 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  |  | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Full sample. | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E4 | T1 | T1 vs C | O1 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E5 | T1 | T1 vs C | O2 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E6 | T1 | T1 vs C | O3 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E7 | T1 | T1 vs C | O1 | Organization users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E8 | T1 | T1 vs C | O2 | Organization users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E9 | T1 | T1 vs C | O3 | Organization users |  | ai_vs_no_ai |  | Table 3 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E10 | T1 | T1 vs C | O1 | Organization users | daily occasions | ai_vs_no_ai |  | Figure 8 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users, at daily occasions. | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E11 | T1 | T1 vs C | O2 | Organization users | daily occasions | ai_vs_no_ai |  | Figure 9 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users, at daily occasions. | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E12 | T1 | T1 vs C | O3 | Organization users | daily occasions | ai_vs_no_ai |  | Figure 10 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users, at daily occasions. | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E13 | T1 | T1 vs C | O1 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Weekends & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E14 | T1 | T1 vs C | O2 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Weekends & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E15 | T1 | T1 vs C | O3 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Weekends & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E16 | T1 | T1 vs C | O1 | Business days |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E17 | T1 | T1 vs C | O2 | Business days |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E18 | T1 | T1 vs C | O3 | Business days |  | ai_vs_no_ai |  | Table 4 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E19 | T1 | T1 vs C | O1 | Business days | daily occasions | ai_vs_no_ai |  | Figure 11 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Business days, at daily occasions. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E20 | T1 | T1 vs C | O2 | Business days | daily occasions | ai_vs_no_ai |  | Figure 12 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Business days, at daily occasions. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E21 | T1 | T1 vs C | O3 | Business days | daily occasions | ai_vs_no_ai |  | Figure 13 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Business days, at daily occasions. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E22 | T1 | T1 vs C | O1 | Organization users on Business days |  | ai_vs_no_ai |  | Table 5 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E23 | T1 | T1 vs C | O2 | Organization users on Business days |  | ai_vs_no_ai |  | Table 5 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E24 | T1 | T1 vs C | O3 | Organization users on Business days |  | ai_vs_no_ai |  | Table 5 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E25 | T1 | T1 vs C | O1 | Organization users on Business days | daily occasions | ai_vs_no_ai |  | Figure 14 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users on Business days, at daily occasions. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E26 | T1 | T1 vs C | O2 | Organization users on Business days | daily occasions | ai_vs_no_ai |  | Figure 14 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users on Business days, at daily occasions. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E27 | T1 | T1 vs C | O3 | Organization users on Business days | daily occasions | ai_vs_no_ai |  | Figure 14 | In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users on Business days, at daily occasions. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |

## b. The exhibits as printed

### Table 1 (p. 25) — GitHub commit and repository event types

Cells found on the page: 16/16 (table_cells).

| # | Event Type | Definition |
|---|---|---|
| 1 | CommitCommentEvent | Triggered upon comments made on specific commits. These comments often contain context, feedback, or discussions related to the changes introduced in that particular commit. |
| 2 | CreateEvent | Signals the creation of repositories, branches, or tags. This event furnishes details about the newly created entity and the user responsible for its creation. |
| 3 | DeleteEvent | Indicates the removal of repositories, branches, or tags. It specifies the entity that was deleted and the user accountable for the deletion. |
| 4 | ForkEvent | Captures instances of repository forking, providing information about the source repository and the user initiating the fork. |
| 5 | GollumEvent | Notifies when Wiki pages are created or modified, offering insights into changes made to the Wiki, such as page creation, updates, or deletions. |
| 6 | IssueEvent | Indicates when issues are opened, closed, or reopened in a repository. Contains data regarding the issue, including its title, number, state, and the user who acted upon it. |
| 7 | IssueCommentEvent | Triggers upon comments added to issues within a repository. It includes comment content and the user who posted it. |
| 8 | LabelEvent | Signifies label changes within a repository, encompassing label creation, deletion, or updates. Provides details about the label and the user responsible for the modification. |
| 9 | MilestoneEvent | Triggered upon milestone creation, closure, or updates. Contains milestone details, like title, state, and the user performing the action. |
| 10 | PublicEvent | Marks the transition of a repository from private to public status, signifying when a repository becomes publicly accessible. |
| 11 | PullRequestEvent | Occurs upon pull request actions such as opening, closing, merging, or synchronization. Provides information about the pull request, its number, title, state, and the user initiating the action. |
| 12 | PullRequestReviewEvent | Generated upon submission, editing, or dismissal of a review on a pull request. Details the review and the user conducting the review action. |
| 13 | PullRequestReviewCommentEvent | Triggers when comments are made on pull request reviews. Contains comment details and the user who posted it. |
| 14 | PushEvent | Indicates commits pushed to a repository, providing information about the commits, their IDs, messages, and the user responsible for the push. |
| 15 | ReleaseEvent | Notifies about the creation or publication of a release within a repository, offering specifics about the release, like tag name, target commit, and the user creating it. |
| 16 | WatchEvent | Triggered when a user stars a repository, signifying their watching or following of updates to that repository. |

### Table 2 (p. 43) — Matrix showing the sizes of the new samples.

Cells found on the page: 27/27 (table_cells).

|  | Organizations & Individuals | Organizations | Individuals |
|---|---|---|---|
| Collaboration | 57,520 | 28,512 | 29,008 |
| All Days Code Quality | 32,287 | 13,429 | 18,858 |
| Code Efficiency | 40,328 | 16,210 | 24,118 |
| Collaboration | 42,486 | 22,095 | 20,391 |
| Business days Code Quality | 24,190 | 10,842 | 13,348 |
| Code Efficiency | 30,330 | 12,966 | 17,364 |
| Collaboration | 15,034 | 6,417 | 8,617 |
| Weekend & Holidays Code Quality | 8,097 | 2,587 | 5,510 |
| Code Efficiency | 9,998 | 3,244 | 6,754 |

### Table 3 (p. 44) — Estimated impact of treatment for individual or organization-related users

Cells found on the page: 32/32 (table_cells).

| Dependent Variable | l_collab (1) | l_error (2) | l_totalEvents (3) | l_collab (4) | l_error (5) | l_totalEvents (6) |
|---|---|---|---|---|---|---|
| Italy_x_After_ban | 0.052 | 0.0512 | 0.0385 | 0.0740* | 0.1850*** | 0.1139*** |
| Italy_x_After_ban (SE) | (0.0363) | (0.0459) | (0.0253) | (0.0443) | (0.0591) | (0.0320) |
| Organization users | No | No | No | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Entity Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 29,008 | 18,858 | 24,118 | 28,512 | 13,429 | 16,210 |
| R2 | 0.0003 | 0.0002 | 0.0002 | 0.0004 | 0.002 | 0.0013 |
| Within R2 | 0.0005 | 0.0003 | 0.0004 | 0.0008 | 0.0029 | 0.0016 |

*Notes:* Estimated impact of treatment for individual or organization-related users on collaboration (l_collab), code quality (l_error) and Code Efficiency (l_totalEvents). Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Table 4 (p. 48) — Estimated impact of treatment in weekends/holidays or business days only

Cells found on the page: 32/32 (table_cells).

| Dependent Variable | l_collab (1) | l_error (2) | l_totalEvents (3) | l_collab (4) | l_error (5) | l_totalEvents (6) |
|---|---|---|---|---|---|---|
| Italy_x_After_ban | 0.0671 | 0.1009 | 0.0322 | 0.0656** | 0.0859** | 0.0703*** |
| Italy_x_After_ban (SE) | (0.0724) | (0.1042) | (0.0379) | (0.0309) | (0.0411) | (0.0261) |
| Time Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Entity Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 15,034 | 8,097 | 9,988 | 42,486 | 24,190 | 30,330 |
| R2 | 0.0004 | 0.0007 | 0.0001 | 0.0004 | 0.0006 | 0.0005 |
| Within R2 | 0.0006 | 0.0009 | 0.0003 | 0.0007 | 0.0008 | 0.0007 |

*Notes:* Estimated impact of treatment in weekends/holidays or business days only on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents). Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Table 5 (p. 52) — Estimated impact of treatment for organization users during business days

Cells found on the page: 16/16 (table_cells).

| Dependent Variable | l_collab (1) | l_error (2) | l_totalEvents (3) |
|---|---|---|---|
| Italy_x_After_ban | 0.0882* | 0.1830*** | 0.1252*** |
| Italy_x_After_ban (SE) | -0.0507 | -0.0685 | -0.0404 |
| Organization users | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes |
| Entity Fixed Effects | 22,095 | 10,842 | 12,966 |
| Observations | 0.0006 | 0.002 | 0.0015 |
| R2 | 0.0012 | 0.0027 | 0.002 |

*Notes:* Estimated impact of treatment for organization users during business days, on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents). Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Figure 1 (p. 9) — Figure 1: Seven Stages of System Development Life Cycle (Kukhnavets 2019)

A conceptual diagram of the system development life cycle without reported numerical effect estimates.

### Figure 2 (p. 15) — Figure 2: ChatGPT training steps and inner workings (Ray 2023)

A diagram displaying ChatGPT training steps and inner workings.

### Figure 3 (p. 19) — Figure 3: Example of ChatGPT and generative AI's applications in the Software Development Life Cycle (Cheng 2023)

An informational visual showing generative AI applications.

### Figure 4 (p. 24) — Figure 4: Example of a GitHub repository user-interface (Operating systems 2017)

A screenshot showing an example of a GitHub repository user-interface.

### Figure 5 (p. 27) — Figure 5: Example of a ForkEvent and PullRequestEvent workflow (Daityari 2016)

A workflow diagram without printed numbers.

### Figure 6 (p. 36) — Figure 6: REST vs GraphQL

A comparison diagram displaying REST versus GraphQL concepts.

### Figure 7 (p. 39) — Figure 7: Server Architecture hosting Jupyter and PySpark

A diagram describing the server architecture configuration.

### Figure 8 (p. 46) — Figure 8: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot depicting DID regression coefficients for daily GitHub collaboration. No explicit numbers are transcribed from its axes or annotations in the text layer.

### Figure 9 (p. 47) — Figure 9: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot showing DID regression coefficients for daily GitHub log error commits.

### Figure 10 (p. 47) — Figure 10: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot displaying DID regression coefficients for daily GitHub log total efficiency events.

### Figure 11 (p. 49) — Figure 11: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot demonstrating DID regression coefficients for daily GitHub collaboration during business days/weekends.

### Figure 12 (p. 50) — Figure 12: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot illustrating DID regression coefficients for daily GitHub log error commits focusing on business days/weekends.

### Figure 13 (p. 51) — Figure 13: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A plot of DID regression coefficients for daily GitHub log total efficiency events for business days/weekends.

### Figure 14 (p. 53) — Figure 14: DID Coefficients over time for l_collab, l_error  and l_totalEvents: Black dots represent DID regression coefficients for daily GitHub collaboration pre - and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A composite plot representing DID regression coefficients for multiple variables for organization users on business days.

### Numbers stated in the text

- p. 7 ✓ “This thesis therefore applies a Difference in Difference analysis, leveraging the ban of ChatGPT in Italy from 01. April 2023 to 28. April 2024 to measure how the restricted access to the Chatbot affected Italian developers (Privacy Laws & Business 2023).” — Duration and dates of the ChatGPT ban in Italy
- p. 14 ✓ “Despite its 117 million parameters, relatively small compared to later versions, GPT -1 showcased good performances across language -related tasks.” — Parameter size of GPT-1 model
- p. 14 ✓ “GPT-2 marked a significant leap with 1.5 billion parameters, distinguishing itself as one of the largest language models upon release.” — Parameter size of GPT-2 model
- p. 14 ✓ “GPT-3 pushed the envelope in size and capability, boasting 175 billion parameters.” — Parameter size of GPT-3 model
- p. 34 ✓ “For the purpose of this study the timeframe which will be examined is defined for before the ban took effect (18/03/2023 00:00 – 31/03/2023 23:59) and during the ban ( 01/04/2023 00:00 – 14/04/2023 23:59).” — Timeframe of the data sample collected for the study
- p. 35 ✓ “Subsequently, these repositories can be used to filter the full dataframe, resulting in a total of 41,080 events ( 654,271 without checking for primary language ).” — Sample size of filtered events with Python repositories
- p. 35 ✓ “Since this represents less than 0.1% (1.5%) of the initial dataset (43,225,558 total), it is necessary to evaluate the second approach – using the GitHub API.” — Percentage and total sample size of the initial dataset
- p. 35 ✓ “The GitHub API’s repository languages endpoint presents a challenge due to its 5,000 requests per hour limit (GitHub, n.d.).” — API request limit rate
- p. 35 ✓ “Considering the 5,280,182 unique repositories, retrieving this data would take about 44 days.” — Number of unique repositories and estimated data retrieval time
- p. 37 ✓ “This approach yields 497,539 unique Python repositories, culminating in a total of 4,521,431 total events within the final dataframe.” — Sample size of Python repositories and total events fetched using GraphQL
- p. 37 ✓ “This represents approximately 10% of the initial dataset, offering an 8.5% increase in data coverage compared to the BigQuery method.” — Proportion of initial dataset captured and coverage increase
- p. 37 ✓ “Considering the voluminous nature of the GitHub Archive dataset, which averages around 1.5 GiB per day of metadata, we focused on a total of 28 days – 14 days before and after the benchmark event, which is the day ChatGPT was banned in Italy – on the 1 st of April 2023 .” — Dataset size per day and length of the sample period
- p. 38 ✓ “The research operations were conducted within a containerized instance allocated with 32 cores, 128 GiB RAM, and 256 GiB of disk space.” — Compute resource specifications allocated for processing
- p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” — Statistical significance and effect size on organizational collaboration, code quality, and efficiency
- p. 45 ✓ “For Model ( 5), for example, the value 𝛽1 means that a unit change in Italy_X_After_ban, in this case, the fact that an Italian user that belongs to an organization is within the period of the ChatGPT ban, coincides with an 18.5% change in l_error or in code quality.” — Percentage change in code quality (error commits) for organizational users
- p. 45 ✓ “Similarly, a one -unit change in the interaction term would result in collaboration l_collab and code efficiency l_totalEvents showing growths of 7.4% and 11.39% for Italian organization users after the ChatGPT ban, respectively.” — Percentage changes in collaboration and efficiency levels for Italian organization users
- p. 48 ✓ “Regarding (iii), however, our hypothesis was proven wrong, with the ChatGPT ban increasing coding efficiency as shown by an 11.39% positive variation in l_totalEvents.” — Positive percentage variation in coding efficiency
- p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” — Significance levels and estimated effect sizes for collaboration, code quality, and efficiency during business days
- p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” — Estimated percentage increase in organizational collaboration on business days
- p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” — Effect size coefficient on code quality for organizational users during business days
- p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” — Effect size on coding efficiency for organizational users during business days
- p. 56 ✓ “On business days, coding errors increased by 8.59%, with this increase being statistically significant at the 5% level (𝑝 < 0.05).” — Percentage increase in coding errors across all users on business days
- p. 56 ✓ “The number of error-related commits increased by 20.06% (𝑝 < 0.001) after restricting access to ChatGPT, implying a significant decrease in code quality.” — Percentage increase in error-related commits for organization-affiliated users on business days
- p. 57 ✓ “For organizations, the ban of ChatGPT in Italy is associated with a statistically significant increase in GitHub actions of approximately 12.12% (𝑝 < 0.001).” — Percentage increase in GitHub actions representing efficiency decrease for organizations
- p. 57 ✓ “Furthermore, for the subsample containing only organisation-affiliated users on business days, we find a statistically significant increase in the number of GitHub actions of roughly 13.39% following the ban (𝑝 < 0.001), also indicating a reduction in coding efficiency.” — Percentage increase in GitHub actions for organization-affiliated users on business days
- p. 59 ✓ “The study employed a DID analysis, more precisely a two -way fixed effects model, to analyze the impact of Italy's ChatGPT ban on GitHub activity over a four-week period from 17/03/2023 to 14/04/2023.” — Analyzed timeframe of the four-week period
- p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect, controlling for entity and time fixed effects.” — Total count of commits and distinct individual users in the final dataset
- p. 60 ✓ “On average, users affiliated with organisations show a 12.12% (𝑝 < 0.001) increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT, while for individual users no significant effect is found.” — Average percentage increase in GitHub events for organization-affiliated users
- p. 60 ✓ “Similarly, regarding development activity on business days, we find an 8.91% (𝑝 < 0.01) increase in coding errors after the introduction of the ban, indicating a decrease in code quality, as opposed to no significant effect for weekends and public holidays.” — Estimated percentage increase in coding errors specifically during business days
- p. 60 ✓ “Finally, for a subgroup of only organization -affiliated software developers which are active on business days, we find a statistically significant increase in coding errors (20.6%, 𝑝 < 0.001) and GitHub actions (13.39%, 𝑝 < 0.001) for Italian software developers after the” — Effect sizes on coding errors and GitHub actions for organization-affiliated developers active on business days
- p. 62 ✓ “Especially adding to existing work by Kreitmeir and Raschky (2023) , who find that the output of Italian developers on GitHub decreased by around 50% in the first two business days after the ban but recovered after that, we expanded the analysis to further areas of interest.” — Percentage decrease in output reported by previous related literature

## c. The estimates mapped to the estimands

### E1 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Full sample.

*No estimate mapped.*

### E2 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Full sample.

*No estimate mapped.*

### E3 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Full sample.

*No estimate mapped.*

### E4 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 3, col l_collab (1), row Italy_x_After_ban | Two-way fixed effects model for Individual users |  |  |  |  |  |  | 29008 | 0.052 | 0.052 | difference_in_differences | log points | 0.0363 |  | 0.1522 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 44 ✓ “none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E4_1 is the main estimate:* Main estimate for the Individual users subgroup reported in Table 3.

### E5 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 3, col l_error (2), row Italy_x_After_ban | Two-way fixed effects model for Individual users |  |  |  |  |  |  | 18858 | 0.0512 | 0.0512 | difference_in_differences | log points | 0.0459 |  | 0.2649 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 44 ✓ “none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E5_1 is the main estimate:* Main estimate for the Individual users subgroup reported in Table 3.

### E6 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 3, col l_totalEvents (3), row Italy_x_After_ban | Two-way fixed effects model for Individual users |  |  |  |  |  |  | 24118 | 0.0385 | 0.0385 | difference_in_differences | log points | 0.0253 |  | 0.1331 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 44 ✓ “none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E6_1 is the main estimate:* Main estimate for the Individual users subgroup reported in Table 3.

### E7 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, col l_collab (4), row Italy_x_After_ban | Two-way fixed effects model for Organization users |  |  |  |  |  |  | 28512 | 0.0740* | 0.074 | difference_in_differences | log points | 0.0443 |  | 0.0947 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947)” |

*Why E7_1 is the main estimate:* Main estimate for the Organization users subgroup reported in Table 3.

### E8 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col l_error (5), row Italy_x_After_ban | Two-way fixed effects model for Organization users |  |  |  |  |  |  | 13429 | 0.1850*** | 0.185 | difference_in_differences | log points | 0.0591 |  | 0.0017 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 45 ✓ “Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017” |

*Why E8_1 is the main estimate:* Main estimate for the Organization users subgroup reported in Table 3.

### E9 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 3, col l_totalEvents (6), row Italy_x_After_ban | Two-way fixed effects model for Organization users |  |  |  |  |  |  | 16210 | 0.1139*** | 0.1139 | difference_in_differences | log points | 0.032 |  | 0.0004 |  |  | user level | p. 44 ✓ “\| Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139*** \|” | p. 45 ✓ “Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” |

*Why E9_1 is the main estimate:* Main estimate for the Organization users subgroup reported in Table 3.

### E10 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users, at daily occasions.

*No estimate mapped.*

### E11 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users, at daily occasions.

*No estimate mapped.*

### E12 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users, at daily occasions.

*No estimate mapped.*

### E13 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Weekends & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 4, col l_collab (1), row Italy_x_After_ban | Two-way fixed effects model for Weekends and Holidays |  |  |  |  |  |  | 15034 | 0.0671 | 0.0671 | difference_in_differences | log points | 0.0724 |  |  |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” |  |

*Why E13_1 is the main estimate:* Main estimate for the Weekends and Holidays subgroup reported in Table 4.

### E14 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Weekends & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 4, col l_error (2), row Italy_x_After_ban | Two-way fixed effects model for Weekends and Holidays |  |  |  |  |  |  | 8097 | 0.1009 | 0.1009 | difference_in_differences | log points | 0.1042 |  |  |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” |  |

*Why E14_1 is the main estimate:* Main estimate for the Weekends and Holidays subgroup reported in Table 4.

### E15 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Weekends & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 4, col l_totalEvents (3), row Italy_x_After_ban | Two-way fixed effects model for Weekends and Holidays |  |  |  |  |  |  | 9988 | 0.0322 | 0.0322 | difference_in_differences | log points | 0.0379 |  |  |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” |  |

*Why E15_1 is the main estimate:* Main estimate for the Weekends and Holidays subgroup reported in Table 4.

### E16 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 4, col l_collab (4), row Italy_x_After_ban | Two-way fixed effects model for Business days |  |  |  |  |  |  | 42486 | 0.0656** | 0.0656 | difference_in_differences | log points | 0.0309 |  | 0.0338 |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338)” |

*Why E16_1 is the main estimate:* Main estimate for the Business days subgroup reported in Table 4.

### E17 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 4, col l_error (5), row Italy_x_After_ban | Two-way fixed effects model for Business days |  |  |  |  |  |  | 24190 | 0.0859** | 0.0859 | difference_in_differences | log points | 0.0411 |  | 0.0364 |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” | p. 49 ✓ “Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364” |

*Why E17_1 is the main estimate:* Main estimate for the Business days subgroup reported in Table 4.

### E18 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 4, col l_totalEvents (6), row Italy_x_After_ban | Two-way fixed effects model for Business days |  |  |  |  |  |  | 30330 | 0.0703*** | 0.0703 | difference_in_differences | log points | 0.0261 |  | 0.0072 |  |  | user level | p. 48 ✓ “\| Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703*** \|” | p. 49 ✓ “Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” |

*Why E18_1 is the main estimate:* Main estimate for the Business days subgroup reported in Table 4.

### E19 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Business days, at daily occasions.

*No estimate mapped.*

### E20 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Business days, at daily occasions.

*No estimate mapped.*

### E21 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Business days, at daily occasions.

*No estimate mapped.*

### E22 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 5, col l_collab (1), row Italy_x_After_ban | Two-way fixed effects model for Organization users on Business days |  |  |  |  |  |  |  | 0.0882* | 0.0882 | difference_in_differences | log points | -0.0507 |  | 0.0817 |  |  | user level | p. 52 ✓ “\| Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252*** \|” | p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” |

*Why E22_1 is the main estimate:* Main estimate for the Organization users on Business days subgroup reported in Table 5.

### E23 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 5, col l_error (2), row Italy_x_After_ban | Two-way fixed effects model for Organization users on Business days |  |  |  |  |  |  |  | 0.1830*** | 0.183 | difference_in_differences | log points | -0.0685 |  | 0.0076 |  |  | user level | p. 52 ✓ “\| Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252*** \|” | p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” |

*Why E23_1 is the main estimate:* Main estimate for the Organization users on Business days subgroup reported in Table 5.

### E24 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 5, col l_totalEvents (3), row Italy_x_After_ban | Two-way fixed effects model for Organization users on Business days |  |  |  |  |  |  |  | 0.1252*** | 0.1252 | difference_in_differences | log points | -0.0404 |  | 0.0019 |  |  | user level | p. 52 ✓ “\| Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252*** \|” | p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” |

*Why E24_1 is the main estimate:* Main estimate for the Organization users on Business days subgroup reported in Table 5.

### E25 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Collaboration activity, for Organization users on Business days, at daily occasions.

*No estimate mapped.*

### E26 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code quality, for Organization users on Business days, at daily occasions.

*No estimate mapped.*

### E27 — In Difference-in-differences analysis of GitHub user activity around the ChatGPT ban, Italian developers before the ChatGPT ban versus Italian developers during the ChatGPT ban on Code efficiency, for Organization users on Business days, at daily occasions.

*No estimate mapped.*

### Estimands without a number

- E1: The paper discusses performing full-sample tests but does not present the numerical estimates for them.
- E2: The paper discusses performing full-sample tests but does not present the numerical estimates for them.
- E3: The paper discusses performing full-sample tests but does not present the numerical estimates for them.
- E10: Figure 8 is a plot of coefficients without explicitly printed numerical values.
- E11: Figure 9 is a plot of coefficients without explicitly printed numerical values.
- E12: Figure 10 is a plot of coefficients without explicitly printed numerical values.
- E19: Figure 11 is a plot of coefficients without explicitly printed numerical values.
- E20: Figure 12 is a plot of coefficients without explicitly printed numerical values.
- E21: Figure 13 is a plot of coefficients without explicitly printed numerical values.
- E25: Figure 14 is a plot of coefficients without explicitly printed numerical values.
- E26: Figure 14 is a plot of coefficients without explicitly printed numerical values.
- E27: Figure 14 is a plot of coefficients without explicitly printed numerical values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "natural_experiment" (p. 7 ✓) |
| identification_strategy | "difference_in_differences" (p. 28 ✓) |
| experimental_design | "within_person" (p. 30 ✓) |
| unit_of_analysis | "individual" (p. 30 ✓) |
| data_source | ["online_platform_data"] (p. 27 ✓) |
| period_start_year | 2023 (p. 34 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 34 ✓) |
| period_end_month | 4 |
| sample_size | 10520 (p. 59 ✓) |
| preregistered | "not_stated" |
| incentivized | "no" (p. 23 ✓) |
| focus_topic | "productivity" (p. 7 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | "The study analyzes GitHub user activity before and during the ChatGPT ban in Italy, comparing Italian developers to German developers as a control group using a Difference-in-Differences model." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Difference-in-differences analysis of GitHub user activity around the ChatGPT ban" |
| task_label | "programming" (p. 23 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "The study observes natural GitHub commits and events." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italian developers during the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 22 ✓) |
| sample_population | "Italian developers (Treatment group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 40 ✓) |
| sample_expertise | "not_stated" (p. 40 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Italy"] (p. 59 ✓) |
| n_arm | 10520 (p. 59 ✓) |
| arm_description | "No access to ChatGPT due to Italy's ban" (p. 22 ✓) |
| arm_notes | "German developers are also used as a control group to estimate the effect via Difference-in-Differences." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Italian developers before the ChatGPT ban" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "Italian developers (Treatment group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 40 ✓) |
| sample_expertise | "not_stated" (p. 40 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Italy"] (p. 59 ✓) |
| n_arm | 10520 (p. 59 ✓) |
| arm_description | "Access to ChatGPT" (p. 34 ✓) |
| arm_notes | "This group had access to ChatGPT prior to the regulatory ban in Italy." |
| ai_model | "ChatGPT" (p. 59 ✓) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "adoption" (p. 28 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 85/85.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration activity | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_collab (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity | Individual users |  | main | ✓ |  |  |  | 0.052 | 0.0363 | 0.1522 | Table 3, col l_collab (1), row Italy_x_After_ban |
| T1 | C |  | Code quality | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_error (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality | Individual users |  | main | ✓ |  |  |  | 0.0512 | 0.0459 | 0.2649 | Table 3, col l_error (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_totalEvents (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency | Individual users |  | main | ✓ |  |  |  | 0.0385 | 0.0253 | 0.1331 | Table 3, col l_totalEvents (3), row Italy_x_After_ban |
| T1 | C |  | Collaboration activity | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_collab (4), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity | Organization users |  | main | ✓ |  |  |  | 0.0740* | 0.0443 | 0.0947 | Table 3, col l_collab (4), row Italy_x_After_ban |
| T1 | C |  | Code quality | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_error (5), row Italy_x_After_ban |
| T1 | T1 | C | Code quality | Organization users |  | main | ✓ |  |  |  | 0.1850*** | 0.0591 | 0.0017 | Table 3, col l_error (5), row Italy_x_After_ban |
| T1 | C |  | Code efficiency | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_totalEvents (6), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency | Organization users |  | main | ✓ |  |  |  | 0.1139*** | 0.032 | 0.0004 | Table 3, col l_totalEvents (6), row Italy_x_After_ban |
| T1 | C |  | Collaboration activity | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_collab (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity | Weekends & Holidays |  | main | ✓ |  |  |  | 0.0671 | 0.0724 |  | Table 4, col l_collab (1), row Italy_x_After_ban |
| T1 | C |  | Code quality | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_error (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality | Weekends & Holidays |  | main | ✓ |  |  |  | 0.1009 | 0.1042 |  | Table 4, col l_error (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_totalEvents (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency | Weekends & Holidays |  | main | ✓ |  |  |  | 0.0322 | 0.0379 |  | Table 4, col l_totalEvents (3), row Italy_x_After_ban |
| T1 | C |  | Collaboration activity | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_collab (4), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity | Business days |  | main | ✓ |  |  |  | 0.0656** | 0.0309 | 0.0338 | Table 4, col l_collab (4), row Italy_x_After_ban |
| T1 | C |  | Code quality | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_error (5), row Italy_x_After_ban |
| T1 | T1 | C | Code quality | Business days |  | main | ✓ |  |  |  | 0.0859** | 0.0411 | 0.0364 | Table 4, col l_error (5), row Italy_x_After_ban |
| T1 | C |  | Code efficiency | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_totalEvents (6), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency | Business days |  | main | ✓ |  |  |  | 0.0703*** | 0.0261 | 0.0072 | Table 4, col l_totalEvents (6), row Italy_x_After_ban |
| T1 | C |  | Collaboration activity | Organization users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_collab (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity | Organization users on Business days |  | main | ✓ |  |  |  | 0.0882* | -0.0507 | 0.0817 | Table 5, col l_collab (1), row Italy_x_After_ban |
| T1 | C |  | Code quality | Organization users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_error (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality | Organization users on Business days |  | main | ✓ |  |  |  | 0.1830*** | -0.0685 | 0.0076 | Table 5, col l_error (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency | Organization users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_totalEvents (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency | Organization users on Business days |  | main | ✓ |  |  |  | 0.1252*** | -0.0404 | 0.0019 | Table 5, col l_totalEvents (3), row Italy_x_After_ban |

### Checks: 10 failing, 39 warnings

- **fail** `tasks[0].results[0].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[1].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[6].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[7].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[12].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[13].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[18].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[19].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[24].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[25].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 29008 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 18858 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0459 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 24118 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0253 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 28512 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0443 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 13429 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0591 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 16210 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 15034 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0724 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 8097 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.1042 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 9988 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0379 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 42486 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0309 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 24190 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0411 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 30330 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0261 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = -0.0507 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = -0.0685 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = -0.0404 is on the cited page but not in the quote
- **warn** `estimates[E4_1]` number_not_in_source_row: p_value = 0.1522 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E5_1]` number_not_in_source_row: p_value = 0.2649 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: p_value = 0.1331 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E7_1]` number_not_in_source_row: p_value = 0.0947 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E8_1]` number_not_in_source_row: p_value = 0.0017 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E9_1]` number_not_in_source_row: p_value = 0.0004 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E16_1]` number_not_in_source_row: p_value = 0.0338 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E17_1]` number_not_in_source_row: p_value = 0.0364 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E18_1]` number_not_in_source_row: p_value = 0.0072 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E22_1]` number_not_in_source_row: p_value = 0.0817 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E23_1]` number_not_in_source_row: p_value = 0.0076 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E24_1]` number_not_in_source_row: p_value = 0.0019 is not in the cited row “Italy_x_After_ban” nor its SE row
