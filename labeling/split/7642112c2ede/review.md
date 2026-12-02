# Split extraction, a trial — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 124,892 input and 49,166 output tokens, about $0.84. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub User Activity Analysis | Analysis of GitHub user activity (commits, pull requests, issues) from Italian and German developers on Python repositories. | Italian and German GitHub users contributing to Python repositories. | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italian users during the ChatGPT ban | Restricted access to ChatGPT (ChatGPT ban) | Italian software developers |  |  | p. 30 ✓ “the post-treatment period, i.e. during the ban of ChatGPT in Italy.” |
| T1 | T1 |  |  | Users with access to ChatGPT | Access to ChatGPT | German users and Italian users before the ban |  |  | p. 29 ✓ “a group of users unaffected by the ban to which the effects in Italy can be compared to. Germany was selected to be the control group” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | collaboration activity-level | log-transformed count | neutral | behaviour |  | other | worker | log-transformed daily collaboration events on GitHub | p. 30 ✓ “For RQ1 for example, it would be the log-transformed collaboration activity-level, defined by its entity (user) and time period.” |
| O2 | error-related commits | log-transformed count | down | performance | error_count | productivity_quality | worker | log-transformed daily error commits on GitHub | p. 56 ✓ “The number of error-related commits increased by 20.06% (p < 0.001) after restricting access to ChatGPT, implying a significant decrease in code quality.” |
| O3 | total efficiency events | log-transformed count | down | performance | output_count | productivity_time | worker | sum of different event types on GitHub | p. 45 ✓ “With an increase of the total events, we can assume that code efficiency decreased during the ban, if we consider that l_totalEvents is measured by the sum of different event types” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C vs T1 | O1 | full sample |  | ai_vs_no_ai |  |  | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E2 | T1 | C vs T1 | O2 | full sample |  | ai_vs_no_ai |  |  | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E3 | T1 | C vs T1 | O3 | full sample |  | ai_vs_no_ai |  |  | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events | p. 60 ✓ “We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E4 | T1 | C vs T1 | O1 | Individual Users |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Individual Users | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E5 | T1 | C vs T1 | O2 | Individual Users |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Individual Users | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E6 | T1 | C vs T1 | O3 | Individual Users |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Individual Users | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E7 | T1 | C vs T1 | O1 | Organizations |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organizations | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E8 | T1 | C vs T1 | O2 | Organizations |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organizations | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E9 | T1 | C vs T1 | O3 | Organizations |  | ai_vs_no_ai |  | Table 3 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organizations | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E10 | T1 | C vs T1 | O1 | Organizations | daily | ai_vs_no_ai |  | Figure 8 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organizations, at daily | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E11 | T1 | C vs T1 | O2 | Organizations | daily | ai_vs_no_ai |  | Figure 9 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organizations, at daily | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E12 | T1 | C vs T1 | O3 | Organizations | daily | ai_vs_no_ai |  | Figure 10 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organizations, at daily | p. 46 ✓ “The following graphs show the results for the three dependent variables analyzed in this section:” |
| E13 | T1 | C vs T1 | O1 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Weekends & Holidays | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E14 | T1 | C vs T1 | O2 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Weekends & Holidays | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E15 | T1 | C vs T1 | O3 | Weekends & Holidays |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Weekends & Holidays | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E16 | T1 | C vs T1 | O1 | Business days |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Business days | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E17 | T1 | C vs T1 | O2 | Business days |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Business days | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E18 | T1 | C vs T1 | O3 | Business days |  | ai_vs_no_ai |  | Table 4 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Business days | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E19 | T1 | C vs T1 | O1 | Business days | daily | ai_vs_no_ai |  | Figure 11 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Business days, at daily | p. 49 ✓ “we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| E20 | T1 | C vs T1 | O2 | Business days | daily | ai_vs_no_ai |  | Figure 12 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Business days, at daily | p. 49 ✓ “we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| E21 | T1 | C vs T1 | O3 | Business days | daily | ai_vs_no_ai |  | Figure 13 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Business days, at daily | p. 49 ✓ “we run three dynamic DID regressions utilizing the same models as introduced in the previous section, with results presented in Figure 11, Figure 12 and Figure 13.” |
| E22 | T1 | C vs T1 | O1 | Organization Users on Business days |  | ai_vs_no_ai |  | Table 5 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organization Users on Business days | p. 51 ✓ “With this narrow subset, we aim to isolate only the significant groups of all results obtained until this point, as shown in Table 5.” |
| E23 | T1 | C vs T1 | O2 | Organization Users on Business days |  | ai_vs_no_ai |  | Table 5 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organization Users on Business days | p. 51 ✓ “With this narrow subset, we aim to isolate only the significant groups of all results obtained until this point, as shown in Table 5.” |
| E24 | T1 | C vs T1 | O3 | Organization Users on Business days |  | ai_vs_no_ai |  | Table 5 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organization Users on Business days | p. 51 ✓ “With this narrow subset, we aim to isolate only the significant groups of all results obtained until this point, as shown in Table 5.” |
| E25 | T1 | C vs T1 | O1 | Organization Users on Business days | daily | ai_vs_no_ai |  | Figure 14 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organization Users on Business days, at daily | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E26 | T1 | C vs T1 | O2 | Organization Users on Business days | daily | ai_vs_no_ai |  | Figure 14 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organization Users on Business days, at daily | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |
| E27 | T1 | C vs T1 | O3 | Organization Users on Business days | daily | ai_vs_no_ai |  | Figure 14 | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organization Users on Business days, at daily | p. 52 ✓ “Looking at the final dynamic regression and thus causality tests results, one can observe in Figure 14.” |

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

