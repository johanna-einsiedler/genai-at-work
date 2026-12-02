# Split extraction, a trial — When Influencers Delegate Replies: How Social AI Agents Shape User Engagement (0127d35cdad2)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 107,152 input and 59,375 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | User engagement with influencer posts | Users who commented on an influencer's first-day post with the AI agent feature activated, tracked over time for their engagement. | Users who commented on influencers' first-day posts on Weibo | p. 9 ✓ “To assess the impact of receiving an AI reply, we track both groups’ commenting behaviors on posts published by the same influencer throughout the observation window.” |
| T2 | Influencer content creation | Influencers who adopted the AI agent feature compared to matched nonadopters, tracked for their content creation productivity. | Top influencers on Weibo | p. 14 ✓ “we conduct an influencer-level DID analysis comparing content creation patterns between adopting influencers and a matched set of nonadopters” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control users | Did not receive an AI reply | Users who commented on the same post but never received an AI reply | 21407 | p. 9 ✓ “This procedure leads to 448 first-day posts, 1,238 treated users, and 21,407 control users.” | p. 9 ✓ “treatment group, while those who commented on the same post but never received an AI reply throughout the observation period” |
| T1 | T1 |  |  | Treated users | Received an AI reply from the influencer's social AI agent | Users who commented on first-day posts and received an AI reply | 1238 | p. 9 ✓ “This procedure leads to 448 first-day posts, 1,238 treated users, and 21,407 control users.” | p. 8 ✓ “Users who commented on such first-day posts and received an AI reply constitute the Figure 2. (Color online” |
| C2 | T2 | yes | no_ai_concurrent | Matched nonadopters | Did not adopt the AI agent feature | Matched set of nonadopting influencers |  |  | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters” |
| T2 | T2 |  |  | Adopting influencers | Adopted the AI agent feature | Influencers who activated the AI agent feature |  |  | p. 15 ✓ “adopting the AI agent significantly increases influencers’ content productivity, reflected in higher frequencies” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_commented_posts | CommentedPosts | posts per day | up | behaviour |  | other | worker | measured by the daily number of posts from an influencer that a user comments on | p. 9 ✓ “Our outcome variable, CommentedPosts, captures user commenting behavior, measured by the daily number of posts from an influencer that a user comments on.” |
| O_sponsored_posts | CommentedSponsoredPosts | posts per day | up | behaviour |  | other | worker | capture the number of sponsored posts a user comments on | p. 14 ✓ “Using this classification, we construct two outcome variables: CommentedSponsoredPosts and CommentedNonSponsoredPosts” |
| O_nonsponsored_posts | CommentedNonSponsoredPosts | posts per day | up | behaviour |  | other | worker | capture the number of nonsponsored posts a user comments on | p. 14 ✓ “which capture the number of sponsored and nonsponsored posts a user comments on, respectively.” |
| O_reposted_posts | RepostedPosts | posts per day | up | behaviour |  | other | worker | capturing the number of posts a user reposts from the influencer each day | p. 14 ✓ “the variable RepostedPosts, capturing the number of posts a user reposts from the influencer each day” |
| O_original_posts | Original posts | posts per period | up | performance | output_count | productivity_time | worker | number of original posts they produced | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts” |
| O_video_posts | Video posts | posts per period | up | performance | output_count | productivity_time | worker | number of video posts they produced | p. 14 ✓ “(b) video posts, and (c) promotional posts they produced.” |
| O_promotional_posts | Promotional posts | posts per period | up | performance | output_count | productivity_time | worker | number of promotional posts they produced | p. 15 ✓ “reflected in higher frequencies of all three post types.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_1 | T1 | T1 vs C | O_commented_posts | full sample |  | ai_vs_no_ai |  | Table 2 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts. | p. 9 ✓ “Table 2 presents the estimation results.” |
| E_2 | T1 | T1 vs C | O_commented_posts | loyal fan vs non-fan |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for loyal fan vs non-fan. | p. 13 ✓ “first, receiving an AI reply has a more pronounced positive effect on engagement for fans” |
| E_3 | T1 | T1 vs C | O_commented_posts | commercialized vs non-commercialized influencer |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for commercialized vs non-commercialized influencer. | p. 13 ✓ “Second, the effect diminishes for commercialized influencers, as users may interpret AI replies from these accounts as a commercial strategy” |
| E_4 | T1 | T1 vs C | O_commented_posts | technology vs non-technology influencer |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for technology vs non-technology influencer. | p. 13 ✓ “Third, receiving an AI reply has a weaker effect for technology influencers compared with nontechnology influencers” |
| E_5 | T1 | T1 vs C | O_commented_posts | high vs low influencer previous reply rate |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for high vs low influencer previous reply rate. | p. 13 ✓ “The negative coefficient of the interaction term AIReply × InfluencerPrevReplyRate indicates that the treatment effect is stronger when influencers have low previous reply rates” |
| E_6 | T1 | T1 vs C | O_commented_posts | influencer personally replied vs did not reply in focal post |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for influencer personally replied vs did not reply in focal post. | p. 13 ✓ “In addition, the coefficient of AIReply × InfluencerReplied is also negative.” |
| E_7 | T1 | T1 vs C | O_commented_posts | high vs low AI reply prevalence |  | interaction |  | Table 5 | In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for high vs low AI reply prevalence. | p. 13 ✓ “Results in column (6) of Table 5 also show that AI reply effectiveness weakens as AI replies become more prevalent” |
| E_8 | T1 | T1 vs C | O_sponsored_posts | full sample |  | ai_vs_no_ai |  | Table 6 | In User engagement with influencer posts, Treated users versus Control users on CommentedSponsoredPosts. | p. 14 ✓ “Results in Table 6 show that the coefficients of AIReply are positive and statistically significant for both types of content” |
| E_9 | T1 | T1 vs C | O_nonsponsored_posts | full sample |  | ai_vs_no_ai |  | Table 6 | In User engagement with influencer posts, Treated users versus Control users on CommentedNonSponsoredPosts. | p. 14 ✓ “suggesting that receiving an AI reply boosts user engagement with influencer posts regardless of sponsorship” |
| E_10 | T1 | T1 vs C | O_reposted_posts | full sample |  | ai_vs_no_ai |  | Table 7 | In User engagement with influencer posts, Treated users versus Control users on RepostedPosts. | p. 14 ✓ “As shown in Table 7 , the coefficients on AIReply are positive and statistically significant across all specifications.” |
| E_11 | T2 | T2 vs C2 | O_original_posts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer content creation, Adopting influencers versus Matched nonadopters on Original posts. | p. 15 ✓ “in Table 8 show that adopting the AI agent significantly increases influencers’ content productivity, reflected in higher frequencies of all three post types.” |
| E_12 | T2 | T2 vs C2 | O_video_posts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer content creation, Adopting influencers versus Matched nonadopters on Video posts. | p. 15 ✓ “demonstrating the additional value of AI agent adoption.” |
| E_13 | T2 | T2 vs C2 | O_promotional_posts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer content creation, Adopting influencers versus Matched nonadopters on Promotional posts. | p. 15 ✓ “adopting the AI agent significantly increases influencers’ content productivity” |

