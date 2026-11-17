# Split extraction, a trial — Generative AI and the Nature of Work (70c9a88df035)

Four passes run 2026-11-17 08:14 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 184,246 input and 135,448 output tokens, about $1.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open source software development | Developers making contributions to open source software projects on the GitHub platform, with their activity tracked weekly. | Top developers who are maintainers of OSS projects on GitHub | p. 3 ✓ “We start with a panel of 187,489 distinct developers observed weekly from June 2022 through June 2023, which results in millions of developer-week observations for Copilot usage and activity levels in public GitHub repositories.” |
| T2 | Student open source software development | Open source software development by GitHub users with education accounts compared to non-students. | GitHub users with education accounts (students) compared to non-students. | p. 67 ✓ “In Panel B, we take a sample of GitHub users with education accounts (students) and compare them with a comparable sample of non-students, from one year prior to GA to one year after.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Ineligible for free Copilot | Standard GitHub access without complimentary Copilot AI. | Top developers on GitHub with a normalized minimum ranking above zero. |  |  | p. 15 ✓ “Developers with rankings below zero receive free access to the AI through the top developer channel while those above do not.” |
| T1 | T1 |  |  | Eligible for free Copilot | Complimentary access to GitHub Copilot generative AI. | Top developers on GitHub with a normalized minimum ranking below zero. |  |  | p. 12 ✓ “Developers for projects below a given threshold of the eligibility ranking are granted complimentary Copilot access for one year.” |
| C2 | T2 | yes | other | Non-students (1 month trial) | 1 month of trial access to GitHub Copilot. | GitHub users without education accounts. |  |  | p. 67 ✓ “exploiting the fact that students were eligible for 1 year of complimentary access to GitHub Copilot at GA while non-students were only eligible for 1 month of trial access.” |
| T2 | T2 |  |  | Students (1 year complimentary) | 1 year of complimentary access to GitHub Copilot. | GitHub users with education accounts. |  |  | p. 67 ✓ “students were eligible for 1 year of complimentary access to GitHub Copilot at GA while non-students were only eligible for 1 month of trial access.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of days the Copilot AI was used | days | up | behaviour |  | adoption_usage | worker | API transactions | p. 40 ✓ “Total Days ... The first two columns show cross-sectional estimates on the total days of AI adoption” |
| O2 | Whether a developer ever adopted the AI | indicator | up | behaviour |  | adoption_usage | worker | API transactions | p. 43 ✓ “whether a developer ever adopted the AI” |
| O3 | Days per week of AI adoption | days per week | up | behaviour |  | adoption_usage | worker | API transactions | p. 40 ✓ “Days/Week ... The last two columns show the panel estimates of the days per week of AI adoption” |
| O4 | Exposure shares (cumulative days of AI adoption over cumulative total days) | share | up | behaviour |  | adoption_usage | worker | API transactions | p. 40 ✓ “Exposure ... exposure shares, i.e. the cumulative days of AI adoption over the cumulative total days” |
| O5 | Share of coding activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 19 ✓ “We find that coding activities as a percentage of all activity increase by 5.4 percentage points” |
| O6 | Share of project management activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 19 ✓ “while project management as a percentage of all activity drops by 10 percentage points” |
| O7 | Cumulative exposure to new repositories | log count | up | behaviour |  | other | worker | Platform activity logs | p. 42 ✓ “a measure of exploration, the developers (log) cumulative exposure to new repositories” |
| O8 | Cumulative count of repositories previously interacted with | log count | neutral | behaviour |  | other | worker | Platform activity logs | p. 42 ✓ “a measure of exploitation, the developer’s (log) cumulative count of repositories that they have previously interacted with.” |
| O9 | Cumulative number of distinct programming languages exposed to | count | up | behaviour |  | other | worker | Platform activity logs | p. 42 ✓ “the cumulative number of distinct programming languages the developer has been exposed to” |
| O10 | Cumulative programming language exposure weighted by median salary | log dollars | up | behaviour |  | wages_earnings | worker | Platform activity logs and survey data | p. 42 ✓ “an alternative version weighted by the salary language practitioners are typically paid.” |
| O11 | Share of Create Repository activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| O12 | Share of Fork Repository activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| O13 | Share of Create Pull Request activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| O14 | Share of Push Commit activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| O15 | Share of Issue: Assigned activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O16 | Share of Issue: Closed activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O17 | Share of Issue: Create activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O18 | Share of Issue: Delete Comment activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O19 | Share of Issue: Label activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O20 | Share of Issue: Merged activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O21 | Share of Issue: Reopen activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O22 | Share of Issue: Request Review activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O23 | Share of Issue: Subscribe activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O24 | Share of Review Pull Request activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O25 | Share of Create Project Board activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O26 | Share of Comment activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| O27 | Share of Reaction activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| O28 | Share of Starring activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| O29 | Share of Unstarring activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| O30 | Share of Residual activities | share | neutral | behaviour |  | task_shift | worker | Platform activity logs | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| O31 | Share of repository activity (centrality) | share | up | performance | other | other | worker | Platform activity logs | p. 41 ✓ “a measure of their share of repository activity (i.e. centrality)” |
| O32 | Number of GitHub achievements | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Platform activity logs | p. 55 ✓ “Number of Achievements counts the cumulative total of “badges” the developer has earned on the GitHub platform.” |
| O33 | Pull request acceptance rate | rate | up | performance | pass_rate | productivity_quality | worker | Platform activity logs | p. 21 ✓ “the rate at which their proposed contributions are integrated (pull request acceptance)” |
| O34 | Number of critical Common Vulnerabilities and Exposures (CVEs) | count | down | performance | error_count | productivity_quality | output | Platform activity logs | p. 21 ✓ “the frequency of critical software vulnerabilities (CVEs)” |
| O35 | Adoption of continuous integration tools | indicator | up | behaviour |  | other | output | Platform activity logs | p. 21 ✓ “whether the repository has enabled security features like continuous integration” |
| O36 | Adoption of dependency scanning tools | indicator | up | behaviour |  | other | output | Platform activity logs | p. 21 ✓ “whether the repository has enabled security features like continuous integration and dependency scanning.” |
| O37 | Cumulative mean number of distinct collaborators | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 54 ✓ “the cumulative mean number of distinct collaborators the developer interacts with across all public projects” |
| O38 | Collaborators - Fork Repo | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O39 | Collaborators - Create Pull Request | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O40 | Collaborators - Push Commit | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O41 | Collaborators - Create Repo | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O42 | Collaborators - Issue: Subscribe | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O43 | Collaborators - Issue: Assigned | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O44 | Collaborators - Review Pull Request | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O45 | Collaborators - Issue: Request Review | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O46 | Collaborators - Issue: Closed | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O47 | Collaborators - Issue: Create | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O48 | Collaborators - Issue: Reopen | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O49 | Collaborators - Issue: Label | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O50 | Collaborators - Issue: Merged | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O51 | Collaborators - Issue: Delete Comment | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O52 | Collaborators - Create Project Board | count | neutral | behaviour |  | other | worker | Platform activity logs | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| O53 | Coding activities (absolute) | count | up | performance | output_count | productivity_time | worker | Platform activity logs | p. 63 ✓ “intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |
| O54 | Project management activities (absolute) | count | up | performance | output_count | productivity_time | worker | Platform activity logs | p. 63 ✓ “intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2, Figure C2, Figure C3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Total number of days the Copilot AI was used, for full sample | p. 40 ✓ “This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Whether a developer ever adopted the AI, for full sample | p. 40 ✓ “This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Days per week of AI adoption, for full sample | p. 40 ✓ “This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Exposure shares (cumulative days of AI adoption over cumulative total days), for full sample | p. 40 ✓ “This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Figure C3, Figure C4, Table C2, Table C3, Table C6, Table C7, Table C8 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample | p. 41 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares) and project management (shares) for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Figure C3, Figure C4, Table C2, Table C3, Table C6, Table C7, Table C8 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample | p. 41 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares) and project management (shares) for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible” |
| E7 | T1 | T1 vs C | O5 | full sample | Quarter 1 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 1 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E8 | T1 | T1 vs C | O5 | full sample | Quarter 2 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 2 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E9 | T1 | T1 vs C | O5 | full sample | Quarter 3 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 3 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E10 | T1 | T1 vs C | O5 | full sample | Quarter 4 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 4 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E11 | T1 | T1 vs C | O5 | full sample | Quarter 5 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 5 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E12 | T1 | T1 vs C | O5 | full sample | Quarter 6 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 6 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E13 | T1 | T1 vs C | O5 | full sample | Quarter 7 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 7 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E14 | T1 | T1 vs C | O5 | full sample | Quarter 8 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 8 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E15 | T1 | T1 vs C | O6 | full sample | Quarter 1 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 1 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E16 | T1 | T1 vs C | O6 | full sample | Quarter 2 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 2 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E17 | T1 | T1 vs C | O6 | full sample | Quarter 3 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 3 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E18 | T1 | T1 vs C | O6 | full sample | Quarter 4 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 4 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E19 | T1 | T1 vs C | O6 | full sample | Quarter 5 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 5 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E20 | T1 | T1 vs C | O6 | full sample | Quarter 6 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 6 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E21 | T1 | T1 vs C | O6 | full sample | Quarter 7 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 7 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E22 | T1 | T1 vs C | O6 | full sample | Quarter 8 | ai_vs_no_ai |  | Figure 4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 8 | p. 37 ✓ “The figures plots the relative treatment effects... by pooling observations in quarters since the general access (GA) period.” |
| E23 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative exposure to new repositories, for full sample | p. 42 ✓ “This table shows the coefficient estimates from the intent-to-treat specification for several measures of experimentation for top developers” |
| E24 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative count of repositories previously interacted with, for full sample | p. 42 ✓ “This table shows the coefficient estimates from the intent-to-treat specification for several measures of experimentation for top developers” |
| E25 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative number of distinct programming languages exposed to, for full sample | p. 42 ✓ “This table shows the coefficient estimates from the intent-to-treat specification for several measures of experimentation for top developers” |
| E26 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative programming language exposure weighted by median salary, for full sample | p. 42 ✓ “This table shows the coefficient estimates from the intent-to-treat specification for several measures of experimentation for top developers” |
| E27 | T1 | T1 vs C | O5 | Centrality Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Centrality Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E28 | T1 | T1 vs C | O5 | Centrality High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Centrality High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E29 | T1 | T1 vs C | O5 | Achievements Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Achievements Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E30 | T1 | T1 vs C | O5 | Achievements High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Achievements High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E31 | T1 | T1 vs C | O5 | Followers Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Followers Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E32 | T1 | T1 vs C | O5 | Followers High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Followers High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E33 | T1 | T1 vs C | O5 | Tenure Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Tenure Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E34 | T1 | T1 vs C | O5 | Tenure High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Tenure High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E35 | T1 | T1 vs C | O6 | Centrality Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Centrality Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E36 | T1 | T1 vs C | O6 | Centrality High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Centrality High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E37 | T1 | T1 vs C | O6 | Achievements Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Achievements Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E38 | T1 | T1 vs C | O6 | Achievements High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Achievements High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E39 | T1 | T1 vs C | O6 | Followers Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Followers Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E40 | T1 | T1 vs C | O6 | Followers High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Followers High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E41 | T1 | T1 vs C | O6 | Tenure Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Tenure Low | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E42 | T1 | T1 vs C | O6 | Tenure High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Tenure High | p. 43 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B)... across low and high ability developers.” |
| E43 | T1 | T1 vs C | O5 | Firm Affiliated No |  | ai_vs_no_ai |  | Table A6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated No | p. 52 ✓ “This table shows the coefficient estimates from the intent-to-treat specification across coding (shares) and project management (shares) for top developers” |
| E44 | T1 | T1 vs C | O5 | Firm Affiliated Yes |  | ai_vs_no_ai |  | Table A6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated Yes | p. 52 ✓ “This table shows the coefficient estimates from the intent-to-treat specification across coding (shares) and project management (shares) for top developers” |
| E45 | T1 | T1 vs C | O6 | Firm Affiliated No |  | ai_vs_no_ai |  | Table A6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated No | p. 52 ✓ “This table shows the coefficient estimates from the intent-to-treat specification across coding (shares) and project management (shares) for top developers” |
| E46 | T1 | T1 vs C | O6 | Firm Affiliated Yes |  | ai_vs_no_ai |  | Table A6 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated Yes | p. 52 ✓ “This table shows the coefficient estimates from the intent-to-treat specification across coding (shares) and project management (shares) for top developers” |
| E47 | T1 | T1 vs C | O31 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of repository activity (centrality), for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E48 | T1 | T1 vs C | O32 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of GitHub achievements, for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E49 | T1 | T1 vs C | O33 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Pull request acceptance rate, for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E50 | T1 | T1 vs C | O34 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of critical Common Vulnerabilities and Exposures (CVEs), for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E51 | T1 | T1 vs C | O35 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of continuous integration tools, for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E52 | T1 | T1 vs C | O36 | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of dependency scanning tools, for full sample | p. 53 ✓ “This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers” |
| E53 | T1 | T1 vs C | O37 | full sample |  | ai_vs_no_ai |  | Table A8 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative mean number of distinct collaborators, for full sample | p. 54 ✓ “This table shows the coefficient estimates from the intent-to-treat specification that compares top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible” |
| E54 | T1 | T1 vs C | O53 | full sample |  | ai_vs_no_ai |  | Table C4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Coding activities (absolute), for full sample | p. 63 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |
| E55 | T1 | T1 vs C | O54 | full sample |  | ai_vs_no_ai |  | Table C4 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Project management activities (absolute), for full sample | p. 63 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |
| E56 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table C5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Comment activities, for full sample | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| E57 | T1 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  | Table C5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Reaction activities, for full sample | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| E58 | T1 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  | Table C5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Starring activities, for full sample | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| E59 | T1 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  | Table C5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Unstarring activities, for full sample | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| E60 | T1 | T1 vs C | O30 | full sample |  | ai_vs_no_ai |  | Table C5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Residual activities, for full sample | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly” |
| E61 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Repository activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| E62 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Fork Repository activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| E63 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Pull Request activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| E64 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Push Commit activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A)” |
| E65 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Assigned activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E66 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Closed activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E67 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Create activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E68 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Delete Comment activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E69 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Label activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E70 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Merged activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E71 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Reopen activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E72 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Request Review activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E73 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Subscribe activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E74 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Review Pull Request activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E75 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Project Board activities, for full sample | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| E76 | T1 | T1 vs C | O38 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Fork Repo, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E77 | T1 | T1 vs C | O39 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Pull Request, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E78 | T1 | T1 vs C | O40 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Push Commit, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E79 | T1 | T1 vs C | O41 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Repo, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E80 | T1 | T1 vs C | O42 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Subscribe, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E81 | T1 | T1 vs C | O43 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Assigned, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E82 | T1 | T1 vs C | O44 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Review Pull Request, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E83 | T1 | T1 vs C | O45 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Request Review, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E84 | T1 | T1 vs C | O46 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Closed, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E85 | T1 | T1 vs C | O47 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Create, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E86 | T1 | T1 vs C | O48 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Reopen, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E87 | T1 | T1 vs C | O49 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Label, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E88 | T1 | T1 vs C | O50 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Merged, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E89 | T1 | T1 vs C | O51 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Delete Comment, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E90 | T1 | T1 vs C | O52 | full sample |  | ai_vs_no_ai |  | Figure A3 | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Project Board, for full sample | p. 46 ✓ “cumulative mean of distinct collaborators a developer interacts with ... calculated for each granular activity” |
| E91 | T2 | T2 vs C2 | O5 | full sample |  | dose |  | Table C8 | In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of coding activities, for full sample | p. 67 ✓ “exploiting the fact that students were eligible for 1 year of complimentary access to GitHub Copilot at GA while non-students were only eligible for 1 month of trial access.” |
| E92 | T2 | T2 vs C2 | O6 | full sample |  | dose |  | Table C8 | In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of project management activities, for full sample | p. 67 ✓ “exploiting the fact that students were eligible for 1 year of complimentary access to GitHub Copilot at GA while non-students were only eligible for 1 month of trial access.” |

