# Split extraction, a trial — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Four passes run 2026-11-04 05:45 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 51,115 input and 10,093 output tokens, about $0.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub user activity | Analysis of daily GitHub events to measure collaboration, code quality, and coding efficiency. | GitHub users from Italy and Germany | p. 29 ✓ “In the following analysis, the effect of the introduction of ChatGPT on GitHub is analyzed by means of a quasi-experimental approach, the Difference-in-Differences (DID) analysis.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | German users | ChatGPT accessible | German GitHub users |  |  | p. 29 ✓ “Germany was selected to be the control group due to several reasons. Primarily, Germany’s economic and technological landscape is closely aligned with Italy’s” |
| T1 | T1 |  |  | Italian users | ChatGPT banned | Italian GitHub users |  |  | p. 28 ✓ “The unexpected regulatory decision by Italy on April 1st, 2023, to ban ChatGPT over concerns of consent and privacy of personal data has provided just such an opportunity.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_collab | Collaboration (l_collab) | log events | neutral | behaviour |  | other | worker | Log-transformed number of daily collaboration-related events on GitHub | p. 30 ✓ “For RQ1 for example, it would be the log-transformed collaboration activity-level, defined by its entity (user) and time period.” |
| out_error | Code quality (l_error) | log events | down | performance | error_count | productivity_quality | worker | Log-transformed number of error commits | p. 45 ✓ “Regarding code quality, we can conclude a positive change in the parameter, which implies that more errors have been made after the ban, meaning that the code quality decreased.” |
| out_efficiency | Code efficiency (l_totalEvents) | log events | down | performance | output_count | productivity_time | worker | Log-transformed total number of efficiency-related events | p. 45 ✓ “With an increase of the total events, we can assume that code efficiency decreased during the ban, if we consider that l_totalEvents is measured by the sum of different event types” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_collab | Full sample |  | other | itt |  | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Full sample. | p. 55 ✓ “In examining the impact of ChatGPT's ban on collaborative efforts among software developers, the analysis reveals significant coefficients indicating a change in collaboration levels.” |
| est_2 | T1 | T1 vs C | out_error | Full sample |  | other | itt |  | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Full sample. | p. 56 ✓ “Initially, the results for the full sample did not allow to infer causality due to the violation of parallel trends, thereby suggesting that the ban's effect was not universal across all developers.” |
| est_3 | T1 | T1 vs C | out_efficiency | Full sample |  | other | itt |  | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Full sample. | p. 57 ✓ “Analyzing the impact of ChatGPT's ban on coding efficiency among software developers, the overall results do not support a significant change in coding efficiency, as evidenced by the lack of significant coefficients.” |
| est_4 | T1 | T1 vs C | out_collab | Individual users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Individual users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_5 | T1 | T1 vs C | out_error | Individual users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Individual users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_6 | T1 | T1 vs C | out_efficiency | Individual users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Individual users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_7 | T1 | T1 vs C | out_collab | Organization users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_8 | T1 | T1 vs C | out_error | Organization users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_9 | T1 | T1 vs C | out_efficiency | Organization users |  | other | itt | Table 3 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users. | p. 44 ✓ “As mentioned before, three of these were run on a specific subset with only individuals (1), (2), and (3), that do not belong to organizations, presented on the left side of the table, and the other three, (4), (5), (6), on an organization user exclusive subset, as can be seen in the right side of the table below.” |
| est_10 | T1 | T1 vs C | out_collab | Weekends and holidays |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Weekends and holidays. | p. 48 ✓ “This allows the division of the dataset into two subsets, one containing only weekends and public holidays and the other containing only business days.” |
| est_11 | T1 | T1 vs C | out_error | Weekends and holidays |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Weekends and holidays. | p. 48 ✓ “This allows the division of the dataset into two subsets, one containing only weekends and public holidays and the other containing only business days.” |
| est_12 | T1 | T1 vs C | out_efficiency | Weekends and holidays |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Weekends and holidays. | p. 48 ✓ “This allows the division of the dataset into two subsets, one containing only weekends and public holidays and the other containing only business days.” |
| est_13 | T1 | T1 vs C | out_collab | Business days |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Business days. | p. 48 ✓ “The business days-only regression results are similar to those obtained for the subsample that only includes organizations.” |
| est_14 | T1 | T1 vs C | out_error | Business days |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Business days. | p. 48 ✓ “The business days-only regression results are similar to those obtained for the subsample that only includes organizations.” |
| est_15 | T1 | T1 vs C | out_efficiency | Business days |  | other | itt | Table 4 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Business days. | p. 48 ✓ “The business days-only regression results are similar to those obtained for the subsample that only includes organizations.” |
| est_16 | T1 | T1 vs C | out_collab | Organization users on business days |  | other | itt | Table 5 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| est_17 | T1 | T1 vs C | out_error | Organization users on business days |  | other | itt | Table 5 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| est_18 | T1 | T1 vs C | out_efficiency | Organization users on business days |  | other | itt | Table 5 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| est_19 | T1 | T1 vs C | out_collab | Organization users | over time | other | itt | Figure 8 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users, at over time. | p. 46 ✓ “For l_collab, the dynamic DID results violate the parallel trends assumption.” |
| est_20 | T1 | T1 vs C | out_error | Organization users | over time | other | itt | Figure 9 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users, at over time. | p. 47 ✓ “Similarly, for l_error, while there are few coefficient confidence interval values either including or being very close to zero, we still cannot confirm parallel trends in this case.” |
| est_21 | T1 | T1 vs C | out_efficiency | Organization users | over time | other | itt | Figure 10 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users, at over time. | p. 47 ✓ “Looking at l_totalEvents, however, we can confirm the parallel trends assumption before the ChatGPT ban, as the coefficients before the ban are found to be close to zero, not statistically significant, as well as stable and consistently within a narrow range.” |
| est_22 | T1 | T1 vs C | out_collab | Business days | over time | other | itt | Figure 11 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Business days, at over time. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| est_23 | T1 | T1 vs C | out_error | Business days | over time | other | itt | Figure 12 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Business days, at over time. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| est_24 | T1 | T1 vs C | out_efficiency | Business days | over time | other | itt | Figure 13 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Business days, at over time. | p. 49 ✓ “To verify whether the shown coefficient values and significance do present causal effects now that we have eliminated a big part of the previously demonstrated heterogeneity, we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| est_25 | T1 | T1 vs C | out_collab | Organization users on business days | over time | other | itt | Figure 14 | In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users on business days, at over time. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14. Examining all three outcomes, we can affirm that two of them, l_error and l_totalEvents, present sufficient evidence to confirm parallel trends” |
| est_26 | T1 | T1 vs C | out_error | Organization users on business days | over time | other | itt | Figure 14 | In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users on business days, at over time. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14. Examining all three outcomes, we can affirm that two of them, l_error and l_totalEvents, present sufficient evidence to confirm parallel trends” |
| est_27 | T1 | T1 vs C | out_efficiency | Organization users on business days | over time | other | itt | Figure 14 | In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users on business days, at over time. | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14. Examining all three outcomes, we can affirm that two of them, l_error and l_totalEvents, present sufficient evidence to confirm parallel trends” |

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

