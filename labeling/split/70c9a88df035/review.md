# Split extraction, a trial — Generative AI and the Nature of Work (70c9a88df035)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,479 input and 63,588 output tokens, about $1.06. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open source software contribution by developers | Developers engage in coding and project management activities in public GitHub repositories. | top developers | p. 3 ✓ “We start with a panel of 187,489 distinct developers observed weekly from June 2022 through June 2023, which results in millions of developer-week observations for Copilot usage and activity levels in public GitHub repositories.” |
| T2 | Open source software project maintenance at the repository level | Measures of cybersecurity and security features enabled at the repository level. | eligible repositories | p. 21 ✓ “At the project level, we focus on measures of cybersecurity, such as the frequency of critical software vulnerabilities (CVEs) and whether the repository has enabled security features like continuous integration and dependency scanning.” |
| T3 | Student open source software contribution | Students and non-students engage in coding and project management activities on GitHub. | GitHub users with education accounts (students) and non-students | p. 67 ✓ “we take a sample of GitHub users with education accounts (students) and compare them with a comparable sample of non-students” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Ineligible for free Copilot | No free access to GitHub Copilot | top developers and repositories ranked above zero |  |  | p. 35 ✓ “Developers with rankings below zero receive free access to the AI through the top developer channel while those above do not.” |
| T1 | T1, T2 |  |  | Eligible for free Copilot | Free access to the generative AI tool GitHub Copilot | top developers and repositories ranked below zero |  |  | p. 12 ✓ “Developers for projects below a given threshold of the eligibility ranking are granted complimentary Copilot access for one year.” |
| C2 | T3 | yes | other | Non-students | Eligible for 1 month of trial access to GitHub Copilot. | GitHub users without education accounts |  |  | p. 67 ✓ “non-students were only eligible for 1 month of trial access.” |
| T2 | T3 |  |  | Students | Eligible for 1 year of complimentary access to GitHub Copilot. | GitHub users with education accounts |  |  | p. 67 ✓ “students were eligible for 1 year of complimentary access to GitHub Copilot at GA” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_adopt_days | Total Days | days | up | behaviour |  | adoption_usage | worker | direct observation of Copilot API transactions | p. 14 ✓ “AI usage is measured directly when a developer uses GitHub Copilot as a plugin within their integrated developer interface by observing the developer’s transactions with the Copilot API.” |
| O_adopt_ever | Ever Use | binary | up | behaviour |  | adoption_usage | worker | direct observation of Copilot API transactions | p. 40 ✓ “whether a developer ever adopted the AI.” |
| O_adopt_days_week | Days/Week | days per week | up | behaviour |  | adoption_usage | worker | direct observation of Copilot API transactions | p. 40 ✓ “the days per week of AI adoption” |
| O_adopt_exposure | Exposure | share | up | behaviour |  | adoption_usage | worker | cumulative days of AI adoption over cumulative total days | p. 40 ✓ “exposure shares, i.e. the cumulative days of AI adoption over the cumulative total days from the general access period onward.” |
| O_coding_share | Coding | share | neutral | behaviour |  | task_shift | worker | cumulative sum of coding activity over overall total cumulative activity | p. 17 ✓ “we create a cumulative share measure defined as the cumulative sum of the activity over the developers overall 12For example, developers can” |
| O_pm_share | Project Management | share | neutral | behaviour |  | task_shift | worker | cumulative sum of PM activity over overall total cumulative activity | p. 15 ✓ “The average developer allocates 44% of their engagement towards coding and, 37% towards project management.” |
| O_new_repo | New Repositories | log cumulative exposure | up | behaviour |  | other | worker | log cumulative count of new repositories | p. 42 ✓ “the developers (log) cumulative exposure to repositories that they have never engaged with before” |
| O_old_repo | Old Repositories | log cumulative count | neutral | behaviour |  | other | worker | log cumulative count of old repositories | p. 42 ✓ “the developer’s (log) cumulative count of repositories that they have previously interacted with.” |
| O_lang_exp | Language Exposure | count | up | behaviour |  | other | worker | cumulative number of distinct programming languages exposed to | p. 42 ✓ “the cumulative number of distinct programming languages the developer has been exposed to” |
| O_sal_exp | Salary Exposure | log dollars | up | behaviour |  | other | worker | language exposure weighted by median reported salary | p. 42 ✓ “an alternative version weighted by the salary language practitioners are typically paid.” |
| O_collab | Number of Distinct Collaborators | count | neutral | behaviour |  | other | worker | cumulative mean number of distinct collaborators | p. 54 ✓ “the cumulative mean number of distinct collaborators the developer interacts with across all public projects through the current period.” |
| O_centrality | Centrality | share | up | behaviour |  | other | worker | share of project commits | p. 21 ✓ “a maintainer’s share of project commits, number of GitHub achievements, and the rate at which their proposed contributions are integrated” |
| O_achievements | Achievements | count | up | performance | other | productivity_quality | worker | count of GitHub platform achievements | p. 43 ✓ “the developer’s number of GitHub achievements” |
| O_pr_accept | PR Acceptance Rate | rate | up | performance | pass_rate | productivity_quality | worker | rate at which proposed contributions are integrated | p. 21 ✓ “the rate at which their proposed contributions are integrated (pull request acceptance)” |
| O_cve | Critical CVEs | frequency | down | performance | error_count | productivity_quality | output | frequency of critical software vulnerabilities | p. 21 ✓ “the frequency of critical software vulnerabilities (CVEs)” |
| O_ci | Continuous Integration | binary | up | behaviour |  | adoption_usage | output | whether the repository has enabled continuous integration | p. 21 ✓ “whether the repository has enabled security features like continuous integration and dependency scanning.” |
| O_ds | Dependency Scanning | binary | up | behaviour |  | adoption_usage | output | whether the repository has enabled dependency scanning | p. 53 ✓ “the adoption of continuous integration tools and dependency scanning tools.” |
| O_coding_abs | Coding (absolute) | count | up | performance | output_count | productivity_time | worker | absolute count of coding activities | p. 63 ✓ “the intent-to-treat effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |
| O_pm_abs | Project Management (absolute) | count | up | performance | output_count | productivity_time | worker | absolute count of PM activities | p. 63 ✓ “effects of the generative AI tool Copilot on the work activities of coding and project management using the absolute measures.” |
| O_granular_share_create_pr | Create Pull Request | share | neutral | behaviour |  | task_shift | worker | cumulative share of specific granular activity | p. 38 ✓ “The figures show the intent-to-treat coefficient estimates on the granular outcomes of coding (shares, Panel A) and project management (shares, Panel B)” |
| O_residual_comment | Comment | share | neutral | behaviour |  | task_shift | worker | cumulative share of specific residual activity | p. 64 ✓ “This table shows the intent-to-treat effects of the generative AI tool Copilot on work activities of the residual decomposed into comments, reactions, starring and unstarring” |
| O_collab_create_pr | Create Pull Request (Collaborators) | count | neutral | behaviour |  | other | worker | cumulative mean distinct collaborators on specific granular activity | p. 46 ✓ “This measure is calculated for each granular activity of coding (shares, Panel A) and project management (shares, Panel B).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_adopt_days | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Total Days, for full sample. | p. 40 ✓ “This table shows the first stage uptake of the generative AI tool Copilot for top developers that are eligible based on the internal GitHub ranking” |
| E2 | T1 | T1 vs C | O_adopt_ever | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Ever Use, for full sample. | p. 40 ✓ “The first two columns show cross-sectional estimates on the total days of AI adoption and whether a developer ever adopted the AI.” |
| E3 | T1 | T1 vs C | O_adopt_days_week | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Days/Week, for full sample. | p. 40 ✓ “The last two columns show the panel estimates of the days per week of AI adoption and exposure shares” |
| E4 | T1 | T1 vs C | O_adopt_exposure | full sample |  | ai_vs_no_ai |  | Table 1 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Exposure, for full sample. | p. 40 ✓ “i.e. the cumulative days of AI adoption over the cumulative total days from the general access period onward.” |
| E5 | T1 | T1 vs C | O_coding_share | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Table C2, Table C3, Table C6, Table C7, Table C8, Figure C3, Figure C4 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for full sample. | p. 19 ✓ “Table 2 shows the intent-to-treat estimates of the Copilot generative AI on work activities.” |
| E6 | T1 | T1 vs C | O_pm_share | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Table C2, Table C3, Table C6, Table C7, Table C8, Figure C3, Figure C4 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Project Management, for full sample. | p. 19 ✓ “The table displays the reduced form effect of AI on activities that relate directly to programmer work.” |
| E7 | T1 | T1 vs C | O_new_repo | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on New Repositories, for full sample. | p. 23 ✓ “Table 3 contains intent-to-treat coefficients for free Copilot eligibility on several measures of relative exploration or experimentation and exploitation.” |
| E8 | T1 | T1 vs C | O_old_repo | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Old Repositories, for full sample. | p. 24 ✓ “In Panel A, we investigate how Copilot influences (1) the developer’s cumulative exposure to repositories that they have never engaged with before (exploration) and (2) the extent to which the developer revisits repositories” |
| E9 | T1 | T1 vs C | O_lang_exp | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Language Exposure, for full sample. | p. 24 ✓ “In Panel B, we can see that eligible developers increase their cumulative exposure to new programming languages” |
| E10 | T1 | T1 vs C | O_sal_exp | full sample |  | ai_vs_no_ai |  | Table 3 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Salary Exposure, for full sample. | p. 24 ✓ “We also estimate a version of this cumulative programming language exposure measure weighted by the median salary reported by software developers” |
| E11 | T1 | T1 vs C | O_coding_share | Centrality Low |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Centrality Low. | p. 43 ✓ “The core sample is split along the median to create high and low ability subsamples for four different proxies” |
| E12 | T1 | T1 vs C | O_coding_share | Centrality High |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Centrality High. | p. 43 ✓ “a measure of their share of repository activity (i.e. centrality), the developer’s number of GitHub achievements” |
| E13 | T1 | T1 vs C | O_coding_share | Firm Affiliated No |  | ai_vs_no_ai |  | Table A6 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Firm Affiliated No. | p. 52 ✓ “The second and fourth columns contain the subset of developers that are affiliated with a firm while the first and third columns contain the subset of developers that are not affiliated with a firm.” |
| E14 | T1 | T1 vs C | O_coding_share | full sample | Quarter 1 | ai_vs_no_ai |  | Figure 4 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for full sample, at Quarter 1. | p. 37 ✓ “by pooling observations in quarters since the general access (GA) period.” |
| E15 | T1 | T1 vs C | O_centrality | full sample |  | ai_vs_no_ai |  | Table A7 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Centrality, for full sample. | p. 21 ✓ “In Table A7, we present intent-to-treat effects of Copilot AI on individual and project-level measures of ability or quality.” |
| E16 | T1 | T1 vs C | O_collab | full sample |  | ai_vs_no_ai |  | Table A8 | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Number of Distinct Collaborators, for full sample. | p. 23 ✓ “The coefficient estimates for this measure are presented in Table A8 and suggest that Copilot eligibility induces developers to reduce the number of peers” |
| E17 | T3 | T2 vs C2 | O_coding_share | full sample |  | dose |  | Table C8 | In Student open source software contribution, Students versus Non-students on Coding, for full sample. | p. 67 ✓ “We compare the difference in work patterns between these two groups up to one year before GA with the difference up to one year after.” |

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
- p. 18 ✓ “For the panel, we find an increase of 0.12 days per week (223% relative to the baseline) and an exposure increase of 1.8 percentage points (214% relative to the baseline).” — Outcome effect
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