| Dependent Variable | Individual Users (1) l_collab | Individual Users (2) l_error | Individual Users (3) l_totalEvents | Organizations (4) l_collab | Organizations (5) l_error | Organizations (6) l_totalEvents |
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

| Dependent Variable | Weekends (1) l_collab | Weekends (2) l_error | Weekends (3) l_totalEvents | Business days (4) l_collab | Business days (5) l_error | Business days (6) l_totalEvents |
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

| Dependent Variable | Organization Users on Business days (1) l_collab | Organization Users on Business days (2) l_error | Organization Users on Business days (3) l_totalEvents |
|---|---|---|---|
| Italy_x_After_ban | 0.0882* | 0.1830*** | 0.1252*** |
| Italy_x_After_ban (SE) | -0.0507 | -0.0685 | -0.0404 |
| Organization users | Yes | Yes | Yes |
| Time Fixed Effects | Yes | Yes | Yes |
| Entity Fixed Effects | 22,095 | 10,842 | 12,966 |
| Observations | 0.0006 | 0.002 | 0.0015 |
| R2 | 0.0012 | 0.0027 | 0.002 |

*Notes:* Estimated impact of treatment for organization users during business days, on collaboration (l_collab), code quality (l_error) and code efficiency (l_totalEvents). Robust standard errors are clustered on the user level, p-values are shown in parentheses. Significance levels denoted by: *p<0.1; **p<0.05; ***p<0.01.

### Figure 1 (p. 9) — Seven Stages of System Development Life Cycle

Diagram showing the stages of system development. No text numbers to extract.

### Figure 2 (p. 15) — ChatGPT training steps and inner workings

Diagram showing ChatGPT training steps. No text numbers to extract.

### Figure 3 (p. 19) — Example of ChatGPT and generative AI's applications in the Software Development Life Cycle

Diagram illustrating applications in software development. No text numbers to extract.

### Figure 4 (p. 24) — Example of a GitHub repository user-interface

Screenshot of GitHub interface. No effect or arm descriptive text numbers to extract.

### Figure 5 (p. 27) — Example of a ForkEvent and PullRequestEvent workflow

Diagram showing a workflow. No text numbers to extract.