### Table 2 (p. 42) — Matrix showing the sizes of the new samples.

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

### Table 3 (p. 44) — Estimated impact of treatment for individual or organization-related users

Cells found on the page: 32/32 (table_cells).

| Dependent Variable | l_collab | l_error | l_totalEvents | l_collab | l_error | l_totalEvents |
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

| Dependent Variable | l_collab | l_error | l_totalEvents | l_collab | l_error | l_totalEvents |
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

| Dependent Variable | l_collab | l_error | l_totalEvents |
|---|---|---|---|
| Italy_x_After_ban | 0.0882* | 0.1830*** | 0.1252*** |
| Italy_x_After_ban (SE) | -0.0507 | -0.0685 | -0.0404 |
| Organization users | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes |
| Entity Fixed Effects | 22,095 | 10,842 | 12,966 |
| Observations | 0.0006 | 0.002 | 0.0015 |
| R2 | 0.0012 | 0.0027 | 0.002 |

*Notes:* Estimated impact of treatment for organization users during business days, on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents). Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Figure 8 (p. 46) — Figure 8: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 9 (p. 47) — Figure 9: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 10 (p. 47) — Figure 10: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 11 (p. 49) — Figure 11: DID Coefficients over time for l_collab : Black dots represent DID regression coefficients for daily GitHub collaboration pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 12 (p. 50) — Figure 12: DID Coefficients over time for l_error : Black dots represent DID regression coefficients for daily GitHub log error commits pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 13 (p. 51) — Figure 13: DID Coefficients over time for l_totalEvents : Black dots represent DID regression coefficients for daily GitHub log total efficiency events pre and post -ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Figure 14 (p. 53) — Figure 14: DID Coefficients over time for l_collab, l_error and l_totalEvents: Black dots represent DID regression coefficients for daily GitHub collaboration pre - and post-ChatGPT ban. Vertical bars indicate 95% confidence intervals, clustered at the user level. The timeline reflects days relative to the ban's start, with day -1 (31/03/23) as the omitted reference.