## b. The exhibits as printed

### Table 1 (p. 43) — AI ADOPTION ACROSS DEVELOPER RANKINGS

Cells found on the page: 30/30 (table_cells).

|  | Total Days | Ever Use | Days/Week | Exposure |
|---|---|---|---|---|
| 1 (Eligible ) | 6.896*** | 0.061** | 0.125*** | 0.018*** |
| 1 (Eligible ) (SE) | (1.574) | (0 .023) | (0 .008) | (0 .001) |
| Baseline | 2.146*** | 0.100*** | 0.056*** | 0.008*** |
| Baseline (SE) | (0.593) | (0 .013) | (0 .003) | (0 .000) |
| Rel. TE (%) | 321.3 | 61.0 | 223.2 | 214.3 |
| F | 18.0 | 17.8 | 435.7 | 557.5 |
| N | 4,268 | 4,268 | 215,169 | 215,169 |

*Notes:* Note: This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. The first two columns show cross-sectional estimates on the total days of AI adoption and whether a developer ever adopted the AI. The last two columns show the panel estimates of the days per week of AI adoption and exposure shares, i.e. the cumulative days of AI adoption over the cumulative total days from the general access period onward. The panel model is estimated using equation 1 while the cross-sectional version is using the same model equation aggregated to the individual level. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table 2 (p. 44) — INTENT -TO-TREAT EFFECT OF COPILOT AI ON WORK ACTIVITIES

Cells found on the page: 26/26 (table_cells).

|  | Coding | Coding | Project Management | Project Management |
|---|---|---|---|---|
| 1 (Eligible ) | 0.054*** | 0.041*** | -0.100*** | -0.089*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .002) | (0 .002) | (0 .002) |
| Baseline | 0.434*** | 0.457*** | 0.402*** | 0.443*** |
| Baseline (SE) | (0.001) | (0 .001) | (0 .001) | (0 .001) |
| Rel. TE (%) | 12.4 | 9.0 | -24.9 | -20.1 |
| N | 269,546 | 248,032 | 269,546 | 248,032 |
| Controls |  | ✓ |  | ✓ |

*Notes:* Note: This table shows the coefficient estimates from the intent-to-treat specification on coding (shares) and project management (shares) for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. Covariate controls include the developer’s GitHub account age in days, number of GitHub achievements, number of followers, and a measure of their share of repository activity (i.e. centrality). We use equation 2 to estimate the model. We omit other coefficients for brevity.We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table 3 (p. 45) — INTENT -TO-TREAT EFFECT OF COPILOT ON EXPERIMENTATION

Cells found on the page: 52/52 (table_cells).

**Panel Panel A: Projects**

**Panel A: Projects**
|  | New Repositories | New Repositories | Old Repositories | Old Repositories |
|---|---|---|---|---|
| 1 (Eligible ) | 0.484*** | 0.367*** | -0.087*** | -0.114*** |
| 1 (Eligible ) (SE) | (0.010) | (0 .010) | (0 .011) | (0 .011) |
| Baseline | 3.097*** | 2.272*** | 4.289*** | 3.645*** |
| Baseline (SE) | (0.007) | (0 .007) | (0 .007) | (0 .008) |
| TE (%) | 62.3 | 44 .3 | -9.1 | -12.0 |
| N | 269,546 | 248,032 | 269,546 | 248,032 |
| Controls |  | ✓ |  | ✓ |

**Panel Panel B: Languages**

**Panel B: Languages**
|  | Language Exposure | Language Exposure | Salary Exposure | Salary Exposure |
|---|---|---|---|---|
| 1 (Eligible ) | 1.753*** | 1.152*** | 0.014*** | 0.013*** |
| 1 (Eligible ) (SE) | (0.075) | (0 .076) | (0 .000) | (0 .000) |
| Baseline | 9.245*** | 5.127*** | 11.691*** | 11.685*** |
| Baseline (SE) | (0.047) | (0 .054) | (0 .000) | (0 .000) |
| TE (%) | 19.0 | 22 .5 | 1 .4 | 1 .3 |
| N | 181,798 | 170,411 | 181,798 | 170,411 |
| Controls |  | ✓ |  | ✓ |

*Notes:* a Note: This table shows the coefficient estimates from the intent-to-treat specification for several measures of experimentation for top developers within the bandwidth of ranks h ∈ [−100, 100]. Panel A compares the effect of Copilot AI on a measure of exploration, the developers (log) cumulative exposure to new repositories, against its effect on a measure of exploitation, the developer’s (log) cumulative count of repositories that they have previously interacted with. In Panel B, we present the estimates for two additional measures of developer experimentation, the cumulative number of distinct programming languages the developer has been exposed to and an alternative version weighted by the salary language practitioners are typically paid. Salary exposure is a version of the language exposure measure where each distinct language is weighted by the median reported salary reported by software engineers who use the language (Stack Overflow Developer Survey 2023). We take the natural log of the resulting quantity plus one. Since the specifications for New Repositories, Old Repositories, and Salary Exposure are log-linear, we interpret the coefficients directly to derive a treatment effect in percentage terms. For Language Exposure, we present the treatment effect relative to the baseline. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table 4 (p. 46) — INTENT -TO-TREAT EFFECTS OF COPILOT ON WORK ACTIVITIES BY ABILITY

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Coding**

**Panel A: Coding**
|  | Centrality Low | Centrality High | Achievements Low | Achievements High | Followers Low | Followers High | Tenure Low | Tenure High |
|---|---|---|---|---|---|---|---|---|
| 1 (Eligible ) | 0.061*** | 0.021*** | 0.082*** | 0.046*** | 0.098*** | 0.043*** | 0.112*** | 0.025*** |
| 1 (Eligible ) (SE) | (0.003) | (0 .003) | (0 .003) | (0 .002) | (0 .003) | (0 .002) | (0 .003) | (0 .003) |
| Baseline | 0.431*** | 0.443*** | 0.427*** | 0.438*** | 0.422*** | 0.435*** | 0.421*** | 0.443*** |
| Baseline (SE) | (0.002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) |
| Rel. TE (%) | 14.2 | 4 .7 | 19 .2 | 10 .6 | 23 .3 | 9 .8 | 26 .6 | 5 .7 |
| N | 124,077 | 123,977 | 147,814 | 121,732 | 136,011 | 133,535 | 134,999 | 134,496 |

**Panel Panel B: Project Management**

**Panel B: Project Management**
|  | Centrality Low | Centrality High | Achievements Low | Achievements High | Followers Low | Followers High | Tenure Low | Tenure High |
|---|---|---|---|---|---|---|---|---|
| 1 (Eligible ) | -0.142*** | -0.054*** | -0.149*** | -0.084*** | -0.154*** | -0.061*** | -0.160*** | -0.067*** |
| 1 (Eligible ) (SE) | (0.003) | (0 .002) | (0 .003) | (0 .002) | (0 .003) | (0 .002) | (0 .002) | (0 .002) |
| Baseline | 0.432*** | 0.348*** | 0.417*** | 0.375*** | 0.448*** | 0.336*** | 0.434*** | 0.355*** |
| Baseline (SE) | (0.002) | (0 .001) | (0 .002) | (0 .001) | (0 .002) | (0 .001) | (0 .002) | (0 .001) |
| Rel. TE (%) | -33.0 | -15.4 | -35.8 | -22.5 | -34.5 | -18.3 | -36.9 | -19.0 |
| N | 124,077 | 123,977 | 147,814 | 121,732 | 136,011 | 133,535 | 134,999 | 134,496 |

*Notes:* Note: This table shows the coefficient estimates from the intent-to-treat specification on coding (shares, Panel A) and project management (shares, Panel B) for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. The core sample is split along the median to create high and low ability subsamples for four different proxies: a measure of their share of repository activity (i.e. centrality), the developer’s number of GitHub achievements, the number of followers, and their GitHub account age (i.e. tenure). We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table A1 (p. 50) — Classification of Work Activities

Cells found on the page: 0/0 (empty).

| Coding | Project Management |
|---|---|
| Create Repository | Created Project Board |
| Fork Repository | Issue Assigned |
| Pull Request | Issue Closed |
| Push | Issue Comment Deleted |
|  | Issue Labeled |
|  | Issue Merged |
|  | Issue Reopened |
|  | Issue Review Requested |
|  | Issue Subscribed |
|  | Reviewed Pull Request |

*Notes:* Note: Each high-level activity, coding and project management, is defined as the sum of its disaggregated, granular activities.

### Table A2 (p. 51) — DESCRIPTIVE STATISTICS OF TOP MAINTAINERS FOR 1 YEAR

Cells found on the page: 32/32 (table_cells).

|  | Mean | SD | Min | Max |
|---|---|---|---|---|
| AI Treatment |  |  |  |  |
| AI Total Days | 8.12 | 29 .17 | 0 | 349 |
| AI Ever Used | 0.16 | 0 .37 | 0 | 1 |
| AI Exposure Share | 0.03 | 0 .11 | 0 | 1 |
| AI Days Used / Week | 0.17 | 0 .87 | 0 | 7 |
| Work Activities |  |  |  |  |
| Coding | 0.44 | 0 .22 | 0 | 1 |
| Project Management | 0.37 | 0 .20 | 0 | 1 |
| All Activities | 25.79 | 267 .70 | 0 | 8 , 665 |
| Ranking |  |  |  |  |
| Normalized Ranking | -363.94 | 560 .98 | -999 | 1000 |

*Notes:* Note: The table shows univariate descriptive statistics for top developers over one year with the arithmetic mean (Mean) in the first column, followed by the standard deviation (SD), the lowest value of a variable (Min), the highest value of a variable (Max) and the number of observations (N). AI treatment includes measures such as the total days of AI adoption and whether a developer ever adopted the AI. It also includes descriptive statistics on the days per week of AI adoption and exposure shares, i.e. the cumulative days of AI adoption over the cumulative total days from the general access period onward. Under work activities we show the relative share of coding and project management as well as the sum of all activities which also includes residual activities. The full balanced panel contains 2,422,916 observations for 50,032 developers within a time period from July 2022 to July 2023.

### Table A3 (p. 52) — DESCRIPTIVE STATISTICS OF TOP MAINTAINERS WITHIN MAIN BANDWIDTH

Cells found on the page: 32/32 (table_cells).

|  | Mean | SD | Min | Max |
|---|---|---|---|---|
| AI Treatment |  |  |  |  |
| AI Total Days | 4.46 | 19 .06 | 0 | 264 |
| AI Ever Used | 0.13 | 0 .34 | 0 | 1 |
| AI Exposure Share | 0.02 | 0 .09 | 0 | 1 |
| AI Days Used / Week | 0.11 | 0 .70 | 0 | 7 |
| Work Activities |  |  |  |  |
| Coding | 0.44 | 0 .22 | 0 | 1 |
| Project Management | 0.37 | 0 .19 | 0 | 1 |
| All Activities | 17.28 | 51 .50 | 0 | 4 , 942 |
| Ranking |  |  |  |  |
| Normalized Ranking | 0.62 | 60 .33 | -100 | 100 |

*Notes:* Note: The table shows univariate descriptive statistics for top developers with the arithmetic mean (Mean) in the first column, followed by the standard deviation (SD), the lowest value of a variable (Min), the highest value of a variable (Max) and the number of observations (N) for top developer within the bandwidth of h ∈ [−100, 100]. The full balanced panel contains 215,169 observations for 5,521 developers within a time period from July 2022 to July 2023.

### Table A4 (p. 53) — DESCRIPTIVE STATISTICS OF TOP MAINTAINER FOR ALL WORK ACTIVITIES

Cells found on the page: 52/52 (table_cells).

|  | Mean | SD | Min | Max |
|---|---|---|---|---|
| Coding |  |  |  |  |
| Create Repository | 0.04 | 0 .32 | 0 | 173 |
| Fork Repository | 0.07 | 1 .40 | 0 | 1 , 327 |
| Pull Request | 1.03 | 15 .52 | 0 | 5 , 468 |
| Push | 10.15 | 236 .12 | 0 | 85 , 302 |
| Project Management |  |  |  |  |
| Issue: Assigned | 0.48 | 3 .79 | 0 | 1 , 616 |
| Issue: Closed | 1.97 | 17 .21 | 0 | 4 , 889 |
| Issue: Created | 0.30 | 3 .97 | 0 | 1 , 591 |
| Issue: Comment Deleted | 0.01 | 0 .49 | 0 | 225 |
| Issue: Labeled | 1.94 | 43 .13 | 0 | 10 , 161 |
| Issue: Merged | 1.18 | 9 .04 | 0 | 4 , 338 |
| Issue: Reopened | 0.04 | 1 .02 | 0 | 340 |
| Issue: Review Requested | 1.08 | 12 .06 | 0 | 2 , 687 |
| Issue: Subscribed | 1.47 | 8 .91 | 0 | 1 , 550 |

*Notes:* Note: The table shows univariate descriptive statistics with the arithmetic mean (Mean) in the first column, followed by the standard deviation (SD), the lowest value of a variable (Min), the highest value of a variable (Max) across all individual work activities that are included in the categories from Table A2. The full balanced panel contains 2,422,916 observations within a time period from July 2022 to July 2023.

### Table A5 (p. 54) — DESCRIPTIVE STATISTICS OF TOP MAINTAINERS FOR 2 YEARS

Cells found on the page: 32/32 (table_cells).

|  | Mean | SD | Min | Max |
|---|---|---|---|---|
| AI Treatment |  |  |  |  |
| AI Total Days | 27.66 | 76 .52 | 0 | 717 |
| AI Ever Used | 0.24 | 0 .43 | 0 | 1 |
| AI Exposure Share | 0.05 | 0 .14 | 0 | 1 |
| AI Days Used / Week | 0.29 | 1 .12 | 0 | 7 |
| Work Activities |  |  |  |  |
| Coding | 0.45 | 0 .22 | 0 | 1 |
| Project Management | 0.36 | 0 .19 | 0 | 1 |
| All Activities | 23.74 | 253 .10 | 0 | 198 , 498 |
| Ranking |  |  |  |  |
| Normalized Ranking | -368.22 | 558 .72 | -999 | 1000 |