### Figure 6 (p. 36) — REST vs GraphQL

Diagram comparing REST and GraphQL. No text numbers to extract.

### Figure 7 (p. 39) — Server Architecture hosting Jupyter and PySpark

Diagram of server architecture. No text numbers to extract.

### Figure 8 (p. 46) — DID Coefficients over time for l_collab

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 9 (p. 47) — DID Coefficients over time for l_error

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 10 (p. 47) — DID Coefficients over time for l_totalEvents

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 11 (p. 49) — DID Coefficients over time for l_collab

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 12 (p. 50) — DID Coefficients over time for l_error

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 13 (p. 51) — DID Coefficients over time for l_totalEvents

Graph showing regression coefficients over time. No transcribed labels to extract.

### Figure 14 (p. 53) — DID Coefficients over time for l_collab, l_error and l_totalEvents

Graph showing regression coefficients over time. No transcribed labels to extract.

### Numbers stated in the text

- p. 35 ✓ “This approach yields a total of 5,372 Python repositories.” — Number of Python repositories found using BigQuery
- p. 35 ✓ “Subsequently, these repositories can be used to filter the full dataframe, resulting in a total of 41,080 events ( 654,271 without checking for primary language ).” — Total events after filtering by BigQuery python repositories
- p. 35 ✓ “Since this represents less than 0.1% (1.5%) of the initial dataset (43,225,558 total), it is necessary to evaluate the second approach – using the GitHub API.” — Percentage of initial dataset represented and total initial dataset size
- p. 35 ✓ “Considering the 5,280,182 unique repositories, retrieving this data would take about 44 days.” — Time required to retrieve data for all unique repositories
- p. 37 ✓ “This approach yields 497,539 unique Python repositories, culminating in a total of 4,521,431 total events within the final dataframe.” — Number of unique Python repositories and total events using GraphQL
- p. 37 ✓ “This represents approximately 10% of the initial dataset, offering an 8.5% increase in data coverage compared to the BigQuery method.” — Percentage of initial dataset and increase in data coverage
- p. 37 ✓ “Considering the voluminous nature of the GitHub Archive dataset, which averages around 1.5 GiB per day of metadata, we focused on a total of 28 days – 14 days before and after the benchmark event, which is the day ChatGPT was banned in Italy – on the 1 st of April 2023 .” — Average metadata size per day and timeframe of the analysis
- p. 37 ✓ “This amounted to approximately 45 GiB of raw data.” — Total amount of raw data processed
- p. 38 ✓ “The research operations were conducted within a containerized instance allocated with 32 cores, 128 GiB RAM, and 256 GiB of disk space.” — Server resources allocated for research operations
- p. 43 ✓ “Therefore, the two public holidays, Good Friday (07/04/2023) and Easter Monday (10/04/2023), are also omitted, reducing the entire sample of 28 days to 18 days for weekdays = 1.” — Reduction of the entire sample for weekdays analysis
- p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” — P-values for the Italy_X_After_ban coefficient for individual users
- p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947), Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017 and Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” — Coefficient and p-value for the effect of the ban on collaboration, code quality, and efficiency for organizations
- p. 45 ✓ “For Model ( 5), for example, the value 𝛽1 means that a unit change in Italy_X_After_ban, in this case, the fact that an Italian user that belongs to an organization is within the period of the ChatGPT ban, coincides with an 18.5% change in l_error or in code quality.” — Interpretation of the coefficient for code quality among organizational users
- p. 45 ✓ “Similarly, a one -unit change in the interaction term would result in collaboration l_collab and code efficiency l_totalEvents showing growths of 7.4% and 11.39% for Italian organization users after the ChatGPT ban, respectively.” — Interpretation of the coefficients for collaboration and code efficiency among organizational users
- p. 46 ✓ “Most coefficients before the ChatGPT ban stands distant to zero, with only three coefficients having this value on their represented confidence interval values, indicating that there are exogenous differences not explained by the model that does not allow us to isolate the ChatGPT ban effect.” — Description of model coefficient results prior to the ban for the l_collab variable
- p. 48 ✓ “Regarding (iii), however, our hypothesis was proven wrong, with the ChatGPT ban increasing coding efficiency as shown by an 11.39% positive variation in l_totalEvents.” — Effect of the ban on coding efficiency
- p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338), Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364 and Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” — Coefficients and p-values for the effect of the ban on business days only
- p. 50 ✓ “Regarding the l_error variable, however, all coefficients before the ban are insignificant and cross the zero line apart from one day −5 before the ban, which could be attributed to outlier effects that, as seen, did not happen again.” — Significance of coefficients before the ban for the l_error variable
- p. 51 ✓ “For l_totalEvents, we cannot comfortably confirm parallel trends, as there are two significant coefficients before the ban, and they show a repeating pattern.” — Number of significant coefficients before the ban for the l_totalEvents variable
- p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” — Coefficient and p-value for the effect of the ban on collaboration for organization users on business days
- p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” — Coefficient and p-value for the effect of the ban on code quality for organization users on business days
- p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” — Coefficient and p-value for the effect of the ban on total events for organization users on business days
- p. 56 ✓ “On business days, coding errors increased by 8.59%, with this increase being statistically significant at the 5% level (𝑝 < 0.05).” — Effect of the ban on coding errors during business days
- p. 56 ✓ “The number of error-related commits increased by 20.06% (𝑝 < 0.001) after restricting access to ChatGPT, implying a significant decrease in code quality.” — Effect of the ban on error-related commits for organization users on business days
- p. 57 ✓ “For organizations, the ban of ChatGPT in Italy is associated with a statistically significant increase in GitHub actions of approximately 12.12% (𝑝 < 0.001).” — Effect of the ban on GitHub actions for organizational users
- p. 57 ✓ “Furthermore, for the subsample containing only organisation-affiliated users on business days, we find a statistically significant increase in the number of GitHub actions of roughly 13.39% following the ban (𝑝 < 0.001), also indicating a reduction in coding efficiency.” — Effect of the ban on GitHub actions for organizational users on business days
- p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect, controlling for entity and time fixed effects.” — Total number of commits and individual users in the dataset
- p. 60 ✓ “On average, users affiliated with organisations show a 12.12% (𝑝 < 0.001) increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT, while for individual users no significant effect is found.” — Effect of the ban on GitHub events for users affiliated with organizations
- p. 60 ✓ “Similarly, regarding development activity on business days, we find an 8.91% (𝑝 < 0.01) increase in coding errors after the introduction of the ban, indicating a decrease in code quality, as opposed to no significant effect for weekends and public holidays.” — Effect of the ban on coding errors during business days
- p. 60 ✓ “RQ6: Finally, for a subgroup of only organization -affiliated software developers which are active on business days, we find a statistically significant increase in coding errors (20.6%, 𝑝 < 0.001) and GitHub actions (13.39%, 𝑝 < 0.001) for Italian software developers after the” — Effect of the ban on coding errors and GitHub actions for organization-affiliated users on business days
- p. 62 ✓ “Especially adding to existing work by Kreitmeir and Raschky (2023) , who find that the output of Italian developers on GitHub decreased by around 50% in the first two business days after the ban but recovered after that, we expanded the analysis to further areas of interest.” — Previous finding on the output decrease of Italian developers after the ban