A dynamic difference-in-differences plot without explicitly printed numerical effect estimates.

### Numbers stated in the text

- p. 34 ✓ “This approach yields a total of 5,372 Python repositories.” — Sample size resulting from BigQuery filtering
- p. 34 ✓ “Subsequently, these repositories can be used to filter the full dataframe, resulting in a total of 41,080 events ( 654,271 without checking for primary language ).” — Sample size in terms of events from filtered repositories
- p. 34 ✓ “Since this represents less than 0.1% (1.5%) of the initial dataset (43,225,558 total), it is necessary to evaluate the second approach – using the GitHub API.” — Percentage and total size of the initial dataset
- p. 35 ✓ “Considering the 5,280,182 unique repositories, retrieving this data would take about 44 days.” — Total unique repositories and estimated time
- p. 37 ✓ “This approach yields 497,539 unique Python repositories, culminating in a total of 4,521,431 total events within the final dataframe.” — Sample size resulting from the GitHub API approach
- p. 37 ✓ “This represents approximately 10% of the initial dataset, offering an 8.5% increase in data coverage compared to the BigQuery method.” — Percentage of initial dataset coverage from GitHub API approach
- p. 37 ✓ “Considering the voluminous nature of the GitHub Archive dataset, which averages around 1.5 GiB per day of metadata, we focused on a total of 28 days – 14 days before and after the benchmark event, which is the day ChatGPT was banned in Italy – on the 1 st of April 2023 .” — Timeframe scope of the dataset
- p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” — Regression coefficients and p-values for organizational users
- p. 45 ✓ “For Model ( 5), for example, the value 𝛽1 means that a unit change in Italy_X_After_ban, in this case, the fact that an Italian user that belongs to an organization is within the period of the ChatGPT ban, coincides with an 18.5% change in l_error or in code quality.” — Interpretation of the coefficient for code quality
- p. 45 ✓ “Similarly, a one -unit change in the interaction term would result in collaboration l_collab and code efficiency l_totalEvents showing growths of 7.4% and 11.39% for Italian organization users after the ChatGPT ban, respectively.” — Interpretation of coefficients for collaboration and code efficiency
- p. 48 ✓ “Regarding (iii), however, our hypothesis was proven wrong, with the ChatGPT ban increasing coding efficiency as shown by an 11.39% positive variation in l_totalEvents.” — Effect magnitude on coding efficiency
- p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” — Regression coefficients and p-values for business days
- p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” — Effect estimate for collaboration on business days for organizational users
- p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” — Effect estimate for code quality on business days for organizational users
- p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” — Effect estimate for code efficiency on business days for organizational users
- p. 56 ✓ “On business days, coding errors increased by 8.59%, with this increase being statistically significant at the 5% level (𝑝 < 0.05).” — Percentage effect of ChatGPT ban on coding errors during business days
- p. 56 ✓ “The number of error-related commits increased by 20.06% (𝑝 < 0.001) after restricting access to ChatGPT, implying a significant decrease in code quality.” — Percentage effect of ChatGPT ban on error-related commits for organization-affiliated users on business days
- p. 57 ✓ “For organizations, the ban of ChatGPT in Italy is associated with a statistically significant increase in GitHub actions of approximately 12.12% (𝑝 < 0.001).” — Percentage effect on GitHub actions for organizational users
- p. 57 ✓ “Furthermore, for the subsample containing only organisation-affiliated users on business days, we find a statistically significant increase in the number of GitHub actions of roughly 13.39% following the ban (𝑝 < 0.001), also indicating a reduction in coding efficiency.” — Percentage effect on GitHub actions for organization-affiliated users on business days
- p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect, controlling for entity and time fixed effects.” — Overall sample size of commits and individual users
- p. 60 ✓ “On average, users affiliated with organisations show a 12.12% (𝑝 < 0.001) increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT, while for individual users no significant effect is found.” — Percentage effect on GitHub events for organizational users
- p. 60 ✓ “Similarly, regarding development activity on business days, we find an 8.91% (𝑝 < 0.01) increase in coding errors after the introduction of the ban, indicating a decrease in code quality, as opposed to no significant effect for weekends and public holidays.” — Percentage effect on coding errors for business days
- p. 60 ✓ “RQ6: Finally, for a subgroup of only organization -affiliated software developers which are active on business days, we find a statistically significant increase in coding errors (20.6%, 𝑝 < 0.001) and GitHub actions (13.39%, 𝑝 < 0.001) for Italian software developers after the” — Percentage effects on coding errors and actions for organizational developers on business days