*Notes:* Note: The table shows univariate descriptive statistics for top developers over two years with the arithmetic mean (Mean) in the first column, followed by the standard deviation (SD), the lowest value of a variable (Min), the highest value of a variable (Max) and the number of observations (N). The full balanced panel contains 5,381,132 observations for 55,496 developers within a time period from July 2022 to July 2024.

### Table A6 (p. 55) — HETEROGENEITY BY FIRM AFFILIATION

Cells found on the page: 26/26 (table_cells).

|  | Coding Firm Affiliated No | Coding Firm Affiliated Yes | Project Management Firm Affiliated No | Project Management Firm Affiliated Yes |
|---|---|---|---|---|
| 1 (Eligible ) | 0.059*** | 0.068*** | -0.118*** | -0.095*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .005) | (0 .002) | (0 .004) |
| Baseline | 0.434*** | 0.430*** | 0.395*** | 0.434*** |
| Baseline (SE) | (0.001) | (0 .003) | (0 .001) | (0 .003) |
| Rel. TE (%) | 13.6 | 15.9 | -29.8 | -21.9 |
| N | 240,825 | 28,721 | 240,825 | 28,721 |

*Notes:* Note: This table shows the coefficient estimates from the intent-to-treat specification across coding (shares) and project management (shares) for top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. The second and fourth columns contain the subset of developers that are affiliated with a firm while the first and third columns contain the subset of developers that are not affiliated with a firm. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table A7 (p. 56) — INTENT -TO-TREAT EFFECT OF COPILOT AI M EASURES OF QUALITY

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Individual level**

**Panel A: Individual level**
|  | Centrality | Centrality | Achievements | Achievements | PR Acceptance Rate | PR Acceptance Rate |
|---|---|---|---|---|---|---|
| 1 (Eligible ) | 0.076*** | 0.046*** | 1.824*** | 1.139*** | 0.036*** | 0.014*** |
| 1 (Eligible ) (SE) | (0.003) | (0 .003) | (0 .032) | (0 .030) | (0 .002) | (0 .002) |
| Baseline | 0.104*** | 0.026*** | 6.239*** | 2.662*** | 0.765*** | 0.718*** |
| Baseline (SE) | (0.002) | (0 .002) | (0 .021) | (0 .023) | (0 .001) | (0 .002) |
| Rel. TE (%) | 72.7 | 174 .8 | 29 .2 | 42 .8 | 4 .7 | 1 .9 |
| N | 248,054 | 247,918 | 269,430 | 247,918 | 248,360 | 231,847 |
| Controls |  | ✓ |  | ✓ |  | ✓ |

**Panel Panel B: Repository level**

**Panel B: Repository level**
|  | Critical CVEs | Critical CVEs | Continuous Integration | Continuous Integration | Dependency Scanning | Dependency Scanning |
|---|---|---|---|---|---|---|
| 1 (Eligible ) | -1.060*** | -1.405*** | 0.038*** | 0.021*** | 0.029*** | -0.005 |
| 1 (Eligible ) (SE) | (0.305) | (0 .363) | (0 .010) | (0 .011) | (0 .010) | (0 .010) |
| Baseline | 7.801*** | 4.218*** | 0.364*** | 0.387*** | 0.575*** | 0.529*** |
| Baseline (SE) | (0.248) | (0 .295) | (0 .007) | (0 .015) | (0 .007) | (0 .015) |
| Rel. TE (%) | -13.6 | -33.9 | 10 .5 | 5 .4 | 5 .0 | -1.0 |
| N | 76,662 | 63,005 | 39,853 | 34,404 | 39,853 | 34,404 |
| Controls |  | ✓ |  | ✓ |  | ✓ |

*Notes:* Note: Note: This table shows the coefficient estimates from the intent-to-treat specification on individual (Panel A) and repository (Panel B) measures of quality for top developers (Panel A) and repositories (Panel B) that are eligible to use (Panel A) and provide access to (Panel B) GitHub Copilot AI based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. The individual level quality estimates (Panel A) are proxies such as the developer centrality, achievements, and pull request (PR) acceptance rates. Similarly, the repository level quality estimates (Panel B) are proxies including the number of critical Common Vulnerabilities and Exposures (CVEs), the adoption of continuous integration tools and dependency scanning tools. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table A8 (p. 57) — INTENT -TO-TREAT EFFECTS OF COPILOT ON INDEPENDENT WORK

Cells found on the page: 14/14 (table_cells).

|  | Number of Distinct Collaborators | Number of Distinct Collaborators |
|---|---|---|
| 1 (Eligible ) | -17.251*** | -14.697*** |
| 1 (Eligible ) (SE) | (0.346) | (0 .351) |
| Baseline | 21.759*** | 29.947*** |
| Baseline (SE) | (0.279) | (0 .246) |
| Rel. TE (%) | -79.3 | -49.1 |
| N | 161,155 | 155,113 |
| Controls |  | ✓ |

*Notes:* Note: This table shows the coefficient estimates from the intent-to-treat specification that compares top developers that are eligible based on the internal GitHub ranking relative to those who are not eligible through this pathway using a bandwidth of ranks h ∈ [−100, 100]. The outcome is the cumulative mean number of distinct collaborators the developer interacts with across all public projects through the current period. A larger value for this measure indicates that the developer interacts in repositories with more peers. Covariate controls include the developer’s GitHub account age in days, number of GitHub achievements, number of followers, and a measure of their share of repository activity (i.e. centrality). We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table A9 (p. 58) — SUMMARY STATISTICS FOR ABILITY PROXIES

Cells found on the page: 20/20 (table_cells).

|  | Mean | SD | Min | Median | Max |
|---|---|---|---|---|---|
| Max Centrality | 0.129 | 0.222 | 0 | 0.0256 | 1 |
| Number of Achievements | 8.26 | 4.29 | 1 | 8 | 26 |
| Number of Followers | 91.74 | 402 | 1 | 15 | 17,650 |
| GitHub Tenure | 706 | 345 | 2 | 713 | 1,420 |

*Notes:* Note: This table contains summary statistics for the set of ability proxies considered for Hypotheses 4a and 4b with the arithmetic mean (Mean) in the first column, followed by the standard deviation (SD), the lowest value of a variable (Min), and the highest value of a variable (Max). Max centrality the the largest share of commits the developer is responsible for across all public repositories where they have made at least one commits. Number of Achievements counts the cumulative total of “badges” the developer has earned on the GitHub platform. Number of followers count peers who subscribe to notifications that track the developer’s public activity. GitHub tenure is measured by counting the number of days since the developer first created their GitHub account.

### Table C1 (p. 63) — MCCRARY DENSITY TEST

Cells found on the page: 5/5 (table_cells).

|  | Ranking Frequency |
|---|---|
| 1 (Eligible ) | -477.607 |
| 1 (Eligible ) (SE) | (417.169) |
| N | 201 |

*Notes:* Note: This table shows results from a McCrary (2008) test of eligibility manipulation for ranking ∈ [−100, 100] bandwidth. The outcome variable is a count of the developer-week observations aggregated to the rank level. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C2 (p. 64) — DIFFERENT KERNELS FOR COPILOT INTENT -TO-TREAT EFFECTS

Cells found on the page: 20/20 (table_cells).

|  | Coding Uniform | Coding Triangular | Coding Epanechnikov | Project Management Uniform | Project Management Triangular | Project Management Epanechnikov |
|---|---|---|---|---|---|---|
| 1 (Eligible ) | 0.054*** | 0.052*** | 0.054*** | -0.100*** | -0.107*** | -0.110*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) | (0 .002) |
| N | 215,169 | 215,169 | 215,169 | 215,169 | 215,169 | 215,169 |

*Notes:* Note: This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of coding (shares) and project management (shares) using a uniform, triangular, and Epanechnikov kernels. We omit other coefficients for brevity. Our full balanced panel is observed within a time period from July, 2022 to July, 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C3 (p. 65) — OPTIMAL BANDWIDTHS

Cells found on the page: 30/30 (table_cells).

|  | Coding MSE | Coding CER | Project Management MSE | Project Management CER |
|---|---|---|---|---|
| 1 (Eligible ) | 0.043*** | 0.023*** | -0.100*** | -0.051*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .002) | (0 .002) | (0 .003) |
| Baseline | 0.455*** | 0.446*** | 0.354*** | 0.339*** |
| Baseline (SE) | (0.002) | (0 .003) | (0 .002) | (0 .002) |
| Rel. TE (%) | 9.4 | 5.2 | -28.2 | -15.0 |
| Optimal Bandwidth | [−47, 47] | [ −35, 35] | [ −51, 51] | [ −38, 38] |
| N | 123,026 | 90,938 | 132,057 | 95,116 |

*Notes:* Note: This table shows the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding (shares) and project management (shares) using the optimal bandwidth derived from the mean squared error (MSE) in columns 1 and 3 and the coverage error rate (CER) estimator in columns 3 and 4 (Calonico, Cattaneo, and Farrell, 2020). We omit other coefficients for brevity. The full balanced panel is observed within a time period from July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C4 (p. 66) — ABSOLUTE MEASURES

Cells found on the page: 8/8 (table_cells).

|  | Coding | Project Management |
|---|---|---|
| 1 (Eligible ) | 94.377*** | -68.497*** |
| 1 (Eligible ) (SE) | (22.772) | (10.761) |
| N | 269,546 | 269,546 |

*Notes:* Note: This table shows the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures. We omit other coefficients for brevity. The full balanced panel is observed within a time period from July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C5 (p. 67) — RESIDUAL

Cells found on the page: 27/27 (table_cells).

|  | Comment | Reaction | Starring | Unstarring | Residual |
|---|---|---|---|---|---|
| 1 (Eligible ) | -0.014*** | 0.018*** | 0.045*** | 0.006*** | 0.056*** |
| 1 (Eligible ) (SE) | (0.001) | (0.001) | (0.001) | (0.000) | (0.002) |
| Baseline | 0.104*** | 0.026*** | 0.035*** | 0.003*** | 0.168*** |
| Baseline (SE) | (0.001) | (0.000) | (0.001) | (0.000) | (0.001) |
| N | 269,546 | 269,546 | 269,546 | 269,546 | 269,546 |

*Notes:* Note: This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring and jointly in the last column. We omit other coefficients for brevity. The full balanced panel is observed within a time period from July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C6 (p. 68) — WINDSORIZATION

Cells found on the page: 38/38 (table_cells).

|  | Coding 1% | Coding 5% | Coding 10% | Project Management 1% | Project Management 5% | Project Management 10% |
|---|---|---|---|---|---|---|
| 1 (Eligible ) | 0.058*** | 0.044*** | 0.022*** | -0.112*** | -0.089*** | -0.070*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .001) | (0 .001) | (0 .001) | (0 .001) | (0 .001) |
| Baseline | 0.476*** | 0.474*** | 0.478*** | 0.358*** | 0.346*** | 0.337*** |
| Baseline (SE) | (0.001) | (0 .001) | (0 .001) | (0 .001) | (0 .001) | (0 .001) |
| Rel. TE (%) | 12.1 | 9.2 | 4.6 | -31.2 | -25.6 | -20.8 |
| N | 264,181 | 242,598 | 215,655 | 264,167 | 242,592 | 215,636 |

*Notes:* Note: This table shows the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding (shares) and project management (shares) for the subset of observations with outcomes that are within the α/2 and 100 − (α/2) percentiles, where α ∈ { 1, 5, 10}. The above effects are similar with covariate controls. We omit other coefficients for brevity. The full balanced panel is observed within a time period from July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C7 (p. 69) — PROPENSITY SCORE MATCHING

Cells found on the page: 26/26 (table_cells).

|  | Coding | Coding | Project Management | Project Management |
|---|---|---|---|---|
| 1 (Eligible ) | 0.038*** | 0.042*** | -0.099*** | -0.083*** |
| 1 (Eligible ) (SE) | (0.003) | (0 .003) | (0 .003) | (0 .003) |
| Baseline | 0.413*** | 0.429*** | 0.417*** | 0.467*** |
| Baseline (SE) | (0.001) | (0 .002) | (0 .001) | (0 .002) |
| TE (%) | 9.3 | 9.8 | -23.7 | -17.8 |
| N | 108,376 | 108,376 | 108,376 | 108,376 |
| Controls |  | ✓ |  | ✓ |

*Notes:* a Note: This table collects intent-to-treat coefficient estimates using differences-in-differences (Panel A) and matching (Panel B). We take a sample of developers ranked h ∈ [−100, 0] and match them with a developer ranked h ∈ (0, 100] using propensity scores. Propensity scores are derived from a logistic regression of the developers Copilot eligibility status on their rank and covariate controls (platform experience, centrality, follower counts, and platform achievements). The results in Panel B are robust to alternative matching procedures (nearest neighbor, full matching, and coarsened exact matching). We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Table C8 (p. 70) — DIFFERENCES -IN-DIFFERENCES

Cells found on the page: 52/52 (table_cells).

**Panel Panel A: Differences-in-discontinuities**

**Panel A: Differences-in-discontinuities**
|  | Coding | Coding | Project Management | Project Management |
|---|---|---|---|---|
| 1 (Eligible ) | 0.032*** | 0.030*** | -0.033*** | -0.036*** |
| 1 (Eligible ) (SE) | (0.002) | (0 .002) | (0 .001) | (0 .001) |
| Baseline | 0.493*** | 0.525*** | 0.227*** | 0.266*** |
| Baseline (SE) | (0.001) | (0 .001) | (0 .001) | (0 .001) |
| TE (%) | 6.5 | 5.7 | -14.5 | -13.5 |
| N | 1,392,784 | 1,232,051 | 1,392,784 | 1,232,051 |
| Controls |  | ✓ |  | ✓ |

**Panel Panel B: Differences-in-differences, student access**

**Panel B: Differences-in-differences, student access**
|  | Coding | Coding | Project Management | Project Management |
|---|---|---|---|---|
| 1 (Eligible ) | 0.0010*** | 0.010*** | -0.013*** | -0.015*** |
| 1 (Eligible ) (SE) | (0.001) | (0 .000) | (0 .000) | (0 .000) |
| Baseline | 0.563*** | 0.698*** | 0.252*** | 0.162*** |
| Baseline (SE) | (0.000) | (0 .000) | (0 .000) | (0 .000) |
| TE (%) | 1.7 | 1.5 | -5.0 | -8.9 |
| N | 23,551,792 | 23,551,792 | 23,551,792 | 23,551,792 |
| Controls |  | ✓ |  | ✓ |

*Notes:* a Note: This table collects intent-to-treat coefficient estimates using differences-in-discontinuities for the maintainer program (Panel A) and differences-in-differences for student access (Panel B). In Panel A, we select a subsample of developers that were ranked h ∈ [−100, 0] in the first week of the general access period and compare them with a set of developers ranked h ∈ (0, 100] who were never eligible for complementary Copilot AI in the first year following general access. We compare the difference in work patterns between these two groups up to one year before GA with the difference up to one year after. In Panel B, we take a sample of GitHub users with education accounts (students) and compare them with a comparable sample of non-students, from one year prior to GA to one year after. We report the coefficient estimates from a differences-in-differences specification, exploiting the fact that students were eligible for 1 year of complimentary access to GitHub Copilot at GA while non-students were only eligible for 1 month of trial access. We exclude project maintainers from this sample. Treatment effects are calculated relative to baseline mean task allocation for ineligible developers. We omit other coefficients for brevity. Time frame: July 2022 to July 2023. Robust standard errors are in parentheses: *** p < 0.001; ** p < 0.01; * p < 0.05