## b. The exhibits as printed

### Table 1 (p. 4) — Representative Examples of AI-Powered Systems and Their Characteristics

Cells found on the page: 4/4 (table_cells).

| Category | Definition | Example application | Example studies | Technology | Purpose | Identity |
|---|---|---|---|---|---|---|
| Customer service bot | Bot designed to provide assistance in service-oriented environments | Bank of America’s Erica | Schanke et al. ( 2021 ), Han et al. ( 2023 ) | Rule-based NLP → LLM | Functional (problem solving) | Bot identity |
| Utility bot | Bot that performs functional, non-social tasks (e.g., moderation, summarization) | AutoModerator on Reddit | He et al. ( 2025 ), Qin et al. ( 2024 ) | Rule-based NLP → LLM | Functional (information management) | Bot identity |
| Impersonation bot | Bot that mimics real individuals to deceive or manipulate | Manipulative bot on Twitter | Benjamin and Raghu ( 2023 ), De Lima Salge et al. ( 2022 ) | Rule-based NLP → LLM | Social (information manipulation) | Impersonated identity |
| Social bot | Bot with an independent persona that interacts autonomously on social platforms | Weibo’s CommentRobot | Gao et al. ( 2025 ) | LLM | Social (user engagement) | Bot identity |
| Social AI agent | AI agent delegated by a human to manage social interactions on their behalf | Influencer’s AI agent on Weibo | This study | LLM | Social (relationship management) | Human delegates |

### Table 2 (p. 9) — TWFE Analysis

Cells found on the page: 25/25 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AIReply | 0.1074*** | 0.1046*** | 0.0982*** | 0.0962*** | 0.1630*** | 0.1598*** |
| AIReply (SE) | (0.0207) | (0.0206) | (0.0236) | (0.0234) | (0.0329) | (0.0325) |
| User controls |  | ✓ |  | ✓ |  | ✓ |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Post fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R2 | 0.51 | 0.52 | 0.50 | 0.51 | 0.47 | 0.47 |
| Observations | 1,403,990 | 1,403,990 | 199,950 | 199,950 | 88,040 | 88,040 |

*Notes:* Note. *** p < 0.01; ** p < 0.05; * p < 0.1. Standard errors in parentheses are clustered at the user level.

### Table 3 (p. 10) — Summary of Robustness Checks

Cells found on the page: 10/10 (table_cells).