### E1 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Total Days, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T1_C_1 | main | Table 1, col Total Days, row 1 (Eligible ) | Cross-sectional RDD without controls |  | 2.146 |  |  |  |  | 4268 | 6.896*** | 6.896 | regression_coefficient | days | 1.574 |  |  | *** |  | robust | p. 43 ✓ “1 (Eligible )” | p. 18 ✓ “For the cross-section, we observe an increase of 6.90 days (321% relative to the baseline) overall in AI adoption...” |
| E1_Fig2 | supporting | Figure 2, row Estimate: | Linear fit on either side of threshold |  |  |  |  |  |  |  | 6.8955 | 6.8955 | regression_coefficient | days | 1.5736 |  |  |  |  | robust | p. 38 ✓ “Estimate: 6.8955” |  |

*Why E1_T1_C_1 is the main estimate:* Quoted in text as the main estimate for the cross-sectional effect on total days.

### E2 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Ever Use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T1_C_2 | main | Table 1, col Ever Use, row 1 (Eligible ) | Cross-sectional RDD without controls |  | 0.1 |  |  |  |  | 4268 | 0.061** | 0.061 | regression_coefficient | probability | 0.023 |  |  | ** |  | robust | p. 43 ✓ “1 (Eligible )” | p. 18 ✓ “...and an increase of 6.14 percentage points (61.2% relative to the baseline) of developers that ever adopted Copilot.” |

