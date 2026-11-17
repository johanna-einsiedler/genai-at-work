# Split extraction, a trial — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Four passes run 2026-11-18 00:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 149,564 input and 61,877 output tokens, about $1.04. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software development activity on GitHub | GitHub user activity, including collaboration events, error commits, and total events, comparing Italian and German developers to measure the impact of the ChatGPT ban. | Italian and German GitHub users | p. 59 ✓ “A dataset spanning 244,401 commits from 10,520 individual users contrasts Italian developers (Treatment group) with German ones (Control group) to quantify the ban's effect” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italian developers during the ban | No access to ChatGPT (banned) | Italian developers during the ChatGPT ban |  |  | p. 28 ✓ “The unexpected regulatory decision by Italy on April 1st, 2023, to ban ChatGPT over concerns of consent and privacy of personal data has provided just such an opportunity.” |
| T1 | T1 |  |  | German developers and Italian developers pre-ban | Access to ChatGPT | German developers, and Italian developers before the ban |  |  | p. 29 ✓ “Germany was selected to be the control group due to several reasons. Primarily, Germany’s economic and technological landscape is closely aligned with Italy’s” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Collaboration activity (l_collab) | log actions | up | behaviour |  | other | worker | Log-transformed number of collaboration-related GitHub events | p. 44 ✓ “Table 3: Estimated impact of treatment for individual or organization-related users on collaboration (l_collab), code quality (l_error) and Code Efficiency (l_totalEvents).” |
| O2 | Code quality (l_error) | log error commits | down | performance | error_count | productivity_quality | worker | Log-transformed number of error-related commits | p. 45 ✓ “Regarding code quality, we can conclude a positive change in the parameter, which implies that more errors have been made after the ban, meaning that the code quality decreased” |
| O3 | Coding efficiency (l_totalEvents) | log total events | down | performance | output_count | productivity_time | worker | Log-transformed total number of events | p. 45 ✓ “With an increase of the total events, we can assume that code efficiency decreased during the ban, if we consider that l_totalEvents is measured by the sum of different event types” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  |  | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Full sample. | p. 60 ✓ “RQ1 - RQ3: We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E2 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  |  | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Full sample. | p. 60 ✓ “RQ1 - RQ3: We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E3 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  |  | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Full sample. | p. 60 ✓ “RQ1 - RQ3: We do not find empirical evidence, that the introduction of ChatGPT significantly affects collaboration, code quality or coding efficiency among software developers in the full sample.” |
| E4 | T1 | T1 vs C | O1 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E5 | T1 | T1 vs C | O2 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E6 | T1 | T1 vs C | O3 | Individual users |  | ai_vs_no_ai |  | Table 3 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Individual users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E7 | T1 | T1 vs C | O1 | Organization users |  | ai_vs_no_ai |  | Table 3, Figure 8 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E8 | T1 | T1 vs C | O2 | Organization users |  | ai_vs_no_ai |  | Table 3, Figure 9 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E9 | T1 | T1 vs C | O3 | Organization users |  | ai_vs_no_ai |  | Table 3, Figure 10 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Organization users. | p. 44 ✓ “The results of the six regressions ran for this analysis can be observed below in Table 3 showing an apparent disparity between the two groups.” |
| E10 | T1 | T1 vs C | O1 | Weekends and Holidays |  | ai_vs_no_ai |  | Table 4 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Weekends and Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E11 | T1 | T1 vs C | O2 | Weekends and Holidays |  | ai_vs_no_ai |  | Table 4 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Weekends and Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E12 | T1 | T1 vs C | O3 | Weekends and Holidays |  | ai_vs_no_ai |  | Table 4 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Weekends and Holidays. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E13 | T1 | T1 vs C | O1 | Business days |  | ai_vs_no_ai |  | Table 4, Figure 11 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E14 | T1 | T1 vs C | O2 | Business days |  | ai_vs_no_ai |  | Table 4, Figure 12 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E15 | T1 | T1 vs C | O3 | Business days |  | ai_vs_no_ai |  | Table 4, Figure 13 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Business days. | p. 48 ✓ “Table 4 presents this section’s results based on the second approach to identifying professional software development projects by utilizing the weekday variable.” |
| E16 | T1 | T1 vs C | O1 | Organization users on business days |  | ai_vs_no_ai |  | Table 5, Figure 14 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E17 | T1 | T1 vs C | O2 | Organization users on business days |  | ai_vs_no_ai |  | Table 5, Figure 14 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |
| E18 | T1 | T1 vs C | O3 | Organization users on business days |  | ai_vs_no_ai |  | Table 5, Figure 14 | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Organization users on business days. | p. 51 ✓ “As a last step in this subset analysis and based on the previous results, we will perform an analysis of the activity of organization-related users on business days only.” |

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