| Robustness check | Description | Table/figure |
|---|---|---|
| Event study analysis | Tests parallel pretrend assumptions and examines the duration of treatment effect. | Figure E.1 |
| Heterogeneity-robust estimators | Employs alternative estimators developed by Callaway and Sant’Anna ( 2021 ) and Sun and Abraham ( 2021 ) that accommodate treatment effect heterogeneity in staggered adoption designs. | Figure E.3 |
| Alternative specifications | Estimates Poisson models to account for the fact that the outcome is a count variable. | Table E.1 |
| Alternative specifications | Constructs a binary outcome variable to test effect on commenting likelihood. | Table E.2 |
| Comment hour fixed effects | Controls for potential systematic differences in engagement patterns across different comment hours. | Table E.3 |
| Selection bias | Examines whether AI agents systematically target specific user types (based on user profiles and prior commenting activity) or comment characteristics (such as content similarity and toxicity). | Table E.4 |
| Spillover effects on control users | Addresses potential threats to SUTVA (that control users may be affected by observing AI replies to others or receiving AI replies elsewhere) by constructing three alternative control groups with minimal possible exposure to AI replies. | Figure E.4, Figure E.5, Table E.5 |
| Later-adopting influencer cohort | Assesses generalizability of effects across influencers adopting at different times. | Table E.6 |
| Posts without human replies | Analyzes posts with no human replies to isolate the effect of AI replies. | Table E.7 |

### Table 4 (p. 11) — Mechanism Tests

Cells found on the page: 45/45 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| AIReplyContentRelevance | 0.1735*** |  |  | 0.1720*** |  |  | 0.2259*** |  |  |
| AIReplyContentRelevance (SE) | (0.0332) |  |  | (0.0388) |  |  | (0.0488) |  |  |
| AIReplyStyleAlignment |  | 0.2797*** |  |  | 0.2486*** |  |  | 0.3144*** |  |
| AIReplyStyleAlignment (SE) |  | (0.0711) |  |  | (0.0770) |  |  | (0.0751) |  |
| AIReplyLatency |  |  | 0.6505*** |  |  | 0.6953** |  |  | 0.8639** |
| AIReplyLatency (SE) |  |  | (0.2407) |  |  | (0.2808) |  |  | (0.4008) |
| AIReplyLatency2 |  |  | 0.0218*** |  |  | 0.0233** |  |  | 0.0290** |
| AIReplyLatency2 (SE) |  |  | (0.0080) |  |  | (0.0094) |  |  | (0.0134) |
| User controls | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Post fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R2 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.51 | 0.47 | 0.47 | 0.47 |
| Observations | 1,403,990 | 1,403,990 | 1,403,990 | 199,950 | 199,950 | 199,950 | 88,040 | 88,040 | 88,040 |

*Notes:* Note. Standard errors in parentheses are clustered at the user level. ***p < 0:0 1; **p < 0:05; *p < 0:1.

### Table 5 (p. 12) — Heterogeneity Analysis

Cells found on the page: 37/37 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AIReply | 0.0488** | 0.1862*** | 0.2155*** | 0.1115*** | 0.1910*** | 0.1695*** |
| AIReply (SE) | (0.0193) | (0.0442) | (0.0374) | (0.0218) | (0.0417) | (0.0298) |
| AIReply × UserIsFan | 0.0988*** |  |  |  |  |  |
| AIReply × UserIsFan (SE) | (0.0379) |  |  |  |  |  |
| AIReply × InfluencerCommercialized |  | 0.1320*** |  |  |  |  |
| AIReply × InfluencerCommercialized (SE) |  | (0.0476) |  |  |  |  |
| AIReply × TechInfluencer |  |  | 0.2133*** |  |  |  |
| AIReply × TechInfluencer (SE) |  |  | (0.0410) |  |  |  |
| AIReply × InfluencerPrevReplyRate |  |  |  | 0.2503*** |  |  |
| AIReply × InfluencerPrevReplyRate (SE) |  |  |  | (0.0859) |  |  |
| AIReply × InfluencerReplied |  |  |  |  | 0.1553*** |  |
| AIReply × InfluencerReplied (SE) |  |  |  |  | (0.0441) |  |
| AIReply × AIReplyPrevalence |  |  |  |  |  | 0.0004*** |
| AIReply × AIReplyPrevalence (SE) |  |  |  |  |  | (0.0000) |
| User controls | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Post fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R2 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 |
| Observations | 1,403,990 | 1,403,990 | 1,403,990 | 1,403,990 | 1,403,990 | 1,403,990 |

*Notes:* Note. Standard errors in parentheses are clustered at the user level. ***p < 0:0 1; **p < 0:05; *p < 0:1.

### Table 6 (p. 14) — Effect on Sponsored vs. Nonsponsored Posts

Cells found on the page: 25/25 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AIReply | 0.0461*** | 0.0386*** | 0.0747*** | 0.0585*** | 0.0576*** | 0.0850*** |
| AIReply (SE) | (0.0101) | (0.0116) | (0.0142) | (0.0129) | (0.0144) | (0.0214) |
| User controls | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Post fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R2 | 0.38 | 0.34 | 0.31 | 0.50 | 0.51 | 0.45 |
| Observations | 1,403,990 | 199,950 | 88,040 | 1,403,990 | 199,950 | 88,040 |

