# Split extraction, a trial — The Impact of Generative AI on Collaborative Open-Source Software Development: Evidence from GitHub Copilot (nd5de4a8661e)

Four passes run 2026-12-03 05:50 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 64,824 input and 29,684 output tokens, about $0.49. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Main Sample Analysis | Active open-source software projects on GitHub with at least three developers, monitored over a two-year timeframe from January 2021 to December 2022. | Open-source software projects on GitHub | p. 16 ✓ “The final sample includes 7,637 projects, with 4,491 in the treatment group and 3,146 in the control group.” |
| T2 | Within-IDE Analysis | A restricted sample of projects using Copilot-supported IDEs to isolate variation in adoption timing. | Projects using Copilot-supported IDEs | p. 54 ✓ “we conduct the analysis by only focusing on projects using Copilot-supported IDEs and further restricting the treatment versus control group comparison within the same Copilot-supported IDE.” |
| T3 | PSM and DID Analysis | A matched sample of treated and control projects using propensity score matching combined with difference-in-differences estimation. | Propensity score matched projects | p. 56 ✓ “pairing each treated project that adopted Copilot with a single control project that did not use Copilot.” |
| T4 | Instrumental Variable Analysis | Projects analyzed using an instrumental variable approach based on developers' exposure to early Copilot adopters. | Projects connected to prior external collaborators | p. 60 ✓ “Our instrument exploits variation in developers’ exposure to Copilot through their past collaborators outside the focal project.” |
| T5 | Refined Sample Analysis | Projects excluding any developer overlap between the treatment and control groups to eliminate spillover effects. | Projects with no overlapping developers | p. 63 ✓ “we refine our sample to exclusively assess the impact of Copilot on projects where no developer is involved in both groups.” |
| T6 | Outlier Removal Analysis | A sample of projects excluding extreme outliers in merged pull requests and merge times. | Projects excluding outliers | p. 63 ✓ “we conduct an analysis that excludes projects exhibiting unusually high or low values in terms of the number of merged PRs and the average time” |
| T7 | Non-AI Topic Projects Analysis | A sample of projects specifically excluding those associated with artificial intelligence topics. | Non-AI related projects | p. 64 ✓ “we conduct a robustness check by excluding projects associated with AI-related topics and re-estimate the models using the remaining sample.” |
| T8 | Full Sample TWFE Analysis | The full initial dataset of active OSS projects modeled without GSCM matching. | All identified active OSS projects | p. 66 ✓ “We also validate our results using a two-way fixed effects model applied to the full sample.” |
| T9 | Expanded Sample (Two Developers) | A broader sample of projects expanded to include those with at least two developers. | Projects with at least two developers | p. 66 ✓ “we also examine the robustness of our results using an expanded sample that includes projects with two developers.” |
| T10 | Expanded Sample (Including Zero PRs) | A sample that includes all project-month observations, even those with zero merged pull requests. | Project-month observations including zero-merge months | p. 67 ✓ “we replicate the analysis by including all project-month observations, regardless of whether any PRs were merged.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Main Sample) | Projects developed with unsupported IDEs where Copilot was not used. | Projects not using Copilot | 3146 | p. 16 ✓ “with 4,491 in the treatment group and 3,146 in the control group.” | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T1 | T1 |  |  | Copilot Treatment (Main Sample) | Projects where developers used GitHub Copilot within supported IDEs. | Projects using Copilot | 4491 | p. 16 ✓ “with 4,491 in the treatment group and 3,146 in the control group.” | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C2 | T2 | yes | no_ai_concurrent | Control (Within-IDE) | Projects using Copilot-supported IDEs but not yet using Copilot. | Projects using supported IDEs without Copilot | 1247 | p. 54 ✓ “includes 3,215 projects in the treatment group and 1,247 projects in the control group” | p. 54 ✓ “projects that adopted Copilot after March 2022 can be considered as the control group.” |
| T2 | T2 |  |  | Copilot Treatment (Within-IDE) | Projects using Copilot-supported IDEs that adopted Copilot. | Projects using supported IDEs with Copilot | 3215 | p. 54 ✓ “includes 3,215 projects in the treatment group and 1,247 projects in the control group” | p. 54 ✓ “projects that adopted Copilot in the first half of the period from July 2021 to December 2022” |
| C3 | T3 | yes | no_ai_concurrent | Control (Matched) | Matched projects where Copilot was not used. | Matched non-Copilot projects | 1061 | p. 56 ✓ “dataset comprising 2,122 projects, consisting of 1,061 treatments and 1,061 controls.” | p. 56 ✓ “single control project that did not use Copilot.” |
| T3 | T3 |  |  | Copilot Treatment (Matched) | Matched projects that adopted Copilot. | Matched Copilot projects | 1061 | p. 56 ✓ “dataset comprising 2,122 projects, consisting of 1,061 treatments and 1,061 controls.” | p. 56 ✓ “treated project that adopted Copilot” |
| C4 | T4 | yes | no_ai_concurrent | Control (IV) | Projects without Copilot exposure through collaborators. | Projects lacking early adopter exposure |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T4 | T4 |  |  | Copilot Treatment (IV) | Projects adopting Copilot, instrumented by external collaborator exposure. | Projects with early adopter exposure |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C5 | T5 | yes | no_ai_concurrent | Control (Refined) | Projects without Copilot and without developers who also worked on treated projects. | Non-overlapping projects |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T5 | T5 |  |  | Copilot Treatment (Refined) | Projects using Copilot without developers who also worked on control projects. | Non-overlapping projects |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C6 | T6 | yes | no_ai_concurrent | Control (Outlier) | Non-Copilot projects excluding performance outliers. | Non-outlier projects |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T6 | T6 |  |  | Copilot Treatment (Outlier) | Copilot projects excluding performance outliers. | Non-outlier projects |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C7 | T7 | yes | no_ai_concurrent | Control (Non-AI) | Non-Copilot projects with no AI topics. | Non-AI topic projects |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T7 | T7 |  |  | Copilot Treatment (Non-AI) | Copilot projects with no AI topics. | Non-AI topic projects |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C8 | T8 | yes | no_ai_concurrent | Control (TWFE) | Control units for two-way fixed effects on the full sample. | Full sample control projects |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T8 | T8 |  |  | Copilot Treatment (TWFE) | Treated units for two-way fixed effects on the full sample. | Full sample treated projects |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C9 | T9 | yes | no_ai_concurrent | Control (Two Devs) | Non-Copilot projects with at least two developers. | Projects with 2+ devs |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T9 | T9 |  |  | Copilot Treatment (Two Devs) | Copilot projects with at least two developers. | Projects with 2+ devs |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |
| C10 | T10 | yes | no_ai_concurrent | Control (Zero PR) | Non-Copilot project-months including those with zero merged PRs. | Project-months with and without PRs |  |  | p. 16 ✓ “those using unsupported IDEs and not using Copilot as our control group.” |
| T10 | T10 |  |  | Copilot Treatment (Zero PR) | Copilot project-months including those with zero merged PRs. | Project-months with and without PRs |  |  | p. 16 ✓ “projects with developers who used Copilot and one of the supported IDEs as our treatment group” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_merged_pr | Number of merged pull requests | count | up | performance | output_count | productivity_time | worker | Count of successfully merged pull requests at the project-month level. | p. 40 ✓ “The number of code contributions (i.e., merged PRs).” |
| O_merge_time | Average time to accept a PR | hours | down | performance | duration | productivity_time | worker | Duration between submission and acceptance of each PR, averaged per project per month. | p. 40 ✓ “The average time taken (in hours) to accept a code submission.” |
| O_num_devs | Developer coding participation | count | up | behaviour |  | labor_demand | worker | Count of unique developers whose PRs have been merged. | p. 40 ✓ “The number of distinct developers with code contributions.” |
| O_pr_per_dev | Individual productivity | count | up | performance | throughput | productivity_time | worker | Average number of merged PRs per developer. | p. 40 ✓ “The average number of code contributions per developer.” |
| O_comments_per_pr | Code discussion volume | count | neutral | behaviour |  | other | worker | Average number of total comments per merged PR. | p. 40 ✓ “The average number of comments per code contribution.” |
| O_devs_commenting | Code discussion participation | count | neutral | behaviour |  | other | worker | Average number of unique developers who left comments per merged PR. | p. 40 ✓ “The average number of developers who provided comments per code contribution.” |
| O_comments_per_dev | Code discussion intensity | count | neutral | behaviour |  | other | worker | Average number of comments left by each developer per merged PR. | p. 40 ✓ “The average number of comments per developer per code contribution.” |
| O_total_reviews | Total reviews | count | up | behaviour |  | other | worker | Total number of code reviews completed by core developers. | p. 40 ✓ “The number of total reviews of core developers.” |
| O_reviews_per_core | Individual review productivity | count | up | behaviour |  | other | worker | Average reviews completed per individual core developer. | p. 40 ✓ “The average number of reviews per core developer.” |
| O_core_with_reviews | Developer review participation | count | up | behaviour |  | other | worker | Count of unique core developers performing reviews. | p. 40 ✓ “The number of core developers who reviewed code submissions.” |
| O_pr_1d | Timely Merged PRs (1 Day) | count | up | performance | output_count | productivity_time | worker | Number of pull requests merged within 24 hours. | p. 40 ✓ “The number of code submissions accepted within one day.” |
| O_pr_3d | Timely Merged PRs (3 Days) | count | up | performance | output_count | productivity_time | worker | Number of pull requests merged within three days. | p. 40 ✓ “The number of code submissions accepted within three days.” |
| O_pr_10d | Timely Merged PRs (10 Days) | count | up | performance | output_count | productivity_time | worker | Number of pull requests merged within ten days. | p. 40 ✓ “The number of code submissions accepted within ten days.” |
| O_issues | Total issues | count | down | performance | error_count | productivity_quality | output | Total number of issues reported in the project. | p. 40 ✓ “The number of total issues.” |
| O_bugs | Total bugs | count | down | performance | error_count | productivity_quality | output | Total number of bug-related issues reported. | p. 40 ✓ “The number of total bug-related issues.” |
| O_issues_per_pr | Total issues per PR | count | down | performance | error_count | productivity_quality | output | Normalized measure of total issues relative to the number of merged PRs. | p. 40 ✓ “The average number of total issues per code contribution.” |
| O_bugs_per_pr | Total bugs per PR | count | down | performance | error_count | productivity_quality | output | Normalized measure of bug-related issues relative to the number of merged PRs. | p. 40 ✓ “The average number of total bug-related issues per code contribution.” |
| O_stars | Stars | count | up | performance | rating | productivity_quality | output | Count of new stars received by the project per month. | p. 40 ✓ “The monthly increase of stars.” |
| O_forks | Forks | count | up | performance | other | productivity_quality | output | Count of new forks generated by the community per month. | p. 40 ✓ “The monthly increase of forks.” |
| O_core_pr_share | Core developer PR share | share | neutral | performance | other | productivity_time | worker | Proportion of merged PRs originating from core developers. | p. 40 ✓ “The share of code contributions from core developers.” |
| O_peri_time_ratio | Peripheral merge time ratio | ratio | neutral | performance | other | productivity_time | worker | Ratio of merge time for peripheral developers compared to the project average. | p. 40 ✓ “The ratio of the average time taken (in hours) to accept a code submission from peripheral developers to the average time taken to accept a code submission from all developers.” |
| O_peri_pr_1d_share | Peripheral timely merge 1D share | share | neutral | performance | other | productivity_time | worker | Proportion of peripheral PRs merged within one day. | p. 40 ✓ “The share of code submissions from peripheral developers and accepted within one day.” |
| O_peri_pr_3d_share | Peripheral timely merge 3D share | share | neutral | performance | other | productivity_time | worker | Proportion of peripheral PRs merged within three days. | p. 40 ✓ “The share of code submissions from peripheral developers and accepted within three days.” |
| O_peri_pr_10d_share | Peripheral timely merge 10D share | share | neutral | performance | other | productivity_time | worker | Proportion of peripheral PRs merged within ten days. | p. 40 ✓ “The share of code submissions from peripheral developers and accepted within ten days.” |
| O_core_dev_share | Core developer participation share | share | neutral | behaviour |  | other | worker | Proportion of participating developers who are classified as core. | p. 40 ✓ “The share of core developers with code contributions to all developers with code contributions.” |
| O_core_pr_dev_ratio | Core relative productivity | ratio | neutral | performance | other | productivity_time | worker | Ratio of core developer PRs per dev against the project average PRs per dev. | p. 40 ✓ “The ratio of the average code contributions per core developer to the average code contributions per developer of both types (peripheral and core).” |
| O_core_feature_ratio | Core feature contribution share | share | neutral | performance | other | productivity_time | worker | Proportion of feature-related PRs submitted by core developers. | p. 40 ✓ “The share of new feature related code contributions by core developers relative to total number of new feature related code contributions” |
| O_peri_comment_ratio | Peripheral comment volume ratio | ratio | neutral | behaviour |  | other | worker | Ratio of comments on peripheral PRs against the project average. | p. 40 ✓ “The ratio of average number of comments per peripheral developers’ merged PR to average number of comments per merged PR.” |
| O_peri_comment_dev_ratio | Peripheral discussion participation ratio | ratio | neutral | behaviour |  | other | worker | Ratio of unique commenters on peripheral PRs against project average. | p. 40 ✓ “The ratio of average number of developers who provided comments per peripheral developers’ merged PR to average number of developers who provided comments per merged PR.” |
| O_peri_comment_intensity | Peripheral discussion intensity ratio | ratio | neutral | behaviour |  | other | worker | Ratio of comment intensity per developer for peripheral PRs against project average. | p. 40 ✓ “The ratio of average number of comments per developer per peripheral developers’ merged PR to the average number of comments per developer per merged PR.” |
| O_submitted_prs | Submitted PRs | count | up | performance | output_count | productivity_time | worker | Total number of pull requests submitted, regardless of merge status. | p. 64 ✓ “examine alternative measures, including submitted PRs and commits for project-level code contributions” |
| O_commits | Commits | count | up | performance | output_count | productivity_time | worker | Total number of code commits to the project. | p. 64 ✓ “examine alternative measures, including submitted PRs and commits for project-level code contributions” |
| O_merge_days | Merge time in days | days | down | performance | duration | productivity_time | worker | Time taken to merge a PR converted to days. | p. 64 ✓ “time intervals in days and minutes for coordination time.” |
| O_merge_minutes | Merge time in minutes | minutes | down | performance | duration | productivity_time | worker | Time taken to merge a PR measured in minutes. | p. 64 ✓ “time intervals in days and minutes for coordination time.” |
| O_entropy | Discussion topic entropy | score | neutral | behaviour |  | other | worker | Entropy score of topics extracted via LDA from PR comments. | p. 69 ✓ “entropy of topic distribution” |
| O_topics | Discussion topics count | count | neutral | behaviour |  | other | worker | Count of distinct LDA topics identified in PR discussions. | p. 69 ✓ “number of topics discussed per merged PR” |
| O_cycles | Discussion cycles per merged PR | count | neutral | behaviour |  | other | worker | Count of discussion iterations prior to merging. | p. 70 ✓ “number of iterative rounds of discussion concerning the same proposed changes within a single merged PR.” |
| O_new_dev_pct | New peripheral developers proportion | share | neutral | behaviour |  | other | worker | Ratio of first-time peripheral developers to all peripheral developers. | p. 75 ✓ “proportion of new peripheral developers relative to the total number of peripheral developers” |
| O_new_dev_count | New peripheral developers count | count | up | behaviour |  | labor_demand | worker | Absolute count of first-time peripheral developers contributing. | p. 75 ✓ “increase in new peripheral developer participation as well” |
| O_high_fam_pr_ratio | High familiarity developer PR ratio | ratio | neutral | performance | other | productivity_time | worker | Share of merged PRs produced by developers with high project familiarity. | p. 77 ✓ “ratio of code contributions made by high familiarity developers” |
| O_high_fam_time_ratio | High familiarity merge time ratio | ratio | neutral | performance | other | productivity_time | worker | Ratio of merge time for high familiarity developers compared to the project average. | p. 79 ✓ “coordination time required to merge their contributions compared to the project level average” |
| O_review_to_merge | Review to merge duration | hours | down | performance | duration | productivity_time | worker | Time elapsed from the first code review comment until the PR is merged. | p. 81 ✓ “measure coordination time as the duration from the first review to final acceptance, thereby excluding any waiting time” |
| O_review_to_merge_ratio | Peripheral review to merge ratio | ratio | neutral | performance | other | productivity_time | worker | Ratio of the review-to-merge duration for peripheral PRs compared to core PRs. | p. 81 ✓ “peripheral developers exhibited a larger increase in this duration” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_PR | T1 | T1 vs C | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table 2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests. | p. 41 ✓ “Table 2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time” |
| E_T1_Time | T1 | T1 vs C | O_merge_time | full sample |  | ai_vs_no_ai |  | Table 2, Table G.5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR. | p. 41 ✓ “Table 2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time” |
| E_T1_Devs | T1 | T1 vs C | O_num_devs | full sample |  | ai_vs_no_ai |  | Table 3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation. | p. 41 ✓ “Table 3: The Impact of Copilot on Project-Level Code Contributions (Mechanism)” |
| E_T1_PR_per_dev | T1 | T1 vs C | O_pr_per_dev | full sample |  | ai_vs_no_ai |  | Table 3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity. | p. 41 ✓ “Table 3: The Impact of Copilot on Project-Level Code Contributions (Mechanism)” |
| E_T1_Comments | T1 | T1 vs C | O_comments_per_pr | full sample |  | ai_vs_no_ai |  | Table 4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume. | p. 41 ✓ “Table 4: The Impact of Copilot on Project-Level Coordination Time (Mechanism)” |
| E_T1_Devs_Comment | T1 | T1 vs C | O_devs_commenting | full sample |  | ai_vs_no_ai |  | Table 4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation. | p. 41 ✓ “Table 4: The Impact of Copilot on Project-Level Coordination Time (Mechanism)” |
| E_T1_Comments_Intensity | T1 | T1 vs C | O_comments_per_dev | full sample |  | ai_vs_no_ai |  | Table 4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity. | p. 41 ✓ “Table 4: The Impact of Copilot on Project-Level Coordination Time (Mechanism)” |
| E_T1_Reviews | T1 | T1 vs C | O_total_reviews | full sample |  | ai_vs_no_ai |  | Table 5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total reviews. | p. 41 ✓ “Table 5: The Impact of Copilot on Core Developers’ Review Activities” |
| E_T1_Reviews_per_core | T1 | T1 vs C | O_reviews_per_core | full sample |  | ai_vs_no_ai |  | Table 5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual review productivity. | p. 41 ✓ “Table 5: The Impact of Copilot on Core Developers’ Review Activities” |
| E_T1_Core_with_reviews | T1 | T1 vs C | O_core_with_reviews | full sample |  | ai_vs_no_ai |  | Table 5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer review participation. | p. 41 ✓ “Table 5: The Impact of Copilot on Core Developers’ Review Activities” |
| E_T1_PR_1D | T1 | T1 vs C | O_pr_1d | full sample |  | ai_vs_no_ai |  | Table 6 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day). | p. 42 ✓ “Table 6: The Impact of Copilot on Project-Level Timely Merge of Code Contributions” |
| E_T1_PR_3D | T1 | T1 vs C | O_pr_3d | full sample |  | ai_vs_no_ai |  | Table 6 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days). | p. 42 ✓ “Table 6: The Impact of Copilot on Project-Level Timely Merge of Code Contributions” |
| E_T1_PR_10D | T1 | T1 vs C | O_pr_10d | full sample |  | ai_vs_no_ai |  | Table 6 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days). | p. 42 ✓ “Table 6: The Impact of Copilot on Project-Level Timely Merge of Code Contributions” |
| E_T1_Issues | T1 | T1 vs C | O_issues | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total issues. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Bugs | T1 | T1 vs C | O_bugs | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total bugs. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Issues_PR | T1 | T1 vs C | O_issues_per_pr | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total issues per PR. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Bugs_PR | T1 | T1 vs C | O_bugs_per_pr | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total bugs per PR. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Stars | T1 | T1 vs C | O_stars | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Stars. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Forks | T1 | T1 vs C | O_forks | full sample |  | ai_vs_no_ai |  | Table 7 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Forks. | p. 42 ✓ “Table 7: The Impact of Copilot on Project-Level Code Quality” |
| E_T1_Core_share | T1 | T1 vs C | O_core_pr_share | full sample |  | ai_vs_no_ai |  | Table 8 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core developer PR share. | p. 42 ✓ “Table 8: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Peri_time_ratio | T1 | T1 vs C | O_peri_time_ratio | full sample |  | ai_vs_no_ai |  | Table 8 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral merge time ratio. | p. 42 ✓ “Table 8: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Peri_PR_1D | T1 | T1 vs C | O_peri_pr_1d_share | full sample |  | ai_vs_no_ai |  | Table 8 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 1D share. | p. 42 ✓ “Table 8: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Peri_PR_3D | T1 | T1 vs C | O_peri_pr_3d_share | full sample |  | ai_vs_no_ai |  | Table 8 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 3D share. | p. 42 ✓ “Table 8: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Peri_PR_10D | T1 | T1 vs C | O_peri_pr_10d_share | full sample |  | ai_vs_no_ai |  | Table 8 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 10D share. | p. 42 ✓ “Table 8: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Core_dev_share | T1 | T1 vs C | O_core_dev_share | full sample |  | ai_vs_no_ai |  | Table 9 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core developer participation share. | p. 42 ✓ “Table 9: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Core_PR_ratio | T1 | T1 vs C | O_core_pr_dev_ratio | full sample |  | ai_vs_no_ai |  | Table 9 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core relative productivity. | p. 42 ✓ “Table 9: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Core_feature | T1 | T1 vs C | O_core_feature_ratio | full sample |  | ai_vs_no_ai |  | Table 9 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core feature contribution share. | p. 42 ✓ “Table 9: Heterogeneous Effect of Copilot on Core versus Peripheral Developers” |
| E_T1_Peri_comment_ratio | T1 | T1 vs C | O_peri_comment_ratio | full sample |  | ai_vs_no_ai |  | Table 10 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral comment volume ratio. | p. 43 ✓ “Table 10: Heterogeneous Effect of Copilot on Core versus Peripheral Developers (Coordination Time Mechanism)” |
| E_T1_Peri_comment_dev | T1 | T1 vs C | O_peri_comment_dev_ratio | full sample |  | ai_vs_no_ai |  | Table 10 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral discussion participation ratio. | p. 43 ✓ “Table 10: Heterogeneous Effect of Copilot on Core versus Peripheral Developers (Coordination Time Mechanism)” |
| E_T1_Peri_intensity | T1 | T1 vs C | O_peri_comment_intensity | full sample |  | ai_vs_no_ai |  | Table 10 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral discussion intensity ratio. | p. 43 ✓ “Table 10: Heterogeneous Effect of Copilot on Core versus Peripheral Developers (Coordination Time Mechanism)” |
| E_T2_PR | T2 | T2 vs C2 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table D.1 | In Within-IDE Analysis, Copilot Treatment (Within-IDE) versus Control (Within-IDE) on Number of merged pull requests. | p. 55 ✓ “Table D.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Within-IDE Analysis)” |
| E_T2_Time | T2 | T2 vs C2 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table D.1, Table G.5 | In Within-IDE Analysis, Copilot Treatment (Within-IDE) versus Control (Within-IDE) on Average time to accept a PR. | p. 55 ✓ “Table D.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Within-IDE Analysis)” |
| E_T3_PR | T3 | T3 vs C3 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table E.2 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests. | p. 57 ✓ “Table E.2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (PSM and DID)” |
| E_T3_Time | T3 | T3 vs C3 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table E.2, Table G.5 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR. | p. 57 ✓ “Table E.2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (PSM and DID)” |
| E_T3_PR_Pre4m | T3 | T3 vs C3 | O_merged_pr | full sample | Pre4m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre4m. | p. 59 ✓ “Copilot×Pre4m” |
| E_T3_PR_Pre3m | T3 | T3 vs C3 | O_merged_pr | full sample | Pre3m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre3m. | p. 59 ✓ “Copilot×Pre3m” |
| E_T3_PR_Pre2m | T3 | T3 vs C3 | O_merged_pr | full sample | Pre2m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre2m. | p. 59 ✓ “Copilot×Pre2m” |
| E_T3_PR_Pre1m | T3 | T3 vs C3 | O_merged_pr | full sample | Pre1m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre1m. | p. 59 ✓ “Copilot×Pre1m” |
| E_T3_PR_Post0m | T3 | T3 vs C3 | O_merged_pr | full sample | Post0m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post0m. | p. 59 ✓ “Copilot×Post0m” |
| E_T3_PR_Post1m | T3 | T3 vs C3 | O_merged_pr | full sample | Post1m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post1m. | p. 59 ✓ “Copilot×Post1m” |
| E_T3_PR_Post2m | T3 | T3 vs C3 | O_merged_pr | full sample | Post2m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post2m. | p. 59 ✓ “Copilot×Post2m” |
| E_T3_PR_Post3m | T3 | T3 vs C3 | O_merged_pr | full sample | Post3m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post3m. | p. 59 ✓ “Copilot×Post3m” |
| E_T3_PR_Post4m | T3 | T3 vs C3 | O_merged_pr | full sample | Post4m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post4m. | p. 59 ✓ “Copilot×Post4m” |
| E_T3_PR_Post5m_plus | T3 | T3 vs C3 | O_merged_pr | full sample | Post5m+ | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post5m+. | p. 59 ✓ “Copilot×Post5m+” |
| E_T3_Time_Pre4m | T3 | T3 vs C3 | O_merge_time | full sample | Pre4m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre4m. | p. 59 ✓ “Copilot×Pre4m” |
| E_T3_Time_Pre3m | T3 | T3 vs C3 | O_merge_time | full sample | Pre3m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre3m. | p. 59 ✓ “Copilot×Pre3m” |
| E_T3_Time_Pre2m | T3 | T3 vs C3 | O_merge_time | full sample | Pre2m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre2m. | p. 59 ✓ “Copilot×Pre2m” |
| E_T3_Time_Pre1m | T3 | T3 vs C3 | O_merge_time | full sample | Pre1m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre1m. | p. 59 ✓ “Copilot×Pre1m” |
| E_T3_Time_Post0m | T3 | T3 vs C3 | O_merge_time | full sample | Post0m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post0m. | p. 59 ✓ “Copilot×Post0m” |
| E_T3_Time_Post1m | T3 | T3 vs C3 | O_merge_time | full sample | Post1m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post1m. | p. 59 ✓ “Copilot×Post1m” |
| E_T3_Time_Post2m | T3 | T3 vs C3 | O_merge_time | full sample | Post2m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post2m. | p. 59 ✓ “Copilot×Post2m” |
| E_T3_Time_Post3m | T3 | T3 vs C3 | O_merge_time | full sample | Post3m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post3m. | p. 59 ✓ “Copilot×Post3m” |
| E_T3_Time_Post4m | T3 | T3 vs C3 | O_merge_time | full sample | Post4m | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post4m. | p. 59 ✓ “Copilot×Post4m” |
| E_T3_Time_Post5m_plus | T3 | T3 vs C3 | O_merge_time | full sample | Post5m+ | ai_vs_no_ai |  | Table E.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post5m+. | p. 59 ✓ “Copilot×Post5m+” |
| E_T4_PR | T4 | T4 vs C4 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table F.1 | In Instrumental Variable Analysis, Copilot Treatment (IV) versus Control (IV) on Number of merged pull requests. | p. 62 ✓ “Table F.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Instrumental Variable Analysis)” |
| E_T4_Time | T4 | T4 vs C4 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table F.1 | In Instrumental Variable Analysis, Copilot Treatment (IV) versus Control (IV) on Average time to accept a PR. | p. 62 ✓ “Table F.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Instrumental Variable Analysis)” |
| E_T5_PR | T5 | T5 vs C5 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.1 | In Refined Sample Analysis, Copilot Treatment (Refined) versus Control (Refined) on Number of merged pull requests. | p. 63 ✓ “Table G.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Refined Sample)” |
| E_T5_Time | T5 | T5 vs C5 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table G.1, Table G.5 | In Refined Sample Analysis, Copilot Treatment (Refined) versus Control (Refined) on Average time to accept a PR. | p. 63 ✓ “Table G.1: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Refined Sample)” |
| E_T6_PR | T6 | T6 vs C6 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.2 | In Outlier Removal Analysis, Copilot Treatment (Outlier) versus Control (Outlier) on Number of merged pull requests. | p. 64 ✓ “Table G.2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Outlier Removal)” |
| E_T6_Time | T6 | T6 vs C6 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table G.2, Table G.5 | In Outlier Removal Analysis, Copilot Treatment (Outlier) versus Control (Outlier) on Average time to accept a PR. | p. 64 ✓ “Table G.2: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Outlier Removal)” |
| E_T7_PR | T7 | T7 vs C7 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.3 | In Non-AI Topic Projects Analysis, Copilot Treatment (Non-AI) versus Control (Non-AI) on Number of merged pull requests. | p. 64 ✓ “Table G.3: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Non-AI Topic Projects)” |
| E_T7_Time | T7 | T7 vs C7 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table G.3, Table G.5 | In Non-AI Topic Projects Analysis, Copilot Treatment (Non-AI) versus Control (Non-AI) on Average time to accept a PR. | p. 64 ✓ “Table G.3: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Non-AI Topic Projects)” |
| E_T1_Submitted_PRs | T1 | T1 vs C | O_submitted_prs | full sample |  | ai_vs_no_ai |  | Table G.4.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Submitted PRs. | p. 65 ✓ “Table G.4.1: The Impact of Copilot on Project-Level Code Contributions (Alternative Measures of Code Contributions)” |
| E_T1_Commits | T1 | T1 vs C | O_commits | full sample |  | ai_vs_no_ai |  | Table G.4.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Commits. | p. 65 ✓ “Table G.4.1: The Impact of Copilot on Project-Level Code Contributions (Alternative Measures of Code Contributions)” |
| E_T1_Merge_days | T1 | T1 vs C | O_merge_days | full sample |  | ai_vs_no_ai |  | Table G.4.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Merge time in days. | p. 65 ✓ “Table G.4.2: The Impact of Copilot on Project-Level Coordination Time (Alternative Measures of Coordination Time)” |
| E_T1_Merge_minutes | T1 | T1 vs C | O_merge_minutes | full sample |  | ai_vs_no_ai |  | Table G.4.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Merge time in minutes. | p. 65 ✓ “Table G.4.2: The Impact of Copilot on Project-Level Coordination Time (Alternative Measures of Coordination Time)” |
| E_T8_PR | T8 | T8 vs C8 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.6 | In Full Sample TWFE Analysis, Copilot Treatment (TWFE) versus Control (TWFE) on Number of merged pull requests. | p. 66 ✓ “Table G.6: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Two-way Fixed Effects with Full Sample)” |
| E_T8_Time | T8 | T8 vs C8 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table G.6 | In Full Sample TWFE Analysis, Copilot Treatment (TWFE) versus Control (TWFE) on Average time to accept a PR. | p. 66 ✓ “Table G.6: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Two-way Fixed Effects with Full Sample)” |
| E_T9_PR | T9 | T9 vs C9 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.7 | In Expanded Sample (Two Developers), Copilot Treatment (Two Devs) versus Control (Two Devs) on Number of merged pull requests. | p. 67 ✓ “Table G.7: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Expanded Sample that Includes Projects with Two Developers)” |
| E_T9_Time | T9 | T9 vs C9 | O_merge_time | full sample |  | ai_vs_no_ai |  | Table G.7 | In Expanded Sample (Two Developers), Copilot Treatment (Two Devs) versus Control (Two Devs) on Average time to accept a PR. | p. 67 ✓ “Table G.7: The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Expanded Sample that Includes Projects with Two Developers)” |
| E_T10_PR | T10 | T10 vs C10 | O_merged_pr | full sample |  | ai_vs_no_ai |  | Table G.8 | In Expanded Sample (Including Zero PRs), Copilot Treatment (Zero PR) versus Control (Zero PR) on Number of merged pull requests. | p. 67 ✓ “Table G.8: The Impact of Copilot on Project-Level Code Contributions (Expanded Sample that Includes Project-month Observations with Zero Merged PR)” |
| E_T1_Entropy | T1 | T1 vs C | O_entropy | full sample |  | ai_vs_no_ai |  | Table I.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion topic entropy. | p. 70 ✓ “Table I.1: The Impact of Copilot on Project-Level Code Discussion Content Per Merged PR” |
| E_T1_Topics | T1 | T1 vs C | O_topics | full sample |  | ai_vs_no_ai |  | Table I.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion topics count. | p. 70 ✓ “Table I.1: The Impact of Copilot on Project-Level Code Discussion Content Per Merged PR” |
| E_T1_Cycles | T1 | T1 vs C | O_cycles | full sample |  | ai_vs_no_ai |  | Table I.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion cycles per merged PR. | p. 70 ✓ “Table I.2: The Effect of Copilot on Discussion Cycles per Merged PR” |
| E_T1_Simple_PR | T1 | T1 vs C | O_merged_pr | Simple projects |  | ai_vs_no_ai |  | Table J.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Simple projects. | p. 72 ✓ “Table J.1: The Impact of Copilot on Simple Projects” |
| E_T1_Simple_Time | T1 | T1 vs C | O_merge_time | Simple projects |  | ai_vs_no_ai |  | Table J.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Simple projects. | p. 72 ✓ “Table J.1: The Impact of Copilot on Simple Projects” |
| E_T1_Simple_PR1D | T1 | T1 vs C | O_pr_1d | Simple projects |  | ai_vs_no_ai |  | Table J.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Simple projects. | p. 72 ✓ “Table J.1: The Impact of Copilot on Simple Projects” |
| E_T1_Simple_PR3D | T1 | T1 vs C | O_pr_3d | Simple projects |  | ai_vs_no_ai |  | Table J.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Simple projects. | p. 72 ✓ “Table J.1: The Impact of Copilot on Simple Projects” |
| E_T1_Simple_PR10D | T1 | T1 vs C | O_pr_10d | Simple projects |  | ai_vs_no_ai |  | Table J.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Simple projects. | p. 72 ✓ “Table J.1: The Impact of Copilot on Simple Projects” |
| E_T1_Complex_PR | T1 | T1 vs C | O_merged_pr | Complex projects |  | ai_vs_no_ai |  | Table J.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Complex projects. | p. 72 ✓ “Table J.2: The Impact of Copilot on Complex Projects” |
| E_T1_Complex_Time | T1 | T1 vs C | O_merge_time | Complex projects |  | ai_vs_no_ai |  | Table J.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Complex projects. | p. 72 ✓ “Table J.2: The Impact of Copilot on Complex Projects” |
| E_T1_Complex_PR1D | T1 | T1 vs C | O_pr_1d | Complex projects |  | ai_vs_no_ai |  | Table J.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Complex projects. | p. 72 ✓ “Table J.2: The Impact of Copilot on Complex Projects” |
| E_T1_Complex_PR3D | T1 | T1 vs C | O_pr_3d | Complex projects |  | ai_vs_no_ai |  | Table J.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Complex projects. | p. 72 ✓ “Table J.2: The Impact of Copilot on Complex Projects” |
| E_T1_Complex_PR10D | T1 | T1 vs C | O_pr_10d | Complex projects |  | ai_vs_no_ai |  | Table J.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Complex projects. | p. 72 ✓ “Table J.2: The Impact of Copilot on Complex Projects” |
| E_T3_Complex_Interaction_PR | T3 | T3 vs C3 | O_merged_pr | Complex vs Simple projects |  | interaction |  | Table J.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, for Complex vs Simple projects. | p. 72 ✓ “Table J.3: The Impact of Copilot on Project Complexity (PSM and DID)” |
| E_T3_Complex_Interaction_Time | T3 | T3 vs C3 | O_merge_time | Complex vs Simple projects |  | interaction |  | Table J.3 | In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, for Complex vs Simple projects. | p. 72 ✓ “Table J.3: The Impact of Copilot on Project Complexity (PSM and DID)” |
| E_T1_Core_PR | T1 | T1 vs C | O_merged_pr | Core developers |  | ai_vs_no_ai |  | Table K.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Core developers. | p. 74 ✓ “Table K.1: The Effect of Copilot on Core Developers (Absolute Changes)” |
| E_T1_Core_Time | T1 | T1 vs C | O_merge_time | Core developers |  | ai_vs_no_ai |  | Table K.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Core developers. | p. 74 ✓ “Table K.1: The Effect of Copilot on Core Developers (Absolute Changes)” |
| E_T1_Core_PR1D | T1 | T1 vs C | O_pr_1d | Core developers |  | ai_vs_no_ai |  | Table K.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Core developers. | p. 74 ✓ “Table K.1: The Effect of Copilot on Core Developers (Absolute Changes)” |
| E_T1_Core_PR3D | T1 | T1 vs C | O_pr_3d | Core developers |  | ai_vs_no_ai |  | Table K.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Core developers. | p. 74 ✓ “Table K.1: The Effect of Copilot on Core Developers (Absolute Changes)” |
| E_T1_Core_PR10D | T1 | T1 vs C | O_pr_10d | Core developers |  | ai_vs_no_ai |  | Table K.1 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Core developers. | p. 74 ✓ “Table K.1: The Effect of Copilot on Core Developers (Absolute Changes)” |
| E_T1_Peri_PR | T1 | T1 vs C | O_merged_pr | Peripheral developers |  | ai_vs_no_ai |  | Table K.2, Table M.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Peripheral developers. | p. 74 ✓ “Table K.2: The Effect of Copilot on Peripheral Developers (Absolute Changes)” |
| E_T1_Peri_Time | T1 | T1 vs C | O_merge_time | Peripheral developers |  | ai_vs_no_ai |  | Table K.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Peripheral developers. | p. 74 ✓ “Table K.2: The Effect of Copilot on Peripheral Developers (Absolute Changes)” |
| E_T1_Peri_Abs_PR1D | T1 | T1 vs C | O_pr_1d | Peripheral developers |  | ai_vs_no_ai |  | Table K.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Peripheral developers. | p. 74 ✓ “Table K.2: The Effect of Copilot on Peripheral Developers (Absolute Changes)” |
| E_T1_Peri_Abs_PR3D | T1 | T1 vs C | O_pr_3d | Peripheral developers |  | ai_vs_no_ai |  | Table K.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Peripheral developers. | p. 74 ✓ “Table K.2: The Effect of Copilot on Peripheral Developers (Absolute Changes)” |
| E_T1_Peri_Abs_PR10D | T1 | T1 vs C | O_pr_10d | Peripheral developers |  | ai_vs_no_ai |  | Table K.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Peripheral developers. | p. 74 ✓ “Table K.2: The Effect of Copilot on Peripheral Developers (Absolute Changes)” |
| E_T1_Core_Devs | T1 | T1 vs C | O_num_devs | Core developers |  | ai_vs_no_ai |  | Table K.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation, for Core developers. | p. 75 ✓ “Table K.3: The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Core_PR_per_dev | T1 | T1 vs C | O_pr_per_dev | Core developers |  | ai_vs_no_ai |  | Table K.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity, for Core developers. | p. 75 ✓ “Table K.3: The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Core_Comments | T1 | T1 vs C | O_comments_per_pr | Core developers |  | ai_vs_no_ai |  | Table K.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume, for Core developers. | p. 75 ✓ “Table K.3: The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Core_Devs_Comment | T1 | T1 vs C | O_devs_commenting | Core developers |  | ai_vs_no_ai |  | Table K.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation, for Core developers. | p. 75 ✓ “Table K.3: The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Core_Comments_Intensity | T1 | T1 vs C | O_comments_per_dev | Core developers |  | ai_vs_no_ai |  | Table K.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity, for Core developers. | p. 75 ✓ “Table K.3: The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Peri_Devs | T1 | T1 vs C | O_num_devs | Peripheral developers |  | ai_vs_no_ai |  | Table K.4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation, for Peripheral developers. | p. 75 ✓ “Table K.4: The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Peri_PR_per_dev | T1 | T1 vs C | O_pr_per_dev | Peripheral developers |  | ai_vs_no_ai |  | Table K.4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity, for Peripheral developers. | p. 75 ✓ “Table K.4: The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Peri_Comments | T1 | T1 vs C | O_comments_per_pr | Peripheral developers |  | ai_vs_no_ai |  | Table K.4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume, for Peripheral developers. | p. 75 ✓ “Table K.4: The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Peri_Devs_Comment | T1 | T1 vs C | O_devs_commenting | Peripheral developers |  | ai_vs_no_ai |  | Table K.4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation, for Peripheral developers. | p. 75 ✓ “Table K.4: The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_Peri_Comments_Intensity | T1 | T1 vs C | O_comments_per_dev | Peripheral developers |  | ai_vs_no_ai |  | Table K.4 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity, for Peripheral developers. | p. 75 ✓ “Table K.4: The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)” |
| E_T1_New_Dev_Pct | T1 | T1 vs C | O_new_dev_pct | full sample |  | ai_vs_no_ai |  | Table K.5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on New peripheral developers proportion. | p. 76 ✓ “Table K.5: The Effect of Copilot on New and Existing Peripheral Developers Participation” |
| E_T1_New_Dev_Count | T1 | T1 vs C | O_new_dev_count | full sample |  | ai_vs_no_ai |  | Table K.5 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on New peripheral developers count. | p. 76 ✓ “Table K.5: The Effect of Copilot on New and Existing Peripheral Developers Participation” |
| E_T1_HighFam_PR_Ratio | T1 | T1 vs C | O_high_fam_pr_ratio | full sample |  | ai_vs_no_ai |  | Table L.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on High familiarity developer PR ratio. | p. 78 ✓ “Table L.2: Heterogeneous Effect of Copilot on Developers with High vs. Low Project Familiarity” |
| E_T1_HighFam_Time_Ratio | T1 | T1 vs C | O_high_fam_time_ratio | full sample |  | ai_vs_no_ai |  | Table L.2 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on High familiarity merge time ratio. | p. 78 ✓ “Table L.2: Heterogeneous Effect of Copilot on Developers with High vs. Low Project Familiarity” |
| E_T1_Core_Review_Duration | T1 | T1 vs C | O_review_to_merge | Core developers |  | ai_vs_no_ai |  | Table M.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Review to merge duration, for Core developers. | p. 82 ✓ “Table M.3: The Effect of Copilot on Review Duration for Core and Peripheral Developers” |
| E_T1_Peri_Review_Duration | T1 | T1 vs C | O_review_to_merge | Peripheral developers |  | ai_vs_no_ai |  | Table M.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Review to merge duration, for Peripheral developers. | p. 82 ✓ “Table M.3: The Effect of Copilot on Review Duration for Core and Peripheral Developers” |
| E_T1_Peri_Review_Duration_Ratio | T1 | T1 vs C | O_review_to_merge_ratio | full sample |  | ai_vs_no_ai |  | Table M.3 | In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral review to merge ratio. | p. 82 ✓ “Table M.3: The Effect of Copilot on Review Duration for Core and Peripheral Developers” |