*Why E2_T1_C_2 is the main estimate:* Quoted in text as the main estimate for Ever Use outcome.

### E3 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Days/Week, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T1_C_3 | main | Table 1, col Days/Week, row 1 (Eligible ) | Panel RDD without controls |  | 0.056 |  |  |  |  | 215169 | 0.125*** | 0.125 | regression_coefficient | days per week | 0.008 |  |  | *** |  | robust | p. 43 ✓ “1 (Eligible )” | p. 18 ✓ “For the panel, we find an increase of 0.12 days per week (223% relative to the baseline)...” |

*Why E3_T1_C_3 is the main estimate:* Quoted in text as the main estimate for Days/Week outcome.

### E4 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Exposure, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T1_C_4 | main | Table 1, col Exposure, row 1 (Eligible ) | Panel RDD without controls |  | 0.008 |  |  |  |  | 215169 | 0.018*** | 0.018 | regression_coefficient | share | 0.001 |  |  | *** |  | robust | p. 43 ✓ “1 (Eligible )” | p. 18 ✓ “...and an exposure increase of 1.8 percentage points (214% relative to the baseline).” |

*Why E4_T1_C_4 is the main estimate:* Quoted in text as the main estimate for Exposure outcome.

### E5 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T2_C_1 | main | Table 2, col Coding, row 1 (Eligible ) | RDD without controls |  | 0.434 |  |  |  |  | 269546 | 0.054*** | 0.054 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 44 ✓ “1 (Eligible )” | p. 19 ✓ “We find that coding activities as a percentage of all activity increase by 5.4 percentage points (12.4% relative to the baseline)...” |
| E5_T2_C_2 | supporting | Table 2, col Coding, row 1 (Eligible ) | RDD with controls |  | 0.457 |  |  |  |  | 248032 | 0.041*** | 0.041 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 44 ✓ “1 (Eligible )” |  |
| E5_Fig3 | supporting | Figure 3, panel Panel A: Coding, row Coding Estimate: | Linear fit |  |  |  |  |  |  |  | 0.0537 | 0.0537 | regression_coefficient | share | 0.002 |  |  |  |  | robust | p. 39 ✓ “Estimate: 0.0537” |  |
| E5_TC2_C_1 | robustness | Table C2, col Coding Uniform, row 1 (Eligible ) | Uniform kernel |  |  |  |  |  |  | 215169 | 0.054*** | 0.054 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 64 ✓ “1 (Eligible )” |  |
| E5_TC7_C_1 | robustness | Table C7, col Coding, row 1 (Eligible ) | Propensity score matching without controls |  | 0.413 |  |  |  |  | 108376 | 0.038*** | 0.038 | regression_coefficient | share | 0.003 |  |  | *** |  | robust | p. 69 ✓ “1 (Eligible )” |  |
| E5_TC8A_C_1 | robustness | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) | Differences-in-discontinuities without controls |  | 0.493 |  |  |  |  | 1392784 | 0.032*** | 0.032 | difference_in_differences | share | 0.002 |  |  | *** |  | robust | p. 70 ✓ “1 (Eligible )” |  |