*Notes:* Note. Standard errors in parentheses are clustered at the user level. ***p < 0:0 1; **p < 0:05; *p < 0:1.

### Table 7 (p. 15) — Effect on Reposts

Cells found on the page: 25/25 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AIReply | 0.0438*** | 0.0403*** | 0.0444*** | 0.0420*** | 0.0693*** | 0.0646*** |
| AIReply (SE) | (0.0144) | (0.0141) | (0.0150) | (0.0147) | (0.0192) | (0.0185) |
| User controls | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Post fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R2 | 0.56 | 0.56 | 0.71 | 0.72 | 0.49 | 0.50 |
| Observations | 1,403,990 | 1,403,990 | 199,950 | 199,950 | 88,040 | 88,040 |

*Notes:* Note. Standard errors in parentheses are clustered at the user level. ***p < 0:0 1; **p < 0:05; *p < 0:1.

### Table 8 (p. 15) — Effect on Influencers’ Content Creation

Cells found on the page: 18/18 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AIAgentAdoption | 1.3369*** | 1.3369*** | 0.6686*** | 0.6686*** | 0.1645** | 0.1645** |
| AIAgentAdoption (SE) | (0.5097) | (0.5309) | (0.2528) | (0.2572) | (0.0667) | (0.0708) |
| User fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Day fixed effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Observations | 24,034 | 24,034 | 24,034 | 24,034 | 24,034 | 24,034 |

*Notes:* Note. Standard errors in parentheses are clustered at the influencer level. ***p < 0:0 1; **p < 0:05; *p < 0:1.

### Figure 1 (p. 2) — Interaction Modes: Human-Human, Human-AI, and Human-AI Delegation

Figure illustrates different interaction modes without any printed numbers.

### Figure 2 (p. 8) — Example of an AI Reply

Screenshot example of an AI reply without statistical or effect numbers.

### Numbers stated in the text

- p. 3 ✓ “We leverage the July 2024 rollout of a social AI agent feature on Weibo, which allows influencers to activate LLM-powered agents that automatically generate and send a single reply to some users’ comments.” — Rollout date and intervention definition.
- p. 3 ✓ “We find that receiving an AI reply significantly increases user engagement, with treated users exhibiting a 41% increase in subsequent commenting activity compared with their counterfactuals in the control group.” — Main treatment effect on user engagement.
- p. 7 ✓ “Our data come from Weibo, one of the most popular social media platforms in China, with 260 million daily active users as of 2024 (Statista 2024 ).” — Setting platform active user base.
- p. 7 ✓ “In our sample, influencers publish an average of 10 posts per day.” — Influencer posting frequency in the sample.
- p. 7 ✓ “Collectively, they engage an estimated 300 million active followers on the platform.” — Total followers engaged by influencers in the sample.
- p. 7 ✓ “The AI agent feature was first introduced as a small-scale trial in May 2024, with additional details released on June 21, 2024.” — Trial launch date.
- p. 8 ✓ “By monitoring these rankings over four consecutive weeks in August 2024, we compile a data set of 17,359 top influencers.” — Initial sample size of influencers.
- p. 8 ✓ “Notably, only high-profile influencers with substantial reach, such as at least 300,000 total post views in a month, are eligible for the AI agent feature.” — Eligibility threshold for the AI agent feature.
- p. 8 ✓ “As a result, we identify 225 influencers whose feature activation date falls within our observation window.” — Final sample size of treated influencers.
- p. 9 ✓ “This procedure leads to 448 first-day posts, 1,238 treated users, and 21,407 control users.” — Final sample sizes for posts, treated users, and control users.
- p. 10 ✓ “In terms of magnitude, based on the full sample estimation, treated users comment on approximately 0.1 more posts per day compared with control users, which translates to a 41% increase relative to the baseline average of 0.255 posts commented per day in the pretreatment period.” — Average treatment effect on commenting frequency.
- p. 10 ✓ “Although the effect tapers off around day 15, this is reasonable given that the treatment is receiving a single AI reply; observing effects lasting two weeks is already substantial.” — Duration of the treatment effect.
- p. 10 ✓ “To examine the generalizability, we identified 91 influencers who activated the feature in January–February 2025, well after the initial launch, and replicated our analysis for this later-adopting cohort.” — Number of influencers in the later-adopting cohort robustness check.
- p. 11 ✓ “In our sample, the mean of AIReplyLatency for treatment group users is 0.03 days (45 minutes).” — Average latency of AI replies for treated users.
- p. 11 ✓ “For the control group, we impute AIReplyLatency to 30 days.” — Imputed latency value for the control group.
- p. 13 ✓ “To manage scale, we apply this classifier to a random 1% sample of all comments posted by users in the entire observation window.” — Sample proportion used for sentiment classification.
- p. 13 ✓ “The results show that only 0.7% of comments are negative, whereas 99.3% are nonnegative.” — Percentage of negative versus nonnegative comments.
- p. 14 ✓ “Users who receive an AI reply repost approximately 0.04 more posts per day—an increase of 43% from the pretreatment average of 0.09 posts.” — Treatment effect on reposting frequency.
- p. 16 ✓ “Our findings demonstrate that AI replies can effectively increase audience engagement at minimal marginal cost, with a single reply triggering approximately two weeks of increased commenting behavior.” — Duration of the treatment effect on engagement.
- p. 17 ✓ “One concern is users’ potential misattribution of AI replies to influencers despite the AI tag; however, our survey (N  300) shows that 83% of respondents correctly recognized the replies as AI generated (see Online Appendix B for details).” — Survey sample size and accuracy in recognizing AI replies.