## b. The exhibits as printed

### Table 1 (p. 41) — Definitions and Summary Statistics, Project-Month-Level Variables

Cells found on the page: 60/60 (table_cells).

|  | Description | Obs | Mean | Std. | Min | Max |
|---|---|---|---|---|---|---|
| Merged_PR | The number of code contributions (i.e., merged PRs). | 139,329 | 23.65 | 70.59 | 1 | 3956 |
| Merge_time | The average time taken (in hours) to accept a code submission. | 139,329 | 355.63 | 956.50 | 0 | 23810 |
| MergedPR_per_dev | The average number of code contributions per developer. | 139,329 | 3.19 | 6.63 | 1 | 613 |
| Num_devs_with_mergedPR | The number of distinct developers with code contributions. | 139,329 | 6.30 | 13.77 | 1 | 575 |
| Comments_per_mergedPR | The average number of comments per code contribution. | 139,329 | 220.44 | 646.57 | 0 | 17301 |
| Comments_per_dev_per_mergedPR | The average number of comments per developer per code contribution. | 139,329 | 118.19 | 340.95 | 0 | 9757 |
| Num_devs_with_comments_per_mergedPR | The average number of developers who provided comments per code contribution. | 139,329 | 1 | 0.95 | 0 | 7 |
| Reviews | The number of total reviews of core developers. | 139,329 | 24.7 | 85.09 | 1 | 4104 |
| Reviews_per_core | The average number of reviews per core developer. | 139,329 | 3.58 | 7.67 | 1 | 810 |
| Num_core_with_reviews | The number of core developers who reviewed code submissions. | 139,329 | 3.01 | 7.92 | 1 | 186 |
| MergedPR_1D | The number of code submissions accepted within one day. | 139,329 | 14.98 | 47.95 | 0 | 2569 |
| MergedPR_3D | The number of code submissions accepted within three days. | 139,329 | 17.56 | 55.08 | 0 | 2953 |
| MergedPR_10D | The number of code submissions accepted within ten days. | 139,329 | 20.77 | 63.37 | 0 | 3431 |
| Total_issues | The number of total issues. | 139,329 | 35.36 | 114.59 | 0 | 3741 |
| Total_bugs | The number of total bug-related issues. | 139,329 | 3.84 | 18.51 | 0 | 1049 |
| Total_issues_per_PR | The average number of total issues per code contribution. | 139,329 | 1.42 | 2.36 | 0 | 201 |
| Total_bugs_per_PR | The average number of total bug-related issues per code contribution. | 139,329 | 0.14 | 0.59 | 0 | 57 |
| Stars | The monthly increase of stars. | 139,329 | 83.21 | 583.77 | 0 | 67212 |
| Forks | The monthly increase of forks. | 139,329 | 19.58 | 176.45 | 0 | 32300 |
| Core_merged_PR_share | The share of code contributions from core developers. | 118,853 | 0.83 | 0.25 | 0.002 | 1 |
| Peri_merge_time_ratio | The ratio of the average time taken (in hours) to accept a code submission from peripheral developers to the average time taken to accept a code submission from all developers. | 77,888 | 1.56 | 2.56 | 0 | 254.1 |
| Peri_mergedPR_1D_share | The share of code submissions from peripheral developers and accepted within one day. | 66,005 | 0.41 | 0.38 | 0 | 1 |
| Peri_mergedPR_3D_share | The share of code submissions from peripheral developers and accepted within three days. | 68,419 | 0.43 | 0.37 | 0 | 1 |
| Peri_mergedPR_10D_share | The share of code submissions from peripheral developers and accepted within ten days. | 71,447 | 0.46 | 0.37 | 0 | 1 |
| Core_mergedPR_per_dev_ratio | The ratio of the average code contributions per core developer to the average code contributions per developer of both types (peripheral and core). | 118,853 | 1.22 | 0.64 | 0.032 | 38.8 |
| Core_dev_with_mergedPR_share | The share of core developers with code contributions to all developers with code contributions. | 118,853 | 0.76 | 0.29 | 0.005 | 1 |
| Core_new_feature_mergedPR_ratio | The share of new feature related code contributions by core developers relative to total number of new feature related code contributions | 17,257 | 0.43 | 0.34 | 0 | 1 |
| Peri_comment_per_mergedPR_ratio | The ratio of average number of comments per peripheral developers’ merged PR to average number of comments per merged PR. | 77,888 | 0.55 | 0.60 | 0 | 13.09 |
| Peri_comment_dev_per_mergedPR_ratio | The ratio of average number of developers who provided comments per peripheral developers’ merged PR to average number of developers who provided comments per merged PR. | 77,888 | 0.55 | 0.52 | 0 | 2.86 |
| Peri_comment_per_dev_per_mergedPR_ratio | The ratio of average number of comments per developer per peripheral developers’ merged PR to the average number of comments per developer per merged PR. | 77,888 | 0.24 | 0.46 | 0 | 8.62 |