### Figure 1 (p. 37) — G ITHUB COPILOT AI D EPLOYMENT TIMELINE

Note: The figure shows the timeline for the introduction of the generative AI GitHub Copilot.

### Figure 2 (p. 38) — C OPILOT AI A DOPTION ACROSS RANKS

Note: The figure shows the total number of days the Copilot generative AI was used across the overall normalized minimum ranking on GitHub using a linear fit on either side of the threshold within the bandwidth of h ∈ [−100, 100]. Developers with rankings below zero receive free access to the AI through the top developer channel while those above do not. Time frame: June 2022 to June 2023. Robust standard errors are in parentheses.

| label | value |
|---|---|
| Estimate | 6.8955 |
| Estimate (SE) | (1.5736) |

Numbers found on the page: 2/2.

### Figure 3 (p. 39) — I NTENT -TO-TREAT AVERAGE EFFECTS OF COPILOT AI

Note: The figure shows the intent-to-treat effect of the GitHub Copilot generative AI on the outcomes of coding (in shares, Panel A) and project management (in shares, Panel B) using the overall normalized minimum ranking on GitHub via a linear fit on either side of the threshold within the bandwidth of h ∈ [−100, 100]. Developers with rankings below zero receive free access to the AI through the top developer channel while those above do not. Time frame: June 2022 to June 2023. Robust standard errors are in parentheses.

| label | value |
|---|---|
| Coding Estimate | 0.0537 |
| Coding Estimate (SE) | (0.002) |
| Project Management Estimate | -0.1002 |
| Project Management Estimate (SE) | (0.0017) |

Numbers found on the page: 4/4.

### Figure 4 (p. 40) — I NTENT -TO-TREAT EFFECTS OF COPILOT OVER TWO YEARS

Note: The figures plots the relative treatment effects (in percentage terms relative to the baseline) derived from the intent-to-treat coefficient estimates and confidence intervals for top developers being ranked below zero relative to above a zero ranking on the outcomes of coding (in shares, Panel A) and project management (in shares, Panel B) by pooling observations in quarters since the general access (GA) period. Time frame: June 2022 to June 2024. The confidence intervals are based on robust standard errors.

### Figure 5 (p. 41) — G RANULAR INTENT -TO-TREAT EFFECTS OF COPILOT

Note: The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B) since the general access period. Time frame: June 2022 to June 2023. Horizontal error bars represent 95% condfidence intervals for the coefficient estimate and are based on robust standard errors.

### Figure 6 (p. 42) — I NTENT -TO-TREAT EFFECTS OF COPILOT ACROSS ABILITY

Note: The figures show intent-to-treat coefficient estimates and confidence intervals on the outcomes of coding (shares, Panel A) and project management (shares, Panel B) for top developers being ranked below zero relative to above a zero ranking across low and high ability developers. Ability is measured based on ability proxies of developer centrality, follower count, achievements, and tenure split by the median up to the the general access period. Low ability individuals are below the median for each ability proxy while high ability are above the median. Time frame: June 2022 to June 2023. The confidence intervals are based on robust standard errors.

### Figure A1 (p. 47) — G ITHUB COPILOT : A RTIFICIAL INTELLIGENCE IN ACTION

Note: The figure shows a function generated by GitHub Copilot. The user began writing a function (Panel A) and Copilot suggested the rest based on this initial suggestion (Panel B). Source: GitHub 2022

### Figure A2 (p. 48) — D ISTRIBUTION OF MINIMUM RANKINGS

Note: The figure shows the distribution of the minimum rankings for the top developer based on the internal ranking system from GitHub. The dashed line is at the eligibility threshold of the rank zero.

### Figure A3 (p. 49) — G RANULAR INTENT -TO-TREAT EFFECTS ON THE NUMBER OF DISTINCT COLLABORATORS ACROSS EACH ACTIVITY TYPE

Note: The figure shows intent-to-treat coefficient estimates where the outcome variable is the cumulative mean of distinct collaborators a developer interacts with in public repositories. This measure is calculated for each granular activity of coding (shares, Panel A) and project management (shares, Panel B). The estimates uses developers within the ranking bandwidth of h ∈ [−100, 100]. Developers with rankings below zero receive free access to the AI through the top developer channel while those above do not. Time frame: June 2022 to June 2023. Horizontal error bars represent 95% condfidence intervals for the coefficient estimate and are based on robust standard errors.

### Figure C1 (p. 59) — C OVARIATE SMOOTHNESS

Note: The figure shows the covariate smoothness check across the overall minimum ranking on GitHub for (clockwise from upper left) a measure of the developer’s centrality within their repository, follower counts, age of the developer’s GitHub account in days (tenure), and developer platform achievements. After the general access period, developers with rankings below zero receive free access to the AI through the top developer channel while those above do not. Time frame: Covariates are observed between January, 2021 and June, 2023. Maintainer rankings are observed from June 2022 to June 2023. Robust standard errors are in parentheses.

| label | value |
|---|---|
| Centrality Estimate | 0.0174 |
| Centrality Estimate (SE) | (0.0232) |
| Followers Estimate | 0.0068 |
| Followers Estimate (SE) | (0.1815) |
| Achievements Estimate | 0.0425 |
| Achievements Estimate (SE) | (0.4307) |
| Tenure Estimate | -2.2747 |
| Tenure Estimate (SE) | (35.7684) |

Numbers found on the page: 8/8.

### Figure C2 (p. 60) — C OPILOT AI A DOPTION ACROSS RANKS WITH POLYNOMIAL OF DEGREE 2

Note: The figure shows the total number of days the generative AI tool GitHub Copilot was used across the overall minimum ranking based on the six top languages on GitHub with a quadratic fit on either side of the threshold. Developers with rankings below 0 receive free access to the AI through the top developers channel while those above do not. Time frame: June 2022 to June 2023. Robust standard errors are in parentheses.

| label | value |
|---|---|
| Estimate | 11.1324 |
| Estimate (SE) | (2.2911) |

Numbers found on the page: 2/2.

### Figure C3 (p. 61) — I NTENT -TO-TREAT EFFECTS OF COPILOT AI WITH POLYNOMIAL OF DEGREE 2

Note: The figure shows the total number of days the generative AI tool Copilot is used across the overall minimum ranking on GitHub using a quadratic fit on either side of the threshold. Developers with rankings below zero receive free access to the AI through the top developers channel while those above do not. Time frame: June 2022 to June 2023. Robust standard errors are in parentheses.

| label | value |
|---|---|
| Coding Estimate | 0.0508 |
| Coding Estimate (SE) | (0.0031) |
| Project Management Estimate | -0.1143 |
| Project Management Estimate (SE) | (0.0026) |

Numbers found on the page: 4/4.

### Figure C4 (p. 62) — I NTENT -TO-TREAT EFFECTS ACROSS VARYING BANDWIDTHS AND POLYNOMIALS

Note: The figure shows the intent-to-treat effects of the generative AI GitHub Copilot when crossing the ranking threshold from the right to the left. Panel A (B) displays linear (quadratic) effects. The bandwidth of 100 is our baseline estimation using h ∈ [−100, 100]. Time frame: June 2022 to June 2023. Confidence intervals are based on robust standard errors.

### Numbers stated in the text

- p. 6 ✓ “We start with a panel of 187,489 distinct developers observed weekly from June 2022 through June 2023, which results in millions of developer-week observations for Copilot usage and activity levels in public GitHub repositories.” — Sample size
- p. 14 ✓ “This leads to a sample of 50,032 unique “top developers” — those who are maintainers of OSS projects that are among the most popular and widely used on GitHub.” — Sample size
- p. 14 ✓ “In this dataset, the average developer uses Copilot for approximately 8 days and on average 16% of the top developers use Copilot at some point within the general access period from June 2022 to June 2023.” — Outcome/baseline
- p. 14 ✓ “During each week, usage is relatively low, with 3% weekly exposure and 0.17 days of Copilot adoption per week.” — Outcome/baseline
- p. 15 ✓ “The average developer allocates 44% of their engagement towards coding and, 37% towards project management.” — Outcome/baseline
- p. 15 ✓ “The ranking distribution is right skewed with an average developer rank around -364 implying that a substantial amount of variation can be found below the normalized threshold of zero.” — Baseline
- p. 18 ✓ “For the cross-section, we observe an increase of 6.90 days (321% relative to the baseline) overall in AI adoption and an increase of 6.14 percentage points (61.2% relative to the baseline) of developers that ever adopted Copilot.” — Outcome effect
- p. 21 ✓ “For the panel, we find an increase of 0.12 days per week (223% relative to the baseline) and an exposure21 increase of 1.8 percentage points (214% relative to the baseline” — Outcome effect
- p. 19 ✓ “We find that coding activities as a percentage of all activity increase by 5.4 percentage points (12.4% relative to the baseline) while project management as a percentage of all activity drops by 10 percentage points (24.9% relative to the baseline).” — Outcome effect
- p. 21 ✓ “In the first quarter, the effects are slightly weaker (in absolute terms) for the effect of Copilot on coding and project management relative to the peak of the third quarter where effects increases up to 10% and 27% in absolute terms, respectively.” — Outcome effect
- p. 21 ✓ “The impacts of the generative coding tool Copilot continuously attenuates from the fourth quarter onward and stabilize around 2.5 percent for coding and 8 percent for project management.” — Outcome effect
- p. 21 ✓ “Importantly, we find that the frequency of critical vulnerabilities is 33.9% lower for Copilot-eligible repositories, mitigating concern that AI-generated code weakens project-level cybersecurity.” — Outcome effect
- p. 24 ✓ “The coefficient estimates for this measure are presented in Table A8 and suggest that Copilot eligibility induces developers to reduce the number of peers they collaborate with dramatically: eligible developers work in repositories with 17 fewer peers relative to a baseline of 22 (79.3% lower).” — Outcome effect
- p. 25 ✓ “To put these effects into context, Copliot eligible developers engage with an additional 15 new repositories on average relative to ineligible peers.” — Outcome effect
- p. 25 ✓ “In Panel B, we can see that eligible developers increase their cumulative exposure to new programming languages by 21.8% relative to the baseline.” — Outcome effect
- p. 25 ✓ “Access to Copilot induces developers to experiment with programming languages that command a 1.4% higher salary relative to a baseline of $119,371 (an increase of $1,683).” — Outcome effect
- p. 26 ✓ “Although we only use a subset of 187,000 eligible maintainers to allow for a more direct comparison, if we consider the full sample of eligible maintainers at around 300,000 as the possible beneficiaries of usage of Copilot, extrapolating this average effect to the set of all 300,000 developers suggests that GitHub Copilot can improve the aggregate value of labor market potential by roughly $468 million per year.” — Outcome effect extrapolation
- p. 27 ✓ “Based on our data, we find that 45.5% of Copilot usage happens in weeks where no public (OSS) work activity is observed and GitHub has confirmed that the Copilot activity must therefore be related to private repository activity by the individuals.” — Outcome observation
- p. 27 ✓ “As such, we expect that around 50% of the activity of highly active programmers happens on private and 50% on public repositories.” — Extrapolated outcome observation

## c. The estimates mapped to the estimands

### E1 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Total number of days the Copilot AI was used, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_Table1_TotalDays | main | Table 1, col Total Days, row 1 (Eligible ) | Cross-sectional RDD without covariate controls |  | 2.146 |  |  |  |  | 4268 | 6.896*** | 6.896 | regression_coefficient | days | 1.574 |  |  | <0.001 |  |  | p. 43 ✓ “1 (Eligible ) \| 6.896*** \| 0.061** \| 0.125*** \| 0.018***” | p. 18 ✓ “For the cross-section, we observe an increase of 6.90 days (321% relative to the baseline) overall in AI adoption and an increase of 6.14 percentage points (61.2% relative to the baseline) of developers that ever adopted Copilot.” |
| E1_Fig2 | supporting | Figure 2, row Estimate | Linear RDD fit |  |  |  |  |  |  |  | 6.8955 | 6.8955 | regression_coefficient | days | 1.5736 |  |  |  |  |  | p. 38 ✓ “- Estimate: 6.8955  - Estimate (SE): (1.5736)” |  |
| E1_FigC2 | robustness | Figure C2, row Estimate | Quadratic RDD fit |  |  |  |  |  |  |  | 11.1324 | 11.1324 | regression_coefficient | days | 2.2911 |  |  |  |  |  | p. 60 ✓ “- Estimate: 11.1324  - Estimate (SE): (2.2911)” |  |

*Why E1_Table1_TotalDays is the main estimate:* First column of the main table showing the first stage.

### E2 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Whether a developer ever adopted the AI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_Table1_EverUse | main | Table 1, col Ever Use, row 1 (Eligible ) | Cross-sectional RDD without covariate controls |  | 0.1 |  |  |  |  | 4268 | 0.061** | 0.061 | regression_coefficient | probability | 0.023 |  |  | <0.01 |  |  | p. 43 ✓ “1 (Eligible ) \| 6.896*** \| 0.061** \| 0.125*** \| 0.018***” | p. 18 ✓ “For the cross-section, we observe an increase of 6.90 days (321% relative to the baseline) overall in AI adoption and an increase of 6.14 percentage points (61.2% relative to the baseline) of developers that ever adopted Copilot.” |

*Why E2_Table1_EverUse is the main estimate:* Single estimate in main table.

### E3 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Days per week of AI adoption, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_Table1_DaysWeek | main | Table 1, col Days/Week, row 1 (Eligible ) | Panel RDD without covariate controls |  | 0.056 |  |  |  |  | 215169 | 0.125*** | 0.125 | regression_coefficient | days | 0.008 |  |  | <0.001 |  |  | p. 43 ✓ “1 (Eligible ) \| 6.896*** \| 0.061** \| 0.125*** \| 0.018***” | p. 21 ✓ “For the panel, we find an increase of 0.12 days per week (223% relative to the baseline) and an exposure21 increase of 1.8 percentage points (214% relative to the baseline” |

*Why E3_Table1_DaysWeek is the main estimate:* Single estimate in main table.

### E4 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Exposure shares (cumulative days of AI adoption over cumulative total days), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_Table1_Exposure | main | Table 1, col Exposure, row 1 (Eligible ) | Panel RDD without covariate controls |  | 0.008 |  |  |  |  | 215169 | 0.018*** | 0.018 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 43 ✓ “1 (Eligible ) \| 6.896*** \| 0.061** \| 0.125*** \| 0.018***” | p. 21 ✓ “For the panel, we find an increase of 0.12 days per week (223% relative to the baseline) and an exposure21 increase of 1.8 percentage points (214% relative to the baseline” |

*Why E4_Table1_Exposure is the main estimate:* Single estimate in main table.

### E5 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Table2_Coding1 | main | Table 2, col Coding (1), row 1 (Eligible ) | RDD without covariate controls |  | 0.434 |  |  |  |  | 269546 | 0.054*** | 0.054 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 44 ✓ “1 (Eligible ) \| 0.054*** \| 0.041*** \| -0.100*** \| -0.089***” | p. 19 ✓ “We find that coding activities as a percentage of all activity increase by 5.4 percentage points (12.4% relative to the baseline) while project management as a percentage of all activity drops by 10 percentage points (24.9% relative to the baseline).” |
| E5_Table2_Coding2 | supporting | Table 2, col Coding (2), row 1 (Eligible ) | RDD with covariate controls |  | 0.457 |  |  |  |  | 248032 | 0.041*** | 0.041 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 44 ✓ “1 (Eligible ) \| 0.054*** \| 0.041*** \| -0.100*** \| -0.089***” |  |
| E5_Fig3 | supporting | Figure 3, row Coding Estimate | Linear RDD fit |  |  |  |  |  |  |  | 0.0537 | 0.0537 | regression_coefficient | share | 0.002 |  |  |  |  |  | p. 39 ✓ “- Coding Estimate: 0.0537  - Coding Estimate (SE): (0.002)” |  |
| E5_FigC3 | robustness | Figure C3, row Coding Estimate | Quadratic RDD fit |  |  |  |  |  |  |  | 0.0508 | 0.0508 | regression_coefficient | share | 0.0031 |  |  |  |  |  | p. 61 ✓ “- Coding Estimate: 0.0508  - Coding Estimate (SE): (0.0031)” |  |
| E5_TableC2_Uniform | robustness | Table C2, col Coding Uniform, row 1 (Eligible ) | RDD with uniform kernel |  |  |  |  |  |  | 215169 | 0.054*** | 0.054 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E5_TableC2_Triangular | robustness | Table C2, col Coding Triangular, row 1 (Eligible ) | RDD with triangular kernel |  |  |  |  |  |  | 215169 | 0.052*** | 0.052 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E5_TableC2_Epan | robustness | Table C2, col Coding Epanechnikov, row 1 (Eligible ) | RDD with Epanechnikov kernel |  |  |  |  |  |  | 215169 | 0.054*** | 0.054 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E5_TableC3_MSE | robustness | Table C3, col Coding MSE, row 1 (Eligible ) | Optimal bandwidth derived from MSE |  | 0.455 |  |  |  |  | 123026 | 0.043*** | 0.043 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 65 ✓ “1 (Eligible ) \| 0.043*** \| 0.023*** \| -0.100*** \| -0.051***” |  |
| E5_TableC3_CER | robustness | Table C3, col Coding CER, row 1 (Eligible ) | Optimal bandwidth derived from CER |  | 0.446 |  |  |  |  | 90938 | 0.023*** | 0.023 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 65 ✓ “1 (Eligible ) \| 0.043*** \| 0.023*** \| -0.100*** \| -0.051***” |  |
| E5_TableC6_1 | robustness | Table C6, col Coding 1%, row 1 (Eligible ) | Outcomes windsorized at 1% |  | 0.476 |  |  |  |  | 264181 | 0.058*** | 0.058 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E5_TableC6_5 | robustness | Table C6, col Coding 5%, row 1 (Eligible ) | Outcomes windsorized at 5% |  | 0.474 |  |  |  |  | 242598 | 0.044*** | 0.044 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E5_TableC6_10 | robustness | Table C6, col Coding 10%, row 1 (Eligible ) | Outcomes windsorized at 10% |  | 0.478 |  |  |  |  | 215655 | 0.022*** | 0.022 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E5_TableC7_1 | robustness | Table C7, col Coding, row 1 (Eligible ) | Propensity score matching without controls |  | 0.413 |  |  |  |  | 108376 | 0.038*** | 0.038 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 69 ✓ “1 (Eligible ) \| 0.038*** \| 0.042*** \| -0.099*** \| -0.083***” |  |
| E5_TableC7_2 | robustness | Table C7, col Coding, row 1 (Eligible ) | Propensity score matching with controls |  | 0.429 |  |  |  |  | 108376 | 0.042*** | 0.042 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 69 ✓ “1 (Eligible ) \| 0.038*** \| 0.042*** \| -0.099*** \| -0.083***” |  |
| E5_TableC8_1 | robustness | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) | Differences-in-discontinuities without controls |  | 0.493 |  |  |  |  | 1392784 | 0.032*** | 0.032 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.032*** \| 0.030*** \| -0.033*** \| -0.036***” |  |
| E5_TableC8_2 | robustness | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) | Differences-in-discontinuities with controls |  | 0.525 |  |  |  |  | 1232051 | 0.030*** | 0.03 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.032*** \| 0.030*** \| -0.033*** \| -0.036***” |  |