*Why E5_T2_C_1 is the main estimate:* First column of the main table and quoted explicitly in text.

### E6 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Project Management, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T2_C_3 | main | Table 2, col Project Management, row 1 (Eligible ) | RDD without controls |  | 0.402 |  |  |  |  | 269546 | -0.100*** | -0.1 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 44 ✓ “1 (Eligible )” | p. 19 ✓ “...while project management as a percentage of all activity drops by 10 percentage points (24.9% relative to the baseline).” |
| E6_T2_C_4 | supporting | Table 2, col Project Management, row 1 (Eligible ) | RDD with controls |  | 0.443 |  |  |  |  | 248032 | -0.089*** | -0.089 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 44 ✓ “1 (Eligible )” |  |

*Why E6_T2_C_3 is the main estimate:* Quoted in text as the main estimate for Project Management outcome.

### E7 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on New Repositories, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T3A_C_1 | main | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) | Log-linear model without controls |  | 3.097 |  |  |  |  | 269546 | 0.484*** | 0.484 | regression_coefficient | log points | 0.01 |  |  | *** |  | robust | p. 45 ✓ “1 (Eligible )” | p. 25 ✓ “To put these effects into context, Copliot eligible developers engage with an additional 15 new repositories on average relative to ineligible peers.” |

*Why E7_T3A_C_1 is the main estimate:* First column of the relevant outcome.

### E8 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Old Repositories, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_T3A_C_3 | main | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) | Log-linear model without controls |  | 4.289 |  |  |  |  | 269546 | -0.087*** | -0.087 | regression_coefficient | log points | 0.011 |  |  | *** |  | robust | p. 45 ✓ “1 (Eligible )” |  |

*Why E8_T3A_C_3 is the main estimate:* First column of the relevant outcome.

### E9 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Language Exposure, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T3B_C_1 | main | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) | RDD without controls |  | 9.245 |  |  |  |  | 181798 | 1.753*** | 1.753 | regression_coefficient | count | 0.075 |  |  | *** |  | robust | p. 45 ✓ “1 (Eligible )” | p. 25 ✓ “In Panel B, we can see that eligible developers increase their cumulative exposure to new programming languages by 21.8% relative to the baseline.” |

