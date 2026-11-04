# Split extraction, a trial — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Four passes run 2026-11-04 00:56 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 155,119 input and 62,496 output tokens, about $1.06. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub user activity before and during ChatGPT ban | Daily GitHub commit and repository event types analyzed over a four-week period to assess collaboration, code quality, and code efficiency. | 10,520 individual GitHub users (Italian and German) in Python repositories | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | German developers | Unrestricted access to ChatGPT (unaffected by ban) | German GitHub users |  |  | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect” |
| T1 | T1 |  |  | Italian developers | ChatGPT ban (loss of access) | Italian GitHub users |  |  | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Collaboration (l_collab) | log daily events | up | behaviour |  | other | worker | Log-transformed collaboration activity-level defined by user and time period based on GitHub event types. | p. 30 ✓ “For RQ1 for example, it would be the log-transformed collaboration activity-level, defined by its entity (user) and time period.” |
| O2 | Code quality (l_error) | log daily error commits | down | performance | error_count | productivity_quality | output | Log-transformed daily GitHub error commits. | p. 44 ✓ “regarding code quality, we can conclude a positive change in the parameter, which implies that more errors have been made after the ban, meaning that the code quality decreased.” |
| O3 | Code efficiency (l_totalEvents) | log daily total events | down | performance | output_count | productivity_time | worker | Log-transformed daily GitHub total efficiency events. | p. 44 ✓ “With an increase of the total events, we can assume that code efficiency decreased during the ban, if we consider that l_totalEvents is measured by the sum of different event types, which include IssueEvents.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Individual Users |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Individual Users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E2 | T1 | T1 vs C | O2 | Individual Users |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Individual Users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E3 | T1 | T1 vs C | O3 | Individual Users |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Individual Users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E4 | T1 | T1 vs C | O1 | Organizations |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organizations. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E5 | T1 | T1 vs C | O2 | Organizations |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organizations. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E6 | T1 | T1 vs C | O3 | Organizations |  | ai_vs_no_ai | itt | Table 3 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organizations. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E7 | T1 | T1 vs C | O1 | Weekend & Holidays |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Weekend & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E8 | T1 | T1 vs C | O2 | Weekend & Holidays |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Weekend & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E9 | T1 | T1 vs C | O3 | Weekend & Holidays |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Weekend & Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E10 | T1 | T1 vs C | O1 | Business days |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E11 | T1 | T1 vs C | O2 | Business days |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E12 | T1 | T1 vs C | O3 | Business days |  | ai_vs_no_ai | itt | Table 4 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E13 | T1 | T1 vs C | O1 | Organization Users on Business days |  | ai_vs_no_ai | itt | Table 5 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organization Users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E14 | T1 | T1 vs C | O2 | Organization Users on Business days |  | ai_vs_no_ai | itt | Table 5 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organization Users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E15 | T1 | T1 vs C | O3 | Organization Users on Business days |  | ai_vs_no_ai | itt | Table 5 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organization Users on Business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E16 | T1 | T1 vs C | O1 | Organizations | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 8 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organizations, at daily relative to the ban's start. | p. 46 ✓ “To confirm such a hypothesis, we are utilizing the dynamic DID regression introduced in section 2.4” |
| E17 | T1 | T1 vs C | O2 | Organizations | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 9 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organizations, at daily relative to the ban's start. | p. 46 ✓ “To confirm such a hypothesis, we are utilizing the dynamic DID regression introduced in section 2.4” |
| E18 | T1 | T1 vs C | O3 | Organizations | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 10 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organizations, at daily relative to the ban's start. | p. 46 ✓ “To confirm such a hypothesis, we are utilizing the dynamic DID regression introduced in section 2.4” |
| E19 | T1 | T1 vs C | O1 | Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 11 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Business days, at daily relative to the ban's start. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E20 | T1 | T1 vs C | O2 | Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 12 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Business days, at daily relative to the ban's start. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E21 | T1 | T1 vs C | O3 | Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 13 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Business days, at daily relative to the ban's start. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions” |
| E22 | T1 | T1 vs C | O1 | Organization Users on Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 14 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organization Users on Business days, at daily relative to the ban's start. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E23 | T1 | T1 vs C | O2 | Organization Users on Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 14 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organization Users on Business days, at daily relative to the ban's start. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E24 | T1 | T1 vs C | O3 | Organization Users on Business days | daily relative to the ban's start | ai_vs_no_ai | itt | Figure 14 | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organization Users on Business days, at daily relative to the ban's start. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |

## b. The exhibits as printed

### Table 1 (p. 26) — Table 1: GitHub commit and repository event types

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

### Table 2 (p. 43) — Table 2: Matrix showing the sizes of the new samples.

Cells found on the page: 27/27 (table_cells).

|  |  | Organizations & Individuals | Organizations | Individuals |
|---|---|---|---|---|
|  | Collaboration | 57,520 | 28,512 | 29,008 |
| All Days | Code Quality | 32,287 | 13,429 | 18,858 |
|  | Code Efficiency | 40,328 | 16,210 | 24,118 |
|  | Collaboration | 42,486 | 22,095 | 20,391 |
| Business days | Code Quality | 24,190 | 10,842 | 13,348 |
|  | Code Efficiency | 30,330 | 12,966 | 17,364 |
|  | Collaboration | 15,034 | 6,417 | 8,617 |
| Weekend & Holidays | Code Quality | 8,097 | 2,587 | 5,510 |
|  | Code Efficiency | 9,998 | 3,244 | 6,754 |

### Table 3 (p. 44) — Table 3: Estimated impact of treatment for individual or organization-related users on collaboration (l_collab), code quality (l_error) and Code Efficiency (l_totalEvents).

Cells found on the page: 38/38 (table_cells).

|  | Individual Users |  |  | Organizations |  |  |
|---|---|---|---|---|---|---|
|  | (1) | (2) | (3) | (4) | (5) | (6) |
| Dependent Variable | l_collab | l_error | l_totalEvents | l_collab | l_error | l_totalEvents |
| Italy_x_After_ban | 0.052 | 0.0512 | 0.0385 | 0.0740* | 0.1850*** | 0.1139*** |
| Italy_x_After_ban (SE) | (0.0363) | (0.0459) | (0.0253) | (0.0443) | (0.0591) | (0.0320) |
| Organization users | No | No | No | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Entity Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 29,008 | 18,858 | 24,118 | 28,512 | 13,429 | 16,210 |
| R2 | 0.0003 | 0.0002 | 0.0002 | 0.0004 | 0.002 | 0.0013 |
| Within R2 | 0.0005 | 0.0003 | 0.0004 | 0.0008 | 0.0029 | 0.0016 |

*Notes:* Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Table 4 (p. 48) — Table 4: Estimated impact of treatment in weekends/holidays or business days only on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents).

Cells found on the page: 38/38 (table_cells).

|  | Weekends |  |  | Business days |  |  |
|---|---|---|---|---|---|---|
|  | (1) | (2) | (3) | (4) | (5) | (6) |
| Dependent Variable | l_collab | l_error | l_totalEvents | l_collab | l_error | l_totalEvents |
| Italy_x_After_ban | 0.0671 | 0.1009 | 0.0322 | 0.0656** | 0.0859** | 0.0703*** |
| Italy_x_After_ban (SE) | (0.0724) | (0.1042) | (0.0379) | (0.0309) | (0.0411) | (0.0261) |
| Time Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Entity Fixed Effects | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 15,034 | 8,097 | 9,988 | 42,486 | 24,190 | 30,330 |
| R2 | 0.0004 | 0.0007 | 0.0001 | 0.0004 | 0.0006 | 0.0005 |
| Within R2 | 0.0006 | 0.0009 | 0.0003 | 0.0007 | 0.0008 | 0.0007 |

*Notes:* Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Table 5 (p. 52) — Table 5: Estimated impact of treatment for organization users during business days, on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents).

Cells found on the page: 19/19 (table_cells).

|  | Organization Users on Business days |  |  |
|---|---|---|---|
|  | (1) | (2) | (3) |
| Dependent Variable | l_collab | l_error | l_totalEvents |
| Italy_x_After_ban | 0.0882* | 0.1830*** | 0.1252*** |
| Italy_x_After_ban (SE) | -0.0507 | -0.0685 | -0.0404 |
| Organization users | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes |
| Entity Fixed Effects | 22,095 | 10,842 | 12,966 |
| Observations | 0.0006 | 0.002 | 0.0015 |
| R2 | 0.0012 | 0.0027 | 0.002 |

*Notes:* Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Figure 8 (p. 46) — Figure 8: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_collab in organizations.