*Why E5_Table2_Coding1 is the main estimate:* First column of main table, explicitly quoted in the text.

### E6 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_Table2_PM1 | main | Table 2, col Project Management, row 1 (Eligible ) | RDD without covariate controls |  | 0.402 |  |  |  |  | 269546 | -0.100*** | -0.1 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 44 ✓ “1 (Eligible ) \| 0.054*** \| 0.041*** \| -0.100*** \| -0.089***” | p. 19 ✓ “We find that coding activities as a percentage of all activity increase by 5.4 percentage points (12.4% relative to the baseline) while project management as a percentage of all activity drops by 10 percentage points (24.9% relative to the baseline).” |
| E6_Table2_PM2 | supporting | Table 2, col Project Management, row 1 (Eligible ) | RDD with covariate controls |  | 0.443 |  |  |  |  | 248032 | -0.089*** | -0.089 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 44 ✓ “1 (Eligible ) \| 0.054*** \| 0.041*** \| -0.100*** \| -0.089***” |  |
| E6_Fig3 | supporting | Figure 3, row Project Management Estimate | Linear RDD fit |  |  |  |  |  |  |  | -0.1002 | -0.1002 | regression_coefficient | share | 0.0017 |  |  |  |  |  | p. 39 ✓ “- Project Management Estimate: -0.1002  - Project Management Estimate (SE): (0.0017)” |  |
| E6_FigC3 | robustness | Figure C3, row Project Management Estimate | Quadratic RDD fit |  |  |  |  |  |  |  | -0.1143 | -0.1143 | regression_coefficient | share | 0.0026 |  |  |  |  |  | p. 61 ✓ “- Project Management Estimate: -0.1143  - Project Management Estimate (SE): (0.0026)” |  |
| E6_TableC2_Uniform | robustness | Table C2, col Project Management Uniform, row 1 (Eligible ) | RDD with uniform kernel |  |  |  |  |  |  | 215169 | -0.100*** | -0.1 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E6_TableC2_Triangular | robustness | Table C2, col Project Management Triangular, row 1 (Eligible ) | RDD with triangular kernel |  |  |  |  |  |  | 215169 | -0.107*** | -0.107 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E6_TableC2_Epan | robustness | Table C2, col Project Management Epanechnikov, row 1 (Eligible ) | RDD with Epanechnikov kernel |  |  |  |  |  |  | 215169 | -0.110*** | -0.11 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| 0.054*** \| 0.052*** \| 0.054*** \| -0.100*** \| -0.107*** \| -0.110***” |  |
| E6_TableC3_MSE | robustness | Table C3, col Project Management MSE, row 1 (Eligible ) | Optimal bandwidth derived from MSE |  | 0.354 |  |  |  |  | 132057 | -0.100*** | -0.1 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 65 ✓ “1 (Eligible ) \| 0.043*** \| 0.023*** \| -0.100*** \| -0.051***” |  |
| E6_TableC3_CER | robustness | Table C3, col Project Management CER, row 1 (Eligible ) | Optimal bandwidth derived from CER |  | 0.339 |  |  |  |  | 95116 | -0.051*** | -0.051 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 65 ✓ “1 (Eligible ) \| 0.043*** \| 0.023*** \| -0.100*** \| -0.051***” |  |
| E6_TableC6_1 | robustness | Table C6, col Project Management 1%, row 1 (Eligible ) | Outcomes windsorized at 1% |  | 0.358 |  |  |  |  | 264167 | -0.112*** | -0.112 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E6_TableC6_5 | robustness | Table C6, col Project Management 5%, row 1 (Eligible ) | Outcomes windsorized at 5% |  | 0.346 |  |  |  |  | 242592 | -0.089*** | -0.089 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E6_TableC6_10 | robustness | Table C6, col Project Management 10%, row 1 (Eligible ) | Outcomes windsorized at 10% |  | 0.337 |  |  |  |  | 215636 | -0.070*** | -0.07 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 68 ✓ “1 (Eligible ) \| 0.058*** \| 0.044*** \| 0.022*** \| -0.112*** \| -0.089*** \| -0.070***” |  |
| E6_TableC7_1 | robustness | Table C7, col Project Management, row 1 (Eligible ) | Propensity score matching without controls |  | 0.417 |  |  |  |  | 108376 | -0.099*** | -0.099 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 69 ✓ “1 (Eligible ) \| 0.038*** \| 0.042*** \| -0.099*** \| -0.083***” |  |
| E6_TableC7_2 | robustness | Table C7, col Project Management, row 1 (Eligible ) | Propensity score matching with controls |  | 0.467 |  |  |  |  | 108376 | -0.083*** | -0.083 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 69 ✓ “1 (Eligible ) \| 0.038*** \| 0.042*** \| -0.099*** \| -0.083***” |  |
| E6_TableC8_1 | robustness | Table C8, panel Panel A: Differences-in-discontinuities, col Project Management, row 1 (Eligible ) | Differences-in-discontinuities without controls |  | 0.227 |  |  |  |  | 1392784 | -0.033*** | -0.033 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.032*** \| 0.030*** \| -0.033*** \| -0.036***” |  |
| E6_TableC8_2 | robustness | Table C8, panel Panel A: Differences-in-discontinuities, col Project Management, row 1 (Eligible ) | Differences-in-discontinuities with controls |  | 0.266 |  |  |  |  | 1232051 | -0.036*** | -0.036 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.032*** \| 0.030*** \| -0.033*** \| -0.036***” |  |

*Why E6_Table2_PM1 is the main estimate:* First relevant column of main table, explicitly quoted in the text.

### E7 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 1

*No estimate mapped.*

### E8 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 2

*No estimate mapped.*

### E9 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 3

*No estimate mapped.*

### E10 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 4

*No estimate mapped.*

### E11 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 5

*No estimate mapped.*

### E12 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 6

*No estimate mapped.*

### E13 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 7

*No estimate mapped.*

### E14 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for full sample, at Quarter 8

*No estimate mapped.*

### E15 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 1

*No estimate mapped.*

### E16 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 2

*No estimate mapped.*

### E17 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 3

*No estimate mapped.*

### E18 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 4

*No estimate mapped.*

### E19 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 5

*No estimate mapped.*

### E20 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 6

*No estimate mapped.*

### E21 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 7

*No estimate mapped.*

### E22 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for full sample, at Quarter 8

*No estimate mapped.*

### E23 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative exposure to new repositories, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_Table3_NewRepos1 | main | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) | Log-linear RDD without controls |  | 3.097 |  |  |  |  | 269546 | 0.484*** | 0.484 | regression_coefficient | log points | 0.01 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 0.484*** \| 0.367*** \| -0.087*** \| -0.114***” | p. 25 ✓ “To put these effects into context, Copliot eligible developers engage with an additional 15 new repositories on average relative to ineligible peers.” |
| E23_Table3_NewRepos2 | supporting | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) | Log-linear RDD with controls |  | 2.272 |  |  |  |  | 248032 | 0.367*** | 0.367 | regression_coefficient | log points | 0.01 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 0.484*** \| 0.367*** \| -0.087*** \| -0.114***” |  |

*Why E23_Table3_NewRepos1 is the main estimate:* First column of main-text table.

### E24 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative count of repositories previously interacted with, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_Table3_OldRepos1 | main | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) | Log-linear RDD without controls |  | 4.289 |  |  |  |  | 269546 | -0.087*** | -0.087 | regression_coefficient | log points | 0.011 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 0.484*** \| 0.367*** \| -0.087*** \| -0.114***” |  |
| E24_Table3_OldRepos2 | supporting | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) | Log-linear RDD with controls |  | 3.645 |  |  |  |  | 248032 | -0.114*** | -0.114 | regression_coefficient | log points | 0.011 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 0.484*** \| 0.367*** \| -0.087*** \| -0.114***” |  |

*Why E24_Table3_OldRepos1 is the main estimate:* First relevant column of main-text table.

### E25 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative number of distinct programming languages exposed to, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_Table3_Language1 | main | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) | RDD without controls |  | 9.245 |  |  |  |  | 181798 | 1.753*** | 1.753 | regression_coefficient | count | 0.075 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 1.753*** \| 1.152*** \| 0.014*** \| 0.013***” | p. 25 ✓ “In Panel B, we can see that eligible developers increase their cumulative exposure to new programming languages by 21.8% relative to the baseline.” |
| E25_Table3_Language2 | supporting | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) | RDD with controls |  | 5.127 |  |  |  |  | 170411 | 1.152*** | 1.152 | regression_coefficient | count | 0.076 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 1.753*** \| 1.152*** \| 0.014*** \| 0.013***” |  |

*Why E25_Table3_Language1 is the main estimate:* First relevant column of main-text table.

### E26 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative programming language exposure weighted by median salary, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_Table3_Salary1 | main | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) | Log-linear RDD without controls |  | 11.691 |  |  |  |  | 181798 | 0.014*** | 0.014 | regression_coefficient | log points | 0 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 1.753*** \| 1.152*** \| 0.014*** \| 0.013***” | p. 25 ✓ “Access to Copilot induces developers to experiment with programming languages that command a 1.4% higher salary relative to a baseline of $119,371 (an increase of $1,683).” |
| E26_Table3_Salary2 | supporting | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) | Log-linear RDD with controls |  | 11.685 |  |  |  |  | 170411 | 0.013*** | 0.013 | regression_coefficient | log points | 0 |  |  | <0.001 |  |  | p. 45 ✓ “1 (Eligible ) \| 1.753*** \| 1.152*** \| 0.014*** \| 0.013***” |  |

*Why E26_Table3_Salary1 is the main estimate:* First relevant column of main-text table.

### E27 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Centrality Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_Table4_CentLow | main | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.431 |  |  |  |  | 124077 | 0.061*** | 0.061 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E27_Table4_CentLow is the main estimate:* Single estimate for this subgroup.

### E28 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Centrality High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_Table4_CentHigh | main | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.443 |  |  |  |  | 123977 | 0.021*** | 0.021 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E28_Table4_CentHigh is the main estimate:* Single estimate for this subgroup.

### E29 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Achievements Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_Table4_AchLow | main | Table 4, panel Panel A: Coding, col Achievements Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.427 |  |  |  |  | 147814 | 0.082*** | 0.082 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E29_Table4_AchLow is the main estimate:* Single estimate for this subgroup.

### E30 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Achievements High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_Table4_AchHigh | main | Table 4, panel Panel A: Coding, col Achievements High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.438 |  |  |  |  | 121732 | 0.046*** | 0.046 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E30_Table4_AchHigh is the main estimate:* Single estimate for this subgroup.

### E31 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Followers Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_Table4_FolLow | main | Table 4, panel Panel A: Coding, col Followers Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.422 |  |  |  |  | 136011 | 0.098*** | 0.098 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E31_Table4_FolLow is the main estimate:* Single estimate for this subgroup.