## c. The estimates mapped to the estimands

### est_1 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Full sample.

*No estimate mapped.*

### est_2 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Full sample.

*No estimate mapped.*

### est_3 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Full sample.

*No estimate mapped.*

### est_4 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | supporting | Table 3, col l_collab, row Italy_x_After_ban | Two-way fixed effects DID regression for individual users. |  |  |  |  |  |  | 29008 | 0.052 | 0.052 | difference_in_differences | log events | 0.0363 |  |  |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” |  |

### est_5 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | supporting | Table 3, col l_error, row Italy_x_After_ban | Two-way fixed effects DID regression for individual users. |  |  |  |  |  |  | 18858 | 0.0512 | 0.0512 | difference_in_differences | log events | 0.0459 |  |  |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” |  |

### est_6 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | supporting | Table 3, col l_totalEvents, row Italy_x_After_ban | Two-way fixed effects DID regression for individual users. |  |  |  |  |  |  | 24118 | 0.0385 | 0.0385 | difference_in_differences | log events | 0.0253 |  |  |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” |  |

### est_7 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 3, col l_collab, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users. |  |  |  |  |  |  | 28512 | 0.0740* | 0.074 | difference_in_differences | log events | 0.0443 |  | 0.0947 | *p<0.1 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947)” |

*Why est_7_1 is the main estimate:* The text highlights the significance of the results for organization-related users, confirming the hypothesis that organizations depend more on ChatGPT.

### est_8 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table 3, col l_error, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users. |  |  |  |  |  |  | 13429 | 0.1850*** | 0.185 | difference_in_differences | log events | 0.0591 |  | 0.0017 | ***p<0.01 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017” |

*Why est_8_1 is the main estimate:* The text highlights the significance of the results for organization-related users, confirming the hypothesis that organizations depend more on ChatGPT.

### est_9 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table 3, col l_totalEvents, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users. |  |  |  |  |  |  | 16210 | 0.1139*** | 0.1139 | difference_in_differences | log events | 0.032 |  | 0.0004 | ***p<0.01 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” |

*Why est_9_1 is the main estimate:* The text highlights the significance of the results for organization-related users, confirming the hypothesis that organizations depend more on ChatGPT.

### est_10 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Weekends and holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | supporting | Table 4, col l_collab, row Italy_x_After_ban | Two-way fixed effects DID regression for weekends and holidays. |  |  |  |  |  |  | 15034 | 0.0671 | 0.0671 | difference_in_differences | log events | 0.0724 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

### est_11 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Weekends and holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | supporting | Table 4, col l_error, row Italy_x_After_ban | Two-way fixed effects DID regression for weekends and holidays. |  |  |  |  |  |  | 8097 | 0.1009 | 0.1009 | difference_in_differences | log events | 0.1042 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