### Table 2 (p. 42) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Project-level Code Contributions | Coordination Time |
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.059*** | 0.080*** |
| ATT of Copilot (SE) | (0.007) | (0.021) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 3 (p. 42) — The Impact of Copilot on Project-Level Code Contributions (Mechanism)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Developer Coding Participation | Individual Code Contributions |
|  | Log (Num_devs_with_mergedPR) | Log (MergedPR_per_dev) |
| ATT of Copilot | 0.034*** | 0.021*** |
| ATT of Copilot (SE) | (0.004) | (0.005) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 4 (p. 42) — The Impact of Copilot on Project-Level Coordination Time (Mechanism)

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Discussion Volume | Developer Discussion Participation | Individual Discussion Intensity |
|  | Log (Comments _per_mergedPR) | Log (Num_devs_with_comments _per_mergedPR) | Log (Comments_per_dev _per_mergedPR) |
| ATT of Copilot | 0.065*** | 0.017*** | 0.059*** |
| ATT of Copilot (SE) | (0.017) | (0.005) | (0.014) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 5 (p. 42) — The Impact of Copilot on Core Developers’ Review Activities

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Total Reviews | Individual Review Productivity | Developer Review Participation |
|  | Log (Reviews) | Log (Reviews_per_core) | Log (Num_core_with_reviews) |
| ATT of Copilot | 0.059*** | 0.016** | 0.036*** |
| ATT of Copilot (SE) | (0.007) | (0.007) | (0.003) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 6 (p. 43) — The Impact of Copilot on Project-Level Timely Merge of Code Contributions

Cells found on the page: 18/18 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Timely Merged PRs (1 Day) | Timely Merged PRs (3 Days) | Timely Merged PRs (10 Days) |
|  | Log (MergedPR_1D) | Log (MergedPR_3D) | Log (MergedPR_10D) |
| ATT of Copilot | 0.035*** | 0.041*** | 0.051*** |
| ATT of Copilot (SE) | (0.009) | (0.009) | (0.008) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 7 (p. 43) — The Impact of Copilot on Project-Level Code Quality

Cells found on the page: 24/24 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Log (Total_issues) | Log (Total_bugs) | Log (Total_issues_per_PR) | Log (Total_bugs_per_PR) | Log (Stars) | Log (Forks) |
| ATT of Copilot | 0.070*** | 0.052* | 0.006 | 0.002 | -0.008 | 0.008 |
| ATT of Copilot (SE) | (0.007) | (0.030) | (0.004) | (0.002) | (0.010) | (0.006) |
| Project FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 8 (p. 43) — Heterogeneous Effect of Copilot on Core versus Peripheral Developers

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Project-level Code Contributions | Coordination Time | Timely Merged PRs (1 Day) | Timely Merged PRs (3 Days) | Timely Merged PRs (10 Days) |
|  | Core_merged_ PR_share | Peri_merge_time_ratio | Peri_mergedPR_1D_share | Peri_mergedPR _3D_share | Peri_mergedPR _10D_share |
| ATT of Copilot | 0.054*** | 0.085** | -0.021*** | -0.024*** | -0.020*** |
| ATT of Copilot (SE) | (0.017) | (0.036) | (0.006) | (0.006) | (0.005) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 6,423 | 4,154 | 3,350 | 3,528 | 3,729 |
| Observations | 118,853 | 77,888 | 66,005 | 68,419 | 71,447 |

*Notes:* Notes: This table is based on a smaller sample than the main sample because this analysis requires at least one merged PR from core or peripheral developers (in order to compute merge time). The sample becomes smaller in columns (3) to (5) due to the exclusion of observations with zero PR merged in that particular time window, which would lead to a value of zero for the denominator. All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 9 (p. 43) — Heterogeneous Effect of Copilot on Core versus Peripheral Developers (Code Contribution Mechanism)

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Developer Coding Participation | Individual Productivity | Expected Benefits (Core to All) |
|  | Core_dev_with_mergedPR_share | Core_mergedPR_per_dev_ratio | Core_new_feature_mergedPR_ratio |
| ATT of Copilot | 0.023*** | 0.031*** | 0.023** |
| ATT of Copilot (SE) | (0.007) | (0.011) | (0.011) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 6,423 | 6,423 | 837 |
| Observations | 118,853 | 118,853 | 17,257 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table 10 (p. 44) — Heterogeneous Effect of Copilot on Core versus Peripheral Developers (Coordination Time Mechanism)

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Discussion Volume | Discussion Participation | Individual Discussion Intensity |
|  | Peri_comment_ per_mergedPR_ratio | Peri_comment_dev_ per_mergedPR_ratio | Peri_comment_ per_dev_per_mergedPR_ratio |
| ATT of Copilot | 0.029*** | 0.026*** | 0.013** |
| ATT of Copilot (SE) | (0.008) | (0.006) | (0.006) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 4,154 | 4,154 | 4,154 |
| Observations | 77,888 | 77,888 | 77,888 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table D.1 (p. 56) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Within-IDE Analysis)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.031*** | 0.055** |
| ATT of Copilot (SE) | (0.012) | (0.027) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 4,462 | 4,462 |
| Observations | 60,659 | 60,659 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table E.1 (p. 58) — Balance Check of Matched Sample

Cells found on the page: 28/28 (table_cells).

| Variable | Treatment Mean | Control Mean | Difference | P-value |
|---|---|---|---|---|
| Log (Merged_PR) | 2.10 | 2.05 | 0.05 | 0.20 |
| Log (Merge_time) | 4.12 | 4.09 | 0.03 | 0.60 |
| Log (Num_devs_with_mergedPR) | 1.32 | 1.29 | 0.03 | 0.13 |
| Log (Push) | 2.96 | 2.91 | 0.05 | 0.33 |
| Log (Release) | 0.28 | 0.27 | 0.01 | 0.79 |
| Log (Open_issue) | 1.13 | 1.11 | 0.02 | 0.68 |
| Log (Closed_issue) | 1.05 | 1.04 | 0.01 | 0.79 |

### Table E.2 (p. 58) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (PSM and DID)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.172*** | 0.148*** |
| ATT of Copilot (SE) | (0.027) | (0.043) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 2,122 | 2,122 |
| Observations | 42,251 | 42,251 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table E.3 (p. 60) — Pre-trend Test for PSM and DID Analysis

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | PSM and DID | PSM and DID |
|  | Log (Merged_PR) | Log (Merge_time) |
| Copilot×Pre4m | -0.033 | 0.037 |
| Copilot×Pre4m (SE) | (0.034) | (0.088) |
| Copilot×Pre3m | -0.020 | 0.094 |
| Copilot×Pre3m (SE) | (0.038) | (0.090) |
| Copilot×Pre2m | -0.050 | 0.089 |
| Copilot×Pre2m (SE) | (0.041) | (0.094) |
| Copilot×Pre1m | -0.031 | 0.100 |
| Copilot×Pre1m (SE) | (0.041) | (0.094) |
| Copilot×Post0m | 0.036 | 0.165* |
| Copilot×Post0m (SE) | (0.044) | (0.098) |
| Copilot×Post1m | 0.068 | 0.100 |
| Copilot×Post1m (SE) | (0.046) | (0.101) |
| Copilot×Post2m | 0.097** | 0.090 |
| Copilot×Post2m (SE) | (0.047) | (0.100) |
| Copilot×Post3m | 0.042 | 0.237** |
| Copilot×Post3m (SE) | (0.046) | (0.116) |
| Copilot×Post4m | 0.159*** | 0.325*** |
| Copilot×Post4m (SE) | (0.047) | (0.100) |
| Copilot×Post5m+ | 0.175*** | 0.257*** |
| Copilot×Post5m+ (SE) | (0.042) | (0.075) |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table F.1 (p. 63) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Instrumental Variable Analysis)

Cells found on the page: 13/13 (table_cells).

|  | First-stage: (1) Copilot Use | Second-stage: (2) Log (merged_PR) | (3) Log (merge_time) |
|---|---|---|---|
| Early Copilot Adopter Exposure | 0.091*** |  |  |
| Early Copilot Adopter Exposure (SE) | (0.006) |  |  |
| ATT of Copilot |  | 0.070*** | 0.086** |
| ATT of Copilot (SE) |  | (0.017) | (0.038) |
| F-statistics | 268.36 |  |  |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 2,493 | 2,493 | 2,493 |
| Observations | 37,380 | 37,380 | 37,380 |

*Notes:* Robust standard errors clustered at project-month level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.1 (p. 64) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Refined Sample)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.062*** | 0.080*** |
| ATT of Copilot (SE) | (0.007) | (0.022) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,369 | 7,369 |
| Observations | 135,731 | 135,731 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.2 (p. 65) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Outlier Removal)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.060*** | 0.074*** |
| ATT of Copilot (SE) | (0.008) | (0.022) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,557 | 7,557 |
| Observations | 138,123 | 138,123 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.3 (p. 65) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Non-AI Topic Projects)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.057*** | 0.088*** |
| ATT of Copilot (SE) | (0.008) | (0.021) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 6,668 | 6,668 |
| Observations | 121,366 | 121,366 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. Please refer to Table 1 for detailed definitions of the dependent variables used in this table. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.4.1 (p. 66) — The Impact of Copilot on Project-Level Code Contributions (Alternative Measures of Code Contributions)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | GSCM Main Sample | GSCM Main Sample |
|  | Log (Submitted PRs) | Log (Commits) |
| ATT of Copilot | 0.075*** | 0.107*** |
| ATT of Copilot (SE) | (0.009) | (0.014) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.4.2 (p. 66) — The Impact of Copilot on Project-Level Coordination Time (Alternative Measures of Coordination Time)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | GSCM Main Sample | GSCM Main Sample |
|  | Log (Merge time in days) | Log (Merge time in minutes) |
| ATT of Copilot | 0.049*** | 0.101*** |
| ATT of Copilot (SE) | (0.016) | (0.032) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.5 (p. 67) — The Impact of Copilot on Project-Level Coordination Time with Code Submission

Cells found on the page: 36/36 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | GSCM Main Analysis | GSCM Within-IDE Analysis | GSCM Refined Sample | GSCM Outlier Removal | GSCM Non-AI Topic | PSM and DID Single Treatment Turn-on Time |
|  | Log (Merge_time) | Log (Merge_time) | Log (Merge_time) | Log (Merge_time) | Log (Merge_time) | Log (Merge_time) |
| ATT of Copilot | 0.079*** | 0.055** | 0.077*** | 0.072*** | 0.087*** | 0.147*** |
| ATT of Copilot (SE) | (0.023) | (0.028) | (0.021) | (0.023) | (0.021) | (0.044) |
| Log (Open_PR) | 0.031 | 0.041 | 0.054* | 0.021 | 0.028 | 0.057 |
| Log (Open_PR) (SE) | (0.029) | (0.041) | (0.031) | (0.032) | (0.032) | (0.037) |
| Project FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes | Yes |
| # of projects | 7,637 | 4,462 | 7,369 | 7,557 | 6,668 | 2,122 |
| Observations | 139,329 | 60,659 | 135,731 | 138,123 | 121,366 | 42,251 |

*Notes:* Notes: Open_PR refers to the total number of cumulative submitted PRs till the focal month and is added to the regressions to control for the effect of workload. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.6 (p. 67) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Two-way Fixed Effects with Full Sample)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | TWFE Project-level Code Contributions | TWFE Coordination Time |
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.029*** | 0.036** |
| ATT of Copilot (SE) | (0.008) | (0.018) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 9,244 | 9,244 |
| Observations | 140,084 | 140,084 |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.7 (p. 68) — The Impact of Copilot on Project-Level Code Contributions and Coordination Time (Expanded Sample that Includes Projects with Two Developers)

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | GSCM Expanded Sample Project-level Code Contributions | GSCM Expanded Sample Coordination Time |
|  | Log (Merged_PR) | Log (Merge_time) |
| ATT of Copilot | 0.013** | 0.083*** |
| ATT of Copilot (SE) | (0.006) | (0.015) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 12,512 | 12,512 |
| Observations | 240,433 | 240,433 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table G.8 (p. 68) — The Impact of Copilot on Project-Level Code Contributions (Expanded Sample that Includes Project-month Observations with Zero Merged PR)

Cells found on the page: 4/4 (table_cells).

|  | Log (Merged_PR) |
|---|---|
| ATT of Copilot | 0.066*** |
| ATT of Copilot (SE) | (0.006) |
| Project FE | Yes |
| Month FE | Yes |
| # of projects | 8,965 |
| Observations | 206,897 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table H.1 (p. 69) — How Developer Coding Participation and Individual Productivity are Correlated with Project-Level Code Contributions

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Log (Merged_PR) | Log (Merged_PR) |
| Log (Num_devs_with_mergedPR) | 1.213*** |  |
| Log (Num_devs_with_mergedPR) (SE) | (0.006) |  |
| Log (MergedPR_per_dev) |  | 1.173*** |
| Log (MergedPR_per_dev) (SE) |  | (0.006) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table H.2 (p. 69) — How Code Discussion is Correlated with Project-Level Coordination Time

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Log (Merge_time) | Log (Merge_time) | Log (Merge_time) |
| Log (Comment_per_mergedPR) | 0.059*** |  |  |
| Log (Comment_per_mergedPR) (SE) | (0.004) |  |  |
| Log (Num_devs_with_comments_per_mergedPR) |  | 0.259*** |  |
| Log (Num_devs_with_comments_per_mergedPR) (SE) |  | (0.016) |  |
| Log (Comments_per_dev_per_mergedPR) |  |  | 0.063*** |
| Log (Comments_per_dev_per_mergedPR) (SE) |  |  | (0.004) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table H.3 (p. 69) — How Project-Level Code Contributions and Coordination Time are Correlated with Project-Level Timely Merge of Code Contributions

Cells found on the page: 30/30 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
|  | Log (MergedPR_1D) | Log (MergedPR_1D) | Log (MergedPR_3D) | Log (MergedPR_3D) | Log (MergedPR_10D) | Log (MergedPR_10D) |
| Log (Merge_time) | -0.152*** |  | -0.144*** |  | -0.119*** |  |
| Log (Merge_time) (SE) | (0.002) |  | (0.002) |  | (0.002) |  |
| Log (Merged_PR) |  | 1.027*** |  | 1.058*** |  | 1.069*** |
| Log (Merged_PR) (SE) |  | (0.003) |  | (0.002) |  | (0.002) |
| Project FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes | Yes |
| # of projects | 7,637 | 7,637 | 7,637 | 7,637 | 7,637 | 7,637 |
| Observations | 139,329 | 139,329 | 139,329 | 139,329 | 139,329 | 139,329 |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table I.1 (p. 71) — The Impact of Copilot on Project-Level Code Discussion Content Per Merged PR

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Entropy_score_per_mergedPR | Topics_count_per_mergedPR |
| ATT of Copilot | 0.017** | 0.029** |
| ATT of Copilot (SE) | (0.007) | (0.014) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 4,009 | 4,009 |
| Observations | 78,636 | 78,636 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table I.2 (p. 71) — The Effect of Copilot on Discussion Cycles per Merged PR

Cells found on the page: 4/4 (table_cells).

|  | (1) |
|---|---|
|  | Log (discussion_cycles_per_mergedPR) |
| ATT of Copilot | 0.011** |
| ATT of Copilot (SE) | (0.005) |
| Project FE | Yes |
| Month FE | Yes |
| # of projects | 7,637 |
| Observations | 139,329 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table J.1 (p. 73) — The Impact of Copilot on Simple Projects

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Project-level Code Contributions | Coordination Time | Timely Project Outputs (1 Day) | Timely Project Outputs (3 Days) | Timely Project Outputs (10 Days) |
|  | Log (Merged_PR) | Log (Merge_time) | Log (MergedPR_1D) | Log (MergedPR_3D) | Log (MergedPR_10D) |
| ATT of Copilot | 0.046*** | 0.082** | 0.025** | 0.029*** | 0.039*** |
| ATT of Copilot (SE) | (0.011) | (0.032) | (0.012) | (0.011) | (0.011) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 3,591 | 3,591 | 3,591 | 3,591 | 3,591 |
| Observations | 54,404 | 54,404 | 54,404 | 54,404 | 54,404 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table J.2 (p. 73) — The Impact of Copilot on Complex Projects

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Project-level Code Contributions | Coordination Time | Timely Project Outputs (1 Day) | Timely Project Outputs (3 Days) | Timely Project Outputs (10 Days) |
|  | Log (Merged_PR) | Log (Merge_time) | Log (MergedPR_1D) | Log (MergedPR_3D) | Log (MergedPR_10D) |
| ATT of Copilot | 0.086*** | 0.068** | 0.065*** | 0.071*** | 0.079*** |
| ATT of Copilot (SE) | (0.012) | (0.029) | (0.014) | (0.013) | (0.014) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 4,046 | 4,046 | 4,046 | 4,046 | 4,046 |
| Observations | 78,706 | 78,706 | 78,706 | 78,706 | 78,706 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table J.3 (p. 73) — The Impact of Copilot on Project Complexity (PSM and DID)

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Project-level Code Contributions | Coordination Time |
|  | Log (Merged_PR) | Log (Merge_time) |
| Copilot | 0.142*** | 0.150*** |
| Copilot (SE) | (0.034) | (0.057) |
| Copilot*Complexity | 0.059 | -0.003 |
| Copilot*Complexity (SE) | (0.039) | (0.063) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 2,122 | 2,122 |
| Observations | 42,251 | 42,251 |