*Why E9_T3B_C_1 is the main estimate:* First column of the relevant outcome.

### E10 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Salary Exposure, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T3B_C_3 | main | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) | Log-linear RDD without controls |  | 11.691 |  |  |  |  | 181798 | 0.014*** | 0.014 | regression_coefficient | log dollars | 0.0 |  |  | *** |  | robust | p. 45 ✓ “1 (Eligible )” | p. 25 ✓ “Access to Copilot induces developers to experiment with programming languages that command a 1.4% higher salary relative to a baseline of $119,371 (an increase of $1,683).” |

*Why E10_T3B_C_3 is the main estimate:* Quoted in text matching the 1.4% change derived from this log-linear coefficient.

### E11 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Centrality Low.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_T4A_C_1 | main | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) | Subgroup RDD without controls |  | 0.431 |  |  |  |  | 124077 | 0.061*** | 0.061 | regression_coefficient | share | 0.003 |  |  | *** |  | robust | p. 46 ✓ “1 (Eligible )” |  |

*Why E11_T4A_C_1 is the main estimate:* First column for this outcome and subgroup in Table 4.

### E12 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Centrality High.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T4A_C_2 | main | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) | Subgroup RDD without controls |  | 0.443 |  |  |  |  | 123977 | 0.021*** | 0.021 | regression_coefficient | share | 0.003 |  |  | *** |  | robust | p. 46 ✓ “1 (Eligible )” |  |

*Why E12_T4A_C_2 is the main estimate:* First column for this outcome and subgroup in Table 4.

### E13 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Firm Affiliated No.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_TA6_C_1 | main | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) | Subgroup RDD without controls |  | 0.434 |  |  |  |  | 240825 | 0.059*** | 0.059 | regression_coefficient | share | 0.002 |  |  | *** |  | robust | p. 55 ✓ “1 (Eligible )” |  |

*Why E13_TA6_C_1 is the main estimate:* First column for this outcome and subgroup in Table A6.

### E14 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for full sample, at Quarter 1.

*No estimate mapped.*

### E15 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Centrality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_TA7_C_1 | main | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) | RDD without controls |  | 0.104 |  |  |  |  | 248054 | 0.076*** | 0.076 | regression_coefficient | share | 0.003 |  |  | *** |  | robust | p. 56 ✓ “1 (Eligible )” |  |

*Why E15_TA7_C_1 is the main estimate:* First column of the relevant outcome in Table A7.

### E16 — In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Number of Distinct Collaborators, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_TA8_C_1 | main | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) | RDD without controls |  | 21.759 |  |  |  |  | 161155 | -17.251*** | -17.251 | regression_coefficient | count | 0.346 |  |  | *** |  | robust | p. 57 ✓ “1 (Eligible )” | p. 24 ✓ “The coefficient estimates for this measure are presented in Table A8 and suggest that Copilot eligibility induces developers to reduce the number of peers they collaborate with dramatically: eligible developers work in repositories with 17 fewer peers relative to a baseline of 22 (79.3% lower).” |

*Why E16_TA8_C_1 is the main estimate:* Quoted in text as the main estimate.

### E17 — In Student open source software contribution, Students versus Non-students on Coding, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_TC8B_C_1 | main | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) | Differences-in-differences without controls |  | 0.563 |  |  |  |  | 23551792 | 0.0010*** | 0.001 | difference_in_differences | share | 0.001 |  |  | *** |  | robust | p. 70 ✓ “1 (Eligible )” |  |

*Why E17_TC8B_C_1 is the main estimate:* First column of the relevant panel for this estimand.

### Estimands without a number