### E1 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Full sample.

*No estimate mapped.*

### E2 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Full sample.

*No estimate mapped.*

### E3 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Full sample.

*No estimate mapped.*

### E4 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 29008 | 0.052 | 0.052 | difference_in_differences |  | 0.0363 |  | 0.1522 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_E4_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E5 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 18858 | 0.0512 | 0.0512 | difference_in_differences |  | 0.0459 |  | 0.2649 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_E5_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E6 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Individual users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 24118 | 0.0385 | 0.0385 | difference_in_differences |  | 0.0253 |  | 0.1331 |  |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 44 ✓ “Interestingly, none of the three results for the Italy_X_After_ban coefficient is statistically significant for individual users, with p-values of 0.1522, 0.2649, and 0.1331, respectively.” |

*Why est_E6_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E7 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 28512 | 0.0740* | 0.074 | difference_in_differences |  | 0.0443 |  | 0.0947 | *p<0.1 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Specifically, Model (4) regarding collaboration is important at the 10% level (𝛽1 = 0.0740, p-value = 0.0947” |

*Why est_E7_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E8 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col Organizations (5) l_error, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 13429 | 0.1850*** | 0.185 | difference_in_differences |  | 0.0591 |  | 0.0017 | ***p<0.01 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model ( 5) analyzing code quality is significant at the 1% level ( 𝛽1 = 0.1850, p -value = 0.0017” |

*Why est_E8_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E9 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Organization users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 16210 | 0.1139*** | 0.1139 | difference_in_differences |  | 0.032 |  | 0.0004 | ***p<0.01 |  | user level | p. 44 ✓ “Italy_x_After_ban \| 0.052 \| 0.0512 \| 0.0385 \| 0.0740* \| 0.1850*** \| 0.1139***” | p. 45 ✓ “Model (6) for code efficiency is even significant at the 1% level (𝛽1 = 0.11390, p-value = 0.0004” |

*Why est_E9_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E10 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Weekends and Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 15034 | 0.0671 | 0.0671 | difference_in_differences |  | 0.0724 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_E10_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E11 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Weekends and Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 4, col Weekends (2) l_error, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 8097 | 0.1009 | 0.1009 | difference_in_differences |  | 0.1042 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_E11_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E12 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Weekends and Holidays.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 9988 | 0.0322 | 0.0322 | difference_in_differences |  | 0.0379 |  |  |  |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” |  |

*Why est_E12_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E13 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 4, col Business days (4) l_collab, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 42486 | 0.0656** | 0.0656 | difference_in_differences |  | 0.0309 |  | 0.0338 | **p<0.05 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Specifically, Model (4) regarding collaboration is significant at the 5% level (𝛽1 = 0.0656, p-value = 0.0338” |

*Why est_E13_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E14 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 4, col Business days (5) l_error, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 24190 | 0.0859** | 0.0859 | difference_in_differences |  | 0.0411 |  | 0.0364 | **p<0.05 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 5) analyzing code quality is also significant at the 5% level ( 𝛽1 = 0.0859, p -value = 0.0364” |

*Why est_E14_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E15 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  | 30330 | 0.0703*** | 0.0703 | difference_in_differences |  | 0.0261 |  | 0.0072 | ***p<0.01 |  | user level | p. 48 ✓ “Italy_x_After_ban \| 0.0671 \| 0.1009 \| 0.0322 \| 0.0656** \| 0.0859** \| 0.0703***” | p. 49 ✓ “Model ( 6) for coding efficiency is even significant at the 1% level (𝛽1 = 0.0703, p-value = 0.0072” |

*Why est_E15_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E16 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_collab), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  |  | 0.0882* | 0.0882 | difference_in_differences |  | -0.0507 |  | 0.0817 | *p<0.1 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding Model ( 1), the collaboration measure seemingly increased by 8.82% after the ChatGPT ban in Italy (𝛽1 = 0.0882, p-value = 0.0817” |

*Why est_E16_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E17 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  |  | 0.1830*** | 0.183 | difference_in_differences |  | -0.0685 |  | 0.0076 | ***p<0.01 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Regarding code quality, a 𝛽1 of 0.1830, presents a slightly lower DID coefficient compared to pure organization results (p-value = 0.0076” |

*Why est_E17_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### E18 — In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Organization users on business days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban | Difference-in-differences controlling for entity and time fixed effects |  |  |  |  |  |  |  | 0.1252*** | 0.1252 | difference_in_differences |  | -0.0404 |  | 0.0019 | ***p<0.01 |  | user level | p. 52 ✓ “Italy_x_After_ban \| 0.0882* \| 0.1830*** \| 0.1252***” | p. 52 ✓ “Similarly, for l_TotalEvents, the coefficient for this subset ( 𝛽1 = 0.1252, p -value = 0.0019) is the highest obtained for all model specifications in this study” |

*Why est_E18_1 is the main estimate:* Main table reporting difference-in-differences for this subset

### Estimands without a number

- E1: The text mentions models for the full sample but does not report quantitative effects directly.
- E2: The text mentions models for the full sample but does not report quantitative effects directly.
- E3: The text mentions models for the full sample but does not report quantitative effects directly.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 30 ✓) |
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
| preregistered | "not_stated" |
| incentivized | "no" (p. 22 ✓) |
| focus_topic | "productivity" (p. 20 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 20 ✓) |
| study_notes | "The paper uses the unexpected government ban of ChatGPT in Italy as a natural experiment to study its effects on software developers on GitHub, using Germany as the control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development activity on GitHub" |
| task_label | "programming" (p. 34 ✓) |
| soc_major_group | "15" (p. 34 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "Participants naturally engaged in their typical coding activities on GitHub; activity was not assigned." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italian developers during the ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 28 ✓) |
| sample_population | "Italian developers" (p. 59 ✓) |
| sample_population_type | "other" [proposed: GitHub users] (p. 40 ✓) |
| sample_expertise | "mixed" (p. 40 ✓) |
| sample_representativeness | "non_representative_sample" (p. 59 ✓) |
| countries | ["Italy"] (p. 40 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "No access to ChatGPT (banned)" (p. 28 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 34 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "German developers and Italian developers pre-ban" |
| is_baseline | false |
| control_type | null (p. 29 ✓) |
| sample_population | "German developers, and Italian developers before the ban" (p. 59 ✓) |
| sample_population_type | "other" [proposed: GitHub users] (p. 40 ✓) |
| sample_expertise | "mixed" (p. 40 ✓) |
| sample_representativeness | "non_representative_sample" (p. 59 ✓) |
| countries | ["Germany", "Italy"] (p. 59 ✓) |
| n_arm | null (p. 29 ✓) |
| arm_description | "Access to ChatGPT" (p. 29 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 57 ✓) |
| is_agentic | false (p. 57 ✓) |
| ai_measure | "adoption" (p. 28 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 86/86.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration activity (l_collab) | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity (l_collab) | Individual users |  | main | ✓ |  |  |  | 0.052 | 0.0363 | 0.1522 | Table 3, col Individual Users (1) l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Individual users |  | main | ✓ |  |  |  | 0.0512 | 0.0459 | 0.2649 | Table 3, col Individual Users (2) l_error, row Italy_x_After_ban |
| T1 | C |  | Coding efficiency (l_totalEvents) | Individual users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Coding efficiency (l_totalEvents) | Individual users |  | main | ✓ |  |  |  | 0.0385 | 0.0253 | 0.1331 | Table 3, col Individual Users (3) l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration activity (l_collab) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity (l_collab) | Organization users |  | main | ✓ |  |  |  | 0.0740* | 0.0443 | *p<0.1 | Table 3, col Organizations (4) l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (5) l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organization users |  | main | ✓ |  |  |  | 0.1850*** | 0.0591 | ***p<0.01 | Table 3, col Organizations (5) l_error, row Italy_x_After_ban |
| T1 | C |  | Coding efficiency (l_totalEvents) | Organization users |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Coding efficiency (l_totalEvents) | Organization users |  | main | ✓ |  |  |  | 0.1139*** | 0.032 | ***p<0.01 | Table 3, col Organizations (6) l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration activity (l_collab) | Weekends and Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity (l_collab) | Weekends and Holidays |  | main | ✓ |  |  |  | 0.0671 | 0.0724 |  | Table 4, col Weekends (1) l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Weekends and Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (2) l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Weekends and Holidays |  | main | ✓ |  |  |  | 0.1009 | 0.1042 |  | Table 4, col Weekends (2) l_error, row Italy_x_After_ban |
| T1 | C |  | Coding efficiency (l_totalEvents) | Weekends and Holidays |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Coding efficiency (l_totalEvents) | Weekends and Holidays |  | main | ✓ |  |  |  | 0.0322 | 0.0379 |  | Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration activity (l_collab) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (4) l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity (l_collab) | Business days |  | main | ✓ |  |  |  | 0.0656** | 0.0309 | **p<0.05 | Table 4, col Business days (4) l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (5) l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Business days |  | main | ✓ |  |  |  | 0.0859** | 0.0411 | **p<0.05 | Table 4, col Business days (5) l_error, row Italy_x_After_ban |
| T1 | C |  | Coding efficiency (l_totalEvents) | Business days |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Coding efficiency (l_totalEvents) | Business days |  | main | ✓ |  |  |  | 0.0703*** | 0.0261 | ***p<0.01 | Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban |
| T1 | C |  | Collaboration activity (l_collab) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban |
| T1 | T1 | C | Collaboration activity (l_collab) | Organization users on business days |  | main | ✓ |  |  |  | 0.0882* | -0.0507 | *p<0.1 | Table 5, col Organization Users on Business days (1) l_collab, row Italy_x_After_ban |
| T1 | C |  | Code quality (l_error) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban |
| T1 | T1 | C | Code quality (l_error) | Organization users on business days |  | main | ✓ |  |  |  | 0.1830*** | -0.0685 | ***p<0.01 | Table 5, col Organization Users on Business days (2) l_error, row Italy_x_After_ban |
| T1 | C |  | Coding efficiency (l_totalEvents) | Organization users on business days |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban |
| T1 | T1 | C | Coding efficiency (l_totalEvents) | Organization users on business days |  | main | ✓ |  |  |  | 0.1252*** | -0.0404 | ***p<0.01 | Table 5, col Organization Users on Business days (3) l_totalEvents, row Italy_x_After_ban |

### Checks: 3 failing, 39 warnings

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
- **warn** `estimates[est_E4_1]` number_not_in_source_row: p_value = 0.1522 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E5_1]` number_not_in_source_row: p_value = 0.2649 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E6_1]` number_not_in_source_row: p_value = 0.1331 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E7_1]` number_not_in_source_row: p_value = 0.0947 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E8_1]` number_not_in_source_row: p_value = 0.0017 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E9_1]` number_not_in_source_row: p_value = 0.0004 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E13_1]` number_not_in_source_row: p_value = 0.0338 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E14_1]` number_not_in_source_row: p_value = 0.0364 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E15_1]` number_not_in_source_row: p_value = 0.0072 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E16_1]` number_not_in_source_row: p_value = 0.0817 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E17_1]` number_not_in_source_row: p_value = 0.0076 is not in the cited row “Italy_x_After_ban” nor its SE row
- **warn** `estimates[est_E18_1]` number_not_in_source_row: p_value = 0.0019 is not in the cited row “Italy_x_After_ban” nor its SE row

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 3 of 3
- estimands: 18 in both runs, 0 only here, 9 only in r2
- estimates: 15 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 12/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