## c. The estimates mapped to the estimands

### E1 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level

*No estimate mapped.*

### E2 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits

*No estimate mapped.*

### E3 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events

*No estimate mapped.*

### E4 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Individual Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T3_C1 | main | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 29008 | 0.052 | 0.052 | difference_in_differences | log points | 0.0363 |  | 0.1522 |  |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E4_T3_C1 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E5 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Individual Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T3_C2 | main | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 18858 | 0.0512 | 0.0512 | difference_in_differences | log points | 0.0459 |  | 0.2649 |  |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E5_T3_C2 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E6 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Individual Users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T3_C3 | main | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 24118 | 0.0385 | 0.0385 | difference_in_differences | log points | 0.0253 |  | 0.1331 |  |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why E6_T3_C3 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E7 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organizations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T3_C4 | main | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 28512 | 0.0740* | 0.074 | difference_in_differences | log points | 0.0443 |  | 0.0947 | * |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947)” |

*Why E7_T3_C4 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E8 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organizations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T3_C5 | main | Table 3, col Organizations (5) l_error, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 13429 | 0.1850*** | 0.185 | difference_in_differences | log points | 0.0591 |  | 0.0017 | *** |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017” |

*Why E8_T3_C5 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E9 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organizations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T3_C6 | main | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 16210 | 0.1139*** | 0.1139 | difference_in_differences | log points | 0.032 |  | 0.0004 | *** |  | user | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004).” |