### est_12 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Weekends and holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | supporting | Table 4, col l_totalEvents, row Italy_x_After_ban | Two-way fixed effects DID regression for weekends and holidays. |  |  |  |  |  |  | 9988 | 0.0322 | 0.0322 | difference_in_differences | log events | 0.0379 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

### est_13 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | Table 4, col l_collab, row Italy_x_After_ban | Two-way fixed effects DID regression for business days. |  |  |  |  |  |  | 42486 | 0.0656** | 0.0656 | difference_in_differences | log events | 0.0309 |  | 0.0338 | **p<0.05 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338)” |

*Why est_13_1 is the main estimate:* Main results for business days indicating significant changes during professional work hours.

### est_14 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 4, col l_error, row Italy_x_After_ban | Two-way fixed effects DID regression for business days. |  |  |  |  |  |  | 24190 | 0.0859** | 0.0859 | difference_in_differences | log events | 0.0411 |  | 0.0364 | **p<0.05 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364” |

*Why est_14_1 is the main estimate:* Main results for business days indicating significant changes during professional work hours.

### est_15 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | Table 4, col l_totalEvents, row Italy_x_After_ban | Two-way fixed effects DID regression for business days. |  |  |  |  |  |  | 30330 | 0.0703*** | 0.0703 | difference_in_differences | log events | 0.0261 |  | 0.0072 | ***p<0.01 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” |

*Why est_15_1 is the main estimate:* Main results for business days indicating significant changes during professional work hours.

### est_16 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table 5, col l_collab, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users on business days. |  |  |  |  |  |  | 22095 | 0.0882* | 0.0882 | difference_in_differences | log events | -0.0507 |  | 0.0817 | *p<0.1 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” |

*Why est_16_1 is the main estimate:* Main results isolating organizational users on business days to focus tightly on professional developers.

### est_17 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | Table 5, col l_error, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users on business days. |  |  |  |  |  |  | 10842 | 0.1830*** | 0.183 | difference_in_differences | log events | -0.0685 |  | 0.0076 | ***p<0.01 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” |

*Why est_17_1 is the main estimate:* Main results isolating organizational users on business days to focus tightly on professional developers.

### est_18 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | Table 5, col l_totalEvents, row Italy_x_After_ban | Two-way fixed effects DID regression for organization users on business days. |  |  |  |  |  |  | 12966 | 0.1252*** | 0.1252 | difference_in_differences | log events | -0.0404 |  | 0.0019 | ***p<0.01 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” |

*Why est_18_1 is the main estimate:* Main results isolating organizational users on business days to focus tightly on professional developers.

### est_19 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users, at over time.

*No estimate mapped.*

### est_20 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users, at over time.

*No estimate mapped.*

### est_21 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users, at over time.

*No estimate mapped.*

### est_22 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Business days, at over time.

*No estimate mapped.*

### est_23 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Business days, at over time.

*No estimate mapped.*

### est_24 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Business days, at over time.

*No estimate mapped.*

### est_25 — In GitHub user activity, Italian users versus German users on Collaboration (l_collab), for Organization users on business days, at over time.

*No estimate mapped.*

### est_26 — In GitHub user activity, Italian users versus German users on Code quality (l_error), for Organization users on business days, at over time.

*No estimate mapped.*

### est_27 — In GitHub user activity, Italian users versus German users on Code efficiency (l_totalEvents), for Organization users on business days, at over time.

*No estimate mapped.*

### Estimands without a number