## c. The estimates mapped to the estimands

### E_1 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | Table 2, col (1), row AIReply | TWFE, full sample without user controls |  | 0.255 |  |  |  |  | 1403990 | 0.1074*** | 0.1074 | difference_in_differences | posts per day | 0.0207 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074***” |  |
| E1_2 | main | Table 2, col (2), row AIReply | TWFE, full sample with user controls |  | 0.255 |  |  |  |  | 1403990 | 0.1046*** | 0.1046 | difference_in_differences | posts per day | 0.0206 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046***” | p. 10 ✓ “treated users comment on approximately 0.1 more posts per day compared with control users” |
| E1_3 | robustness | Table 2, col (3), row AIReply | TWFE on PSM sample, without user controls |  | 0.255 |  |  |  |  | 199950 | 0.0982*** | 0.0982 | difference_in_differences | posts per day | 0.0236 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982***” |  |
| E1_4 | robustness | Table 2, col (4), row AIReply | TWFE on PSM sample, with user controls |  | 0.255 |  |  |  |  | 199950 | 0.0962*** | 0.0962 | difference_in_differences | posts per day | 0.0234 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962***” |  |
| E1_5 | robustness | Table 2, col (5), row AIReply | TWFE on CEM sample, without user controls |  | 0.255 |  |  |  |  | 88040 | 0.1630*** | 0.163 | difference_in_differences | posts per day | 0.0329 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630***” |  |
| E1_6 | robustness | Table 2, col (6), row AIReply | TWFE on CEM sample, with user controls |  | 0.255 |  |  |  |  | 88040 | 0.1598*** | 0.1598 | difference_in_differences | posts per day | 0.0325 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |
| E1_7 | supporting | text | Percentage change |  | 0.255 |  |  |  |  |  | 41% | 41 | percent_change | percent |  |  |  |  |  |  | p. 10 ✓ “which translates to a 41% increase relative to the baseline average” |  |

*Why E1_2 is the main estimate:* The full-sample estimate with the paper's preferred controls, quoted in the text.

### E_2 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for loyal fan vs non-fan.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 5, col (1), row AIReply × UserIsFan | TWFE, interaction with UserIsFan |  |  |  |  |  |  | 1403990 | 0.0988*** | 0.0988 | interaction | posts per day | 0.0379 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × UserIsFan \| 0.0988***” |  |

*Why E2_1 is the main estimate:* Main interaction specification.

### E_3 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for commercialized vs non-commercialized influencer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 5, col (2), row AIReply × InfluencerCommercialized | TWFE, interaction with InfluencerCommercialized |  |  |  |  |  |  | 1403990 | 0.1320*** | 0.132 | interaction | posts per day | 0.0476 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerCommercialized \|  \| 0.1320***” |  |

*Why E3_1 is the main estimate:* Main interaction specification.

### E_4 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for technology vs non-technology influencer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 5, col (3), row AIReply × TechInfluencer | TWFE, interaction with TechInfluencer |  |  |  |  |  |  | 1403990 | 0.2133*** | 0.2133 | interaction | posts per day | 0.041 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × TechInfluencer \|  \|  \| 0.2133***” |  |

*Why E4_1 is the main estimate:* Main interaction specification.

### E_5 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for high vs low influencer previous reply rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 5, col (4), row AIReply × InfluencerPrevReplyRate | TWFE, interaction with InfluencerPrevReplyRate |  |  |  |  |  |  | 1403990 | 0.2503*** | 0.2503 | interaction | posts per day | 0.0859 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerPrevReplyRate \|  \|  \|  \| 0.2503***” |  |

*Why E5_1 is the main estimate:* Main interaction specification.

### E_6 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for influencer personally replied vs did not reply in focal post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 5, col (5), row AIReply × InfluencerReplied | TWFE, interaction with InfluencerReplied |  |  |  |  |  |  | 1403990 | 0.1553*** | 0.1553 | interaction | posts per day | 0.0441 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerReplied \|  \|  \|  \|  \| 0.1553***” |  |

*Why E6_1 is the main estimate:* Main interaction specification.