*Notes:* Notes: Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table K.1 (p. 75) — The Effect of Copilot on Core Developers (Absolute Changes)

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Project-level Code Contributions | Coordination Time | Timely Merged PRs (1 Day) | Timely Merged PRs (3 Days) | Timely Merged PRs (10 Days) |
|  | Log (Core_ merged_PR) | Log (Core_ merge_time) | Log (Core_ mergedPR_1D) | Log (Core_ mergedPR_3D) | Log (Core_ mergedPR_10D) |
| ATT of Copilot | 0.061*** | 0.067*** | 0.044*** | 0.048*** | 0.058*** |
| ATT of Copilot (SE) | (0.008) | (0.023) | (0.011) | (0.010) | (0.010) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 6,423 | 6,423 | 6,423 | 6,423 | 6,423 |
| Observations | 118,853 | 118,853 | 118,853 | 118,853 | 118,853 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table K.2 (p. 75) — The Effect of Copilot on Peripheral Developers (Absolute Changes)

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Project-level Code Contributions | Coordination Time | Timely Merged PRs (1 Day) | Timely Merged PRs (3 Days) | Timely Merged PRs (10 Days) |
|  | Log (Peri_ merged_PR) | Log (Peri_ merge_time) | Log (Peri_ mergedPR_1D) | Log (Peri_ mergedPR_3D) | Log (Peri_ mergedPR_10D) |
| ATT of Copilot | 0.054*** | 0.053* | 0.023** | 0.024** | 0.036*** |
| ATT of Copilot (SE) | (0.008) | (0.028) | (0.010) | (0.012) | (0.010) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 4,154 | 4,154 | 4,154 | 4,154 | 4,154 |
| Observations | 77,888 | 77,888 | 77,888 | 77,888 | 77,888 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table K.3 (p. 76) — The Effect of Copilot on Core Developers (Absolute Changes, Mechanism Analyses)

Cells found on the page: 20/20 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Coding Participation | Individual Code Contributions | Discussion Volume | Discussion Participation | Individual Discussion Intensity |
|  | Log (Num_core_with_mergedPR) | Log (MergedPR_per_core) | Log (Comment_per_mergedPR) | Log (Num_dev_with_ comments_per_mergedPR) | Log (Comments _per_dev_per_mergedPR) |
| ATT of Copilot | 0.055*** | 0.056*** | 0.041** | 0.016*** | 0.036** |
| ATT of Copilot (SE) | (0.007) | (0.011) | (0.019) | (0.005) | (0.017) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 6,423 | 6,423 | 6,423 | 6,423 | 6,423 |
| Observations | 118,853 | 118,853 | 118,853 | 118,853 | 118,853 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table K.4 (p. 76) — The Effect of Copilot on Peripheral Developers (Absolute Changes, Mechanism Analyses)

Cells found on the page: 20/20 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
|  | Coding Participation | Individual Code Contributions | Discussion Volume | Discussion Participation | Individual Discussion Intensity |
|  | Log (Num_peri_with_mergedPR) | Log (MergedPR_per_peri) | Log (Comment_per_mergedPR) | Log (Num_dev_with_ comments_per_mergedPR) | Log (Comments _per_dev_per_mergedPR) |
| ATT of Copilot | 0.028*** | 0.022*** | 0.126*** | 0.023*** | 0.114*** |
| ATT of Copilot (SE) | (0.005) | (0.006) | (0.033) | (0.007) | (0.026) |
| Project FE | Yes | Yes | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes | Yes | Yes |
| # of projects | 4,154 | 4,154 | 4,154 | 4,154 | 4,154 |
| Observations | 77,888 | 77,888 | 77,888 | 77,888 | 77,888 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table K.5 (p. 77) — The Effect of Copilot on New and Existing Peripheral Developers Participation

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | New_dev_with_mergedPR_pct | Log (nums_new_dev_with_mergedPR) |
| ATT of Copilot | 0.039*** | 0.094*** |
| ATT of Copilot (SE) | (0.003) | (0.007) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 3,584 | 3,584 |
| Observations | 84,807 | 84,807 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table L.1 (p. 78) — Comparison between Core and Peripheral Developers on their Project Familiarity, Measured by Project Working Tenure

Cells found on the page: 4/4 (table_cells).

| Variable | Core Developers | Peripheral Developers | Mean diff | p-value |
|---|---|---|---|---|
| Avg_tenure | 6.98 | 1.64 | 5.34 | 0.00 |

*Notes:* Notes: The table is based on the same sample as the one used in our main analyses in the paper.

### Table L.2 (p. 79) — Heterogeneous Effect of Copilot on Developers with High vs. Low Project Familiarity

Cells found on the page: 8/8 (table_cells).

|  | (1) | (2) |
|---|---|---|
|  | Project-level Code Contributions | Overall Coordination Time |
|  | Ratio of merged PR | Ratio of merge time |
| ATT of Copilot | 0.024*** | -0.052*** |
| ATT of Copilot (SE) | (0.004) | (0.009) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 6,171 | 6,171 |
| Observations | 87,048 | 87,048 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table L.3 (p. 80) — Comparison between Core and Peripheral Developers on their Received Comment

Cells found on the page: 4/4 (table_cells).

| Variable | Core Developers | Peripheral Developers | Mean diff | p-value |
|---|---|---|---|---|
| Context_comment_pct | 0.087 | 0.204 | -0.117 | 0.00 |

### Table M.1 (p. 82) — Comparison between Core and Peripheral Developers

Cells found on the page: 8/8 (table_cells).

| Variable | Core Developers | Peripheral Developers | Mean diff | p-value |
|---|---|---|---|---|
| % of expert developers | 0.68 | 0.67 | 0.01 | 0.15 |
| % of Copilot users | 0.20 | 0.30 | -0.10 | 0.00 |

*Notes:* Notes: The table is based on the same sample as the one used in our main analyses in the paper.

### Table M.2 (p. 82) — The Effect of Copilot on Peripheral Developers’ Code Contributions

Cells found on the page: 16/16 (table_cells).

|  | (1) Log (Peri_merged_PR) | (2) Peri_merged_PR_share |
|---|---|---|
| ATT of Copilot | 0.081*** | -0.022*** |
| ATT of Copilot (SE) | (0.018) | (0.007) |
| Log (avg_core_merge_time_lag) | -0.009** | -0.006*** |
| Log (avg_core_merge_time_lag) (SE) | (0.004) | (0.002) |
| Log (avg_peri_merge_time_lag) | -0.0002 | 0.004** |
| Log (avg_peri_merge_time_lag) (SE) | (0.004) | (0.002) |
| Project FE | Yes | Yes |
| Month FE | Yes | Yes |
| # of projects | 4,154 | 4,154 |
| Observations | 77,888 | 77,888 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Table M.3 (p. 83) — The Effect of Copilot on Review Duration for Core and Peripheral Developers

Cells found on the page: 12/12 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
|  | Core Developers’ Review Duration | Peripheral Developers’ Review Duration | Peripheral Developers’ Review Duration Relative to Core Developers |
|  | Log (Core_review_to_merge) | Log (Peri_review_to_merge) | Peri_review_to_merge_ratio |
| ATT of Copilot | 0.074*** | 0.115*** | 0.049*** |
| ATT of Copilot (SE) | (0.015) | (0.014) | (0.016) |
| Project FE | Yes | Yes | Yes |
| Month FE | Yes | Yes | Yes |
| # of projects | 6,423 | 4,154 | 4,154 |
| Observations | 118,853 | 77,888 | 77,888 |

*Notes:* Notes: All estimations are based on the GSCM method. Robust standard errors clustered at project level in parentheses. *** p<0.01, ** p<0.05, * p<0.1.

### Figure 1 (p. 44) — Figure 1: Open-Source Software Development Process



### Figure B.1 (p. 50) — Figure B.1: Pre-trend test (TOST) of logged merged_PR



### Figure B.2 (p. 50) — Figure B.2: Pre-trend test (TOST) of logged merge_time



### Figure B.3 (p. 51) — Figure B.3: Pre-trend test (TOST) of logged merged_PR_1D



### Figure B.4 (p. 51) — Figure B.4: Pre-trend test (TOST) of logged merged_PR_3D



### Figure B.5 (p. 51) — Figure B.5: Pre-trend test (TOST) of logged merged_PR_10D



### Figure C.1 (p. 53) — Figure C.1 Placebo Equivalence Test of logged merged_PR



### Figure C.2 (p. 53) — Figure C.2: Placebo Equivalence Test of logged merge_time



### Figure C.3 (p. 53) — Figure C.3: Placebo Equivalence Test of logged merged_PR_1D



### Figure C.4 (p. 54) — Figure C.4: Placebo Equivalence Test of logged merged_PR_3D



### Figure C.5 (p. 54) — Figure C.5: Placebo Equivalence Test of logged merged_PR_10D



### Numbers stated in the text

- p. 1 ✓ “Using GitHub's proprietary Copilot usage data, combined with public OSS project data obtained from GitHub, we find that Copilot use increases project-level code contributions by 5.9%.” — increase in project-level code contributions
- p. 1 ✓ “This gain is accompanied by a 3.4% increase in developer coding participation and a 2.1% increase in individual code contributions.” — increases in participation and individual code contributions
- p. 1 ✓ “However, Copilot use is also associated with an 8% increase in coordination time and more code discussions.” — increase in coordination time
- p. 2 ✓ “Recent estimates suggest the demand side value derived from its widespread adoption is approximately $8.8 trillion (Hoffmann et al. 2024).” — demand side value of OSS
- p. 4 ✓ “Our empirical results show that the use of GitHub Copilot is associated with a 5.9% increase in the number of project-level code contributions but also an 8% increase in coordination time.” — increases in code contributions and coordination time
- p. 7 ✓ “For example, Peng et al. (2023) find that GitHub Copilot enables individual developers to implement an HTTP server 55.8% faster than those not using the tool.” — increase in developer speed
- p. 17 ✓ “These criteria result in a sample of 9,244 projects.” — initial sample size
- p. 17 ✓ “In total, our sample includes 5,687 projects in the treatment group and 3,557 projects in the control group.” — sample sizes of treatment and control groups before restrictions
- p. 17 ✓ “The final sample includes 7,637 projects, with 4,491 in the treatment group and 3,146 in the control group.” — final sample sizes for analysis
- p. 21 ✓ “More specifically, as shown in column (1), following Copilot use, the number of merged PRs of active projects increased by 5.9%.” — increase in merged PRs
- p. 22 ✓ “It shows that following the use of Copilot, the average time required to merge a single PR increased by 8% on average.” — increase in average time to merge a PR
- p. 23 ✓ “The results, shown in column (1) of Table 3, indicate that Copilot increased the number of developers whose PRs have been merged by 3.4%.” — increase in developer coding participation
- p. 24 ✓ “As shown in column (2) of Table 3, Copilot use is associated with a 2.1% increase in average number of merged PRs per developer in active projects.” — increase in individual code contributions
- p. 24 ✓ “As shown in column (1) of Table 4, Copilot use is associated with a 6.5% increase in code discussion volume per merged PR.” — increase in code discussion volume
- p. 25 ✓ “Column (2) of Table 4 presents the results, showing a significant 1.7% increase in code discussion participation.” — increase in code discussion participation
- p. 25 ✓ “As shown in column (3) of Table 4, projects using Copilot show a 5.9% increase in code discussion intensity per developer.” — increase in code discussion intensity
- p. 27 ✓ “The results presented in Table 6 indicate that Copilot use is associated with a 3.5% increase in PRs merged within one day, a 4.1% increase in PRs merged within three days, and a 5.1% increase in PRs merged within ten days.” — increases in timely merged PRs
- p. 29 ✓ “As shown in column (1) in Table 8, the proportion of merged PRs from core developers significantly increased by 0.054 or 6.5%9.” — increase in proportion of merged PRs by core developers
- p. 29 ✓ “The mean proportion of merged PRs by core developers to the total number of merged PRs, as reported in Table 1, is 0.83.” — mean proportion of core developers' merged PRs
- p. 29 ✓ “This proportion increased by 0.054, representing a 6.5% increase.” — percentage increase for core developers' merged PRs
- p. 29 ✓ “Additionally, as shown in column (2), peripheral developers experienced an increase of 0.085 or 5.4%10 in their relative average merge time.” — increase in relative average merge time for peripheral developers
- p. 29 ✓ “The mean ratio of the average time taken to merge a PR submitted by peripheral developers to the average time taken to merge a PR submitted by all types of developers, as reported in Table 1, is 1.56.” — mean ratio of merge time for peripheral developers
- p. 29 ✓ “This ratio increases by 0.085, representing a 5.4% increase.” — percentage increase in merge time ratio for peripheral developers
- p. 55 ✓ “This analysis includes 3,215 projects in the treatment group and 1,247 projects in the control group, a total of 4,462 projects.” — sample sizes for within-IDE analysis
- p. 57 ✓ “Following this matching process between projects where Copilot was used and those that Copilot was not used, we arrive at a dataset comprising 2,122 projects, consisting of 1,061 treatments and 1,061 controls.” — matched dataset sample size
- p. 61 ✓ “The first stage shows a significantly positive relationship between the instrumental variable and Copilot use, with an F-statistic of 268.36, indicating strong instrument relevance.” — F-statistic for instrument relevance
- p. 64 ✓ “Approximately 3.5% of the selected projects in our main analysis have developers involved in both groups.” — percentage of projects with cross-group developer overlap
- p. 70 ✓ “Based on these criteria, we identify 10 as the optimal number of topics, balancing topic distinctiveness and coherence.” — optimal number of topics identified by LDA
- p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” — impact of Copilot on core developers
- p. 74 ✓ “In contrast, peripheral developers experienced a 5.4% increase in project-level code contributions and a 5.3% increase in coordination time.” — impact of Copilot on code contributions and coordination time for peripheral developers
- p. 74 ✓ “Their timely integrated code contributions increased by 2.3%, 2.4%, and 3.6% within one, three, and ten days, respectively.” — impact of Copilot on timely integrated code contributions for peripheral developers
- p. 75 ✓ “developer coding participation, a 5.6% increase in individual code contributions, and increases of 4.1%, 1.6%, and 3.6% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively” — impact of Copilot on core developers' participation, contributions, and discussions
- p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” — impact of Copilot on peripheral developers' participation, contributions, and discussions

## c. The estimates mapped to the estimands

### E_T1_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_PR_main | main | Table 2, col (1) Log (Merged_PR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 23.65 |  | 4491 |  |  | 139329 | 0.059*** | 0.059 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.059*** \| 0.080***” | p. 21 ✓ “More specifically, as shown in column (1), following Copilot use, the number of merged PRs of active projects increased by 5.9%.” |

*Why est_T1_PR_main is the main estimate:* Main specification for this estimand.

### E_T1_Time — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Time_main | main | Table 2, col (2) Log (Merge_time), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 355.63 |  | 4491 |  |  | 139329 | 0.080*** | 0.08 | regression_coefficient | log_points | 0.021 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.059*** \| 0.080***” | p. 22 ✓ “It shows that following the use of Copilot, the average time required to merge a single PR increased by 8% on average.” |
| est_T1_Time_robustness | robustness | Table G.5, col (1) GSCM Main Analysis Log (Merge_time), row ATT of Copilot | GSCM model adding Log (Open_PR) as control | 3146 | 355.63 |  | 4491 |  |  | 139329 | 0.079*** | 0.079 | regression_coefficient | log_points | 0.023 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.079*** \| 0.055** \| 0.077*** \| 0.072*** \| 0.087*** \| 0.147***” |  |

*Why est_T1_Time_main is the main estimate:* Main specification for this estimand.

### E_T1_Devs — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Devs | main | Table 3, col (1) Log (Num_devs_with_mergedPR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 6.3 |  | 4491 |  |  | 139329 | 0.034*** | 0.034 | regression_coefficient | log_points | 0.004 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.034*** \| 0.021***” | p. 23 ✓ “The results, shown in column (1) of Table 3, indicate that Copilot increased the number of developers whose PRs have been merged by 3.4%.” |

*Why est_T1_Devs is the main estimate:* Main specification for this estimand.

### E_T1_PR_per_dev — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_PR_per_dev | main | Table 3, col (2) Log (MergedPR_per_dev), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 3.19 |  | 4491 |  |  | 139329 | 0.021*** | 0.021 | regression_coefficient | log_points | 0.005 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.034*** \| 0.021***” | p. 24 ✓ “As shown in column (2) of Table 3, Copilot use is associated with a 2.1% increase in average number of merged PRs per developer in active projects.” |

*Why est_T1_PR_per_dev is the main estimate:* Main specification for this estimand.

### E_T1_Comments — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Comments | main | Table 4, col (1) Log (Comments _per_mergedPR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 220.44 |  | 4491 |  |  | 139329 | 0.065*** | 0.065 | regression_coefficient | log_points | 0.017 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.065*** \| 0.017*** \| 0.059***” | p. 24 ✓ “As shown in column (1) of Table 4, Copilot use is associated with a 6.5% increase in code discussion volume per merged PR.” |

*Why est_T1_Comments is the main estimate:* Main specification for this estimand.

### E_T1_Devs_Comment — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Devs_Comment | main | Table 4, col (2) Log (Num_devs_with_comments _per_mergedPR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 1.0 |  | 4491 |  |  | 139329 | 0.017*** | 0.017 | regression_coefficient | log_points | 0.005 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.065*** \| 0.017*** \| 0.059***” | p. 25 ✓ “Column (2) of Table 4 presents the results, showing a significant 1.7% increase in code discussion participation.” |

*Why est_T1_Devs_Comment is the main estimate:* Main specification for this estimand.

### E_T1_Comments_Intensity — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Comments_Intensity | main | Table 4, col (3) Log (Comments_per_dev _per_mergedPR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 118.19 |  | 4491 |  |  | 139329 | 0.059*** | 0.059 | regression_coefficient | log_points | 0.014 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.065*** \| 0.017*** \| 0.059***” | p. 25 ✓ “As shown in column (3) of Table 4, projects using Copilot show a 5.9% increase in code discussion intensity per developer.” |

*Why est_T1_Comments_Intensity is the main estimate:* Main specification for this estimand.

### E_T1_Reviews — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total reviews.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Reviews | main | Table 5, col (1) Log (Reviews), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 24.7 |  | 4491 |  |  | 139329 | 0.059*** | 0.059 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.059*** \| 0.016** \| 0.036***” |  |

*Why est_T1_Reviews is the main estimate:* Main specification for this estimand.

### E_T1_Reviews_per_core — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual review productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Reviews_per_core | main | Table 5, col (2) Log (Reviews_per_core), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 3.58 |  | 4491 |  |  | 139329 | 0.016** | 0.016 | regression_coefficient | log_points | 0.007 |  |  | ** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.059*** \| 0.016** \| 0.036***” |  |

*Why est_T1_Reviews_per_core is the main estimate:* Main specification for this estimand.

### E_T1_Core_with_reviews — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer review participation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Core_with_reviews | main | Table 5, col (3) Log (Num_core_with_reviews), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 3.01 |  | 4491 |  |  | 139329 | 0.036*** | 0.036 | regression_coefficient | log_points | 0.003 |  |  | *** |  | project level | p. 42 ✓ “ATT of Copilot \| 0.059*** \| 0.016** \| 0.036***” |  |

*Why est_T1_Core_with_reviews is the main estimate:* Main specification for this estimand.

### E_T1_PR_1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_PR_1D | main | Table 6, col (1) Log (MergedPR_1D), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 14.98 |  | 4491 |  |  | 139329 | 0.035*** | 0.035 | regression_coefficient | log_points | 0.009 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.035*** \| 0.041*** \| 0.051***” | p. 27 ✓ “The results presented in Table 6 indicate that Copilot use is associated with a 3.5% increase in PRs merged within one day, a 4.1% increase in PRs merged within three days, and a 5.1% increase in PRs merged within ten days.” |

*Why est_T1_PR_1D is the main estimate:* Main specification for this estimand.

### E_T1_PR_3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_PR_3D | main | Table 6, col (2) Log (MergedPR_3D), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 17.56 |  | 4491 |  |  | 139329 | 0.041*** | 0.041 | regression_coefficient | log_points | 0.009 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.035*** \| 0.041*** \| 0.051***” | p. 27 ✓ “The results presented in Table 6 indicate that Copilot use is associated with a 3.5% increase in PRs merged within one day, a 4.1% increase in PRs merged within three days, and a 5.1% increase in PRs merged within ten days.” |

*Why est_T1_PR_3D is the main estimate:* Main specification for this estimand.