### Figure 9 (p. 47) — Figure 9: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_error in organizations.

### Figure 10 (p. 47) — Figure 10: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_totalEvents in organizations.

### Figure 11 (p. 49) — Figure 11: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_collab on business days.

### Figure 12 (p. 50) — Figure 12: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_error on business days.

### Figure 13 (p. 51) — Figure 13: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for l_totalEvents on business days.

### Figure 14 (p. 53) — Figure 14: DID Coefficients over time for l_collab, l_error and l_totalEvents: Black dots represent DID regression coefficients for daily GitHub collaboration pre - and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

Event study plot showing point estimates and confidence intervals over time for three outcomes for organization users on business days.

### Numbers stated in the text

- p. 7 ✓ “This thesis therefore applies a Difference in Difference analysis, leveraging the ban of ChatGPT in Italy from 01. April 2023 to 28. April 2024 to measure how the restricted access to the Chatbot affected Italian developers (Privacy Laws & Business 2023).” — Timeframe of the intervention
- p. 22 ✓ “Starting on April 1st, 2023, the one-month ban, which remained in effect until April 28th, 2023, provides a clearly defined timeframe for assessing its impact (Privacy Laws & Business 2023).” — Timeframe of the ChatGPT ban in Italy
- p. 28 ✓ “The one-month period during which the ban was in effect, lasting until April 28th, 2023, creates a well-defined window to observe the impact.” — Timeframe of the ChatGPT ban in Italy
- p. 30 ✓ “In the context of analyzing the effect of Italy’s ChatGPT ban on GitHub activity, our panel data includes many entities (users) observed over multiple time periods (four weeks daily measures), which may have unique characteristics that influence the outcome variable.” — Timeframe and frequency of measures for the panel data
- p. 34 ✓ “For the purpose of this study the timeframe which will be examined is defined for before the ban took effect (18/03/2023 00:00 – 31/03/2023 23:59) and during the ban ( 01/04/2023 00:00 – 14/04/2023 23:59).” — Timeframe of study periods
- p. 34 ✓ “Subsequently, these repositories can be used to filter the full dataframe, resulting in a total of 41,080 events ( 654,271 without checking for primary language ).” — Total events remaining after filtering for primary language
- p. 34 ✓ “Since this represents less than 0.1% (1.5%) of the initial dataset (43,225,558 total), it is necessary to evaluate the second approach – using the GitHub API.” — Share of events relative to the initial dataset
- p. 35 ✓ “The GitHub API’s repository languages endpoint presents a challenge due to its 5,000 requests per hour limit (GitHub, n.d.).” — Rate limits for the GitHub API
- p. 35 ✓ “Considering the 5,280,182 unique repositories, retrieving this data would take about 44 days.” — Estimated time to retrieve repository languages data
- p. 35 ✓ “Its utility is particularly evident in high -volume API request scenarios, like the anticipated 5,280,182 calls in this study, where rate limits are a significant constraint.” — Expected number of API calls
- p. 37 ✓ “This approach yields 497,539 unique Python repositories, culminating in a total of 4,521,431 total events within the final dataframe.” — Sample size in terms of repositories and total events
- p. 37 ✓ “This represents approximately 10% of the initial dataset, offering an 8.5% increase in data coverage compared to the BigQuery method.” — Proportion of initial dataset and improvement in data coverage
- p. 37 ✓ “Considering the voluminous nature of the GitHub Archive dataset, which averages around 1.5 GiB per day of metadata, we focused on a total of 28 days – 14 days before and after the benchmark event, which is the day ChatGPT was banned in Italy – on the 1 st of April 2023.” — Data volume per day and study observation period in days
- p. 45 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” — P-values for individual users' treatment effect on the three outcomes
- p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1  =  0.0740, p-value =  0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 =  0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 =  0.11390, p-value =  0.0004).” — Estimated treatment effects and statistical significance for organization users
- p. 45 ✓ “For Model ( 5), for example, the value 𝛽1 means that a unit change in Italy_X_After_ban, in this case, the fact that an Italian user that belongs to an organization is within the period of the ChatGPT ban, coincides with an 18.5% change in l_error or in code quality.” — Effect magnitude on code quality for Italian organization users
- p. 45 ✓ “Similarly, a one -unit change in the interaction term would result in collaboration l_collab and code efficiency l_totalEvents showing growths of 7.4% and 11.39% for Italian organization users after the ChatGPT ban, respectively.” — Effect magnitude on collaboration and code efficiency for Italian organization users
- p. 48 ✓ “Regarding (iii), however, our hypothesis was proven wrong, with the ChatGPT ban increasing coding efficiency as shown by an 11.39% positive variation in l_totalEvents.” — Overall estimated effect of the intervention on coding efficiency for organization users
- p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 =  0.0656, p-value =  0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 =  0.0859, p -value =  0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 =  0.0703, p-value =  0.0072).” — Estimated treatment effects and statistical significance for business days
- p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 =  0.0882, p-value =  0.0817).” — Estimated effect and statistical significance on collaboration for organization users on business days
- p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value =  0.0076).” — Estimated effect and statistical significance on code quality for organization users on business days
- p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 =  0.1252, p -value =  0.0019) is the highest obtained for all model specifications in this study.” — Estimated effect and statistical significance on coding efficiency for organization users on business days
- p. 56 ✓ “On business days, coding errors increased by 8.59%, with this increase being statistically significant at the 5% level (𝑝 <  0.05).” — Magnitude and statistical significance of the effect on coding errors on business days
- p. 56 ✓ “The number of error-related commits increased by 20.06% (𝑝 < 0.001) after restricting access to ChatGPT, implying a significant decrease in code quality.” — Magnitude and statistical significance of the effect on coding errors for organizational users on business days
- p. 57 ✓ “For organizations, the ban of ChatGPT in Italy is associated with a statistically significant increase in GitHub actions of approximately 12.12% (𝑝 <  0.001).” — Magnitude and statistical significance of the effect on GitHub actions for organizational users
- p. 57 ✓ “Furthermore, for the subsample containing only organisation-affiliated users on business days, we find a statistically significant increase in the number of GitHub actions of roughly 13.39% following the ban (𝑝 <  0.001), also indicating a reduction in coding efficiency.” — Magnitude and statistical significance of the effect on GitHub actions for organizational users on business days
- p. 59 ✓ “The study employed a DID analysis, more precisely a two -way fixed effects model, to analyze the impact of Italy's ChatGPT ban on GitHub activity over a four-week period from 17/03/2023 to 14/04/2023.” — Research duration and specific date limits
- p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect, controlling for entity and time fixed effects.” — Sample size in terms of total commits and users analyzed
- p. 60 ✓ “On average, users affiliated with organisations show a 12.12% (𝑝 < 0.001) increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT, while for individual users no significant effect is found.” — Summary of the estimated effect on coding efficiency for organization users
- p. 60 ✓ “Similarly, regarding development activity on business days, we find an 8.91% (𝑝 < 0.01) increase in coding errors after the introduction of the ban, indicating a decrease in code quality, as opposed to no significant effect for weekends and public holidays.” — Summary of the estimated effect on coding errors on business days
- p. 60 ✓ “RQ6: Finally, for a subgroup of only organization -affiliated software developers which are active on business days, we find a statistically significant increase in coding errors (20.6%, 𝑝 < 0.001) and GitHub actions (13.39%, 𝑝 < 0.001) for Italian software developers after the” — Summary of the estimated effects on coding errors and efficiency for organization users on business days
- p. 62 ✓ “Especially adding to existing work by Kreitmeir and Raschky (2023) , who find that the output of Italian developers on GitHub decreased by around 50% in the first two business days after the ban but recovered after that, we expanded the analysis to further areas of interest.” — Effect magnitude found in prior literature