### E_7 — In User engagement with influencer posts, Treated users versus Control users on CommentedPosts, for high vs low AI reply prevalence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 5, col (6), row AIReply × AIReplyPrevalence | TWFE, interaction with AIReplyPrevalence |  |  |  |  |  |  | 1403990 | 0.0004*** | 0.0004 | interaction | posts per day | 0.0 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × AIReplyPrevalence \|  \|  \|  \|  \|  \| 0.0004***” |  |

*Why E7_1 is the main estimate:* Main interaction specification.

### E_8 — In User engagement with influencer posts, Treated users versus Control users on CommentedSponsoredPosts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 6, col (1), row AIReply | TWFE on sponsored posts, full sample |  |  |  |  |  |  | 1403990 | 0.0461*** | 0.0461 | difference_in_differences | posts per day | 0.0101 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461***” |  |
| E8_2 | robustness | Table 6, col (2), row AIReply | TWFE on sponsored posts, PSM sample |  |  |  |  |  |  | 199950 | 0.0386*** | 0.0386 | difference_in_differences | posts per day | 0.0116 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386***” |  |
| E8_3 | robustness | Table 6, col (3), row AIReply | TWFE on sponsored posts, CEM sample |  |  |  |  |  |  | 88040 | 0.0747*** | 0.0747 | difference_in_differences | posts per day | 0.0142 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747***” |  |

*Why E8_1 is the main estimate:* Full sample estimate for sponsored posts.

### E_9 — In User engagement with influencer posts, Treated users versus Control users on CommentedNonSponsoredPosts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 6, col (4), row AIReply | TWFE on nonsponsored posts, full sample |  |  |  |  |  |  | 1403990 | 0.0585*** | 0.0585 | difference_in_differences | posts per day | 0.0129 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585***” |  |
| E9_2 | robustness | Table 6, col (5), row AIReply | TWFE on nonsponsored posts, PSM sample |  |  |  |  |  |  | 199950 | 0.0576*** | 0.0576 | difference_in_differences | posts per day | 0.0144 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576***” |  |
| E9_3 | robustness | Table 6, col (6), row AIReply | TWFE on nonsponsored posts, CEM sample |  |  |  |  |  |  | 88040 | 0.0850*** | 0.085 | difference_in_differences | posts per day | 0.0214 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850***” |  |

*Why E9_1 is the main estimate:* Full sample estimate for nonsponsored posts.

### E_10 — In User engagement with influencer posts, Treated users versus Control users on RepostedPosts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 7, col (1), row AIReply | TWFE on reposted posts, full sample |  | 0.09 |  |  |  |  | 1403990 | 0.0438*** | 0.0438 | difference_in_differences | posts per day | 0.0144 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438***” | p. 14 ✓ “Users who receive an AI reply repost approximately 0.04 more posts per day” |
| E10_2 | supporting | Table 7, col (2), row AIReply | TWFE on reposted posts, full sample |  | 0.09 |  |  |  |  | 1403990 | 0.0403*** | 0.0403 | difference_in_differences | posts per day | 0.0141 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403***” |  |
| E10_3 | robustness | Table 7, col (3), row AIReply | TWFE on reposted posts, PSM sample |  | 0.09 |  |  |  |  | 199950 | 0.0444*** | 0.0444 | difference_in_differences | posts per day | 0.015 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444***” |  |
| E10_4 | robustness | Table 7, col (4), row AIReply | TWFE on reposted posts, PSM sample |  | 0.09 |  |  |  |  | 199950 | 0.0420*** | 0.042 | difference_in_differences | posts per day | 0.0147 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420***” |  |
| E10_5 | robustness | Table 7, col (5), row AIReply | TWFE on reposted posts, CEM sample |  | 0.09 |  |  |  |  | 88040 | 0.0693*** | 0.0693 | difference_in_differences | posts per day | 0.0192 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693***” |  |
| E10_6 | robustness | Table 7, col (6), row AIReply | TWFE on reposted posts, CEM sample |  | 0.09 |  |  |  |  | 88040 | 0.0646*** | 0.0646 | difference_in_differences | posts per day | 0.0185 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646***” |  |
| E10_7 | supporting | text | Percentage change |  | 0.09 |  |  |  |  |  | 43% | 43 | percent_change | percent |  |  |  |  |  |  | p. 14 ✓ “an increase of 43% from the pretreatment average” |  |

*Why E10_1 is the main estimate:* Full sample estimate for reposts.

### E_11 — In Influencer content creation, Adopting influencers versus Matched nonadopters on Original posts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 8, col (1), row AIAgentAdoption | SUNAB estimator for influencer content creation |  |  |  |  |  |  | 24034 | 1.3369*** | 1.3369 | difference_in_differences | posts per period | 0.5097 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369***” |  |
| E11_2 | robustness | Table 8, col (2), row AIAgentAdoption | CSDID estimator for influencer content creation |  |  |  |  |  |  | 24034 | 1.3369*** | 1.3369 | difference_in_differences | posts per period | 0.5309 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369***” |  |

*Why E11_1 is the main estimate:* Preferred estimator (SUNAB) for staggered adoption.