*Why E9_T3_C6 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E10 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organizations, at daily

*No estimate mapped.*

### E11 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organizations, at daily

*No estimate mapped.*

### E12 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organizations, at daily

*No estimate mapped.*

### E13 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Weekends & Holidays

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T4_C1 | main | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 15034 | 0.0671 | 0.0671 | difference_in_differences | log points | 0.0724 |  |  |  |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why E13_T4_C1 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E14 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Weekends & Holidays

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_T4_C2 | main | Table 4, col Weekends (2) l_error, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 8097 | 0.1009 | 0.1009 | difference_in_differences | log points | 0.1042 |  |  |  |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why E14_T4_C2 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E15 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Weekends & Holidays

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_T4_C3 | main | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 9988 | 0.0322 | 0.0322 | difference_in_differences | log points | 0.0379 |  |  |  |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why E15_T4_C3 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E16 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T4_C4 | main | Table 4, col Business days (4) l_collab, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 42486 | 0.0656** | 0.0656 | difference_in_differences | log points | 0.0309 |  | 0.0338 | ** |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338)” |

*Why E16_T4_C4 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E17 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_T4_C5 | main | Table 4, col Business days (5) l_error, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 24190 | 0.0859** | 0.0859 | difference_in_differences | log points | 0.0411 |  | 0.0364 | ** |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364” |

*Why E17_T4_C5 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E18 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_T4_C6 | main | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  | 30330 | 0.0703*** | 0.0703 | difference_in_differences | log points | 0.0261 |  | 0.0072 | *** |  | user | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072).” |

*Why E18_T4_C6 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E19 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Business days, at daily

*No estimate mapped.*

### E20 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Business days, at daily

*No estimate mapped.*

### E21 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Business days, at daily

*No estimate mapped.*

### E22 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organization Users on Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_T5_C1 | main | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  |  | 0.0882* | 0.0882 | difference_in_differences | log points | -0.0507 |  | 0.0817 | * |  | user | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817).” |

*Why E22_T5_C1 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E23 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organization Users on Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_T5_C2 | main | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  |  | 0.1830*** | 0.183 | difference_in_differences | log points | -0.0685 |  | 0.0076 | *** |  | user | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076).” |

*Why E23_T5_C2 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E24 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organization Users on Business days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_T5_C3 | main | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences, log-transformed outcome, with user and time fixed effects |  |  |  |  |  |  |  | 0.1252*** | 0.1252 | difference_in_differences | log points | -0.0404 |  | 0.0019 | *** |  | user | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study.” |

*Why E24_T5_C3 is the main estimate:* It is the only estimate of this estimand, presented in the main text.

### E25 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaboration activity-level, for Organization Users on Business days, at daily

*No estimate mapped.*

### E26 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organization Users on Business days, at daily

*No estimate mapped.*

### E27 — In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Organization Users on Business days, at daily

*No estimate mapped.*

### Estimands without a number