### E32 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Followers High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_Table4_FolHigh | main | Table 4, panel Panel A: Coding, col Followers High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.435 |  |  |  |  | 133535 | 0.043*** | 0.043 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E32_Table4_FolHigh is the main estimate:* Single estimate for this subgroup.

### E33 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Tenure Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_Table4_TenureLow | main | Table 4, panel Panel A: Coding, col Tenure Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.421 |  |  |  |  | 134999 | 0.112*** | 0.112 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E33_Table4_TenureLow is the main estimate:* Single estimate for this subgroup.

### E34 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Tenure High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_Table4_TenureHigh | main | Table 4, panel Panel A: Coding, col Tenure High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.443 |  |  |  |  | 134496 | 0.025*** | 0.025 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| 0.061*** \| 0.021*** \| 0.082*** \| 0.046*** \| 0.098*** \| 0.043*** \| 0.112*** \| 0.025***” |  |

*Why E34_Table4_TenureHigh is the main estimate:* Single estimate for this subgroup.

### E35 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Centrality Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_Table4_PMCentLow | main | Table 4, panel Panel B: Project Management, col Centrality Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.432 |  |  |  |  | 124077 | -0.142*** | -0.142 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E35_Table4_PMCentLow is the main estimate:* Single estimate for this subgroup.

### E36 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Centrality High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_Table4_PMCentHigh | main | Table 4, panel Panel B: Project Management, col Centrality High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.348 |  |  |  |  | 123977 | -0.054*** | -0.054 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E36_Table4_PMCentHigh is the main estimate:* Single estimate for this subgroup.

### E37 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Achievements Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_Table4_PMAchLow | main | Table 4, panel Panel B: Project Management, col Achievements Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.417 |  |  |  |  | 147814 | -0.149*** | -0.149 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E37_Table4_PMAchLow is the main estimate:* Single estimate for this subgroup.

### E38 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Achievements High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_Table4_PMAchHigh | main | Table 4, panel Panel B: Project Management, col Achievements High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.375 |  |  |  |  | 121732 | -0.084*** | -0.084 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E38_Table4_PMAchHigh is the main estimate:* Single estimate for this subgroup.

### E39 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Followers Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_Table4_PMFolLow | main | Table 4, panel Panel B: Project Management, col Followers Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.448 |  |  |  |  | 136011 | -0.154*** | -0.154 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E39_Table4_PMFolLow is the main estimate:* Single estimate for this subgroup.

### E40 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Followers High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_Table4_PMFolHigh | main | Table 4, panel Panel B: Project Management, col Followers High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.336 |  |  |  |  | 133535 | -0.061*** | -0.061 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E40_Table4_PMFolHigh is the main estimate:* Single estimate for this subgroup.

### E41 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Tenure Low

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_Table4_PMTenureLow | main | Table 4, panel Panel B: Project Management, col Tenure Low, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.434 |  |  |  |  | 134999 | -0.160*** | -0.16 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E41_Table4_PMTenureLow is the main estimate:* Single estimate for this subgroup.

### E42 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Tenure High

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_Table4_PMTenureHigh | main | Table 4, panel Panel B: Project Management, col Tenure High, row 1 (Eligible ) | RDD without controls on sample split by ability median |  | 0.355 |  |  |  |  | 134496 | -0.067*** | -0.067 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 46 ✓ “1 (Eligible ) \| -0.142*** \| -0.054*** \| -0.149*** \| -0.084*** \| -0.154*** \| -0.061*** \| -0.160*** \| -0.067***” |  |

*Why E42_Table4_PMTenureHigh is the main estimate:* Single estimate for this subgroup.

### E43 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated No

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_TableA6_FirmNo | main | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) | RDD without controls on Firm Affiliated No sample |  | 0.434 |  |  |  |  | 240825 | 0.059*** | 0.059 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 52 ✓ “1 (Eligible ) \| 0.059*** \| 0.068*** \| -0.118*** \| -0.095***” |  |

*Why E43_TableA6_FirmNo is the main estimate:* Single estimate for this subgroup.

### E44 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated Yes

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_TableA6_FirmYes | main | Table A6, col Coding Firm Affiliated Yes, row 1 (Eligible ) | RDD without controls on Firm Affiliated Yes sample |  | 0.43 |  |  |  |  | 28721 | 0.068*** | 0.068 | regression_coefficient | share | 0.005 |  |  | <0.001 |  |  | p. 52 ✓ “1 (Eligible ) \| 0.059*** \| 0.068*** \| -0.118*** \| -0.095***” |  |

*Why E44_TableA6_FirmYes is the main estimate:* Single estimate for this subgroup.

### E45 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated No

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_TableA6_PMFirmNo | main | Table A6, col Project Management Firm Affiliated No, row 1 (Eligible ) | RDD without controls on Firm Affiliated No sample |  | 0.395 |  |  |  |  | 240825 | -0.118*** | -0.118 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 52 ✓ “1 (Eligible ) \| 0.059*** \| 0.068*** \| -0.118*** \| -0.095***” |  |

*Why E45_TableA6_PMFirmNo is the main estimate:* Single estimate for this subgroup.

### E46 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated Yes

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_TableA6_PMFirmYes | main | Table A6, col Project Management Firm Affiliated Yes, row 1 (Eligible ) | RDD without controls on Firm Affiliated Yes sample |  | 0.434 |  |  |  |  | 28721 | -0.095*** | -0.095 | regression_coefficient | share | 0.004 |  |  | <0.001 |  |  | p. 52 ✓ “1 (Eligible ) \| 0.059*** \| 0.068*** \| -0.118*** \| -0.095***” |  |

*Why E46_TableA6_PMFirmYes is the main estimate:* Single estimate for this subgroup.

### E47 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of repository activity (centrality), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_TableA7_Cent1 | main | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) | RDD without controls |  | 0.104 |  |  |  |  | 248054 | 0.076*** | 0.076 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |
| E47_TableA7_Cent2 | supporting | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) | RDD with controls |  | 0.026 |  |  |  |  | 247918 | 0.046*** | 0.046 | regression_coefficient | share | 0.003 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |

*Why E47_TableA7_Cent1 is the main estimate:* First relevant column of table.

### E48 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of GitHub achievements, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_TableA7_Ach1 | main | Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ) | RDD without controls |  | 6.239 |  |  |  |  | 269430 | 1.824*** | 1.824 | regression_coefficient | count | 0.032 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |
| E48_TableA7_Ach2 | supporting | Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ) | RDD with controls |  | 2.662 |  |  |  |  | 247918 | 1.139*** | 1.139 | regression_coefficient | count | 0.03 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |

*Why E48_TableA7_Ach1 is the main estimate:* First relevant column of table.

### E49 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Pull request acceptance rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_TableA7_PR1 | main | Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ) | RDD without controls |  | 0.765 |  |  |  |  | 248360 | 0.036*** | 0.036 | regression_coefficient | rate | 0.002 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |
| E49_TableA7_PR2 | supporting | Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ) | RDD with controls |  | 0.718 |  |  |  |  | 231847 | 0.014*** | 0.014 | regression_coefficient | rate | 0.002 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| 0.076*** \| 0.046*** \| 1.824*** \| 1.139*** \| 0.036*** \| 0.014***” |  |

*Why E49_TableA7_PR1 is the main estimate:* First relevant column of table.

### E50 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of critical Common Vulnerabilities and Exposures (CVEs), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_TableA7_CVE1 | supporting | Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ) | RDD without controls |  | 7.801 |  |  |  |  | 76662 | -1.060*** | -1.06 | regression_coefficient | count | 0.305 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” |  |
| E50_TableA7_CVE2 | main | Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ) | RDD with controls |  | 4.218 |  |  |  |  | 63005 | -1.405*** | -1.405 | regression_coefficient | count | 0.363 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” | p. 21 ✓ “Importantly, we find that the frequency of critical vulnerabilities is 33.9% lower for Copilot-eligible repositories, mitigating concern that AI-generated code weakens project-level cybersecurity.” |

*Why E50_TableA7_CVE2 is the main estimate:* Column with preferred controls specifically quoted in the text.

### E51 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of continuous integration tools, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_TableA7_CI1 | main | Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ) | RDD without controls |  | 0.364 |  |  |  |  | 39853 | 0.038*** | 0.038 | regression_coefficient | probability | 0.01 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” |  |
| E51_TableA7_CI2 | supporting | Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ) | RDD with controls |  | 0.387 |  |  |  |  | 34404 | 0.021*** | 0.021 | regression_coefficient | probability | 0.011 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” |  |

*Why E51_TableA7_CI1 is the main estimate:* First relevant column of table.

### E52 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of dependency scanning tools, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_TableA7_DS1 | main | Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ) | RDD without controls |  | 0.575 |  |  |  |  | 39853 | 0.029*** | 0.029 | regression_coefficient | probability | 0.01 |  |  | <0.001 |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” |  |
| E52_TableA7_DS2 | supporting | Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ) | RDD with controls |  | 0.529 |  |  |  |  | 34404 | -0.005 | -0.005 | regression_coefficient | probability | 0.01 |  |  |  |  |  | p. 53 ✓ “1 (Eligible ) \| -1.060*** \| -1.405*** \| 0.038*** \| 0.021*** \| 0.029*** \| -0.005” |  |

*Why E52_TableA7_DS1 is the main estimate:* First relevant column of table.

### E53 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative mean number of distinct collaborators, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_TableA8_Collab1 | main | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) | RDD without controls |  | 21.759 |  |  |  |  | 161155 | -17.251*** | -17.251 | regression_coefficient | count | 0.346 |  |  | <0.001 |  |  | p. 54 ✓ “1 (Eligible ) \| -17.251*** \| -14.697***” | p. 24 ✓ “The coefficient estimates for this measure are presented in Table A8 and suggest that Copilot eligibility induces developers to reduce the number of peers they collaborate with dramatically: eligible developers work in repositories with 17 fewer peers relative to a baseline of 22 (79.3% lower).” |
| E53_TableA8_Collab2 | supporting | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) | RDD with controls |  | 29.947 |  |  |  |  | 155113 | -14.697*** | -14.697 | regression_coefficient | count | 0.351 |  |  | <0.001 |  |  | p. 54 ✓ “1 (Eligible ) \| -17.251*** \| -14.697***” |  |

*Why E53_TableA8_Collab1 is the main estimate:* First column of table and explicitly quoted in the text.

### E54 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Coding activities (absolute), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_TableC4_Coding | main | Table C4, col Coding, row 1 (Eligible ) | RDD absolute measure |  |  |  |  |  |  | 269546 | 94.377*** | 94.377 | regression_coefficient | count | 22.772 |  |  | <0.001 |  |  | p. 63 ✓ “1 (Eligible ) \| 94.377*** \| -68.497***” |  |

*Why E54_TableC4_Coding is the main estimate:* Single estimate in appendix table.

### E55 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Project management activities (absolute), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_TableC4_PM | main | Table C4, col Project Management, row 1 (Eligible ) | RDD absolute measure |  |  |  |  |  |  | 269546 | -68.497*** | -68.497 | regression_coefficient | count | 10.761 |  |  | <0.001 |  |  | p. 63 ✓ “1 (Eligible ) \| 94.377*** \| -68.497***” |  |

*Why E55_TableC4_PM is the main estimate:* Single estimate in appendix table.

### E56 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Comment activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_TableC5_Comment | main | Table C5, col Comment, row 1 (Eligible ) | RDD |  | 0.104 |  |  |  |  | 269546 | -0.014*** | -0.014 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| -0.014*** \| 0.018*** \| 0.045*** \| 0.006*** \| 0.056***” |  |

*Why E56_TableC5_Comment is the main estimate:* Single estimate in appendix table.

### E57 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Reaction activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_TableC5_Reaction | main | Table C5, col Reaction, row 1 (Eligible ) | RDD |  | 0.026 |  |  |  |  | 269546 | 0.018*** | 0.018 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| -0.014*** \| 0.018*** \| 0.045*** \| 0.006*** \| 0.056***” |  |

*Why E57_TableC5_Reaction is the main estimate:* Single estimate in appendix table.

### E58 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Starring activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_TableC5_Starring | main | Table C5, col Starring, row 1 (Eligible ) | RDD |  | 0.035 |  |  |  |  | 269546 | 0.045*** | 0.045 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| -0.014*** \| 0.018*** \| 0.045*** \| 0.006*** \| 0.056***” |  |

*Why E58_TableC5_Starring is the main estimate:* Single estimate in appendix table.

### E59 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Unstarring activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_TableC5_Unstarring | main | Table C5, col Unstarring, row 1 (Eligible ) | RDD |  | 0.003 |  |  |  |  | 269546 | 0.006*** | 0.006 | regression_coefficient | share | 0 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| -0.014*** \| 0.018*** \| 0.045*** \| 0.006*** \| 0.056***” |  |

*Why E59_TableC5_Unstarring is the main estimate:* Single estimate in appendix table.

### E60 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Residual activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_TableC5_Residual | main | Table C5, col Residual, row 1 (Eligible ) | RDD |  | 0.168 |  |  |  |  | 269546 | 0.056*** | 0.056 | regression_coefficient | share | 0.002 |  |  | <0.001 |  |  | p. 64 ✓ “1 (Eligible ) \| -0.014*** \| 0.018*** \| 0.045*** \| 0.006*** \| 0.056***” |  |

*Why E60_TableC5_Residual is the main estimate:* Single estimate in appendix table.

### E61 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Repository activities, for full sample

*No estimate mapped.*

### E62 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Fork Repository activities, for full sample

*No estimate mapped.*

### E63 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Pull Request activities, for full sample

*No estimate mapped.*

### E64 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Push Commit activities, for full sample

*No estimate mapped.*

### E65 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Assigned activities, for full sample

*No estimate mapped.*

### E66 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Closed activities, for full sample

*No estimate mapped.*

### E67 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Create activities, for full sample

*No estimate mapped.*

### E68 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Delete Comment activities, for full sample

*No estimate mapped.*

### E69 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Label activities, for full sample

*No estimate mapped.*

### E70 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Merged activities, for full sample

*No estimate mapped.*

### E71 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Reopen activities, for full sample

*No estimate mapped.*

### E72 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Request Review activities, for full sample

*No estimate mapped.*

### E73 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Issue: Subscribe activities, for full sample

*No estimate mapped.*

### E74 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Review Pull Request activities, for full sample

*No estimate mapped.*

### E75 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Create Project Board activities, for full sample

*No estimate mapped.*

### E76 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Fork Repo, for full sample

*No estimate mapped.*

### E77 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Pull Request, for full sample

*No estimate mapped.*

### E78 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Push Commit, for full sample

*No estimate mapped.*

### E79 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Repo, for full sample

*No estimate mapped.*

### E80 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Subscribe, for full sample

*No estimate mapped.*

### E81 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Assigned, for full sample

*No estimate mapped.*

### E82 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Review Pull Request, for full sample

*No estimate mapped.*

### E83 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Request Review, for full sample

*No estimate mapped.*

### E84 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Closed, for full sample

*No estimate mapped.*

### E85 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Create, for full sample

*No estimate mapped.*

### E86 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Reopen, for full sample

*No estimate mapped.*

### E87 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Label, for full sample

*No estimate mapped.*

### E88 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Merged, for full sample

*No estimate mapped.*

### E89 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Issue: Delete Comment, for full sample

*No estimate mapped.*