### E_12 — In Influencer content creation, Adopting influencers versus Matched nonadopters on Video posts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 8, col (3), row AIAgentAdoption | SUNAB estimator for influencer content creation |  |  |  |  |  |  | 24034 | 0.6686*** | 0.6686 | difference_in_differences | posts per period | 0.2528 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686***” |  |
| E12_2 | robustness | Table 8, col (4), row AIAgentAdoption | CSDID estimator for influencer content creation |  |  |  |  |  |  | 24034 | 0.6686*** | 0.6686 | difference_in_differences | posts per period | 0.2572 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686***” |  |

*Why E12_1 is the main estimate:* Preferred estimator (SUNAB) for staggered adoption.

### E_13 — In Influencer content creation, Adopting influencers versus Matched nonadopters on Promotional posts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 8, col (5), row AIAgentAdoption | SUNAB estimator for influencer content creation |  |  |  |  |  |  | 24034 | 0.1645** | 0.1645 | difference_in_differences | posts per period | 0.0667 |  |  | <0.05 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645**” |  |
| E13_2 | robustness | Table 8, col (6), row AIAgentAdoption | CSDID estimator for influencer content creation |  |  |  |  |  |  | 24034 | 0.1645** | 0.1645 | difference_in_differences | posts per period | 0.0708 |  |  | <0.05 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645**” |  |