### E_T1_PR_10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_PR_10D | main | Table 6, col (3) Log (MergedPR_10D), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 20.77 |  | 4491 |  |  | 139329 | 0.051*** | 0.051 | regression_coefficient | log_points | 0.008 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.035*** \| 0.041*** \| 0.051***” | p. 27 ✓ “The results presented in Table 6 indicate that Copilot use is associated with a 3.5% increase in PRs merged within one day, a 4.1% increase in PRs merged within three days, and a 5.1% increase in PRs merged within ten days.” |

*Why est_T1_PR_10D is the main estimate:* Main specification for this estimand.

### E_T1_Issues — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Issues | main | Table 7, col (1) Log (Total_issues), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 35.36 |  | 4491 |  |  | 139329 | 0.070*** | 0.07 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Issues is the main estimate:* Main specification for this estimand.

### E_T1_Bugs — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total bugs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Bugs | main | Table 7, col (2) Log (Total_bugs), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 3.84 |  | 4491 |  |  | 139329 | 0.052* | 0.052 | regression_coefficient | log_points | 0.03 |  |  | * |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Bugs is the main estimate:* Main specification for this estimand.

### E_T1_Issues_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total issues per PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Issues_PR | main | Table 7, col (3) Log (Total_issues_per_PR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 1.42 |  | 4491 |  |  | 139329 | 0.006 | 0.006 | regression_coefficient | log_points | 0.004 |  |  |  |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Issues_PR is the main estimate:* Main specification for this estimand.

### E_T1_Bugs_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Total bugs per PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Bugs_PR | main | Table 7, col (4) Log (Total_bugs_per_PR), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.14 |  | 4491 |  |  | 139329 | 0.002 | 0.002 | regression_coefficient | log_points | 0.002 |  |  |  |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Bugs_PR is the main estimate:* Main specification for this estimand.

### E_T1_Stars — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Stars | main | Table 7, col (5) Log (Stars), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 83.21 |  | 4491 |  |  | 139329 | -0.008 | -0.008 | regression_coefficient | log_points | 0.01 |  |  |  |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Stars is the main estimate:* Main specification for this estimand.

### E_T1_Forks — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Forks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Forks | main | Table 7, col (6) Log (Forks), row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 19.58 |  | 4491 |  |  | 139329 | 0.008 | 0.008 | regression_coefficient | log_points | 0.006 |  |  |  |  | project level | p. 43 ✓ “ATT of Copilot \| 0.070*** \| 0.052* \| 0.006 \| 0.002 \| -0.008 \| 0.008” |  |

*Why est_T1_Forks is the main estimate:* Main specification for this estimand.

### E_T1_Core_share — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core developer PR share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Core_share | main | Table 8, col (1) Core_merged_ PR_share, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.83 |  | 4491 |  |  | 118853 | 0.054*** | 0.054 | regression_coefficient | share | 0.017 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.054*** \| 0.085** \| -0.021*** \| -0.024*** \| -0.020***” | p. 29 ✓ “As shown in column (1) in Table 8, the proportion of merged PRs from core developers significantly increased by 0.054 or 6.5%9.” |

*Why est_T1_Core_share is the main estimate:* Main specification for this estimand.

### E_T1_Peri_time_ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral merge time ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_time_ratio | main | Table 8, col (2) Peri_merge_time_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 1.56 |  | 4491 |  |  | 77888 | 0.085** | 0.085 | regression_coefficient | ratio | 0.036 |  |  | ** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.054*** \| 0.085** \| -0.021*** \| -0.024*** \| -0.020***” | p. 29 ✓ “Additionally, as shown in column (2), peripheral developers experienced an increase of 0.085 or 5.4%10 in their relative average merge time.” |

*Why est_T1_Peri_time_ratio is the main estimate:* Main specification for this estimand.

### E_T1_Peri_PR_1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 1D share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_PR_1D | main | Table 8, col (3) Peri_mergedPR_1D_share, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.41 |  | 4491 |  |  | 66005 | -0.021*** | -0.021 | regression_coefficient | share | 0.006 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.054*** \| 0.085** \| -0.021*** \| -0.024*** \| -0.020***” |  |

*Why est_T1_Peri_PR_1D is the main estimate:* Main specification for this estimand.

### E_T1_Peri_PR_3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 3D share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_PR_3D | main | Table 8, col (4) Peri_mergedPR _3D_share, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.43 |  | 4491 |  |  | 68419 | -0.024*** | -0.024 | regression_coefficient | share | 0.006 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.054*** \| 0.085** \| -0.021*** \| -0.024*** \| -0.020***” |  |

*Why est_T1_Peri_PR_3D is the main estimate:* Main specification for this estimand.

### E_T1_Peri_PR_10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral timely merge 10D share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_PR_10D | main | Table 8, col (5) Peri_mergedPR _10D_share, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.46 |  | 4491 |  |  | 71447 | -0.020*** | -0.02 | regression_coefficient | share | 0.005 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.054*** \| 0.085** \| -0.021*** \| -0.024*** \| -0.020***” |  |

*Why est_T1_Peri_PR_10D is the main estimate:* Main specification for this estimand.

### E_T1_Core_dev_share — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core developer participation share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Core_dev_share | main | Table 9, col (1) Core_dev_with_mergedPR_share, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.76 |  | 4491 |  |  | 118853 | 0.023*** | 0.023 | regression_coefficient | share | 0.007 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.023*** \| 0.031*** \| 0.023**” |  |

*Why est_T1_Core_dev_share is the main estimate:* Main specification for this estimand.

### E_T1_Core_PR_ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core relative productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Core_PR_ratio | main | Table 9, col (2) Core_mergedPR_per_dev_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 1.22 |  | 4491 |  |  | 118853 | 0.031*** | 0.031 | regression_coefficient | ratio | 0.011 |  |  | *** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.023*** \| 0.031*** \| 0.023**” |  |

*Why est_T1_Core_PR_ratio is the main estimate:* Main specification for this estimand.

### E_T1_Core_feature — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Core feature contribution share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Core_feature | main | Table 9, col (3) Core_new_feature_mergedPR_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.43 |  | 4491 |  |  | 17257 | 0.023** | 0.023 | regression_coefficient | ratio | 0.011 |  |  | ** |  | project level | p. 43 ✓ “ATT of Copilot \| 0.023*** \| 0.031*** \| 0.023**” |  |

*Why est_T1_Core_feature is the main estimate:* Main specification for this estimand.

### E_T1_Peri_comment_ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral comment volume ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_comment_ratio | main | Table 10, col (1) Peri_comment_ per_mergedPR_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.55 |  | 4491 |  |  | 77888 | 0.029*** | 0.029 | regression_coefficient | ratio | 0.008 |  |  | *** |  | project level | p. 44 ✓ “ATT of Copilot \| 0.029*** \| 0.026*** \| 0.013**” |  |

*Why est_T1_Peri_comment_ratio is the main estimate:* Main specification for this estimand.

### E_T1_Peri_comment_dev — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral discussion participation ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_comment_dev | main | Table 10, col (2) Peri_comment_dev_ per_mergedPR_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.55 |  | 4491 |  |  | 77888 | 0.026*** | 0.026 | regression_coefficient | ratio | 0.006 |  |  | *** |  | project level | p. 44 ✓ “ATT of Copilot \| 0.029*** \| 0.026*** \| 0.013**” |  |

*Why est_T1_Peri_comment_dev is the main estimate:* Main specification for this estimand.

### E_T1_Peri_intensity — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral discussion intensity ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Peri_intensity | main | Table 10, col (3) Peri_comment_ per_dev_per_mergedPR_ratio, row ATT of Copilot | GSCM model with project and month fixed effects | 3146 | 0.24 |  | 4491 |  |  | 77888 | 0.013** | 0.013 | regression_coefficient | ratio | 0.006 |  |  | ** |  | project level | p. 44 ✓ “ATT of Copilot \| 0.029*** \| 0.026*** \| 0.013**” |  |

*Why est_T1_Peri_intensity is the main estimate:* Main specification for this estimand.

### E_T2_PR — In Within-IDE Analysis, Copilot Treatment (Within-IDE) versus Control (Within-IDE) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_PR | main | Table D.1, col (1) Log (Merged_PR), row ATT of Copilot | GSCM model with project and month fixed effects for IDE restricted sample | 1247 |  |  | 3215 |  |  | 60659 | 0.031*** | 0.031 | regression_coefficient | log_points | 0.012 |  |  | *** |  | project level | p. 55 ✓ “ATT of Copilot \| 0.031*** \| 0.055**” |  |

*Why est_T2_PR is the main estimate:* Main specification for this estimand.

### E_T2_Time — In Within-IDE Analysis, Copilot Treatment (Within-IDE) versus Control (Within-IDE) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Time_main | main | Table D.1, col (2) Log (Merge_time), row ATT of Copilot | GSCM model with project and month fixed effects for IDE restricted sample | 1247 |  |  | 3215 |  |  | 60659 | 0.055** | 0.055 | regression_coefficient | log_points | 0.027 |  |  | ** |  | project level | p. 55 ✓ “ATT of Copilot \| 0.031*** \| 0.055**” |  |
| est_T2_Time_robustness | robustness | Table G.5, col (2) GSCM Within-IDE Analysis Log (Merge_time), row ATT of Copilot | GSCM model for Within-IDE sample adding Log (Open_PR) as control | 1247 |  |  | 3215 |  |  | 60659 | 0.055** | 0.055 | regression_coefficient | log_points | 0.028 |  |  | ** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.079*** \| 0.055** \| 0.077*** \| 0.072*** \| 0.087*** \| 0.147***” |  |

*Why est_T2_Time_main is the main estimate:* Main specification for this estimand.

### E_T3_PR — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR | main | Table E.2, col (1) Log (Merged_PR), row ATT of Copilot | PSM and DID Analysis | 1061 | 2.05 |  | 1061 |  |  | 42251 | 0.172*** | 0.172 | regression_coefficient | log_points | 0.027 |  |  | *** |  | project level | p. 58 ✓ “ATT of Copilot \| 0.172*** \| 0.148***” |  |

*Why est_T3_PR is the main estimate:* Main specification for this estimand.

### E_T3_Time — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_main | main | Table E.2, col (2) Log (Merge_time), row ATT of Copilot | PSM and DID Analysis | 1061 | 4.09 |  | 1061 |  |  | 42251 | 0.148*** | 0.148 | regression_coefficient | log_points | 0.043 |  |  | *** |  | project level | p. 58 ✓ “ATT of Copilot \| 0.172*** \| 0.148***” |  |
| est_T3_Time_robustness | robustness | Table G.5, col (6) PSM and DID Single Treatment Turn-on Time Log (Merge_time), row ATT of Copilot | PSM and DID Analysis adding Log (Open_PR) as control | 1061 | 4.09 |  | 1061 |  |  | 42251 | 0.147*** | 0.147 | regression_coefficient | log_points | 0.044 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.079*** \| 0.055** \| 0.077*** \| 0.072*** \| 0.087*** \| 0.147***” |  |

*Why est_T3_Time_main is the main estimate:* Main specification for this estimand.

### E_T3_PR_Pre4m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre4m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Pre4m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre4m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | -0.033 | -0.033 | regression_coefficient | log_points | 0.034 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre4m \| -0.033 \| 0.037” |  |

*Why est_T3_PR_Pre4m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Pre3m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre3m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Pre3m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre3m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | -0.020 | -0.02 | regression_coefficient | log_points | 0.038 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre3m \| -0.020 \| 0.094” |  |

*Why est_T3_PR_Pre3m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Pre2m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre2m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Pre2m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre2m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | -0.050 | -0.05 | regression_coefficient | log_points | 0.041 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre2m \| -0.050 \| 0.089” |  |

*Why est_T3_PR_Pre2m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Pre1m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Pre1m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Pre1m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre1m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | -0.031 | -0.031 | regression_coefficient | log_points | 0.041 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre1m \| -0.031 \| 0.100” |  |

*Why est_T3_PR_Pre1m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Post0m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post0m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post0m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post0m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | 0.036 | 0.036 | regression_coefficient | log_points | 0.044 |  |  |  |  | project level | p. 60 ✓ “Copilot×Post0m \| 0.036 \| 0.165*” |  |

*Why est_T3_PR_Post0m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Post1m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post1m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post1m | main | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post1m | Relative Time Model for PSM and DID | 1061 | 2.05 |  | 1061 |  |  |  | 0.068 | 0.068 | regression_coefficient | log_points | 0.046 |  |  |  |  | project level | p. 60 ✓ “Copilot×Post1m \| 0.068 \| 0.100” |  |

*Why est_T3_PR_Post1m is the main estimate:* Main specification for this estimand.

### E_T3_PR_Post2m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post2m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post2m | main | Table E.3, col (1), row Copilot×Post2m | PSM and DID event study specification, log dependent variable. |  | 2.05 |  |  |  |  |  | 0.097** | 0.097 | regression_coefficient | log points | 0.047 |  |  | ** |  | project level | p. 60 ✓ “Copilot×Post2m \| 0.097**” |  |

*Why est_T3_PR_Post2m is the main estimate:* Sole estimate of this estimand.

### E_T3_PR_Post3m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post3m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post3m | main | Table E.3, col (1), row Copilot×Post3m | PSM and DID event study specification, log dependent variable. |  | 2.05 |  |  |  |  |  | 0.042 | 0.042 | regression_coefficient | log points | 0.046 |  |  |  |  | project level | p. 60 ✓ “Copilot×Post3m \| 0.042” |  |

*Why est_T3_PR_Post3m is the main estimate:* Sole estimate of this estimand.

### E_T3_PR_Post4m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post4m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post4m | main | Table E.3, col (1), row Copilot×Post4m | PSM and DID event study specification, log dependent variable. |  | 2.05 |  |  |  |  |  | 0.159*** | 0.159 | regression_coefficient | log points | 0.047 |  |  | *** |  | project level | p. 60 ✓ “Copilot×Post4m \| 0.159***” |  |

*Why est_T3_PR_Post4m is the main estimate:* Sole estimate of this estimand.

### E_T3_PR_Post5m_plus — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, at Post5m+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_PR_Post5m_plus | main | Table E.3, col (1), row Copilot×Post5m+ | PSM and DID event study specification, log dependent variable. |  | 2.05 |  |  |  |  |  | 0.175*** | 0.175 | regression_coefficient | log points | 0.042 |  |  | *** |  | project level | p. 60 ✓ “Copilot×Post5m+ \| 0.175***” |  |

*Why est_T3_PR_Post5m_plus is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Pre4m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre4m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Pre4m | main | Table E.3, col (2), row Copilot×Pre4m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.037 | 0.037 | regression_coefficient | log points | 0.088 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre4m \| 0.037” |  |

*Why est_T3_Time_Pre4m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Pre3m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre3m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Pre3m | main | Table E.3, col (2), row Copilot×Pre3m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.094 | 0.094 | regression_coefficient | log points | 0.09 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre3m \| 0.094” |  |

*Why est_T3_Time_Pre3m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Pre2m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre2m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Pre2m | main | Table E.3, col (2), row Copilot×Pre2m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.089 | 0.089 | regression_coefficient | log points | 0.094 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre2m \| 0.089” |  |

*Why est_T3_Time_Pre2m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Pre1m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Pre1m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Pre1m | main | Table E.3, col (2), row Copilot×Pre1m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.100 | 0.1 | regression_coefficient | log points | 0.094 |  |  |  |  | project level | p. 60 ✓ “Copilot×Pre1m \| 0.100” |  |

*Why est_T3_Time_Pre1m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post0m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post0m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post0m | main | Table E.3, col (2), row Copilot×Post0m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.165* | 0.165 | regression_coefficient | log points | 0.098 |  |  | * |  | project level | p. 60 ✓ “Copilot×Post0m \| 0.165*” |  |

*Why est_T3_Time_Post0m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post1m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post1m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post1m | main | Table E.3, col (2), row Copilot×Post1m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.100 | 0.1 | regression_coefficient | log points | 0.101 |  |  |  |  | project level | p. 60 ✓ “Copilot×Post1m \| 0.100” |  |

*Why est_T3_Time_Post1m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post2m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post2m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post2m | main | Table E.3, col (2), row Copilot×Post2m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.090 | 0.09 | regression_coefficient | log points | 0.1 |  |  |  |  | project level | p. 60 ✓ “Copilot×Post2m \| 0.090” |  |

*Why est_T3_Time_Post2m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post3m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post3m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post3m | main | Table E.3, col (2), row Copilot×Post3m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.237** | 0.237 | regression_coefficient | log points | 0.116 |  |  | ** |  | project level | p. 60 ✓ “Copilot×Post3m \| 0.237**” |  |

*Why est_T3_Time_Post3m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post4m — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post4m.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post4m | main | Table E.3, col (2), row Copilot×Post4m | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.325*** | 0.325 | regression_coefficient | log points | 0.1 |  |  | *** |  | project level | p. 60 ✓ “Copilot×Post4m \| 0.325***” |  |

*Why est_T3_Time_Post4m is the main estimate:* Sole estimate of this estimand.

### E_T3_Time_Post5m_plus — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, at Post5m+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_Post5m_plus | main | Table E.3, col (2), row Copilot×Post5m+ | PSM and DID event study specification, log dependent variable. |  | 4.09 |  |  |  |  |  | 0.257*** | 0.257 | regression_coefficient | log points | 0.075 |  |  | *** |  | project level | p. 60 ✓ “Copilot×Post5m+ \| 0.257***” |  |

*Why est_T3_Time_Post5m_plus is the main estimate:* Sole estimate of this estimand.

### E_T4_PR — In Instrumental Variable Analysis, Copilot Treatment (IV) versus Control (IV) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_PR | main | Table F.1, col Second-stage: (2) Log (merged_PR), row ATT of Copilot | 2SLS IV estimation. |  |  |  |  |  |  | 37380 | 0.070*** | 0.07 | regression_coefficient | log points | 0.017 |  |  | *** |  | project-month level | p. 63 ✓ “ATT of Copilot \| 0.070***” |  |

*Why est_T4_PR is the main estimate:* Sole estimate of this estimand.

### E_T4_Time — In Instrumental Variable Analysis, Copilot Treatment (IV) versus Control (IV) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_Time | main | Table F.1, col (3) Log (merge_time), row ATT of Copilot | 2SLS IV estimation. |  |  |  |  |  |  | 37380 | 0.086** | 0.086 | regression_coefficient | log points | 0.038 |  |  | ** |  | project-month level | p. 63 ✓ “ATT of Copilot \| 0.086**” |  |

*Why est_T4_Time is the main estimate:* Sole estimate of this estimand.

### E_T5_PR — In Refined Sample Analysis, Copilot Treatment (Refined) versus Control (Refined) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_PR | main | Table G.1, col (1), row ATT of Copilot | GSCM method, Refined Sample. |  |  |  |  |  |  | 135731 | 0.062*** | 0.062 | regression_coefficient | log points | 0.007 |  |  | *** |  | project level | p. 64 ✓ “ATT of Copilot \| 0.062***” |  |

*Why est_T5_PR is the main estimate:* Sole estimate of this estimand.

### E_T5_Time — In Refined Sample Analysis, Copilot Treatment (Refined) versus Control (Refined) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_Time_main | main | Table G.1, col (2), row ATT of Copilot | GSCM method, Refined Sample. |  |  |  |  |  |  | 135731 | 0.080*** | 0.08 | regression_coefficient | log points | 0.022 |  |  | *** |  | project level | p. 64 ✓ “ATT of Copilot \| 0.080***” |  |
| est_T5_Time_rob | robustness | Table G.5, col (3), row ATT of Copilot | GSCM method with control for total cumulative submitted PRs (workload). |  |  |  |  |  |  | 135731 | 0.077*** | 0.077 | regression_coefficient | log points | 0.021 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.077***” |  |

*Why est_T5_Time_main is the main estimate:* First column reporting this estimate.

### E_T6_PR — In Outlier Removal Analysis, Copilot Treatment (Outlier) versus Control (Outlier) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T6_PR | main | Table G.2, col (1), row ATT of Copilot | GSCM method, Outlier Removal. |  |  |  |  |  |  | 138123 | 0.060*** | 0.06 | regression_coefficient | log points | 0.008 |  |  | *** |  | project level | p. 65 ✓ “ATT of Copilot \| 0.060***” |  |

*Why est_T6_PR is the main estimate:* Sole estimate of this estimand.

### E_T6_Time — In Outlier Removal Analysis, Copilot Treatment (Outlier) versus Control (Outlier) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T6_Time_main | main | Table G.2, col (2), row ATT of Copilot | GSCM method, Outlier Removal. |  |  |  |  |  |  | 138123 | 0.074*** | 0.074 | regression_coefficient | log points | 0.022 |  |  | *** |  | project level | p. 65 ✓ “ATT of Copilot \| 0.074***” |  |
| est_T6_Time_rob | robustness | Table G.5, col (4), row ATT of Copilot | GSCM method with control for total cumulative submitted PRs (workload). |  |  |  |  |  |  | 138123 | 0.072*** | 0.072 | regression_coefficient | log points | 0.023 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.072***” |  |

*Why est_T6_Time_main is the main estimate:* First column reporting this estimate.

### E_T7_PR — In Non-AI Topic Projects Analysis, Copilot Treatment (Non-AI) versus Control (Non-AI) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T7_PR | main | Table G.3, col (1), row ATT of Copilot | GSCM method, Non-AI Topic Projects. |  |  |  |  |  |  | 121366 | 0.057*** | 0.057 | regression_coefficient | log points | 0.008 |  |  | *** |  | project level | p. 65 ✓ “ATT of Copilot \| 0.057***” |  |

*Why est_T7_PR is the main estimate:* Sole estimate of this estimand.