### E90 — In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Collaborators - Create Project Board, for full sample

*No estimate mapped.*

### E91 — In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of coding activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_TableC8_StudentCoding1 | main | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) | Differences-in-differences without controls |  | 0.563 |  |  |  |  | 23551792 | 0.0010*** | 0.001 | regression_coefficient | share | 0.001 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.0010*** \| 0.010*** \| -0.013*** \| -0.015***” |  |
| E91_TableC8_StudentCoding2 | supporting | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) | Differences-in-differences with controls |  | 0.698 |  |  |  |  | 23551792 | 0.010*** | 0.01 | regression_coefficient | share | 0 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.0010*** \| 0.010*** \| -0.013*** \| -0.015***” |  |

*Why E91_TableC8_StudentCoding1 is the main estimate:* First column of table.

### E92 — In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of project management activities, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_TableC8_StudentPM1 | main | Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ) | Differences-in-differences without controls |  | 0.252 |  |  |  |  | 23551792 | -0.013*** | -0.013 | regression_coefficient | share | 0 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.0010*** \| 0.010*** \| -0.013*** \| -0.015***” |  |
| E92_TableC8_StudentPM2 | supporting | Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ) | Differences-in-differences with controls |  | 0.162 |  |  |  |  | 23551792 | -0.015*** | -0.015 | regression_coefficient | share | 0 |  |  | <0.001 |  |  | p. 70 ✓ “1 (Eligible ) \| 0.0010*** \| 0.010*** \| -0.013*** \| -0.015***” |  |

*Why E92_TableC8_StudentPM1 is the main estimate:* First relevant column of table.

### Estimands without a number

- E7: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E8: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E9: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E10: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E11: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E12: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E13: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E14: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E15: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E16: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E17: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E18: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E19: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E20: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E21: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E22: Figure 4 shows estimates by quarter but the printed exhibit contains no explicit numbers.
- E61: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E62: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E63: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E64: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E65: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E66: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E67: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E68: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E69: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E70: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E71: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E72: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E73: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E74: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E75: Figure 5 graphs coefficients for disaggregated tasks but prints no numbers.
- E76: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E77: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E78: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E79: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E80: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E81: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E82: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E83: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E84: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E85: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E86: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E87: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E88: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E89: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.
- E90: Figure A3 graphs coefficients for collaborators per activity type but prints no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 15 ✓) |
| identification_strategy | "regression_discontinuity" (p. 16 ✓) |
| experimental_design | "across_person" (p. 16 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["online_platform_data", "ai_usage_data"] (p. 13 ✓) |
| period_start_year | 2022 (p. 6 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 6 |
| sample_size | 187489 (p. 6 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "substitute_complement" (p. 4 ✓) |
| focus_topic_secondary | ["productivity", "inequality"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 27 ✓) |
| study_notes | "The study primarily relies on an RDD around a GitHub internal ranking threshold for maintainers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open source software development" |
| task_label | "programming" (p. 14 ✓) |
| soc_major_group | "15" (p. 10 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Analyzes changes in task allocation between coding and project management." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Ineligible for free Copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "those who are ineligible (i.e. ranking above zero)" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Standard GitHub access without complimentary Copilot AI." (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Eligible for free Copilot" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "those who are eligible for complimentary Copilot access through the maintainer program (i.e. ranking below zero)" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Complimentary access to GitHub Copilot generative AI." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Student open source software development" |
| task_label | "programming" (p. 10 ✓) |
| soc_major_group | "15" (p. 10 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Uses a differences-in-differences design comparing students (1 year free) to non-students (1 month trial)." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Non-students (1 month trial)" |
| is_baseline | true |
| control_type | "other" (p. 67 ✓) |
| sample_population | "GitHub users without education accounts" (p. 67 ✓) |
| sample_population_type | "general_population" (p. 67 ✓) |
| sample_expertise | "mixed" (p. 67 ✓) |
| sample_representativeness | "non_representative_sample" (p. 67 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 67 ✓) |
| arm_description | "1 month of trial access to GitHub Copilot." (p. 67 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 67 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Students (1 year complimentary)" |
| is_baseline | false |
| control_type | null (p. 67 ✓) |
| sample_population | "GitHub users with education accounts" (p. 67 ✓) |
| sample_population_type | "students" (p. 67 ✓) |
| sample_expertise | "intermediate" (p. 67 ✓) |
| sample_representativeness | "non_representative_sample" (p. 67 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 67 ✓) |
| arm_description | "1 year of complimentary access to GitHub Copilot." (p. 67 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 67 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 67 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 137 result row(s) (46 reference-arm rows, 91 marked main). Quotes found: 299/301.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of days the Copilot AI was used | full sample |  | reference | ✓ |  | 2.146 |  |  |  |  | Table 1, col Total Days, row 1 (Eligible ) |
| T1 | T1 | C | Total number of days the Copilot AI was used | full sample |  | main | ✓ |  |  |  | 6.896*** | 1.574 | <0.001 | Table 1, col Total Days, row 1 (Eligible ) |
| T1 | T1 | C | Total number of days the Copilot AI was used | full sample |  | supporting |  |  |  |  | 6.8955 | 1.5736 |  | Figure 2, row Estimate |
| T1 | T1 | C | Total number of days the Copilot AI was used | full sample |  | robustness |  |  |  |  | 11.1324 | 2.2911 |  | Figure C2, row Estimate |
| T1 | C |  | Whether a developer ever adopted the AI | full sample |  | reference | ✓ |  | 0.1 |  |  |  |  | Table 1, col Ever Use, row 1 (Eligible ) |
| T1 | T1 | C | Whether a developer ever adopted the AI | full sample |  | main | ✓ |  |  |  | 0.061** | 0.023 | <0.01 | Table 1, col Ever Use, row 1 (Eligible ) |
| T1 | C |  | Days per week of AI adoption | full sample |  | reference | ✓ |  | 0.056 |  |  |  |  | Table 1, col Days/Week, row 1 (Eligible ) |
| T1 | T1 | C | Days per week of AI adoption | full sample |  | main | ✓ |  |  |  | 0.125*** | 0.008 | <0.001 | Table 1, col Days/Week, row 1 (Eligible ) |
| T1 | C |  | Exposure shares (cumulative days of AI adoption over cumulative total days) | full sample |  | reference | ✓ |  | 0.008 |  |  |  |  | Table 1, col Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Exposure shares (cumulative days of AI adoption over cumulative total days) | full sample |  | main | ✓ |  |  |  | 0.018*** | 0.001 | <0.001 | Table 1, col Exposure, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | full sample |  | reference | ✓ |  | 0.434 |  |  |  |  | Table 2, col Coding (1), row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | main | ✓ |  |  |  | 0.054*** | 0.002 | <0.001 | Table 2, col Coding (1), row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | supporting |  |  |  |  | 0.041*** | 0.002 | <0.001 | Table 2, col Coding (2), row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | supporting |  |  |  |  | 0.0537 | 0.002 |  | Figure 3, row Coding Estimate |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.0508 | 0.0031 |  | Figure C3, row Coding Estimate |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.054*** | 0.002 | <0.001 | Table C2, col Coding Uniform, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.052*** | 0.002 | <0.001 | Table C2, col Coding Triangular, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.054*** | 0.002 | <0.001 | Table C2, col Coding Epanechnikov, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.043*** | 0.002 | <0.001 | Table C3, col Coding MSE, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.023*** | 0.002 | <0.001 | Table C3, col Coding CER, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.058*** | 0.002 | <0.001 | Table C6, col Coding 1%, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.044*** | 0.001 | <0.001 | Table C6, col Coding 5%, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.022*** | 0.001 | <0.001 | Table C6, col Coding 10%, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.038*** | 0.003 | <0.001 | Table C7, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.042*** | 0.003 | <0.001 | Table C7, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.032*** | 0.002 | <0.001 | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | full sample |  | robustness |  |  |  |  | 0.030*** | 0.002 | <0.001 | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | full sample |  | reference | ✓ |  | 0.402 |  |  |  |  | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | main | ✓ |  |  |  | -0.100*** | 0.002 | <0.001 | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | supporting |  |  |  |  | -0.089*** | 0.002 | <0.001 | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | supporting |  |  |  |  | -0.1002 | 0.0017 |  | Figure 3, row Project Management Estimate |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.1143 | 0.0026 |  | Figure C3, row Project Management Estimate |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.100*** | 0.002 | <0.001 | Table C2, col Project Management Uniform, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.107*** | 0.002 | <0.001 | Table C2, col Project Management Triangular, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.110*** | 0.002 | <0.001 | Table C2, col Project Management Epanechnikov, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.100*** | 0.002 | <0.001 | Table C3, col Project Management MSE, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.051*** | 0.003 | <0.001 | Table C3, col Project Management CER, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.112*** | 0.001 | <0.001 | Table C6, col Project Management 1%, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.089*** | 0.001 | <0.001 | Table C6, col Project Management 5%, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.070*** | 0.001 | <0.001 | Table C6, col Project Management 10%, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.099*** | 0.003 | <0.001 | Table C7, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.083*** | 0.003 | <0.001 | Table C7, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.033*** | 0.001 | <0.001 | Table C8, panel Panel A: Differences-in-discontinuities, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | full sample |  | robustness |  |  |  |  | -0.036*** | 0.001 | <0.001 | Table C8, panel Panel A: Differences-in-discontinuities, col Project Management, row 1 (Eligible ) |
| T1 | C |  | Cumulative exposure to new repositories | full sample |  | reference | ✓ |  | 3.097 |  |  |  |  | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative exposure to new repositories | full sample |  | main | ✓ |  |  |  | 0.484*** | 0.01 | <0.001 | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative exposure to new repositories | full sample |  | supporting |  |  |  |  | 0.367*** | 0.01 | <0.001 | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) |
| T1 | C |  | Cumulative count of repositories previously interacted with | full sample |  | reference | ✓ |  | 4.289 |  |  |  |  | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative count of repositories previously interacted with | full sample |  | main | ✓ |  |  |  | -0.087*** | 0.011 | <0.001 | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative count of repositories previously interacted with | full sample |  | supporting |  |  |  |  | -0.114*** | 0.011 | <0.001 | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) |
| T1 | C |  | Cumulative number of distinct programming languages exposed to | full sample |  | reference | ✓ |  | 9.245 |  |  |  |  | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative number of distinct programming languages exposed to | full sample |  | main | ✓ |  |  |  | 1.753*** | 0.075 | <0.001 | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative number of distinct programming languages exposed to | full sample |  | supporting |  |  |  |  | 1.152*** | 0.076 | <0.001 | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) |
| T1 | C |  | Cumulative programming language exposure weighted by median salary | full sample |  | reference | ✓ |  | 11.691 |  |  |  |  | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative programming language exposure weighted by median salary | full sample |  | main | ✓ |  |  |  | 0.014*** | 0 | <0.001 | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative programming language exposure weighted by median salary | full sample |  | supporting |  |  |  |  | 0.013*** | 0 | <0.001 | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Centrality Low |  | reference | ✓ |  | 0.431 |  |  |  |  | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Centrality Low |  | main | ✓ |  |  |  | 0.061*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Centrality High |  | reference | ✓ |  | 0.443 |  |  |  |  | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Centrality High |  | main | ✓ |  |  |  | 0.021*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Achievements Low |  | reference | ✓ |  | 0.427 |  |  |  |  | Table 4, panel Panel A: Coding, col Achievements Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Achievements Low |  | main | ✓ |  |  |  | 0.082*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Achievements Low, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Achievements High |  | reference | ✓ |  | 0.438 |  |  |  |  | Table 4, panel Panel A: Coding, col Achievements High, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Achievements High |  | main | ✓ |  |  |  | 0.046*** | 0.002 | <0.001 | Table 4, panel Panel A: Coding, col Achievements High, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Followers Low |  | reference | ✓ |  | 0.422 |  |  |  |  | Table 4, panel Panel A: Coding, col Followers Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Followers Low |  | main | ✓ |  |  |  | 0.098*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Followers Low, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Followers High |  | reference | ✓ |  | 0.435 |  |  |  |  | Table 4, panel Panel A: Coding, col Followers High, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Followers High |  | main | ✓ |  |  |  | 0.043*** | 0.002 | <0.001 | Table 4, panel Panel A: Coding, col Followers High, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Tenure Low |  | reference | ✓ |  | 0.421 |  |  |  |  | Table 4, panel Panel A: Coding, col Tenure Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Tenure Low |  | main | ✓ |  |  |  | 0.112*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Tenure Low, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Tenure High |  | reference | ✓ |  | 0.443 |  |  |  |  | Table 4, panel Panel A: Coding, col Tenure High, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Tenure High |  | main | ✓ |  |  |  | 0.025*** | 0.003 | <0.001 | Table 4, panel Panel A: Coding, col Tenure High, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Centrality Low |  | reference | ✓ |  | 0.432 |  |  |  |  | Table 4, panel Panel B: Project Management, col Centrality Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Centrality Low |  | main | ✓ |  |  |  | -0.142*** | 0.003 | <0.001 | Table 4, panel Panel B: Project Management, col Centrality Low, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Centrality High |  | reference | ✓ |  | 0.348 |  |  |  |  | Table 4, panel Panel B: Project Management, col Centrality High, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Centrality High |  | main | ✓ |  |  |  | -0.054*** | 0.002 | <0.001 | Table 4, panel Panel B: Project Management, col Centrality High, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Achievements Low |  | reference | ✓ |  | 0.417 |  |  |  |  | Table 4, panel Panel B: Project Management, col Achievements Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Achievements Low |  | main | ✓ |  |  |  | -0.149*** | 0.003 | <0.001 | Table 4, panel Panel B: Project Management, col Achievements Low, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Achievements High |  | reference | ✓ |  | 0.375 |  |  |  |  | Table 4, panel Panel B: Project Management, col Achievements High, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Achievements High |  | main | ✓ |  |  |  | -0.084*** | 0.002 | <0.001 | Table 4, panel Panel B: Project Management, col Achievements High, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Followers Low |  | reference | ✓ |  | 0.448 |  |  |  |  | Table 4, panel Panel B: Project Management, col Followers Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Followers Low |  | main | ✓ |  |  |  | -0.154*** | 0.003 | <0.001 | Table 4, panel Panel B: Project Management, col Followers Low, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Followers High |  | reference | ✓ |  | 0.336 |  |  |  |  | Table 4, panel Panel B: Project Management, col Followers High, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Followers High |  | main | ✓ |  |  |  | -0.061*** | 0.002 | <0.001 | Table 4, panel Panel B: Project Management, col Followers High, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Tenure Low |  | reference | ✓ |  | 0.434 |  |  |  |  | Table 4, panel Panel B: Project Management, col Tenure Low, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Tenure Low |  | main | ✓ |  |  |  | -0.160*** | 0.002 | <0.001 | Table 4, panel Panel B: Project Management, col Tenure Low, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Tenure High |  | reference | ✓ |  | 0.355 |  |  |  |  | Table 4, panel Panel B: Project Management, col Tenure High, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Tenure High |  | main | ✓ |  |  |  | -0.067*** | 0.002 | <0.001 | Table 4, panel Panel B: Project Management, col Tenure High, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Firm Affiliated No |  | reference | ✓ |  | 0.434 |  |  |  |  | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Firm Affiliated No |  | main | ✓ |  |  |  | 0.059*** | 0.002 | <0.001 | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) |
| T1 | C |  | Share of coding activities | Firm Affiliated Yes |  | reference | ✓ |  | 0.43 |  |  |  |  | Table A6, col Coding Firm Affiliated Yes, row 1 (Eligible ) |
| T1 | T1 | C | Share of coding activities | Firm Affiliated Yes |  | main | ✓ |  |  |  | 0.068*** | 0.005 | <0.001 | Table A6, col Coding Firm Affiliated Yes, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Firm Affiliated No |  | reference | ✓ |  | 0.395 |  |  |  |  | Table A6, col Project Management Firm Affiliated No, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Firm Affiliated No |  | main | ✓ |  |  |  | -0.118*** | 0.002 | <0.001 | Table A6, col Project Management Firm Affiliated No, row 1 (Eligible ) |
| T1 | C |  | Share of project management activities | Firm Affiliated Yes |  | reference | ✓ |  | 0.434 |  |  |  |  | Table A6, col Project Management Firm Affiliated Yes, row 1 (Eligible ) |
| T1 | T1 | C | Share of project management activities | Firm Affiliated Yes |  | main | ✓ |  |  |  | -0.095*** | 0.004 | <0.001 | Table A6, col Project Management Firm Affiliated Yes, row 1 (Eligible ) |
| T1 | C |  | Share of repository activity (centrality) | full sample |  | reference | ✓ |  | 0.104 |  |  |  |  | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) |
| T1 | T1 | C | Share of repository activity (centrality) | full sample |  | main | ✓ |  |  |  | 0.076*** | 0.003 | <0.001 | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) |
| T1 | T1 | C | Share of repository activity (centrality) | full sample |  | supporting |  |  |  |  | 0.046*** | 0.003 | <0.001 | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) |
| T1 | C |  | Number of GitHub achievements | full sample |  | reference | ✓ |  | 6.239 |  |  |  |  | Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ) |
| T1 | T1 | C | Number of GitHub achievements | full sample |  | main | ✓ |  |  |  | 1.824*** | 0.032 | <0.001 | Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ) |
| T1 | T1 | C | Number of GitHub achievements | full sample |  | supporting |  |  |  |  | 1.139*** | 0.03 | <0.001 | Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ) |
| T1 | C |  | Pull request acceptance rate | full sample |  | reference | ✓ |  | 0.765 |  |  |  |  | Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ) |
| T1 | T1 | C | Pull request acceptance rate | full sample |  | main | ✓ |  |  |  | 0.036*** | 0.002 | <0.001 | Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ) |
| T1 | T1 | C | Pull request acceptance rate | full sample |  | supporting |  |  |  |  | 0.014*** | 0.002 | <0.001 | Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ) |
| T1 | C |  | Number of critical Common Vulnerabilities and Exposures (CVEs) | full sample |  | reference |  |  | 7.801 |  |  |  |  | Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ) |
| T1 | T1 | C | Number of critical Common Vulnerabilities and Exposures (CVEs) | full sample |  | supporting |  |  |  |  | -1.060*** | 0.305 | <0.001 | Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ) |
| T1 | T1 | C | Number of critical Common Vulnerabilities and Exposures (CVEs) | full sample |  | main | ✓ |  |  |  | -1.405*** | 0.363 | <0.001 | Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ) |
| T1 | C |  | Adoption of continuous integration tools | full sample |  | reference | ✓ |  | 0.364 |  |  |  |  | Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ) |
| T1 | T1 | C | Adoption of continuous integration tools | full sample |  | main | ✓ |  |  |  | 0.038*** | 0.01 | <0.001 | Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ) |
| T1 | T1 | C | Adoption of continuous integration tools | full sample |  | supporting |  |  |  |  | 0.021*** | 0.011 | <0.001 | Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ) |
| T1 | C |  | Adoption of dependency scanning tools | full sample |  | reference | ✓ |  | 0.575 |  |  |  |  | Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ) |
| T1 | T1 | C | Adoption of dependency scanning tools | full sample |  | main | ✓ |  |  |  | 0.029*** | 0.01 | <0.001 | Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ) |
| T1 | T1 | C | Adoption of dependency scanning tools | full sample |  | supporting |  |  |  |  | -0.005 | 0.01 |  | Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ) |
| T1 | C |  | Cumulative mean number of distinct collaborators | full sample |  | reference | ✓ |  | 21.759 |  |  |  |  | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative mean number of distinct collaborators | full sample |  | main | ✓ |  |  |  | -17.251*** | 0.346 | <0.001 | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) |
| T1 | T1 | C | Cumulative mean number of distinct collaborators | full sample |  | supporting |  |  |  |  | -14.697*** | 0.351 | <0.001 | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) |
| T1 | C |  | Coding activities (absolute) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C4, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Coding activities (absolute) | full sample |  | main | ✓ |  |  |  | 94.377*** | 22.772 | <0.001 | Table C4, col Coding, row 1 (Eligible ) |
| T1 | C |  | Project management activities (absolute) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C4, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Project management activities (absolute) | full sample |  | main | ✓ |  |  |  | -68.497*** | 10.761 | <0.001 | Table C4, col Project Management, row 1 (Eligible ) |
| T1 | C |  | Share of Comment activities | full sample |  | reference | ✓ |  | 0.104 |  |  |  |  | Table C5, col Comment, row 1 (Eligible ) |
| T1 | T1 | C | Share of Comment activities | full sample |  | main | ✓ |  |  |  | -0.014*** | 0.001 | <0.001 | Table C5, col Comment, row 1 (Eligible ) |
| T1 | C |  | Share of Reaction activities | full sample |  | reference | ✓ |  | 0.026 |  |  |  |  | Table C5, col Reaction, row 1 (Eligible ) |
| T1 | T1 | C | Share of Reaction activities | full sample |  | main | ✓ |  |  |  | 0.018*** | 0.001 | <0.001 | Table C5, col Reaction, row 1 (Eligible ) |
| T1 | C |  | Share of Starring activities | full sample |  | reference | ✓ |  | 0.035 |  |  |  |  | Table C5, col Starring, row 1 (Eligible ) |
| T1 | T1 | C | Share of Starring activities | full sample |  | main | ✓ |  |  |  | 0.045*** | 0.001 | <0.001 | Table C5, col Starring, row 1 (Eligible ) |
| T1 | C |  | Share of Unstarring activities | full sample |  | reference | ✓ |  | 0.003 |  |  |  |  | Table C5, col Unstarring, row 1 (Eligible ) |
| T1 | T1 | C | Share of Unstarring activities | full sample |  | main | ✓ |  |  |  | 0.006*** | 0 | <0.001 | Table C5, col Unstarring, row 1 (Eligible ) |
| T1 | C |  | Share of Residual activities | full sample |  | reference | ✓ |  | 0.168 |  |  |  |  | Table C5, col Residual, row 1 (Eligible ) |
| T1 | T1 | C | Share of Residual activities | full sample |  | main | ✓ |  |  |  | 0.056*** | 0.002 | <0.001 | Table C5, col Residual, row 1 (Eligible ) |
| T2 | C2 |  | Share of coding activities | full sample |  | reference | ✓ |  | 0.563 |  |  |  |  | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) |
| T2 | T2 | C2 | Share of coding activities | full sample |  | main | ✓ |  |  |  | 0.0010*** | 0.001 | <0.001 | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) |
| T2 | T2 | C2 | Share of coding activities | full sample |  | supporting |  |  |  |  | 0.010*** | 0 | <0.001 | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) |
| T2 | C2 |  | Share of project management activities | full sample |  | reference | ✓ |  | 0.252 |  |  |  |  | Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ) |
| T2 | T2 | C2 | Share of project management activities | full sample |  | main | ✓ |  |  |  | -0.013*** | 0 | <0.001 | Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ) |
| T2 | T2 | C2 | Share of project management activities | full sample |  | supporting |  |  |  |  | -0.015*** | 0 | <0.001 | Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ) |