- E14: Figure 4 plots dynamic impacts over quarters without printing numbers for Q1, and the text describes Q1 qualitatively without providing a specific point estimate.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Panel A: Columns Achievements Low, Achievements High, Followers Low, Followers High, Tenure Low, Tenure High: Effect on Coding for various additional subgroups
- Table 4, Panel B: Effect on Project Management for subgroups based on Centrality, Achievements, Followers, and Tenure
- Table A6, Column Coding Firm Affiliated Yes and Columns Project Management Firm Affiliated No/Yes: Effect on Coding and Project Management by Firm Affiliation subgroups
- Table A7, Panel A: Achievements, PR Acceptance Rate and Panel B: Critical CVEs, Continuous Integration, Dependency Scanning: Effect of AI on repository and individual level measures of quality and cybersecurity
- Table C4, Columns Coding, Project Management: Intent-to-treat effects on absolute measures of Coding and Project Management (count)
- Table C5, Columns Comment, Reaction, Starring, Unstarring, Residual: Effect on residual work activities
- Table C7, Columns Project Management: Propensity score matching estimates for Project Management
- Table C8, Panel A: Project Management, Panel B: Project Management: Diff-in-disc and Diff-in-diff estimates for Project Management
- Figure 5, Granular activities: Intent-to-treat effects for specific disaggregated activities (Create Pull Request, Fork Repo, etc.)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "regression_discontinuity" (p. 16 ✓) |
| experimental_design | "across_person" (p. 16 ✓) |
| unit_of_analysis | "individual" (p. 16 ✓) |
| data_source | ["online_platform_data"] (p. 10 ✓) |
| period_start_year | 2022 (p. 3 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 3 ✓) |
| period_end_month | 6 |
| sample_size | 50032 (p. 14 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "other" [proposed: nature of work and task allocation] (p. 5 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 10 ✓) |
| study_notes | "The paper uses an RDD design assigning treatment at the developer level based on the minimum rank among the repositories they are maintaining." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "coding and project management activities in public GitHub repositories" |
| task_label | null (p. 13 ✓) |
| soc_major_group | "15" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Main outcomes are the relative shares of coding versus project management activities." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Ineligible for free Copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 35 ✓) |
| sample_population | "developers with rankings above zero" (p. 35 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "No free access to GitHub Copilot" (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Eligible for free Copilot" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Developers for projects below a given threshold of the eligibility ranking" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Free access to the generative AI tool GitHub Copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer 3 series (GPT-3) from OpenAI" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "project-level measures of cybersecurity and security features" |
| task_label | null (p. 21 ✓) |
| soc_major_group | "15" (p. 21 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Outcomes are at the repository level, such as critical CVEs and adoption of continuous integration tools." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Ineligible for free Copilot" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 35 ✓) |
| sample_population | "repositories ranked above zero" (p. 53 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "No free access to GitHub Copilot" (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 53 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Eligible for free Copilot" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "repositories that are eligible to use... GitHub Copilot AI based on the internal GitHub ranking" (p. 53 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Free access to the generative AI tool GitHub Copilot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer 3 series (GPT-3) from OpenAI" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 53 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "coding and project management activities on GitHub for students and non-students" |
| task_label | null (p. 67 ✓) |
| soc_major_group | "15" (p. 67 ✓) |
| task_structure | "open_ended" (p. 67 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Uses a diff-in-diff design exploiting the different lengths of free Copilot access for students (1 year) vs non-students (1 month)." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Non-students" |
| is_baseline | true |
| control_type | "other" (p. 67 ✓) |
| sample_population | "GitHub users without education accounts" (p. 67 ✓) |
| sample_population_type | "general_population" (p. 67 ✓) |
| sample_expertise | "mixed" (p. 67 ✓) |
| sample_representativeness | "non_representative_sample" (p. 67 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 67 ✓) |
| arm_description | "Eligible for 1 month of trial access to GitHub Copilot." (p. 67 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer 3 series (GPT-3) from OpenAI" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 67 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Students" |
| is_baseline | false |
| control_type | null (p. 67 ✓) |
| sample_population | "GitHub users with education accounts (students)" (p. 67 ✓) |
| sample_population_type | "students" (p. 67 ✓) |
| sample_expertise | "intermediate" (p. 67 ✓) |
| sample_representativeness | "non_representative_sample" (p. 67 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 67 ✓) |
| arm_description | "Eligible for 1 year of complimentary access to GitHub Copilot." (p. 67 ✓) |
| arm_notes | null |
| ai_model | "Generative Pre-trained Transformer 3 series (GPT-3) from OpenAI" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 67 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 39 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 170/170.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total Days | full sample |  | reference | ✓ |  | 2.146 |  |  |  |  | Table 1, col Total Days, row 1 (Eligible ) |
| T1 | T1 | C | Total Days | full sample |  | main | ✓ |  |  |  | 6.896*** | 1.574 | *** | Table 1, col Total Days, row 1 (Eligible ) |
| T1 | T1 | C | Total Days | full sample |  | supporting |  |  |  |  | 6.8955 | 1.5736 |  | Figure 2, row Estimate: |
| T1 | C |  | Ever Use | full sample |  | reference | ✓ |  | 0.1 |  |  |  |  | Table 1, col Ever Use, row 1 (Eligible ) |
| T1 | T1 | C | Ever Use | full sample |  | main | ✓ |  |  |  | 0.061** | 0.023 | ** | Table 1, col Ever Use, row 1 (Eligible ) |
| T1 | C |  | Days/Week | full sample |  | reference | ✓ |  | 0.056 |  |  |  |  | Table 1, col Days/Week, row 1 (Eligible ) |
| T1 | T1 | C | Days/Week | full sample |  | main | ✓ |  |  |  | 0.125*** | 0.008 | *** | Table 1, col Days/Week, row 1 (Eligible ) |
| T1 | C |  | Exposure | full sample |  | reference | ✓ |  | 0.008 |  |  |  |  | Table 1, col Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Exposure | full sample |  | main | ✓ |  |  |  | 0.018*** | 0.001 | *** | Table 1, col Exposure, row 1 (Eligible ) |
| T1 | C |  | Coding | full sample |  | reference | ✓ |  | 0.434 |  |  |  |  | Table 2, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Coding | full sample |  | main | ✓ |  |  |  | 0.054*** | 0.002 | *** | Table 2, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Coding | full sample |  | supporting |  |  |  |  | 0.041*** | 0.002 | *** | Table 2, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Coding | full sample |  | supporting |  |  |  |  | 0.0537 | 0.002 |  | Figure 3, panel Panel A: Coding, row Coding Estimate: |
| T1 | T1 | C | Coding | full sample |  | robustness |  |  |  |  | 0.054*** | 0.002 | *** | Table C2, col Coding Uniform, row 1 (Eligible ) |
| T1 | T1 | C | Coding | full sample |  | robustness |  |  |  |  | 0.038*** | 0.003 | *** | Table C7, col Coding, row 1 (Eligible ) |
| T1 | T1 | C | Coding | full sample |  | robustness |  |  |  |  | 0.032*** | 0.002 | *** | Table C8, panel Panel A: Differences-in-discontinuities, col Coding, row 1 (Eligible ) |
| T1 | C |  | Project Management | full sample |  | reference | ✓ |  | 0.402 |  |  |  |  | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Project Management | full sample |  | main | ✓ |  |  |  | -0.100*** | 0.002 | *** | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | T1 | C | Project Management | full sample |  | supporting |  |  |  |  | -0.089*** | 0.002 | *** | Table 2, col Project Management, row 1 (Eligible ) |
| T1 | C |  | New Repositories | full sample |  | reference | ✓ |  | 3.097 |  |  |  |  | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) |
| T1 | T1 | C | New Repositories | full sample |  | main | ✓ |  |  |  | 0.484*** | 0.01 | *** | Table 3, panel Panel A: Projects, col New Repositories, row 1 (Eligible ) |
| T1 | C |  | Old Repositories | full sample |  | reference | ✓ |  | 4.289 |  |  |  |  | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) |
| T1 | T1 | C | Old Repositories | full sample |  | main | ✓ |  |  |  | -0.087*** | 0.011 | *** | Table 3, panel Panel A: Projects, col Old Repositories, row 1 (Eligible ) |
| T1 | C |  | Language Exposure | full sample |  | reference | ✓ |  | 9.245 |  |  |  |  | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Language Exposure | full sample |  | main | ✓ |  |  |  | 1.753*** | 0.075 | *** | Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ) |
| T1 | C |  | Salary Exposure | full sample |  | reference | ✓ |  | 11.691 |  |  |  |  | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) |
| T1 | T1 | C | Salary Exposure | full sample |  | main | ✓ |  |  |  | 0.014*** | 0.0 | *** | Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ) |
| T1 | C |  | Coding | Centrality Low |  | reference | ✓ |  | 0.431 |  |  |  |  | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) |
| T1 | T1 | C | Coding | Centrality Low |  | main | ✓ |  |  |  | 0.061*** | 0.003 | *** | Table 4, panel Panel A: Coding, col Centrality Low, row 1 (Eligible ) |
| T1 | C |  | Coding | Centrality High |  | reference | ✓ |  | 0.443 |  |  |  |  | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) |
| T1 | T1 | C | Coding | Centrality High |  | main | ✓ |  |  |  | 0.021*** | 0.003 | *** | Table 4, panel Panel A: Coding, col Centrality High, row 1 (Eligible ) |
| T1 | C |  | Coding | Firm Affiliated No |  | reference | ✓ |  | 0.434 |  |  |  |  | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) |
| T1 | T1 | C | Coding | Firm Affiliated No |  | main | ✓ |  |  |  | 0.059*** | 0.002 | *** | Table A6, col Coding Firm Affiliated No, row 1 (Eligible ) |
| T1 | C |  | Centrality | full sample |  | reference | ✓ |  | 0.104 |  |  |  |  | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) |
| T1 | T1 | C | Centrality | full sample |  | main | ✓ |  |  |  | 0.076*** | 0.003 | *** | Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ) |
| T1 | C |  | Number of Distinct Collaborators | full sample |  | reference | ✓ |  | 21.759 |  |  |  |  | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) |
| T1 | T1 | C | Number of Distinct Collaborators | full sample |  | main | ✓ |  |  |  | -17.251*** | 0.346 | *** | Table A8, col Number of Distinct Collaborators, row 1 (Eligible ) |
| T3 | C2 |  | Coding | full sample |  | reference | ✓ |  | 0.563 |  |  |  |  | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) |
| T3 | T2 | C2 | Coding | full sample |  | main | ✓ |  |  |  | 0.0010*** | 0.001 | *** | Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ) |