### E_T7_Time — In Non-AI Topic Projects Analysis, Copilot Treatment (Non-AI) versus Control (Non-AI) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T7_Time_main | main | Table G.3, col (2), row ATT of Copilot | GSCM method, Non-AI Topic Projects. |  |  |  |  |  |  | 121366 | 0.088*** | 0.088 | regression_coefficient | log points | 0.021 |  |  | *** |  | project level | p. 65 ✓ “ATT of Copilot \| 0.088***” |  |
| est_T7_Time_rob | robustness | Table G.5, col (5), row ATT of Copilot | GSCM method with control for total cumulative submitted PRs (workload). |  |  |  |  |  |  | 121366 | 0.087*** | 0.087 | regression_coefficient | log points | 0.021 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.087***” |  |

*Why est_T7_Time_main is the main estimate:* First column reporting this estimate.

### E_T1_Submitted_PRs — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Submitted PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Submitted_PRs | main | Table G.4.1, col (1), row ATT of Copilot | GSCM estimator, log submitted PRs. |  |  |  |  |  |  | 139329 | 0.075*** | 0.075 | regression_coefficient | log points | 0.009 |  |  | *** |  | project level | p. 66 ✓ “ATT of Copilot \| 0.075***” |  |

*Why est_T1_Submitted_PRs is the main estimate:* Sole estimate of this estimand.

### E_T1_Commits — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Commits | main | Table G.4.1, col (2), row ATT of Copilot | GSCM estimator, log commits. |  |  |  |  |  |  | 139329 | 0.107*** | 0.107 | regression_coefficient | log points | 0.014 |  |  | *** |  | project level | p. 66 ✓ “ATT of Copilot \| 0.107***” |  |

*Why est_T1_Commits is the main estimate:* Sole estimate of this estimand.

### E_T1_Merge_days — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Merge time in days.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Merge_days | main | Table G.4.2, col (1), row ATT of Copilot | GSCM estimator, log merge time in days. |  |  |  |  |  |  | 139329 | 0.049*** | 0.049 | regression_coefficient | log points | 0.016 |  |  | *** |  | project level | p. 66 ✓ “ATT of Copilot \| 0.049***” |  |

*Why est_T1_Merge_days is the main estimate:* Sole estimate of this estimand.

### E_T1_Merge_minutes — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Merge time in minutes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Merge_minutes | main | Table G.4.2, col (2), row ATT of Copilot | GSCM estimator, log merge time in minutes. |  |  |  |  |  |  | 139329 | 0.101*** | 0.101 | regression_coefficient | log points | 0.032 |  |  | *** |  | project level | p. 66 ✓ “ATT of Copilot \| 0.101***” |  |

*Why est_T1_Merge_minutes is the main estimate:* Sole estimate of this estimand.

### E_T8_PR — In Full Sample TWFE Analysis, Copilot Treatment (TWFE) versus Control (TWFE) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T8_PR | main | Table G.6, col (1), row ATT of Copilot | Two-way fixed effects OLS. |  |  |  |  |  |  | 140084 | 0.029*** | 0.029 | regression_coefficient | log points | 0.008 |  |  | *** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.029***” |  |

*Why est_T8_PR is the main estimate:* Sole estimate of this estimand.

### E_T8_Time — In Full Sample TWFE Analysis, Copilot Treatment (TWFE) versus Control (TWFE) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T8_Time | main | Table G.6, col (2), row ATT of Copilot | Two-way fixed effects OLS. |  |  |  |  |  |  | 140084 | 0.036** | 0.036 | regression_coefficient | log points | 0.018 |  |  | ** |  | project level | p. 67 ✓ “ATT of Copilot \| 0.036**” |  |

*Why est_T8_Time is the main estimate:* Sole estimate of this estimand.

### E_T9_PR — In Expanded Sample (Two Developers), Copilot Treatment (Two Devs) versus Control (Two Devs) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T9_PR | main | Table G.7, col (1), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 240433 | 0.013** | 0.013 | regression_coefficient | log points | 0.006 |  |  | ** |  | project level | p. 68 ✓ “ATT of Copilot \| 0.013**” |  |

*Why est_T9_PR is the main estimate:* Sole estimate of this estimand.

### E_T9_Time — In Expanded Sample (Two Developers), Copilot Treatment (Two Devs) versus Control (Two Devs) on Average time to accept a PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T9_Time | main | Table G.7, col (2), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 240433 | 0.083*** | 0.083 | regression_coefficient | log points | 0.015 |  |  | *** |  | project level | p. 68 ✓ “ATT of Copilot \| 0.083***” |  |

*Why est_T9_Time is the main estimate:* Sole estimate of this estimand.

### E_T10_PR — In Expanded Sample (Including Zero PRs), Copilot Treatment (Zero PR) versus Control (Zero PR) on Number of merged pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T10_PR | main | Table G.8, col Log (Merged_PR), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 206897 | 0.066*** | 0.066 | regression_coefficient | log points | 0.006 |  |  | *** |  | project level | p. 68 ✓ “ATT of Copilot \| 0.066***” |  |

*Why est_T10_PR is the main estimate:* Sole estimate of this estimand.

### E_T1_Entropy — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion topic entropy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Entropy | main | Table I.1, col (1), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 78636 | 0.017** | 0.017 | regression_coefficient | score | 0.007 |  |  | ** |  | project level | p. 71 ✓ “ATT of Copilot \| 0.017**” |  |

*Why est_T1_Entropy is the main estimate:* Sole estimate of this estimand.

### E_T1_Topics — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion topics count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Topics | main | Table I.1, col (2), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 78636 | 0.029** | 0.029 | regression_coefficient | count | 0.014 |  |  | ** |  | project level | p. 71 ✓ “ATT of Copilot \| 0.029**” |  |

*Why est_T1_Topics is the main estimate:* Sole estimate of this estimand.

### E_T1_Cycles — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Discussion cycles per merged PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Cycles | main | Table I.2, col (1), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 139329 | 0.011** | 0.011 | regression_coefficient | log points | 0.005 |  |  | ** |  | project level | p. 71 ✓ “ATT of Copilot \| 0.011**” |  |

*Why est_T1_Cycles is the main estimate:* Sole estimate of this estimand.

### E_T1_Simple_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Simple_PR | main | Table J.1, col (1), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 54404 | 0.046*** | 0.046 | regression_coefficient | log points | 0.011 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.046***” |  |

*Why est_T1_Simple_PR is the main estimate:* Sole estimate of this estimand.

### E_T1_Simple_Time — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Simple_Time | main | Table J.1, col (2), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 54404 | 0.082** | 0.082 | regression_coefficient | log points | 0.032 |  |  | ** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.082**” |  |

*Why est_T1_Simple_Time is the main estimate:* Sole estimate of this estimand.

### E_T1_Simple_PR1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Simple_PR1D | main | Table J.1, col (3), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 54404 | 0.025** | 0.025 | regression_coefficient | log points | 0.012 |  |  | ** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.025**” |  |

*Why est_T1_Simple_PR1D is the main estimate:* Sole estimate of this estimand.

### E_T1_Simple_PR3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Simple_PR3D | main | Table J.1, col (4), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 54404 | 0.029*** | 0.029 | regression_coefficient | log points | 0.011 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.029***” |  |

*Why est_T1_Simple_PR3D is the main estimate:* Sole estimate of this estimand.

### E_T1_Simple_PR10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Simple_PR10D | main | Table J.1, col (5), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 54404 | 0.039*** | 0.039 | regression_coefficient | log points | 0.011 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.039***” |  |

*Why est_T1_Simple_PR10D is the main estimate:* Sole estimate of this estimand.

### E_T1_Complex_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Complex projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Complex_PR | main | Table J.2, col (1), row ATT of Copilot | GSCM estimator. |  |  |  |  |  |  | 78706 | 0.086*** | 0.086 | regression_coefficient | log points | 0.012 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.086***” |  |

*Why est_T1_Complex_PR is the main estimate:* Sole estimate of this estimand.

### E_T1_Complex_Time — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Complex projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Complex_Time_1 | main | Table J.2, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 78706 | 0.068** | 0.068 | regression_coefficient | log_points | 0.029 |  |  | ** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.086*** \| 0.068** \| 0.065*** \| 0.071*** \| 0.079***” |  |

*Why est_E_T1_Complex_Time_1 is the main estimate:* Appendix table J.2 for the complex projects subgroup.

### E_T1_Complex_PR1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Complex projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Complex_PR1D_1 | main | Table J.2, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 78706 | 0.065*** | 0.065 | regression_coefficient | log_points | 0.014 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.086*** \| 0.068** \| 0.065*** \| 0.071*** \| 0.079***” |  |

*Why est_E_T1_Complex_PR1D_1 is the main estimate:* Appendix table J.2 for the complex projects subgroup.

### E_T1_Complex_PR3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Complex projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Complex_PR3D_1 | main | Table J.2, col (4), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 78706 | 0.071*** | 0.071 | regression_coefficient | log_points | 0.013 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.086*** \| 0.068** \| 0.065*** \| 0.071*** \| 0.079***” |  |

*Why est_E_T1_Complex_PR3D_1 is the main estimate:* Appendix table J.2 for the complex projects subgroup.

### E_T1_Complex_PR10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Complex projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Complex_PR10D_1 | main | Table J.2, col (5), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 78706 | 0.079*** | 0.079 | regression_coefficient | log_points | 0.014 |  |  | *** |  | project level | p. 73 ✓ “ATT of Copilot \| 0.086*** \| 0.068** \| 0.065*** \| 0.071*** \| 0.079***” |  |

*Why est_E_T1_Complex_PR10D_1 is the main estimate:* Appendix table J.2 for the complex projects subgroup.

### E_T3_Complex_Interaction_PR — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Number of merged pull requests, for Complex vs Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T3_Complex_Interaction_PR_1 | main | Table J.3, col (1), row Copilot*Complexity | PSM and DID, interaction term |  |  |  |  |  |  | 42251 | 0.059 | 0.059 | interaction | log_points | 0.039 |  |  |  |  | project level | p. 73 ✓ “Copilot*Complexity \| 0.059 \| -0.003” |  |

*Why est_E_T3_Complex_Interaction_PR_1 is the main estimate:* Appendix table J.3 for the subgroup interaction.

### E_T3_Complex_Interaction_Time — In PSM and DID Analysis, Copilot Treatment (Matched) versus Control (Matched) on Average time to accept a PR, for Complex vs Simple projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T3_Complex_Interaction_Time_1 | main | Table J.3, col (2), row Copilot*Complexity | PSM and DID, interaction term |  |  |  |  |  |  | 42251 | -0.003 | -0.003 | interaction | log_points | 0.063 |  |  |  |  | project level | p. 73 ✓ “Copilot*Complexity \| 0.059 \| -0.003” |  |

*Why est_E_T3_Complex_Interaction_Time_1 is the main estimate:* Appendix table J.3 for the subgroup interaction.

### E_T1_Core_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_PR_1 | main | Table K.1, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.061*** | 0.061 | regression_coefficient | log_points | 0.008 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.061*** \| 0.067*** \| 0.044*** \| 0.048*** \| 0.058***” | p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” |

*Why est_E_T1_Core_PR_1 is the main estimate:* Appendix table K.1 for core developers

### E_T1_Core_Time — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Time_1 | main | Table K.1, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.067*** | 0.067 | regression_coefficient | log_points | 0.023 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.061*** \| 0.067*** \| 0.044*** \| 0.048*** \| 0.058***” | p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” |

*Why est_E_T1_Core_Time_1 is the main estimate:* Appendix table K.1 for core developers

### E_T1_Core_PR1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_PR1D_1 | main | Table K.1, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.044*** | 0.044 | regression_coefficient | log_points | 0.011 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.061*** \| 0.067*** \| 0.044*** \| 0.048*** \| 0.058***” | p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” |

*Why est_E_T1_Core_PR1D_1 is the main estimate:* Appendix table K.1 for core developers

### E_T1_Core_PR3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_PR3D_1 | main | Table K.1, col (4), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.048*** | 0.048 | regression_coefficient | log_points | 0.01 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.061*** \| 0.067*** \| 0.044*** \| 0.048*** \| 0.058***” | p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” |

*Why est_E_T1_Core_PR3D_1 is the main estimate:* Appendix table K.1 for core developers

### E_T1_Core_PR10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_PR10D_1 | main | Table K.1, col (5), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.058*** | 0.058 | regression_coefficient | log_points | 0.01 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.061*** \| 0.067*** \| 0.044*** \| 0.048*** \| 0.058***” | p. 74 ✓ “For core developers, Copilot led to a 6.1% increase in project-level code contributions, a 6.7% increase in coordination time, and increases in timely integrated code contributions within one, three, and ten days by 4.4%, 4.8%, and 5.8%, respectively.” |

*Why est_E_T1_Core_PR10D_1 is the main estimate:* Appendix table K.1 for core developers

### E_T1_Peri_PR — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Number of merged pull requests, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_PR_1 | robustness | Table K.2, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.054*** | 0.054 | regression_coefficient | log_points | 0.008 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.054*** \| 0.053* \| 0.023** \| 0.024** \| 0.036***” | p. 74 ✓ “In contrast, peripheral developers experienced a 5.4% increase in project-level code contributions and a 5.3% increase in coordination time.” |
| est_E_T1_Peri_PR_2 | robustness | Table M.2, col (1) Log (Peri_merged_PR), row ATT of Copilot | GSCM controlling for lagged merge time |  |  |  |  |  |  | 77888 | 0.081*** | 0.081 | regression_coefficient | log_points | 0.018 |  |  | *** |  | project level | p. 82 ✓ “ATT of Copilot \| 0.081*** \| -0.022***” |  |

### E_T1_Peri_Time — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Average time to accept a PR, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Time_1 | main | Table K.2, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.053* | 0.053 | regression_coefficient | log_points | 0.028 |  |  | * |  | project level | p. 75 ✓ “ATT of Copilot \| 0.054*** \| 0.053* \| 0.023** \| 0.024** \| 0.036***” | p. 74 ✓ “In contrast, peripheral developers experienced a 5.4% increase in project-level code contributions and a 5.3% increase in coordination time.” |

*Why est_E_T1_Peri_Time_1 is the main estimate:* Appendix table K.2 for peripheral developers

### E_T1_Peri_Abs_PR1D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (1 Day), for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Abs_PR1D_1 | main | Table K.2, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.023** | 0.023 | regression_coefficient | log_points | 0.01 |  |  | ** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.054*** \| 0.053* \| 0.023** \| 0.024** \| 0.036***” | p. 74 ✓ “Their timely integrated code contributions increased by 2.3%, 2.4%, and 3.6% within one, three, and ten days, respectively.” |

*Why est_E_T1_Peri_Abs_PR1D_1 is the main estimate:* Appendix table K.2 for peripheral developers

### E_T1_Peri_Abs_PR3D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (3 Days), for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Abs_PR3D_1 | main | Table K.2, col (4), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.024** | 0.024 | regression_coefficient | log_points | 0.012 |  |  | ** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.054*** \| 0.053* \| 0.023** \| 0.024** \| 0.036***” | p. 74 ✓ “Their timely integrated code contributions increased by 2.3%, 2.4%, and 3.6% within one, three, and ten days, respectively.” |

*Why est_E_T1_Peri_Abs_PR3D_1 is the main estimate:* Appendix table K.2 for peripheral developers

### E_T1_Peri_Abs_PR10D — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Timely Merged PRs (10 Days), for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Abs_PR10D_1 | main | Table K.2, col (5), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.036*** | 0.036 | regression_coefficient | log_points | 0.01 |  |  | *** |  | project level | p. 75 ✓ “ATT of Copilot \| 0.054*** \| 0.053* \| 0.023** \| 0.024** \| 0.036***” | p. 74 ✓ “Their timely integrated code contributions increased by 2.3%, 2.4%, and 3.6% within one, three, and ten days, respectively.” |

*Why est_E_T1_Peri_Abs_PR10D_1 is the main estimate:* Appendix table K.2 for peripheral developers

### E_T1_Core_Devs — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Devs_1 | main | Table K.3, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.055*** | 0.055 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.055*** \| 0.056*** \| 0.041** \| 0.016*** \| 0.036**” |  |

*Why est_E_T1_Core_Devs_1 is the main estimate:* Appendix table K.3 mechanism analyses

### E_T1_Core_PR_per_dev — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_PR_per_dev_1 | main | Table K.3, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.056*** | 0.056 | regression_coefficient | log_points | 0.011 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.055*** \| 0.056*** \| 0.041** \| 0.016*** \| 0.036**” | p. 75 ✓ “developer coding participation, a 5.6% increase in individual code contributions, and increases of 4.1%, 1.6%, and 3.6% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively” |

*Why est_E_T1_Core_PR_per_dev_1 is the main estimate:* Appendix table K.3 mechanism analyses

### E_T1_Core_Comments — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Comments_1 | main | Table K.3, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.041** | 0.041 | regression_coefficient | log_points | 0.019 |  |  | ** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.055*** \| 0.056*** \| 0.041** \| 0.016*** \| 0.036**” | p. 75 ✓ “developer coding participation, a 5.6% increase in individual code contributions, and increases of 4.1%, 1.6%, and 3.6% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively” |

*Why est_E_T1_Core_Comments_1 is the main estimate:* Appendix table K.3 mechanism analyses

### E_T1_Core_Devs_Comment — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Devs_Comment_1 | main | Table K.3, col (4), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.016*** | 0.016 | regression_coefficient | log_points | 0.005 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.055*** \| 0.056*** \| 0.041** \| 0.016*** \| 0.036**” | p. 75 ✓ “developer coding participation, a 5.6% increase in individual code contributions, and increases of 4.1%, 1.6%, and 3.6% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively” |

*Why est_E_T1_Core_Devs_Comment_1 is the main estimate:* Appendix table K.3 mechanism analyses

### E_T1_Core_Comments_Intensity — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Comments_Intensity_1 | main | Table K.3, col (5), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.036** | 0.036 | regression_coefficient | log_points | 0.017 |  |  | ** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.055*** \| 0.056*** \| 0.041** \| 0.016*** \| 0.036**” | p. 75 ✓ “developer coding participation, a 5.6% increase in individual code contributions, and increases of 4.1%, 1.6%, and 3.6% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively” |

*Why est_E_T1_Core_Comments_Intensity_1 is the main estimate:* Appendix table K.3 mechanism analyses

### E_T1_Peri_Devs — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Developer coding participation, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Devs_1 | main | Table K.4, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.028*** | 0.028 | regression_coefficient | log_points | 0.005 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.028*** \| 0.022*** \| 0.126*** \| 0.023*** \| 0.114***” | p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” |

*Why est_E_T1_Peri_Devs_1 is the main estimate:* Appendix table K.4 mechanism analyses

### E_T1_Peri_PR_per_dev — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Individual productivity, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_PR_per_dev_1 | main | Table K.4, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.022*** | 0.022 | regression_coefficient | log_points | 0.006 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.028*** \| 0.022*** \| 0.126*** \| 0.023*** \| 0.114***” | p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” |

*Why est_E_T1_Peri_PR_per_dev_1 is the main estimate:* Appendix table K.4 mechanism analyses

### E_T1_Peri_Comments — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion volume, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Comments_1 | main | Table K.4, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.126*** | 0.126 | regression_coefficient | log_points | 0.033 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.028*** \| 0.022*** \| 0.126*** \| 0.023*** \| 0.114***” | p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” |

*Why est_E_T1_Peri_Comments_1 is the main estimate:* Appendix table K.4 mechanism analyses

### E_T1_Peri_Devs_Comment — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion participation, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Devs_Comment_1 | main | Table K.4, col (4), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.023*** | 0.023 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.028*** \| 0.022*** \| 0.126*** \| 0.023*** \| 0.114***” | p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” |

*Why est_E_T1_Peri_Devs_Comment_1 is the main estimate:* Appendix table K.4 mechanism analyses

### E_T1_Peri_Comments_Intensity — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Code discussion intensity, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Comments_Intensity_1 | main | Table K.4, col (5), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.114*** | 0.114 | regression_coefficient | log_points | 0.026 |  |  | *** |  | project level | p. 76 ✓ “ATT of Copilot \| 0.028*** \| 0.022*** \| 0.126*** \| 0.023*** \| 0.114***” | p. 75 ✓ “For peripheral developers, as indicated in Table K.4, they experienced a 2.8% increase in developer coding participation, a 2.2% increase in individual code contributions, and increases of 12.6%, 2.3%, and 11.4% in code discussion volume, code discussion participation, and code discussion intensity per developer, respectively.” |

*Why est_E_T1_Peri_Comments_Intensity_1 is the main estimate:* Appendix table K.4 mechanism analyses

### E_T1_New_Dev_Pct — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on New peripheral developers proportion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_New_Dev_Pct_1 | main | Table K.5, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 84807 | 0.039*** | 0.039 | regression_coefficient | outcome_units | 0.003 |  |  | *** |  | project level | p. 77 ✓ “ATT of Copilot \| 0.039*** \| 0.094***” |  |

*Why est_E_T1_New_Dev_Pct_1 is the main estimate:* Appendix table K.5 mechanism analyses

### E_T1_New_Dev_Count — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on New peripheral developers count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_New_Dev_Count_1 | main | Table K.5, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 84807 | 0.094*** | 0.094 | regression_coefficient | log_points | 0.007 |  |  | *** |  | project level | p. 77 ✓ “ATT of Copilot \| 0.039*** \| 0.094***” |  |

*Why est_E_T1_New_Dev_Count_1 is the main estimate:* Appendix table K.5 mechanism analyses