## c. The estimates mapped to the estimands

### E1 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Individual Users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, col (1), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 29008 | 0.052 | 0.052 | difference_in_differences | log points | 0.0363 |  | 0.1522 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_1 is the main estimate:* Main DID regression results answering RQ4 for individual users on collaboration.

### E2 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Individual Users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 3, col (2), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 18858 | 0.0512 | 0.0512 | difference_in_differences | log points | 0.0459 |  | 0.2649 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_2 is the main estimate:* Main DID regression results answering RQ4 for individual users on code quality.

### E3 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Individual Users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, col (3), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 24118 | 0.0385 | 0.0385 | difference_in_differences | log points | 0.0253 |  | 0.1331 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_3 is the main estimate:* Main DID regression results answering RQ4 for individual users on code efficiency.

### E4 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organizations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, col (4), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 28512 | 0.0740* | 0.074 | difference_in_differences | log points | 0.0443 |  | 0.0947 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1  =  0.0740, p-value =  0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 =  0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 =  0.11390, p-value =  0.0004).” |

*Why est_4 is the main estimate:* Main DID regression results answering RQ4 for organization users on collaboration.

### E5 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organizations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col (5), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 13429 | 0.1850*** | 0.185 | difference_in_differences | log points | 0.0591 |  | 0.0017 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1  =  0.0740, p-value =  0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 =  0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 =  0.11390, p-value =  0.0004).” |