- est_1: The authors do not report numerical results for the full sample, proceeding directly to the subgroup analyses.
- est_2: The authors do not report numerical results for the full sample, proceeding directly to the subgroup analyses.
- est_3: The authors do not report numerical results for the full sample, proceeding directly to the subgroup analyses.
- est_19: Dynamic difference-in-differences coefficients are plotted in Figure 8 but no numerical values are printed.
- est_20: Dynamic difference-in-differences coefficients are plotted in Figure 9 but no numerical values are printed.
- est_21: Dynamic difference-in-differences coefficients are plotted in Figure 10 but no numerical values are printed.
- est_22: Dynamic difference-in-differences coefficients are plotted in Figure 11 but no numerical values are printed.
- est_23: Dynamic difference-in-differences coefficients are plotted in Figure 12 but no numerical values are printed.
- est_24: Dynamic difference-in-differences coefficients are plotted in Figure 13 but no numerical values are printed.
- est_25: Dynamic difference-in-differences coefficients are plotted in Figure 14 but no numerical values are printed.
- est_26: Dynamic difference-in-differences coefficients are plotted in Figure 14 but no numerical values are printed.
- est_27: Dynamic difference-in-differences coefficients are plotted in Figure 14 but no numerical values are printed.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 30 ✓) |
| research_design | "natural_experiment" (p. 7 ✓) |
| identification_strategy | "difference_in_differences" (p. 29 ✓) |
| experimental_design | "across_person" (p. 59 ✓) |
| unit_of_analysis | "individual" (p. 30 ✓) |
| data_source | ["online_platform_data"] (p. 27 ✓) |
| period_start_year | 2023 (p. 34 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 34 ✓) |
| period_end_month | 4 |
| sample_size | 10520 (p. 59 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 22 ✓) |
| focus_topic | "productivity" (p. 8 ✓) |
| focus_topic_secondary | [] (p. 8 ✓) |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | "The paper uses the ban of ChatGPT in Italy as a natural experiment to measure its impact on software development outcomes on GitHub, using a Difference-in-Differences design with German users as the control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "GitHub user activity" |
| task_label | "programming" (p. 59 ✓) |
| soc_major_group | "15" (p. 12 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "The task encompasses general software development activities recorded as events on GitHub, evaluated for collaboration, code quality, and efficiency." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "German users" |
| is_baseline | true |
| control_type | "other" (p. 29 ✓) |
| sample_population | "German ones (Control group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 59 ✓) |
| sample_expertise | "mixed" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Germany"] (p. 59 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "ChatGPT accessible" (p. 29 ✓) |
| arm_notes | "German users were used as the control group because they maintained access to ChatGPT throughout the observation period." |
| ai_model | "ChatGPT" (p. 59 ✗) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "adoption" (p. 40 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Italian users" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "Italian developers (Treatment group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 59 ✓) |
| sample_expertise | "mixed" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 61 ✓) |
| countries | ["Italy"] (p. 59 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "ChatGPT banned" (p. 28 ✓) |
| arm_notes | "This group consists of users situated in Italy who were affected by the sudden ban on ChatGPT." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 24 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 84/85.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Collaboration (l_collab) | Individual users |  | supporting |  |  |  |  | 0.052 | 0.0363 |  | Table 3, col l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Individual users |  | supporting |  |  |  |  | 0.0512 | 0.0459 |  | Table 3, col l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Individual users |  | supporting |  |  |  |  | 0.0385 | 0.0253 |  | Table 3, col l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Organization users |  | main | ✓ |  |  |  | 0.0740* | 0.0443 | *p<0.1 | Table 3, col l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organization users |  | main | ✓ |  |  |  | 0.1850*** | 0.0591 | ***p<0.01 | Table 3, col l_error, row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Organization users |  | main | ✓ |  |  |  | 0.1139*** | 0.032 | ***p<0.01 | Table 3, col l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Weekends and holidays |  | supporting |  |  |  |  | 0.0671 | 0.0724 |  | Table 4, col l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Weekends and holidays |  | supporting |  |  |  |  | 0.1009 | 0.1042 |  | Table 4, col l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Weekends and holidays |  | supporting |  |  |  |  | 0.0322 | 0.0379 |  | Table 4, col l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Business days |  | main | ✓ |  |  |  | 0.0656** | 0.0309 | **p<0.05 | Table 4, col l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Business days |  | main | ✓ |  |  |  | 0.0859** | 0.0411 | **p<0.05 | Table 4, col l_error, row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Business days |  | main | ✓ |  |  |  | 0.0703*** | 0.0261 | ***p<0.01 | Table 4, col l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration (l_collab) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration (l_collab) | Organization users on business days |  | main | ✓ |  |  |  | 0.0882* | -0.0507 | *p<0.1 | Table 5, col l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organization users on business days |  | main | ✓ |  |  |  | 0.1830*** | -0.0685 | ***p<0.01 | Table 5, col l_error, row Italy_x_After_ban |
| T1 | C |  | Code efficiency (l_totalEvents) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Code efficiency (l_totalEvents) | Organization users on business days |  | main | ✓ |  |  |  | 0.1252*** | -0.0404 | ***p<0.01 | Table 5, col l_totalEvents, row Italy_x_After_ban |

### Checks: 19 failing, 84 warnings

- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 59): "ChatGPT"
- **fail** `estimates[est_7_1]` source_cell_mismatch: effect 0.074 is not printed in the cited cell “0.052” (Table 3, row “Italy_x_After_ban”, column “l_collab”)
- **fail** `estimates[est_8_1]` source_cell_mismatch: effect 0.185 is not printed in the cited cell “0.0512” (Table 3, row “Italy_x_After_ban”, column “l_error”)
- **fail** `estimates[est_9_1]` source_cell_mismatch: effect 0.1139 is not printed in the cited cell “0.0385” (Table 3, row “Italy_x_After_ban”, column “l_totalEvents”)
- **fail** `estimates[est_13_1]` source_cell_mismatch: effect 0.0656 is not printed in the cited cell “0.0671” (Table 4, row “Italy_x_After_ban”, column “l_collab”)
- **fail** `estimates[est_14_1]` source_cell_mismatch: effect 0.0859 is not printed in the cited cell “0.1009” (Table 4, row “Italy_x_After_ban”, column “l_error”)
- **fail** `estimates[est_15_1]` source_cell_mismatch: effect 0.0703 is not printed in the cited cell “0.0322” (Table 4, row “Italy_x_After_ban”, column “l_totalEvents”)
- **fail** `estimates[est_4_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 1): est_4_1, est_7_1
- **fail** `estimates[est_5_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 2): est_5_1, est_8_1
- **fail** `estimates[est_6_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 3): est_6_1, est_9_1
- **fail** `estimates[est_10_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 1): est_10_1, est_13_1
- **fail** `estimates[est_11_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 2): est_11_1, est_14_1
- **fail** `estimates[est_12_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 3): est_12_1, est_15_1
- **fail** `estimates[est_7_1]` se_differs_from_table: se 0.0443 but the table prints “(0.0363)”
- **fail** `estimates[est_8_1]` se_differs_from_table: se 0.0591 but the table prints “(0.0459)”
- **fail** `estimates[est_9_1]` se_differs_from_table: se 0.032 but the table prints “(0.0253)”
- **fail** `estimates[est_13_1]` se_differs_from_table: se 0.0309 but the table prints “(0.0724)”
- **fail** `estimates[est_14_1]` se_differs_from_table: se 0.0411 but the table prints “(0.1042)”
- **fail** `estimates[est_15_1]` se_differs_from_table: se 0.0261 but the table prints “(0.0379)”
- **warn** `tasks[0].results[0].effect:n_obs` number_on_page_not_in_quote: n_obs = 29008 is on the cited page but not in the quote
- **warn** `tasks[0].results[0].effect:se` number_on_page_not_in_quote: se = 0.0363 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 18858 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0459 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 24118 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0253 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 28512 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0443 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 13429 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0591 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 16210 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 15034 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0724 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 8097 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.1042 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 9988 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0379 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 42486 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0309 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 24190 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.0411 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 30330 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0261 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 22095 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = -0.0507 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 10842 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = -0.0685 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 12966 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = -0.0404 is on the cited page but not in the quote
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].results[0].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[0].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[1].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[2].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[3].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[4].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[4].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[6].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[8].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[9].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[9].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[10].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[11].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[12].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[13].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[13].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[15].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[17].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[18].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[19].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[19].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[21].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[23].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `estimates[est_7_1]` number_not_in_source_row: p_value = 0.0947 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_8_1]` number_not_in_source_row: p_value = 0.0017 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_9_1]` number_not_in_source_row: p_value = 0.0004 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_13_1]` number_not_in_source_row: p_value = 0.0338 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_14_1]` number_not_in_source_row: p_value = 0.0364 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_15_1]` number_not_in_source_row: p_value = 0.0072 is not in the cited row “Italy_x_After_ban” nor its SE row
- …