### E_T1_HighFam_PR_Ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on High familiarity developer PR ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_HighFam_PR_Ratio_1 | main | Table L.2, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 87048 | 0.024*** | 0.024 | regression_coefficient | outcome_units | 0.004 |  |  | *** |  | project level | p. 79 ✓ “ATT of Copilot \| 0.024*** \| -0.052***” |  |

*Why est_E_T1_HighFam_PR_Ratio_1 is the main estimate:* Appendix table L.2 checking project familiarity

### E_T1_HighFam_Time_Ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on High familiarity merge time ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_HighFam_Time_Ratio_1 | main | Table L.2, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 87048 | -0.052*** | -0.052 | regression_coefficient | outcome_units | 0.009 |  |  | *** |  | project level | p. 79 ✓ “ATT of Copilot \| 0.024*** \| -0.052***” |  |

*Why est_E_T1_HighFam_Time_Ratio_1 is the main estimate:* Appendix table L.2 checking project familiarity

### E_T1_Core_Review_Duration — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Review to merge duration, for Core developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Core_Review_Duration_1 | main | Table M.3, col (1), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 118853 | 0.074*** | 0.074 | regression_coefficient | log_points | 0.015 |  |  | *** |  | project level | p. 83 ✓ “ATT of Copilot \| 0.074*** \| 0.115*** \| 0.049***” |  |

*Why est_E_T1_Core_Review_Duration_1 is the main estimate:* Appendix table M.3 checking review duration.

### E_T1_Peri_Review_Duration — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Review to merge duration, for Peripheral developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Review_Duration_1 | main | Table M.3, col (2), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.115*** | 0.115 | regression_coefficient | log_points | 0.014 |  |  | *** |  | project level | p. 83 ✓ “ATT of Copilot \| 0.074*** \| 0.115*** \| 0.049***” |  |

*Why est_E_T1_Peri_Review_Duration_1 is the main estimate:* Appendix table M.3 checking review duration.

### E_T1_Peri_Review_Duration_Ratio — In Main Sample Analysis, Copilot Treatment (Main Sample) versus Control (Main Sample) on Peripheral review to merge ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E_T1_Peri_Review_Duration_Ratio_1 | main | Table M.3, col (3), row ATT of Copilot | GSCM method with project and month fixed effects |  |  |  |  |  |  | 77888 | 0.049*** | 0.049 | regression_coefficient | outcome_units | 0.016 |  |  | *** |  | project level | p. 83 ✓ “ATT of Copilot \| 0.074*** \| 0.115*** \| 0.049***” |  |

*Why est_E_T1_Peri_Review_Duration_Ratio_1 is the main estimate:* Appendix table M.3 checking review duration.

### Effect estimates in the exhibits that belong to no estimand

- Table E.3, row Copilot×Post2m, column (1) PSM and DID Log (Merged_PR): Effect of Copilot on merged PRs for matched projects in Post2m
- Table E.3, row Copilot×Post3m, column (1) PSM and DID Log (Merged_PR): Effect of Copilot on merged PRs for matched projects in Post3m
- Table E.3, row Copilot×Post4m, column (1) PSM and DID Log (Merged_PR): Effect of Copilot on merged PRs for matched projects in Post4m
- Table E.3, row Copilot×Post5m+, column (1) PSM and DID Log (Merged_PR): Effect of Copilot on merged PRs for matched projects in Post5m+
- Table E.3, row Copilot×Pre4m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Pre4m
- Table E.3, row Copilot×Pre3m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Pre3m
- Table E.3, row Copilot×Pre2m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Pre2m
- Table E.3, row Copilot×Pre1m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Pre1m
- Table E.3, row Copilot×Post0m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post0m
- Table E.3, row Copilot×Post1m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post1m
- Table E.3, row Copilot×Post2m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post2m
- Table E.3, row Copilot×Post3m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post3m
- Table E.3, row Copilot×Post4m, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post4m
- Table E.3, row Copilot×Post5m+, column (2) PSM and DID Log (Merge_time): Effect of Copilot on merge time for matched projects in Post5m+
- Table J.3, row Copilot, column (1) Log (Merged_PR): Effect of Copilot on merged PRs for simple projects in PSM and DID analysis
- Table J.3, row Copilot, column (2) Log (Merge_time): Effect of Copilot on merge time for simple projects in PSM and DID analysis
- Table M.2, row ATT of Copilot, column (2) Peri_merged_PR_share: Effect of Copilot on the share of merged PRs by peripheral developers, controlling for lagged merge times