### Checks: 37 failing, 118 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 2.146 does not appear in its quote
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 6.896 does not appear in its quote
- **fail** `tasks[0].results[1].effect:se` number_not_in_quote: se = 1.574 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.1 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.061 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.125 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.008 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 0.008 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = 0.041 does not appear in its quote
- **fail** `tasks[0].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.054 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[15].effect:effect_value` number_not_in_quote: effect_value = 0.032 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.402 does not appear in its quote
- **fail** `tasks[0].results[18].effect:effect_value` number_not_in_quote: effect_value = -0.089 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 3.097 does not appear in its quote
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.484 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 4.289 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.087 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 9.245 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 1.753 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 11.691 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 0.431 does not appear in its quote
- **fail** `tasks[0].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.061 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.443 does not appear in its quote
- **fail** `tasks[0].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.021 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 0.434 does not appear in its quote
- **fail** `tasks[0].results[32].effect:effect_value` number_not_in_quote: effect_value = 0.059 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 0.104 does not appear in its quote
- **fail** `tasks[0].results[34].effect:effect_value` number_not_in_quote: effect_value = 0.076 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 21.759 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = -17.251 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.563 does not appear in its quote
- **fail** `tasks[2].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.001 does not appear in its quote
- **fail** `estimates[E5_T2_C_2]` source_cell_mismatch: effect 0.041 is not printed in the cited cell “0.054***” (Table 2, row “1 (Eligible )”, column “Coding”)
- **fail** `estimates[E6_T2_C_4]` source_cell_mismatch: effect -0.089 is not printed in the cited cell “-0.100***” (Table 2, row “1 (Eligible )”, column “Project Management”)
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 4268 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 4268 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 215169 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 269546 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 248032 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 215169 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 108376 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1392784 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 269546 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 248032 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 269546 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 269546 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 181798 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 181798 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 124077 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 123977 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 240825 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 248054 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 161155 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.346 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 23551792 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].se` se_rounds_to_zero: the SE is printed as zero: unusable as a variance (the CI or p, if printed, is not)
- **warn** `tasks[2].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[E1_T1_C_1]` number_not_in_source_row: mean_ref = 2.146 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E3_T1_C_3]` number_not_in_source_row: mean_ref = 0.056 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E5_T2_C_1]` number_not_in_source_row: mean_ref = 0.434 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E5_T2_C_2]` number_not_in_source_row: mean_ref = 0.457 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E5_TC7_C_1]` number_not_in_source_row: mean_ref = 0.413 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E5_TC8A_C_1]` number_not_in_source_row: mean_ref = 0.493 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E6_T2_C_3]` number_not_in_source_row: mean_ref = 0.402 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E6_T2_C_4]` number_not_in_source_row: mean_ref = 0.443 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E7_T3A_C_1]` number_not_in_source_row: mean_ref = 3.097 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E8_T3A_C_3]` number_not_in_source_row: mean_ref = 4.289 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E9_T3B_C_1]` number_not_in_source_row: mean_ref = 9.245 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E10_T3B_C_3]` number_not_in_source_row: mean_ref = 11.691 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E11_T4A_C_1]` number_not_in_source_row: mean_ref = 0.431 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E12_T4A_C_2]` number_not_in_source_row: mean_ref = 0.443 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E13_TA6_C_1]` number_not_in_source_row: mean_ref = 0.434 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E15_TA7_C_1]` number_not_in_source_row: mean_ref = 0.104 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E16_TA8_C_1]` number_not_in_source_row: mean_ref = 21.759 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `estimates[E17_TC8B_C_1]` number_not_in_source_row: mean_ref = 0.563 is not in the cited row “1 (Eligible )” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Baseline” of Table 1 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 4 of 4; outcomes 22 of 22
- estimands: 17 in both runs, 0 only here, 0 only in r2
- estimates: 23 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 9/12, arms 44/48
- design cells over 0 runs and the primary: 63 agree, 6 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 50032 by 2 of 3 readings; also 187489 (1)
- `study.focus_topic`: 3 readings, no majority: other (1), productivity (1), substitute_complement (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('other',) (1)
- `tasks[0].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[1].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[2].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