*Why est_5 is the main estimate:* Main DID regression results answering RQ4 for organization users on code quality.

### E6 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organizations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, col (6), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 16210 | 0.1139*** | 0.1139 | difference_in_differences | log points | 0.032 |  | 0.0004 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1  =  0.0740, p-value =  0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 =  0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 =  0.11390, p-value =  0.0004).” |

*Why est_6 is the main estimate:* Main DID regression results answering RQ4 for organization users on code efficiency.

### E7 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Weekend & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 4, col (1), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 15034 | 0.0671 | 0.0671 | difference_in_differences | log points | 0.0724 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_7 is the main estimate:* Main DID regression results answering RQ5 for weekends/holidays on collaboration.

### E8 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Weekend & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 4, col (2), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 8097 | 0.1009 | 0.1009 | difference_in_differences | log points | 0.1042 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_8 is the main estimate:* Main DID regression results answering RQ5 for weekends/holidays on code quality.

### E9 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Weekend & Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 4, col (3), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 9988 | 0.0322 | 0.0322 | difference_in_differences | log points | 0.0379 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_9 is the main estimate:* Main DID regression results answering RQ5 for weekends/holidays on code efficiency.

### E10 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 4, col (4), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 42486 | 0.0656** | 0.0656 | difference_in_differences | log points | 0.0309 |  | 0.0338 |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 =  0.0656, p-value =  0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 =  0.0859, p -value =  0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 =  0.0703, p-value =  0.0072).” |

*Why est_10 is the main estimate:* Main DID regression results answering RQ5 for business days on collaboration.

### E11 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 4, col (5), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 24190 | 0.0859** | 0.0859 | difference_in_differences | log points | 0.0411 |  | 0.0364 |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 =  0.0656, p-value =  0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 =  0.0859, p -value =  0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 =  0.0703, p-value =  0.0072).” |

*Why est_11 is the main estimate:* Main DID regression results answering RQ5 for business days on code quality.

### E12 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 4, col (6), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 30330 | 0.0703*** | 0.0703 | difference_in_differences | log points | 0.0261 |  | 0.0072 |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 =  0.0656, p-value =  0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 =  0.0859, p -value =  0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 =  0.0703, p-value =  0.0072).” |

*Why est_12 is the main estimate:* Main DID regression results answering RQ5 for business days on code efficiency.

### E13 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organization Users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 5, col (1), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 22095 | 0.0882* | 0.0882 | difference_in_differences | log points | -0.0507 |  | 0.0817 |  |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 =  0.0882, p-value =  0.0817).” |

*Why est_13 is the main estimate:* Main DID regression results answering RQ6 for organization users on business days on collaboration.

### E14 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organization Users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 5, col (2), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 10842 | 0.1830*** | 0.183 | difference_in_differences | log points | -0.0685 |  | 0.0076 |  |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value =  0.0076).” |

*Why est_14 is the main estimate:* Main DID regression results answering RQ6 for organization users on business days on code quality.

### E15 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organization Users on Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 5, col (3), row Italy_x_After_ban | DID with user and time FE |  |  |  |  |  |  | 12966 | 0.1252*** | 0.1252 | difference_in_differences | log points | -0.0404 |  | 0.0019 |  |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 =  0.1252, p -value =  0.0019) is the highest obtained for all model specifications in this study.” |

*Why est_15 is the main estimate:* Main DID regression results answering RQ6 for organization users on business days on code efficiency.

### E16 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organizations, at daily relative to the ban's start.

*No estimate mapped.*

### E17 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organizations, at daily relative to the ban's start.

*No estimate mapped.*

### E18 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organizations, at daily relative to the ban's start.

*No estimate mapped.*

### E19 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Business days, at daily relative to the ban's start.

*No estimate mapped.*