### Checks: 70 failing, 347 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 11): "identify a bug or asking for a new feature... take the project in a different direction"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 10): "modifies project code in a local copy of the repository... engage within the repository’s 'issues board'"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.146 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 0.1 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.008 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 0.402 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 3.097 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 4.289 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 9.245 does not appear in its quote
- **fail** `tasks[0].results[53].stats:mean` number_not_in_quote: mean = 11.691 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 0.431 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 0.443 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.427 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 0.438 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.422 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 0.435 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.421 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.443 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 0.432 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 0.348 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 0.417 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 0.375 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.448 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 0.336 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 0.355 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[90].stats:mean` number_not_in_quote: mean = 0.43 does not appear in its quote
- **fail** `tasks[0].results[92].stats:mean` number_not_in_quote: mean = 0.395 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[96].stats:mean` number_not_in_quote: mean = 0.104 does not appear in its quote
- **fail** `tasks[0].results[99].stats:mean` number_not_in_quote: mean = 6.239 does not appear in its quote
- **fail** `tasks[0].results[102].stats:mean` number_not_in_quote: mean = 0.765 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = 7.801 does not appear in its quote
- **fail** `tasks[0].results[108].stats:mean` number_not_in_quote: mean = 0.364 does not appear in its quote
- **fail** `tasks[0].results[111].stats:mean` number_not_in_quote: mean = 0.575 does not appear in its quote
- **fail** `tasks[0].results[114].stats:mean` number_not_in_quote: mean = 21.759 does not appear in its quote
- **fail** `tasks[0].results[118].effect:se` number_not_in_quote: se = 22.772 does not appear in its quote
- **fail** `tasks[0].results[120].effect:se` number_not_in_quote: se = 10.761 does not appear in its quote
- **fail** `tasks[0].results[121].stats:mean` number_not_in_quote: mean = 0.104 does not appear in its quote
- **fail** `tasks[0].results[123].stats:mean` number_not_in_quote: mean = 0.026 does not appear in its quote
- **fail** `tasks[0].results[125].stats:mean` number_not_in_quote: mean = 0.035 does not appear in its quote
- **fail** `tasks[0].results[127].stats:mean` number_not_in_quote: mean = 0.003 does not appear in its quote
- **fail** `tasks[0].results[129].stats:mean` number_not_in_quote: mean = 0.168 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.563 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 0.252 does not appear in its quote
- **fail** `estimates[E5_Table2_Coding2]` source_cell_mismatch: effect 0.041 is not printed in the cited cell “0.054***” (Table 2, row “1 (Eligible )”, column “Coding (2)”)
- **fail** `estimates[E5_TableC7_2]` source_cell_mismatch: effect 0.042 is not printed in the cited cell “0.038***” (Table C7, row “1 (Eligible )”, column “Coding”)
- **fail** `estimates[E5_TableC8_2]` source_cell_mismatch: effect 0.03 is not printed in the cited cell “0.032***” (Table C8, row “1 (Eligible )”, column “Coding”)
- **fail** `estimates[E6_Table2_PM2]` source_cell_mismatch: effect -0.089 is not printed in the cited cell “-0.100***” (Table 2, row “1 (Eligible )”, column “Project Management”)
- **fail** `estimates[E6_TableC7_2]` source_cell_mismatch: effect -0.083 is not printed in the cited cell “-0.099***” (Table C7, row “1 (Eligible )”, column “Project Management”)
- **fail** `estimates[E6_TableC8_2]` source_cell_mismatch: effect -0.036 is not printed in the cited cell “-0.033***” (Table C8, row “1 (Eligible )”, column “Project Management”)
- **fail** `estimates[E23_Table3_NewRepos2]` source_cell_mismatch: effect 0.367 is not printed in the cited cell “0.484***” (Table 3, row “1 (Eligible )”, column “New Repositories”)
- **fail** `estimates[E24_Table3_OldRepos2]` source_cell_mismatch: effect -0.114 is not printed in the cited cell “-0.087***” (Table 3, row “1 (Eligible )”, column “Old Repositories”)
- **fail** `estimates[E25_Table3_Language2]` source_cell_mismatch: effect 1.152 is not printed in the cited cell “1.753***” (Table 3, row “1 (Eligible )”, column “Language Exposure”)
- **fail** `estimates[E26_Table3_Salary2]` source_cell_mismatch: effect 0.013 is not printed in the cited cell “0.014***” (Table 3, row “1 (Eligible )”, column “Salary Exposure”)
- **fail** `estimates[E47_TableA7_Cent2]` source_cell_mismatch: effect 0.046 is not printed in the cited cell “0.076***” (Table A7, row “1 (Eligible )”, column “Centrality”)
- **fail** `estimates[E48_TableA7_Ach2]` source_cell_mismatch: effect 1.139 is not printed in the cited cell “1.824***” (Table A7, row “1 (Eligible )”, column “Achievements”)
- **fail** `estimates[E49_TableA7_PR2]` source_cell_mismatch: effect 0.014 is not printed in the cited cell “0.036***” (Table A7, row “1 (Eligible )”, column “PR Acceptance Rate”)
- **fail** `estimates[E50_TableA7_CVE2]` source_cell_mismatch: effect -1.405 is not printed in the cited cell “-1.060***” (Table A7, row “1 (Eligible )”, column “Critical CVEs”)
- **fail** `estimates[E51_TableA7_CI2]` source_cell_mismatch: effect 0.021 is not printed in the cited cell “0.038***” (Table A7, row “1 (Eligible )”, column “Continuous Integration”)
- **fail** `estimates[E52_TableA7_DS2]` source_cell_mismatch: effect -0.005 is not printed in the cited cell “0.029***” (Table A7, row “1 (Eligible )”, column “Dependency Scanning”)
- **fail** `estimates[E53_TableA8_Collab2]` source_cell_mismatch: effect -14.697 is not printed in the cited cell “-17.251***” (Table A8, row “1 (Eligible )”, column “Number of Distinct Collaborators”)
- **fail** `estimates[E91_TableC8_StudentCoding2]` source_cell_mismatch: effect 0.01 is not printed in the cited cell “0.0010***” (Table C8, row “1 (Eligible )”, column “Coding”)
- **fail** `estimates[E92_TableC8_StudentPM2]` source_cell_mismatch: effect -0.015 is not printed in the cited cell “-0.013***” (Table C8, row “1 (Eligible )”, column “Project Management”)
- **fail** `estimates[E25_Table3_Language2]` se_differs_from_table: se 0.076 but the table prints “(0.075)”
- **fail** `estimates[E50_TableA7_CVE2]` se_differs_from_table: se 0.363 but the table prints “(0.305)”
- **fail** `estimates[E53_TableA8_Collab2]` se_differs_from_table: se 0.351 but the table prints “(0.346)”
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 4268 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 1.574 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 4268 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 215169 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 215169 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 269546 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 248032 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 123026 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 90938 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 264181 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 242598 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 215655 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 108376 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 108376 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392784 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1232051 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 269546 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 248032 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 132057 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 95116 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 264167 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 242592 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 215636 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 108376 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 108376 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 54 of 54
- estimands: 92 in both runs, 0 only here, 0 only in r2
- estimates: 91 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 8/8, arms 29/32
- design cells over 0 runs and the primary: 47 agree, 6 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 50032 by 2 of 3 readings; also 187489 (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality', 'productivity') (1), ('substitute_complement',) (1), ('inequality',) (1)
- `tasks[0].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
- `tasks[1].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
- `tasks[1].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