*Why E13_1 is the main estimate:* Preferred estimator (SUNAB) for staggered adoption.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, rows AIReplyContentRelevance, AIReplyStyleAlignment, AIReplyLatency, AIReplyLatency2: mechanism effects of AI reply characteristics on user engagement
- Table 5, row AIReply: main effect in interaction models

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 7 ✓) |
| period_start_year | 2024 (p. 8 ✓) |
| period_start_month | 7 |
| period_end_year | 2024 (p. 8 ✓) |
| period_end_month | 8 |
| sample_size | 22645 (p. 9 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| preregistration_id | null (p. 1 ✓) |
| also_reported_in | null (p. 1 ✓) |
| incentivized | "not_stated" (p. 1 ✓) |
| focus_topic | "other" [proposed: user engagement] (p. 3 ✓) |
| focus_topic_secondary | [] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The study observes AI replies generated by a platform feature (natural experiment) and estimates effects on users (Task 1) and on the influencers themselves (Task 2)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "replying to user comments" |
| task_label | "customer_interaction" (p. 1 ✓) |
| soc_major_group | "27" (p. 1 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Reversed design: the AI agent replies to user comments in place of the human influencer, and outcomes are measured on the users (recipients)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control users" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "users who commented on the same post but did not receive a reply." (p. 3 ✓) |
| sample_population_type | "recipients" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 21407 (p. 9 ✓) |
| arm_description | "Did not receive an AI reply" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated users" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "users whose comments on a given influencer's post received an AI reply" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 1238 (p. 9 ✓) |
| arm_description | "Received an AI reply from the influencer's social AI agent" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Weibo's social AI agent" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "content creation" |
| task_label | "writing_editing" (p. 14 ✓) |
| soc_major_group | "27" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Measures whether adopting the AI agent for managing interactions increases the influencers' own content creation productivity." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Matched nonadopters" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "matched set of nonadopters" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Did not adopt the AI agent feature" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null (p. 14 ✓) |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null (p. 14 ✓) |
| is_agentic | null (p. 14 ✓) |
| ai_measure | null (p. 14 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Adopting influencers" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adopting influencers" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Adopted the AI agent feature" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Weibo's social AI agent" (p. 7 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 2 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 45 result row(s) (13 reference-arm rows, 25 marked main). Quotes found: 161/161.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | CommentedPosts | full sample |  | reference |  |  | 0.255 |  |  |  |  | Table 2, col (1), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | supporting |  |  |  |  | 0.1074*** | 0.0207 | <0.01 | Table 2, col (1), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | main | ✓ |  |  |  | 0.1046*** | 0.0206 | <0.01 | Table 2, col (2), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.0982*** | 0.0236 | <0.01 | Table 2, col (3), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.0962*** | 0.0234 | <0.01 | Table 2, col (4), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.1630*** | 0.0329 | <0.01 | Table 2, col (5), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.1598*** | 0.0325 | <0.01 | Table 2, col (6), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | supporting |  |  |  |  | 41% |  |  | text |
| T1 | C |  | CommentedPosts | loyal fan vs non-fan |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row AIReply × UserIsFan |
| T1 | T1 | C | CommentedPosts | loyal fan vs non-fan |  | main | ✓ |  |  |  | 0.0988*** | 0.0379 | <0.01 | Table 5, col (1), row AIReply × UserIsFan |
| T1 | C |  | CommentedPosts | commercialized vs non-commercialized influencer |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AIReply × InfluencerCommercialized |
| T1 | T1 | C | CommentedPosts | commercialized vs non-commercialized influencer |  | main | ✓ |  |  |  | 0.1320*** | 0.0476 | <0.01 | Table 5, col (2), row AIReply × InfluencerCommercialized |
| T1 | C |  | CommentedPosts | technology vs non-technology influencer |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3), row AIReply × TechInfluencer |
| T1 | T1 | C | CommentedPosts | technology vs non-technology influencer |  | main | ✓ |  |  |  | 0.2133*** | 0.041 | <0.01 | Table 5, col (3), row AIReply × TechInfluencer |
| T1 | C |  | CommentedPosts | high vs low influencer previous reply rate |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (4), row AIReply × InfluencerPrevReplyRate |
| T1 | T1 | C | CommentedPosts | high vs low influencer previous reply rate |  | main | ✓ |  |  |  | 0.2503*** | 0.0859 | <0.01 | Table 5, col (4), row AIReply × InfluencerPrevReplyRate |
| T1 | C |  | CommentedPosts | influencer personally replied vs did not reply in focal post |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (5), row AIReply × InfluencerReplied |
| T1 | T1 | C | CommentedPosts | influencer personally replied vs did not reply in focal post |  | main | ✓ |  |  |  | 0.1553*** | 0.0441 | <0.01 | Table 5, col (5), row AIReply × InfluencerReplied |
| T1 | C |  | CommentedPosts | high vs low AI reply prevalence |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6), row AIReply × AIReplyPrevalence |
| T1 | T1 | C | CommentedPosts | high vs low AI reply prevalence |  | main | ✓ |  |  |  | 0.0004*** | 0.0 | <0.01 | Table 5, col (6), row AIReply × AIReplyPrevalence |
| T1 | C |  | CommentedSponsoredPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | main | ✓ |  |  |  | 0.0461*** | 0.0101 | <0.01 | Table 6, col (1), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0386*** | 0.0116 | <0.01 | Table 6, col (2), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0747*** | 0.0142 | <0.01 | Table 6, col (3), row AIReply |
| T1 | C |  | CommentedNonSponsoredPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | main | ✓ |  |  |  | 0.0585*** | 0.0129 | <0.01 | Table 6, col (4), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0576*** | 0.0144 | <0.01 | Table 6, col (5), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0850*** | 0.0214 | <0.01 | Table 6, col (6), row AIReply |
| T1 | C |  | RepostedPosts | full sample |  | reference | ✓ |  | 0.09 |  |  |  |  | Table 7, col (1), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | main | ✓ |  |  |  | 0.0438*** | 0.0144 | <0.01 | Table 7, col (1), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | supporting |  |  |  |  | 0.0403*** | 0.0141 | <0.01 | Table 7, col (2), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0444*** | 0.015 | <0.01 | Table 7, col (3), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0420*** | 0.0147 | <0.01 | Table 7, col (4), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0693*** | 0.0192 | <0.01 | Table 7, col (5), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0646*** | 0.0185 | <0.01 | Table 7, col (6), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | supporting |  |  |  |  | 43% |  |  | text |
| T2 | C2 |  | Original posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1), row AIAgentAdoption |
| T2 | T2 | C2 | Original posts | full sample |  | main | ✓ |  |  |  | 1.3369*** | 0.5097 | <0.01 | Table 8, col (1), row AIAgentAdoption |
| T2 | T2 | C2 | Original posts | full sample |  | robustness |  |  |  |  | 1.3369*** | 0.5309 | <0.01 | Table 8, col (2), row AIAgentAdoption |
| T2 | C2 |  | Video posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (3), row AIAgentAdoption |
| T2 | T2 | C2 | Video posts | full sample |  | main | ✓ |  |  |  | 0.6686*** | 0.2528 | <0.01 | Table 8, col (3), row AIAgentAdoption |
| T2 | T2 | C2 | Video posts | full sample |  | robustness |  |  |  |  | 0.6686*** | 0.2572 | <0.01 | Table 8, col (4), row AIAgentAdoption |
| T2 | C2 |  | Promotional posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (5), row AIAgentAdoption |
| T2 | T2 | C2 | Promotional posts | full sample |  | main | ✓ |  |  |  | 0.1645** | 0.0667 | <0.05 | Table 8, col (5), row AIAgentAdoption |
| T2 | T2 | C2 | Promotional posts | full sample |  | robustness |  |  |  |  | 0.1645** | 0.0708 | <0.05 | Table 8, col (6), row AIAgentAdoption |

### Checks: 1 failing, 100 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 22645 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0207 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0206 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0236 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0234 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0329 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0325 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0379 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0476 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.0859 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0441 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0101 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0129 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0144 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0214 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0144 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0141 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0147 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0192 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0185 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.5097 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.5309 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.2528 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.2572 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.0667 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 24034 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.0708 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 7 of 7
- estimands: 13 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 5/8, arms 24/32
- design cells over 0 runs and the primary: 44 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'customer_interaction' by 2 of 3 readings; also other (1)
- `tasks[0].soc_major_group`: '27' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].task_label`: 'thinking_creatively' by 2 of 3 readings; also writing_editing (1)