### E20 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Business days, at daily relative to the ban's start.

*No estimate mapped.*

### E21 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Business days, at daily relative to the ban's start.

*No estimate mapped.*

### E22 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_collab), for Organization Users on Business days, at daily relative to the ban's start.

*No estimate mapped.*

### E23 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organization Users on Business days, at daily relative to the ban's start.

*No estimate mapped.*

### E24 — In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Organization Users on Business days, at daily relative to the ban's start.

*No estimate mapped.*

### Estimands without a number

- E16: Event study figure with no point estimates printed.
- E17: Event study figure with no point estimates printed.
- E18: Event study figure with no point estimates printed.
- E19: Event study figure with no point estimates printed.
- E20: Event study figure with no point estimates printed.
- E21: Event study figure with no point estimates printed.
- E22: Event study figure with no point estimates printed.
- E23: Event study figure with no point estimates printed.
- E24: Event study figure with no point estimates printed.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 59 ✓) |
| research_design | "natural_experiment" (p. 28 ✓) |
| identification_strategy | "difference_in_differences" (p. 29 ✓) |
| experimental_design | "within_person" (p. 30 ✓) |
| unit_of_analysis | "individual" (p. 59 ✓) |
| data_source | ["online_platform_data"] (p. 22 ✓) |
| period_start_year | 2023 (p. 59 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 59 ✓) |
| period_end_month | 4 |
| sample_size | 10520 (p. 59 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 22 ✓) |
| focus_topic | ["productivity"] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | "The study leverages the ChatGPT ban in Italy as a natural experiment to assess its impact on Italian software developers active on GitHub, using German developers as a control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "GitHub user activity before and during ChatGPT ban" |
| task_label | "programming" (p. 20 ✓) |
| soc_major_group | "15" (p. 19 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "Observational study analyzing platform events like commits, pull requests, and issues." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "German developers" |
| is_baseline | true |
| control_type | "other" (p. 59 ✓) |
| sample_population | "German ones (Control group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 28 ✓) |
| sample_expertise | "not_stated" (p. 59 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Germany"] (p. 59 ✓) |
| n_arm | null (p. 59 ✓) |
| arm_description | "Unrestricted access to ChatGPT (unaffected by ban)" (p. 59 ✓) |
| arm_notes | "Control group developers located in Germany unaffected by the Italian ban." |
| ai_model | "ChatGPT" (p. 59 ✗) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "adoption" (p. 28 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Italian developers" |
| is_baseline | false |
| control_type | null (p. 59 ✓) |
| sample_population | "Italian developers (Treatment group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 28 ✓) |
| sample_expertise | "not_stated" (p. 59 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Italy"] (p. 59 ✓) |
| n_arm | null (p. 59 ✓) |
| arm_description | "ChatGPT ban (loss of access)" (p. 59 ✓) |
| arm_notes | "Treatment group developers in Italy who were subjected to the exogenous shock of a nationwide ChatGPT ban." |
| ai_model | "ChatGPT" (p. 59 ✗) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "adoption" (p. 28 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 87/90.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration (l_collab) | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Individual Users |  | main | ✓ |  |  |  | 0.052 | 0.0363 | 0.1522 | Table 3, col (1), row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Individual Users |  | main | ✓ |  |  |  | 0.0512 | 0.0459 | 0.2649 | Table 3, col (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Individual Users |  | main | ✓ |  |  |  | 0.0385 | 0.0253 | 0.1331 | Table 3, col (3), row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Organizations |  | main | ✓ |  |  |  | 0.0740* | 0.0443 | 0.0947 | Table 3, col (4), row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (5), row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organizations |  | main | ✓ |  |  |  | 0.1850*** | 0.0591 | 0.0017 | Table 3, col (5), row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Organizations |  | main | ✓ |  |  |  | 0.1139*** | 0.032 | 0.0004 | Table 3, col (6), row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Weekend & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Weekend & Holidays |  | main | ✓ |  |  |  | 0.0671 | 0.0724 |  | Table 4, col (1), row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Weekend & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Weekend & Holidays |  | main | ✓ |  |  |  | 0.1009 | 0.1042 |  | Table 4, col (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Weekend & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Weekend & Holidays |  | main | ✓ |  |  |  | 0.0322 | 0.0379 |  | Table 4, col (3), row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Business days |  | main | ✓ |  |  |  | 0.0656** | 0.0309 | 0.0338 | Table 4, col (4), row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (5), row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Business days |  | main | ✓ |  |  |  | 0.0859** | 0.0411 | 0.0364 | Table 4, col (5), row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (6), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Business days |  | main | ✓ |  |  |  | 0.0703*** | 0.0261 | 0.0072 | Table 4, col (6), row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Organization Users on Business days |  | main | ✓ |  |  |  | 0.0882* | -0.0507 | 0.0817 | Table 5, col (1), row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organization Users on Business days |  | main | ✓ |  |  |  | 0.1830*** | -0.0685 | 0.0076 | Table 5, col (2), row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3), row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Organization Users on Business days |  | main | ✓ |  |  |  | 0.1252*** | -0.0404 | 0.0019 | Table 5, col (3), row Italy_x_After_ban |

### Checks: 3 failing, 83 warnings

- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 23): "This collaborative nature extends beyond code; GitHub also offers issue tracking and project management tools that enabl"
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 59): "ChatGPT"
- **fail** `tasks[0].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 59): "ChatGPT"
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
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 22095 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = -0.0507 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 10842 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = -0.0685 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 12966 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = -0.0404 is on the cited page but not in the quote
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].results[0].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[1].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[6].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[7].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[12].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[13].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[18].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[19].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[24].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[25].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `estimates[est_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(1)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_1]` number_not_in_source_row: p_value = 0.1522 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_2]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(2)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_2]` number_not_in_source_row: p_value = 0.2649 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_3]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(3)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_3]` number_not_in_source_row: p_value = 0.1331 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_4]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(4)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_4]` number_not_in_source_row: p_value = 0.0947 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_5]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(5)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_5]` number_not_in_source_row: p_value = 0.0017 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_6]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': '(6)', 'row': 'Italy_x_After_ban', 'page': 44}
- **warn** `estimates[est_6]` number_not_in_source_row: p_value = 0.0004 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_7]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': '(1)', 'row': 'Italy_x_After_ban', 'page': 48}
- **warn** `estimates[est_8]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': '(2)', 'row': 'Italy_x_After_ban', 'page': 48}
- **warn** `estimates[est_9]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': '(3)', 'row': 'Italy_x_After_ban', 'page': 48}
- **warn** `estimates[est_10]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': '(4)', 'row': 'Italy_x_After_ban', 'page': 48}
- **warn** `estimates[est_10]` number_not_in_source_row: p_value = 0.0338 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_11]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': '(5)', 'row': 'Italy_x_After_ban', 'page': 48}
- **warn** `estimates[est_11]` number_not_in_source_row: p_value = 0.0364 is not in the cited row “Italy_x_After_ban” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 3 of 3
- estimands: 24 in both runs, 0 only here, 3 only in r2
- estimates: 9 stable, 6 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/13, tasks 4/4, arms 7/16