- E1: The text describes the comparison on the full sample (e.g., in the Overall Results Discussion) but prints no numerical effect estimates for it.
- E2: The text describes the comparison on the full sample but prints no numerical effect estimates for it.
- E3: The text describes the comparison on the full sample but prints no numerical effect estimates for it.
- E10: Figure 8 plots daily DID coefficients but prints no numeric labels for them.
- E11: Figure 9 plots daily DID coefficients but prints no numeric labels for them.
- E12: Figure 10 plots daily DID coefficients but prints no numeric labels for them.
- E19: Figure 11 plots daily DID coefficients but prints no numeric labels for them.
- E20: Figure 12 plots daily DID coefficients but prints no numeric labels for them.
- E21: Figure 13 plots daily DID coefficients but prints no numeric labels for them.
- E25: Figure 14 plots daily DID coefficients but prints no numeric labels for them.
- E26: Figure 14 plots daily DID coefficients but prints no numeric labels for them.
- E27: Figure 14 plots daily DID coefficients but prints no numeric labels for them.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 59 ✓) |
| research_design | "natural_experiment" (p. 28 ✓) |
| identification_strategy | "difference_in_differences" (p. 29 ✓) |
| experimental_design | "within_person" (p. 30 ✓) |
| unit_of_analysis | "individual" (p. 30 ✓) |
| data_source | ["online_platform_data"] (p. 27 ✓) |
| period_start_year | 2023 (p. 59 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 59 ✓) |
| period_end_month | 4 |
| sample_size | 10520 (p. 59 ✓) |
| preregistered | "not_stated" (p. 59 ✓) |
| preregistration_id | null (p. 59 ✓) |
| also_reported_in | null (p. 59 ✓) |
| incentivized | "not_stated" (p. 59 ✓) |
| focus_topic | "productivity" (p. 7 ✓) |
| focus_topic_secondary | [] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Analysis of GitHub user activity (commits, pull requests, issues) from Italian and German developers on Python repositories." |
| task_label | "programming" (p. 19 ✓) |
| soc_major_group | "15" (p. 55 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italian users during the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 30 ✓) |
| sample_population | "Italian developers" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 55 ✓) |
| sample_expertise | "expert" (p. 55 ✓) |
| sample_representativeness | "non_representative_sample" (p. 59 ✓) |
| countries | ["Italy"] (p. 59 ✓) |
| n_arm | null (p. 30 ✓) |
| arm_description | "Restricted access to ChatGPT (ChatGPT ban)" (p. 30 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Users with access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "German ones (Control group)" (p. 59 ✓) |
| sample_population_type | "professionals_in_domain" (p. 55 ✓) |
| sample_expertise | "expert" (p. 55 ✓) |
| sample_representativeness | "non_representative_sample" (p. 59 ✓) |
| countries | ["Germany", "Italy"] (p. 59 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "Access to ChatGPT" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 40 ✓) |
| ai_use_required | "optional" (p. 40 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 95/95.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 |  | collaboration activity-level | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban |
| T1 | C | T1 | collaboration activity-level | Individual Users |  | main | ✓ |  |  |  | 0.052 | 0.0363 | 0.1522 | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban |
| T1 | T1 |  | error-related commits | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban |
| T1 | C | T1 | error-related commits | Individual Users |  | main | ✓ |  |  |  | 0.0512 | 0.0459 | 0.2649 | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban |
| T1 | T1 |  | total efficiency events | Individual Users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban |
| T1 | C | T1 | total efficiency events | Individual Users |  | main | ✓ |  |  |  | 0.0385 | 0.0253 | 0.1331 | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 |  | collaboration activity-level | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban |
| T1 | C | T1 | collaboration activity-level | Organizations |  | main | ✓ |  |  |  | 0.0740* | 0.0443 | * | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban |
| T1 | T1 |  | error-related commits | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (5) l_error, row Italy_x_After_ban |
| T1 | C | T1 | error-related commits | Organizations |  | main | ✓ |  |  |  | 0.1850*** | 0.0591 | *** | Table 3, col Organizations (5) l_error, row Italy_x_After_ban |
| T1 | T1 |  | total efficiency events | Organizations |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban |
| T1 | C | T1 | total efficiency events | Organizations |  | main | ✓ |  |  |  | 0.1139*** | 0.032 | *** | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 |  | collaboration activity-level | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban |
| T1 | C | T1 | collaboration activity-level | Weekends & Holidays |  | main | ✓ |  |  |  | 0.0671 | 0.0724 |  | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban |
| T1 | T1 |  | error-related commits | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (2) l_error, row Italy_x_After_ban |
| T1 | C | T1 | error-related commits | Weekends & Holidays |  | main | ✓ |  |  |  | 0.1009 | 0.1042 |  | Table 4, col Weekends (2) l_error, row Italy_x_After_ban |
| T1 | T1 |  | total efficiency events | Weekends & Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban |
| T1 | C | T1 | total efficiency events | Weekends & Holidays |  | main | ✓ |  |  |  | 0.0322 | 0.0379 |  | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 |  | collaboration activity-level | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (4) l_collab, row Italy_x_After_ban |
| T1 | C | T1 | collaboration activity-level | Business days |  | main | ✓ |  |  |  | 0.0656** | 0.0309 | ** | Table 4, col Business days (4) l_collab, row Italy_x_After_ban |
| T1 | T1 |  | error-related commits | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (5) l_error, row Italy_x_After_ban |
| T1 | C | T1 | error-related commits | Business days |  | main | ✓ |  |  |  | 0.0859** | 0.0411 | ** | Table 4, col Business days (5) l_error, row Italy_x_After_ban |
| T1 | T1 |  | total efficiency events | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban |
| T1 | C | T1 | total efficiency events | Business days |  | main | ✓ |  |  |  | 0.0703*** | 0.0261 | *** | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 |  | collaboration activity-level | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban |
| T1 | C | T1 | collaboration activity-level | Organization Users on Business days |  | main | ✓ |  |  |  | 0.0882* | -0.0507 | * | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban |
| T1 | T1 |  | error-related commits | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban |
| T1 | C | T1 | error-related commits | Organization Users on Business days |  | main | ✓ |  |  |  | 0.1830*** | -0.0685 | *** | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban |
| T1 | T1 |  | total efficiency events | Organization Users on Business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban |
| T1 | C | T1 | total efficiency events | Organization Users on Business days |  | main | ✓ |  |  |  | 0.1252*** | -0.0404 | *** | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban |

### Checks: 3 failing, 42 warnings

- **fail** `tasks[0].results[25].se` se_nonpositive: se = -0.0507
- **fail** `tasks[0].results[27].se` se_nonpositive: se = -0.0685
- **fail** `tasks[0].results[29].se` se_nonpositive: se = -0.0404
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
- **warn** `estimates[E4_T3_C1]` number_not_in_source_row: p_value = 0.1522 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E5_T3_C2]` number_not_in_source_row: p_value = 0.2649 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E6_T3_C3]` number_not_in_source_row: p_value = 0.1331 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E7_T3_C4]` number_not_in_source_row: p_value = 0.0947 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E8_T3_C5]` number_not_in_source_row: p_value = 0.0017 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E9_T3_C6]` number_not_in_source_row: p_value = 0.0004 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E16_T4_C4]` number_not_in_source_row: p_value = 0.0338 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E17_T4_C5]` number_not_in_source_row: p_value = 0.0364 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E18_T4_C6]` number_not_in_source_row: p_value = 0.0072 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E22_T5_C1]` number_not_in_source_row: p_value = 0.0817 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E23_T5_C2]` number_not_in_source_row: p_value = 0.0076 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[E24_T5_C3]` number_not_in_source_row: p_value = 0.0019 is not in the cited row “Italy_x_After_ban” nor its SE row
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 3 of 3
- estimands: 27 in both runs, 0 only here, 0 only in r2
- estimates: 15 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 12/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also not_stated (1)