*Pass c was asked in 3 request(s) of 40, 40, 33 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 3 ✓) |
| research_design | "observational" (p. 17 ✓) |
| identification_strategy | "other" [proposed: Generalized Synthetic Control Method (GSCM)] (p. 17 ✓) |
| experimental_design | "not_applicable" (p. 3 ✓) |
| unit_of_analysis | "team" (p. 1 ✓) |
| data_source | ["online_platform_data", "ai_usage_data"] (p. 3 ✓) |
| period_start_year | 2021 (p. 15 ✓) |
| period_start_month | 1 |
| period_end_year | 2022 (p. 15 ✓) |
| period_end_month | 12 |
| sample_size | -1 (p. 16 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 1 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates GitHub Copilot usage on GitHub projects using the Generalized Synthetic Control Method (GSCM)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "collaborative open-source software (OSS) development" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Main analysis sample of GitHub projects with at least three developers." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Main Sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects where Copilot was not used throughout the sample period" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 3146 (p. 16 ✓) |
| arm_description | "Projects developed with unsupported IDEs where Copilot was not used." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot Treatment (Main Sample)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects where Copilot was both supported by local coding environments and used by developers to code" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 4491 (p. 16 ✓) |
| arm_description | "Projects where developers used GitHub Copilot within supported IDEs." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "collaborative open-source software (OSS) development within supported IDEs" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Restricted to projects using Copilot-supported IDEs to control for development environments." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Within-IDE)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 54 ✓) |
| sample_population | "projects that adopted Copilot after March 2022 can be considered as the control group" (p. 54 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 1247 (p. 54 ✓) |
| arm_description | "Projects using Copilot-supported IDEs but not yet using Copilot." (p. 54 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 54 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Copilot Treatment (Within-IDE)" |
| is_baseline | false |
| control_type | null (p. 54 ✓) |
| sample_population | "projects that adopted Copilot in the first half of the period" (p. 54 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 3215 (p. 54 ✓) |
| arm_description | "Projects using Copilot-supported IDEs that adopted Copilot." (p. 54 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "collaborative open-source software (OSS) development (propensity score matched)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Propensity score matching combined with difference-in-differences." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control (Matched)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 56 ✓) |
| sample_population | "single control project that did not use Copilot" (p. 56 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 1061 (p. 56 ✓) |
| arm_description | "Matched projects where Copilot was not used." (p. 56 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 56 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Copilot Treatment (Matched)" |
| is_baseline | false |
| control_type | null (p. 56 ✓) |
| sample_population | "each treated project that adopted Copilot" (p. 56 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 1061 (p. 56 ✓) |
| arm_description | "Matched projects that adopted Copilot." (p. 56 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "collaborative open-source software (OSS) development (IV analysis)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Instrumental variable analysis based on developers' exposure to early Copilot adopters." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Control (IV)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects lacking early adopter exposure" (p. 60 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Projects without Copilot exposure through collaborators." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 60 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Copilot Treatment (IV)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects adopting Copilot, instrumented by external collaborator exposure" (p. 60 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Projects adopting Copilot, instrumented by external collaborator exposure." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "collaborative open-source software (OSS) development (Refined Sample Analysis)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Refined sample to eliminate developer overlap across groups." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Control (Refined)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects where no developer is involved in both groups" (p. 63 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Projects without Copilot and without developers who also worked on treated projects." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 63 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Copilot Treatment (Refined)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects where no developer is involved in both groups" (p. 63 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Projects using Copilot without developers who also worked on control projects." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "collaborative open-source software (OSS) development (Outlier Removal Analysis)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Sample excluding extreme outliers." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Control (Outlier)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects excluding those exhibiting unusually high or low values" (p. 63 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Non-Copilot projects excluding performance outliers." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 63 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Copilot Treatment (Outlier)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects excluding those exhibiting unusually high or low values" (p. 63 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Copilot projects excluding performance outliers." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "collaborative open-source software (OSS) development (Non-AI Topic Projects Analysis)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Sample specifically excluding projects associated with artificial intelligence topics." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Control (Non-AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects excluding those associated with AI-related topics" (p. 64 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Non-Copilot projects with no AI topics." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 64 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Copilot Treatment (Non-AI)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects excluding those associated with AI-related topics" (p. 64 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Copilot projects with no AI topics." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "collaborative open-source software (OSS) development (Full Sample TWFE Analysis)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Full initial dataset analyzed using two-way fixed effects without GSCM matching." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Control (TWFE)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "full sample of active OSS projects" (p. 66 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Control units for two-way fixed effects on the full sample." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 66 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Copilot Treatment (TWFE)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "full sample of active OSS projects" (p. 66 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Treated units for two-way fixed effects on the full sample." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "collaborative open-source software (OSS) development (Expanded Sample Two Developers)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Broader sample expanded to include projects with at least two developers." |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Control (Two Devs)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "projects with at least two developers" (p. 66 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Non-Copilot projects with at least two developers." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 66 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Copilot Treatment (Two Devs)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "projects with at least two developers" (p. 66 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Copilot projects with at least two developers." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "collaborative open-source software (OSS) development (Expanded Sample Including Zero PRs)" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Sample that includes all project-month observations, even those with zero merged pull requests." |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Control (Zero PR)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "all project-month observations, regardless of whether any PRs were merged" (p. 67 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Non-Copilot project-months including those with zero merged PRs." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 67 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Copilot Treatment (Zero PR)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "all project-month observations, regardless of whether any PRs were merged" (p. 67 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✗) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Copilot project-months including those with zero merged PRs." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 16 ✓) |

## The assembled record and its checks

10 task(s), 20 arm(s), 232 result row(s) (112 reference-arm rows, 224 marked main). Quotes found: 644/664.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of merged pull requests | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 2, col (1) Log (Merged_PR), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | full sample |  | main | ✓ | 4491 |  |  | 0.059*** | 0.007 | *** | Table 2, col (1) Log (Merged_PR), row ATT of Copilot |
| T1 | C |  | Average time to accept a PR | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 2, col (2) Log (Merge_time), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | full sample |  | main | ✓ | 4491 |  |  | 0.080*** | 0.021 | *** | Table 2, col (2) Log (Merge_time), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | full sample |  | robustness |  | 4491 |  |  | 0.079*** | 0.023 | *** | Table G.5, col (1) GSCM Main Analysis Log (Merge_time), row ATT of Copilot |
| T1 | C |  | Developer coding participation | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 3, col (1) Log (Num_devs_with_mergedPR), row ATT of Copilot |
| T1 | T1 | C | Developer coding participation | full sample |  | main | ✓ | 4491 |  |  | 0.034*** | 0.004 | *** | Table 3, col (1) Log (Num_devs_with_mergedPR), row ATT of Copilot |
| T1 | C |  | Individual productivity | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 3, col (2) Log (MergedPR_per_dev), row ATT of Copilot |
| T1 | T1 | C | Individual productivity | full sample |  | main | ✓ | 4491 |  |  | 0.021*** | 0.005 | *** | Table 3, col (2) Log (MergedPR_per_dev), row ATT of Copilot |
| T1 | C |  | Code discussion volume | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 4, col (1) Log (Comments _per_mergedPR), row ATT of Copilot |
| T1 | T1 | C | Code discussion volume | full sample |  | main | ✓ | 4491 |  |  | 0.065*** | 0.017 | *** | Table 4, col (1) Log (Comments _per_mergedPR), row ATT of Copilot |
| T1 | C |  | Code discussion participation | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 4, col (2) Log (Num_devs_with_comments _per_mergedPR), row ATT of Copilot |
| T1 | T1 | C | Code discussion participation | full sample |  | main | ✓ | 4491 |  |  | 0.017*** | 0.005 | *** | Table 4, col (2) Log (Num_devs_with_comments _per_mergedPR), row ATT of Copilot |
| T1 | C |  | Code discussion intensity | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 4, col (3) Log (Comments_per_dev _per_mergedPR), row ATT of Copilot |
| T1 | T1 | C | Code discussion intensity | full sample |  | main | ✓ | 4491 |  |  | 0.059*** | 0.014 | *** | Table 4, col (3) Log (Comments_per_dev _per_mergedPR), row ATT of Copilot |
| T1 | C |  | Total reviews | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 5, col (1) Log (Reviews), row ATT of Copilot |
| T1 | T1 | C | Total reviews | full sample |  | main | ✓ | 4491 |  |  | 0.059*** | 0.007 | *** | Table 5, col (1) Log (Reviews), row ATT of Copilot |
| T1 | C |  | Individual review productivity | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 5, col (2) Log (Reviews_per_core), row ATT of Copilot |
| T1 | T1 | C | Individual review productivity | full sample |  | main | ✓ | 4491 |  |  | 0.016** | 0.007 | ** | Table 5, col (2) Log (Reviews_per_core), row ATT of Copilot |
| T1 | C |  | Developer review participation | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 5, col (3) Log (Num_core_with_reviews), row ATT of Copilot |
| T1 | T1 | C | Developer review participation | full sample |  | main | ✓ | 4491 |  |  | 0.036*** | 0.003 | *** | Table 5, col (3) Log (Num_core_with_reviews), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (1 Day) | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 6, col (1) Log (MergedPR_1D), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (1 Day) | full sample |  | main | ✓ | 4491 |  |  | 0.035*** | 0.009 | *** | Table 6, col (1) Log (MergedPR_1D), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (3 Days) | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 6, col (2) Log (MergedPR_3D), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (3 Days) | full sample |  | main | ✓ | 4491 |  |  | 0.041*** | 0.009 | *** | Table 6, col (2) Log (MergedPR_3D), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (10 Days) | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 6, col (3) Log (MergedPR_10D), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (10 Days) | full sample |  | main | ✓ | 4491 |  |  | 0.051*** | 0.008 | *** | Table 6, col (3) Log (MergedPR_10D), row ATT of Copilot |
| T1 | C |  | Total issues | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (1) Log (Total_issues), row ATT of Copilot |
| T1 | T1 | C | Total issues | full sample |  | main | ✓ | 4491 |  |  | 0.070*** | 0.007 | *** | Table 7, col (1) Log (Total_issues), row ATT of Copilot |
| T1 | C |  | Total bugs | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (2) Log (Total_bugs), row ATT of Copilot |
| T1 | T1 | C | Total bugs | full sample |  | main | ✓ | 4491 |  |  | 0.052* | 0.03 | * | Table 7, col (2) Log (Total_bugs), row ATT of Copilot |
| T1 | C |  | Total issues per PR | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (3) Log (Total_issues_per_PR), row ATT of Copilot |
| T1 | T1 | C | Total issues per PR | full sample |  | main | ✓ | 4491 |  |  | 0.006 | 0.004 |  | Table 7, col (3) Log (Total_issues_per_PR), row ATT of Copilot |
| T1 | C |  | Total bugs per PR | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (4) Log (Total_bugs_per_PR), row ATT of Copilot |
| T1 | T1 | C | Total bugs per PR | full sample |  | main | ✓ | 4491 |  |  | 0.002 | 0.002 |  | Table 7, col (4) Log (Total_bugs_per_PR), row ATT of Copilot |
| T1 | C |  | Stars | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (5) Log (Stars), row ATT of Copilot |
| T1 | T1 | C | Stars | full sample |  | main | ✓ | 4491 |  |  | -0.008 | 0.01 |  | Table 7, col (5) Log (Stars), row ATT of Copilot |
| T1 | C |  | Forks | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 7, col (6) Log (Forks), row ATT of Copilot |
| T1 | T1 | C | Forks | full sample |  | main | ✓ | 4491 |  |  | 0.008 | 0.006 |  | Table 7, col (6) Log (Forks), row ATT of Copilot |
| T1 | C |  | Core developer PR share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 8, col (1) Core_merged_ PR_share, row ATT of Copilot |
| T1 | T1 | C | Core developer PR share | full sample |  | main | ✓ | 4491 |  |  | 0.054*** | 0.017 | *** | Table 8, col (1) Core_merged_ PR_share, row ATT of Copilot |
| T1 | C |  | Peripheral merge time ratio | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 8, col (2) Peri_merge_time_ratio, row ATT of Copilot |
| T1 | T1 | C | Peripheral merge time ratio | full sample |  | main | ✓ | 4491 |  |  | 0.085** | 0.036 | ** | Table 8, col (2) Peri_merge_time_ratio, row ATT of Copilot |
| T1 | C |  | Peripheral timely merge 1D share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 8, col (3) Peri_mergedPR_1D_share, row ATT of Copilot |
| T1 | T1 | C | Peripheral timely merge 1D share | full sample |  | main | ✓ | 4491 |  |  | -0.021*** | 0.006 | *** | Table 8, col (3) Peri_mergedPR_1D_share, row ATT of Copilot |
| T1 | C |  | Peripheral timely merge 3D share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 8, col (4) Peri_mergedPR _3D_share, row ATT of Copilot |
| T1 | T1 | C | Peripheral timely merge 3D share | full sample |  | main | ✓ | 4491 |  |  | -0.024*** | 0.006 | *** | Table 8, col (4) Peri_mergedPR _3D_share, row ATT of Copilot |
| T1 | C |  | Peripheral timely merge 10D share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 8, col (5) Peri_mergedPR _10D_share, row ATT of Copilot |
| T1 | T1 | C | Peripheral timely merge 10D share | full sample |  | main | ✓ | 4491 |  |  | -0.020*** | 0.005 | *** | Table 8, col (5) Peri_mergedPR _10D_share, row ATT of Copilot |
| T1 | C |  | Core developer participation share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 9, col (1) Core_dev_with_mergedPR_share, row ATT of Copilot |
| T1 | T1 | C | Core developer participation share | full sample |  | main | ✓ | 4491 |  |  | 0.023*** | 0.007 | *** | Table 9, col (1) Core_dev_with_mergedPR_share, row ATT of Copilot |
| T1 | C |  | Core relative productivity | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 9, col (2) Core_mergedPR_per_dev_ratio, row ATT of Copilot |
| T1 | T1 | C | Core relative productivity | full sample |  | main | ✓ | 4491 |  |  | 0.031*** | 0.011 | *** | Table 9, col (2) Core_mergedPR_per_dev_ratio, row ATT of Copilot |
| T1 | C |  | Core feature contribution share | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 9, col (3) Core_new_feature_mergedPR_ratio, row ATT of Copilot |
| T1 | T1 | C | Core feature contribution share | full sample |  | main | ✓ | 4491 |  |  | 0.023** | 0.011 | ** | Table 9, col (3) Core_new_feature_mergedPR_ratio, row ATT of Copilot |
| T1 | C |  | Peripheral comment volume ratio | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 10, col (1) Peri_comment_ per_mergedPR_ratio, row ATT of Copilot |
| T1 | T1 | C | Peripheral comment volume ratio | full sample |  | main | ✓ | 4491 |  |  | 0.029*** | 0.008 | *** | Table 10, col (1) Peri_comment_ per_mergedPR_ratio, row ATT of Copilot |
| T1 | C |  | Peripheral discussion participation ratio | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 10, col (2) Peri_comment_dev_ per_mergedPR_ratio, row ATT of Copilot |
| T1 | T1 | C | Peripheral discussion participation ratio | full sample |  | main | ✓ | 4491 |  |  | 0.026*** | 0.006 | *** | Table 10, col (2) Peri_comment_dev_ per_mergedPR_ratio, row ATT of Copilot |
| T1 | C |  | Peripheral discussion intensity ratio | full sample |  | reference | ✓ | 3146 |  |  |  |  |  | Table 10, col (3) Peri_comment_ per_dev_per_mergedPR_ratio, row ATT of Copilot |
| T1 | T1 | C | Peripheral discussion intensity ratio | full sample |  | main | ✓ | 4491 |  |  | 0.013** | 0.006 | ** | Table 10, col (3) Peri_comment_ per_dev_per_mergedPR_ratio, row ATT of Copilot |
| T1 | C |  | Submitted PRs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4.1, col (1), row ATT of Copilot |
| T1 | T1 | C | Submitted PRs | full sample |  | main | ✓ |  |  |  | 0.075*** | 0.009 | *** | Table G.4.1, col (1), row ATT of Copilot |
| T1 | C |  | Commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4.1, col (2), row ATT of Copilot |
| T1 | T1 | C | Commits | full sample |  | main | ✓ |  |  |  | 0.107*** | 0.014 | *** | Table G.4.1, col (2), row ATT of Copilot |
| T1 | C |  | Merge time in days | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4.2, col (1), row ATT of Copilot |
| T1 | T1 | C | Merge time in days | full sample |  | main | ✓ |  |  |  | 0.049*** | 0.016 | *** | Table G.4.2, col (1), row ATT of Copilot |
| T1 | C |  | Merge time in minutes | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.4.2, col (2), row ATT of Copilot |
| T1 | T1 | C | Merge time in minutes | full sample |  | main | ✓ |  |  |  | 0.101*** | 0.032 | *** | Table G.4.2, col (2), row ATT of Copilot |
| T1 | C |  | Discussion topic entropy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I.1, col (1), row ATT of Copilot |
| T1 | T1 | C | Discussion topic entropy | full sample |  | main | ✓ |  |  |  | 0.017** | 0.007 | ** | Table I.1, col (1), row ATT of Copilot |
| T1 | C |  | Discussion topics count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I.1, col (2), row ATT of Copilot |
| T1 | T1 | C | Discussion topics count | full sample |  | main | ✓ |  |  |  | 0.029** | 0.014 | ** | Table I.1, col (2), row ATT of Copilot |
| T1 | C |  | Discussion cycles per merged PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I.2, col (1), row ATT of Copilot |
| T1 | T1 | C | Discussion cycles per merged PR | full sample |  | main | ✓ |  |  |  | 0.011** | 0.005 | ** | Table I.2, col (1), row ATT of Copilot |
| T1 | C |  | Number of merged pull requests | Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.1, col (1), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | Simple projects |  | main | ✓ |  |  |  | 0.046*** | 0.011 | *** | Table J.1, col (1), row ATT of Copilot |
| T1 | C |  | Average time to accept a PR | Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.1, col (2), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | Simple projects |  | main | ✓ |  |  |  | 0.082** | 0.032 | ** | Table J.1, col (2), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (1 Day) | Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.1, col (3), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (1 Day) | Simple projects |  | main | ✓ |  |  |  | 0.025** | 0.012 | ** | Table J.1, col (3), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (3 Days) | Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.1, col (4), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (3 Days) | Simple projects |  | main | ✓ |  |  |  | 0.029*** | 0.011 | *** | Table J.1, col (4), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (10 Days) | Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.1, col (5), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (10 Days) | Simple projects |  | main | ✓ |  |  |  | 0.039*** | 0.011 | *** | Table J.1, col (5), row ATT of Copilot |
| T1 | C |  | Number of merged pull requests | Complex projects |  | reference | ✓ |  |  |  |  |  |  | Table J.2, col (1), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | Complex projects |  | main | ✓ |  |  |  | 0.086*** | 0.012 | *** | Table J.2, col (1), row ATT of Copilot |
| T1 | C |  | Average time to accept a PR | Complex projects |  | reference | ✓ |  |  |  |  |  |  | Table J.2, col (2), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | Complex projects |  | main | ✓ |  |  |  | 0.068** | 0.029 | ** | Table J.2, col (2), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (1 Day) | Complex projects |  | reference | ✓ |  |  |  |  |  |  | Table J.2, col (3), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (1 Day) | Complex projects |  | main | ✓ |  |  |  | 0.065*** | 0.014 | *** | Table J.2, col (3), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (3 Days) | Complex projects |  | reference | ✓ |  |  |  |  |  |  | Table J.2, col (4), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (3 Days) | Complex projects |  | main | ✓ |  |  |  | 0.071*** | 0.013 | *** | Table J.2, col (4), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (10 Days) | Complex projects |  | reference | ✓ |  |  |  |  |  |  | Table J.2, col (5), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (10 Days) | Complex projects |  | main | ✓ |  |  |  | 0.079*** | 0.014 | *** | Table J.2, col (5), row ATT of Copilot |
| T1 | C |  | Number of merged pull requests | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.1, col (1), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | Core developers |  | main | ✓ |  |  |  | 0.061*** | 0.008 | *** | Table K.1, col (1), row ATT of Copilot |
| T1 | C |  | Average time to accept a PR | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.1, col (2), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | Core developers |  | main | ✓ |  |  |  | 0.067*** | 0.023 | *** | Table K.1, col (2), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (1 Day) | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.1, col (3), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (1 Day) | Core developers |  | main | ✓ |  |  |  | 0.044*** | 0.011 | *** | Table K.1, col (3), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (3 Days) | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.1, col (4), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (3 Days) | Core developers |  | main | ✓ |  |  |  | 0.048*** | 0.01 | *** | Table K.1, col (4), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (10 Days) | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.1, col (5), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (10 Days) | Core developers |  | main | ✓ |  |  |  | 0.058*** | 0.01 | *** | Table K.1, col (5), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | Peripheral developers |  | robustness |  |  |  |  | 0.054*** | 0.008 | *** | Table K.2, col (1), row ATT of Copilot |
| T1 | T1 | C | Number of merged pull requests | Peripheral developers |  | robustness |  |  |  |  | 0.081*** | 0.018 | *** | Table M.2, col (1) Log (Peri_merged_PR), row ATT of Copilot |
| T1 | C |  | Average time to accept a PR | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.2, col (2), row ATT of Copilot |
| T1 | T1 | C | Average time to accept a PR | Peripheral developers |  | main | ✓ |  |  |  | 0.053* | 0.028 | * | Table K.2, col (2), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (1 Day) | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.2, col (3), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (1 Day) | Peripheral developers |  | main | ✓ |  |  |  | 0.023** | 0.01 | ** | Table K.2, col (3), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (3 Days) | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.2, col (4), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (3 Days) | Peripheral developers |  | main | ✓ |  |  |  | 0.024** | 0.012 | ** | Table K.2, col (4), row ATT of Copilot |
| T1 | C |  | Timely Merged PRs (10 Days) | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.2, col (5), row ATT of Copilot |
| T1 | T1 | C | Timely Merged PRs (10 Days) | Peripheral developers |  | main | ✓ |  |  |  | 0.036*** | 0.01 | *** | Table K.2, col (5), row ATT of Copilot |
| T1 | C |  | Developer coding participation | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.3, col (1), row ATT of Copilot |
| T1 | T1 | C | Developer coding participation | Core developers |  | main | ✓ |  |  |  | 0.055*** | 0.007 | *** | Table K.3, col (1), row ATT of Copilot |
| T1 | C |  | Individual productivity | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.3, col (2), row ATT of Copilot |
| T1 | T1 | C | Individual productivity | Core developers |  | main | ✓ |  |  |  | 0.056*** | 0.011 | *** | Table K.3, col (2), row ATT of Copilot |
| T1 | C |  | Code discussion volume | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.3, col (3), row ATT of Copilot |
| T1 | T1 | C | Code discussion volume | Core developers |  | main | ✓ |  |  |  | 0.041** | 0.019 | ** | Table K.3, col (3), row ATT of Copilot |
| T1 | C |  | Code discussion participation | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.3, col (4), row ATT of Copilot |
| T1 | T1 | C | Code discussion participation | Core developers |  | main | ✓ |  |  |  | 0.016*** | 0.005 | *** | Table K.3, col (4), row ATT of Copilot |
| T1 | C |  | Code discussion intensity | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table K.3, col (5), row ATT of Copilot |
| T1 | T1 | C | Code discussion intensity | Core developers |  | main | ✓ |  |  |  | 0.036** | 0.017 | ** | Table K.3, col (5), row ATT of Copilot |
| T1 | C |  | Developer coding participation | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.4, col (1), row ATT of Copilot |
| T1 | T1 | C | Developer coding participation | Peripheral developers |  | main | ✓ |  |  |  | 0.028*** | 0.005 | *** | Table K.4, col (1), row ATT of Copilot |
| T1 | C |  | Individual productivity | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.4, col (2), row ATT of Copilot |
| T1 | T1 | C | Individual productivity | Peripheral developers |  | main | ✓ |  |  |  | 0.022*** | 0.006 | *** | Table K.4, col (2), row ATT of Copilot |
| T1 | C |  | Code discussion volume | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.4, col (3), row ATT of Copilot |
| T1 | T1 | C | Code discussion volume | Peripheral developers |  | main | ✓ |  |  |  | 0.126*** | 0.033 | *** | Table K.4, col (3), row ATT of Copilot |
| T1 | C |  | Code discussion participation | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.4, col (4), row ATT of Copilot |
| T1 | T1 | C | Code discussion participation | Peripheral developers |  | main | ✓ |  |  |  | 0.023*** | 0.007 | *** | Table K.4, col (4), row ATT of Copilot |
| T1 | C |  | Code discussion intensity | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table K.4, col (5), row ATT of Copilot |
| T1 | T1 | C | Code discussion intensity | Peripheral developers |  | main | ✓ |  |  |  | 0.114*** | 0.026 | *** | Table K.4, col (5), row ATT of Copilot |
| T1 | C |  | New peripheral developers proportion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table K.5, col (1), row ATT of Copilot |
| T1 | T1 | C | New peripheral developers proportion | full sample |  | main | ✓ |  |  |  | 0.039*** | 0.003 | *** | Table K.5, col (1), row ATT of Copilot |
| T1 | C |  | New peripheral developers count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table K.5, col (2), row ATT of Copilot |
| T1 | T1 | C | New peripheral developers count | full sample |  | main | ✓ |  |  |  | 0.094*** | 0.007 | *** | Table K.5, col (2), row ATT of Copilot |
| T1 | C |  | High familiarity developer PR ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table L.2, col (1), row ATT of Copilot |
| T1 | T1 | C | High familiarity developer PR ratio | full sample |  | main | ✓ |  |  |  | 0.024*** | 0.004 | *** | Table L.2, col (1), row ATT of Copilot |
| T1 | C |  | High familiarity merge time ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table L.2, col (2), row ATT of Copilot |
| T1 | T1 | C | High familiarity merge time ratio | full sample |  | main | ✓ |  |  |  | -0.052*** | 0.009 | *** | Table L.2, col (2), row ATT of Copilot |
| T1 | C |  | Review to merge duration | Core developers |  | reference | ✓ |  |  |  |  |  |  | Table M.3, col (1), row ATT of Copilot |
| T1 | T1 | C | Review to merge duration | Core developers |  | main | ✓ |  |  |  | 0.074*** | 0.015 | *** | Table M.3, col (1), row ATT of Copilot |
| T1 | C |  | Review to merge duration | Peripheral developers |  | reference | ✓ |  |  |  |  |  |  | Table M.3, col (2), row ATT of Copilot |
| T1 | T1 | C | Review to merge duration | Peripheral developers |  | main | ✓ |  |  |  | 0.115*** | 0.014 | *** | Table M.3, col (2), row ATT of Copilot |
| T1 | C |  | Peripheral review to merge ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table M.3, col (3), row ATT of Copilot |
| T1 | T1 | C | Peripheral review to merge ratio | full sample |  | main | ✓ |  |  |  | 0.049*** | 0.016 | *** | Table M.3, col (3), row ATT of Copilot |
| T2 | C2 |  | Number of merged pull requests | full sample |  | reference | ✓ | 1247 |  |  |  |  |  | Table D.1, col (1) Log (Merged_PR), row ATT of Copilot |
| T2 | T2 | C2 | Number of merged pull requests | full sample |  | main | ✓ | 3215 |  |  | 0.031*** | 0.012 | *** | Table D.1, col (1) Log (Merged_PR), row ATT of Copilot |
| T2 | C2 |  | Average time to accept a PR | full sample |  | reference | ✓ | 1247 |  |  |  |  |  | Table D.1, col (2) Log (Merge_time), row ATT of Copilot |
| T2 | T2 | C2 | Average time to accept a PR | full sample |  | main | ✓ | 3215 |  |  | 0.055** | 0.027 | ** | Table D.1, col (2) Log (Merge_time), row ATT of Copilot |
| T2 | T2 | C2 | Average time to accept a PR | full sample |  | robustness |  | 3215 |  |  | 0.055** | 0.028 | ** | Table G.5, col (2) GSCM Within-IDE Analysis Log (Merge_time), row ATT of Copilot |
| T3 | C3 |  | Number of merged pull requests | full sample |  | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.2, col (1) Log (Merged_PR), row ATT of Copilot |
| T3 | T3 | C3 | Number of merged pull requests | full sample |  | main | ✓ | 1061 |  |  | 0.172*** | 0.027 | *** | Table E.2, col (1) Log (Merged_PR), row ATT of Copilot |
| T3 | C3 |  | Average time to accept a PR | full sample |  | reference | ✓ | 1061 | 4.09 |  |  |  |  | Table E.2, col (2) Log (Merge_time), row ATT of Copilot |
| T3 | T3 | C3 | Average time to accept a PR | full sample |  | main | ✓ | 1061 |  |  | 0.148*** | 0.043 | *** | Table E.2, col (2) Log (Merge_time), row ATT of Copilot |
| T3 | T3 | C3 | Average time to accept a PR | full sample |  | robustness |  | 1061 |  |  | 0.147*** | 0.044 | *** | Table G.5, col (6) PSM and DID Single Treatment Turn-on Time Log (Merge_time), row ATT of Copilot |
| T3 | C3 |  | Number of merged pull requests | full sample | Pre4m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre4m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Pre4m | main | ✓ | 1061 |  |  | -0.033 | 0.034 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre4m |
| T3 | C3 |  | Number of merged pull requests | full sample | Pre3m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre3m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Pre3m | main | ✓ | 1061 |  |  | -0.020 | 0.038 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre3m |
| T3 | C3 |  | Number of merged pull requests | full sample | Pre2m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre2m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Pre2m | main | ✓ | 1061 |  |  | -0.050 | 0.041 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre2m |
| T3 | C3 |  | Number of merged pull requests | full sample | Pre1m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre1m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Pre1m | main | ✓ | 1061 |  |  | -0.031 | 0.041 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Pre1m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post0m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post0m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post0m | main | ✓ | 1061 |  |  | 0.036 | 0.044 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post0m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post1m | reference | ✓ | 1061 | 2.05 |  |  |  |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post1m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post1m | main | ✓ | 1061 |  |  | 0.068 | 0.046 |  | Table E.3, col (1) PSM and DID Log (Merged_PR), row Copilot×Post1m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post2m | reference | ✓ |  | 2.05 |  |  |  |  | Table E.3, col (1), row Copilot×Post2m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post2m | main | ✓ |  |  |  | 0.097** | 0.047 | ** | Table E.3, col (1), row Copilot×Post2m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post3m | reference | ✓ |  | 2.05 |  |  |  |  | Table E.3, col (1), row Copilot×Post3m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post3m | main | ✓ |  |  |  | 0.042 | 0.046 |  | Table E.3, col (1), row Copilot×Post3m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post4m | reference | ✓ |  | 2.05 |  |  |  |  | Table E.3, col (1), row Copilot×Post4m |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post4m | main | ✓ |  |  |  | 0.159*** | 0.047 | *** | Table E.3, col (1), row Copilot×Post4m |
| T3 | C3 |  | Number of merged pull requests | full sample | Post5m+ | reference | ✓ |  | 2.05 |  |  |  |  | Table E.3, col (1), row Copilot×Post5m+ |
| T3 | T3 | C3 | Number of merged pull requests | full sample | Post5m+ | main | ✓ |  |  |  | 0.175*** | 0.042 | *** | Table E.3, col (1), row Copilot×Post5m+ |
| T3 | C3 |  | Average time to accept a PR | full sample | Pre4m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Pre4m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Pre4m | main | ✓ |  |  |  | 0.037 | 0.088 |  | Table E.3, col (2), row Copilot×Pre4m |
| T3 | C3 |  | Average time to accept a PR | full sample | Pre3m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Pre3m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Pre3m | main | ✓ |  |  |  | 0.094 | 0.09 |  | Table E.3, col (2), row Copilot×Pre3m |
| T3 | C3 |  | Average time to accept a PR | full sample | Pre2m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Pre2m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Pre2m | main | ✓ |  |  |  | 0.089 | 0.094 |  | Table E.3, col (2), row Copilot×Pre2m |
| T3 | C3 |  | Average time to accept a PR | full sample | Pre1m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Pre1m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Pre1m | main | ✓ |  |  |  | 0.100 | 0.094 |  | Table E.3, col (2), row Copilot×Pre1m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post0m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post0m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post0m | main | ✓ |  |  |  | 0.165* | 0.098 | * | Table E.3, col (2), row Copilot×Post0m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post1m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post1m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post1m | main | ✓ |  |  |  | 0.100 | 0.101 |  | Table E.3, col (2), row Copilot×Post1m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post2m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post2m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post2m | main | ✓ |  |  |  | 0.090 | 0.1 |  | Table E.3, col (2), row Copilot×Post2m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post3m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post3m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post3m | main | ✓ |  |  |  | 0.237** | 0.116 | ** | Table E.3, col (2), row Copilot×Post3m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post4m | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post4m |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post4m | main | ✓ |  |  |  | 0.325*** | 0.1 | *** | Table E.3, col (2), row Copilot×Post4m |
| T3 | C3 |  | Average time to accept a PR | full sample | Post5m+ | reference | ✓ |  | 4.09 |  |  |  |  | Table E.3, col (2), row Copilot×Post5m+ |
| T3 | T3 | C3 | Average time to accept a PR | full sample | Post5m+ | main | ✓ |  |  |  | 0.257*** | 0.075 | *** | Table E.3, col (2), row Copilot×Post5m+ |
| T3 | C3 |  | Number of merged pull requests | Complex vs Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.3, col (1), row Copilot*Complexity |
| T3 | T3 | C3 | Number of merged pull requests | Complex vs Simple projects |  | main | ✓ |  |  |  | 0.059 | 0.039 |  | Table J.3, col (1), row Copilot*Complexity |
| T3 | C3 |  | Average time to accept a PR | Complex vs Simple projects |  | reference | ✓ |  |  |  |  |  |  | Table J.3, col (2), row Copilot*Complexity |
| T3 | T3 | C3 | Average time to accept a PR | Complex vs Simple projects |  | main | ✓ |  |  |  | -0.003 | 0.063 |  | Table J.3, col (2), row Copilot*Complexity |
| T4 | C4 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table F.1, col Second-stage: (2) Log (merged_PR), row ATT of Copilot |
| T4 | T4 | C4 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.070*** | 0.017 | *** | Table F.1, col Second-stage: (2) Log (merged_PR), row ATT of Copilot |
| T4 | C4 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table F.1, col (3) Log (merge_time), row ATT of Copilot |
| T4 | T4 | C4 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.086** | 0.038 | ** | Table F.1, col (3) Log (merge_time), row ATT of Copilot |
| T5 | C5 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (1), row ATT of Copilot |
| T5 | T5 | C5 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.062*** | 0.007 | *** | Table G.1, col (1), row ATT of Copilot |
| T5 | C5 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.1, col (2), row ATT of Copilot |
| T5 | T5 | C5 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.080*** | 0.022 | *** | Table G.1, col (2), row ATT of Copilot |
| T5 | T5 | C5 | Average time to accept a PR | full sample |  | robustness |  |  |  |  | 0.077*** | 0.021 | *** | Table G.5, col (3), row ATT of Copilot |
| T6 | C6 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.2, col (1), row ATT of Copilot |
| T6 | T6 | C6 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.060*** | 0.008 | *** | Table G.2, col (1), row ATT of Copilot |
| T6 | C6 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.2, col (2), row ATT of Copilot |
| T6 | T6 | C6 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.074*** | 0.022 | *** | Table G.2, col (2), row ATT of Copilot |
| T6 | T6 | C6 | Average time to accept a PR | full sample |  | robustness |  |  |  |  | 0.072*** | 0.023 | *** | Table G.5, col (4), row ATT of Copilot |
| T7 | C7 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.3, col (1), row ATT of Copilot |
| T7 | T7 | C7 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.057*** | 0.008 | *** | Table G.3, col (1), row ATT of Copilot |
| T7 | C7 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.3, col (2), row ATT of Copilot |
| T7 | T7 | C7 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.088*** | 0.021 | *** | Table G.3, col (2), row ATT of Copilot |
| T7 | T7 | C7 | Average time to accept a PR | full sample |  | robustness |  |  |  |  | 0.087*** | 0.021 | *** | Table G.5, col (5), row ATT of Copilot |
| T8 | C8 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.6, col (1), row ATT of Copilot |
| T8 | T8 | C8 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.029*** | 0.008 | *** | Table G.6, col (1), row ATT of Copilot |
| T8 | C8 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.6, col (2), row ATT of Copilot |
| T8 | T8 | C8 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.036** | 0.018 | ** | Table G.6, col (2), row ATT of Copilot |
| T9 | C9 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.7, col (1), row ATT of Copilot |
| T9 | T9 | C9 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.013** | 0.006 | ** | Table G.7, col (1), row ATT of Copilot |
| T9 | C9 |  | Average time to accept a PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.7, col (2), row ATT of Copilot |
| T9 | T9 | C9 | Average time to accept a PR | full sample |  | main | ✓ |  |  |  | 0.083*** | 0.015 | *** | Table G.7, col (2), row ATT of Copilot |
| T10 | C10 |  | Number of merged pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table G.8, col Log (Merged_PR), row ATT of Copilot |
| T10 | T10 | C10 | Number of merged pull requests | full sample |  | main | ✓ |  |  |  | 0.066*** | 0.006 | *** | Table G.8, col Log (Merged_PR), row ATT of Copilot |

### Checks: 32 failing, 432 warnings

- **fail** `tasks[0].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[0].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[1].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[1].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[2].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[2].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[3].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[3].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[4].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[4].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[5].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[5].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[6].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[6].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[7].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[7].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[8].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[8].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[9].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `tasks[9].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 15): "we focus on projects with at least three developers contributing each month"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[1].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.004 does not appear in its quote
- **fail** `tasks[0].results[8].effect:se` number_not_in_quote: se = 0.005 does not appear in its quote
- **fail** `tasks[0].results[12].effect:se` number_not_in_quote: se = 0.005 does not appear in its quote
- **fail** `tasks[0].results[14].effect:se` number_not_in_quote: se = 0.014 does not appear in its quote
- **fail** `tasks[0].results[22].effect:se` number_not_in_quote: se = 0.009 does not appear in its quote
- **fail** `tasks[0].results[24].effect:se` number_not_in_quote: se = 0.009 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.008 does not appear in its quote
- **fail** `tasks[0].results[40].effect:se` number_not_in_quote: se = 0.017 does not appear in its quote
- **fail** `tasks[0].results[42].effect:se` number_not_in_quote: se = 0.036 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 139329 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` n_not_in_quote: n = 3146 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` n_not_in_quote: n = 4491 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 139329 is on the cited page but not in the quote
- …