Disagreements:

- `study.experimental_design`: the runs give 'within_person' and 'across_person'
- `tasks[0].arms[0].sample_population_type`: the runs give 'professionals_in_domain' and 'general_population'
- `tasks[0].arms[0].sample_expertise`: the runs give 'not_stated' and 'mixed'
- `tasks[0].arms[0].ai_measure`: the runs give 'adoption' and 'exposure'
- `tasks[0].arms[1].sample_population_type`: the runs give 'professionals_in_domain' and 'general_population'
- `tasks[0].arms[1].sample_expertise`: the runs give 'not_stated' and 'mixed'
- `tasks[0].arms[1].ai_model`: the runs give 'ChatGPT' and None
- `tasks[0].arms[1].ai_role`: the runs give 'open_ended_assistance' and 'none'
- `tasks[0].arms[1].is_agentic`: the runs give False and None
- `tasks[0].arms[1].ai_measure`: the runs give 'adoption' and None
- `tasks[0].results[1]`: estimate est_1: run r2 gives p_value=None, role=supporting
- `tasks[0].results[3]`: estimate est_2: run r2 gives p_value=None, role=supporting
- `tasks[0].results[5]`: estimate est_3: run r2 gives p_value=None, role=supporting
- `tasks[0].results[13]`: estimate est_7: run r2 gives role=supporting
- `tasks[0].results[15]`: estimate est_8: run r2 gives role=supporting
- `tasks[0].results[17]`: estimate est_9: run r2 gives role=supporting
