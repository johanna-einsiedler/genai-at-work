# Split extraction, a trial — When Influencers Delegate Replies: How Social AI Agents Shape User Engagement (0127d35cdad2)

Four passes run 2026-11-17 23:38 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 128,286 input and 80,600 output tokens, about $1.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | User Commenting Behavior Tracking | Users who commented on an influencer's first-day post were tracked to count the number of posts from the same influencer they commented on each day. | Users commenting on influencers' first-day posts on Weibo | p. 9 ✓ “To assess the impact of receiving an AI reply, we track both groups’ commenting behaviors on posts published by the same influencer throughout the observation window.” |
| T2 | Influencer Content Creation Tracking | Influencers' content creation patterns were compared between those who adopted the AI agent and a matched set of nonadopters. | Influencers on Weibo | p. 14 ✓ “we conduct an influencer-level DID analysis comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts, (b) video posts, and (c) promotional posts” |
| T3 | User Commenting Behavior Tracking (Later-adopting cohort) | Replication of the main analysis with influencers who activated the AI agent feature in January-February 2025. | Users commenting on later-adopting influencers' first-day posts | p. 10 ✓ “we identified 91 influencers who activated the feature in January–February 2025, well after the initial launch, and replicated our analysis for this later-adopting cohort.” |
| T4 | User Commenting Behavior Tracking (Several months later) | Analysis of posts published by the same influencers several months later to test if the engagement effect persists after novelty wears off. | Users commenting on influencers' posts several months later | p. 13 ✓ “we analyzed posts published by the same influencers several months later (November–December 2024), when audiences had become familiar with AI replies.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control users | Did not receive an AI reply | Users who commented on the first-day post but never received an AI reply | 21407 | p. 9 ✓ “This procedure leads to 448 first-day posts, 1,238 treated users, and 21,407 control users.” | p. 9 ✓ “while those who commented on the same post but never received an AI reply throughout the observation period serve as the control group.” |
| T1 | T1 |  |  | Treated users | Received an AI reply from the influencer's social AI agent | Users who commented on the first-day post and received an AI reply | 1238 | p. 9 ✓ “This procedure leads to 448 first-day posts, 1,238 treated users, and 21,407 control users.” | p. 8 ✓ “Users who commented on such first-day posts and received an AI reply constitute the Figure 2. (Color online” |
| C2 | T2 | yes | no_ai_concurrent | Non-adopting influencers | Did not adopt the AI agent | Matched set of nonadopting influencers |  |  | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters” |
| T2 | T2 |  |  | Adopting influencers | Adopted the AI agent | Influencers who adopted the AI agent |  |  | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters” |
| C3 | T3 | yes | no_ai_concurrent | Control users (later cohort) | Did not receive an AI reply | Users who commented on later-adopting influencers' first-day posts but never received an AI reply |  |  | p. 11 ✓ “replicated our analysis for this later-adopting cohort. Results in Table E.6 in the Online Appendix continue to show a significant positive effect” |
| T3 | T3 |  |  | Treated users (later cohort) | Received an AI reply | Users who commented on later-adopting influencers' first-day posts and received an AI reply |  |  | p. 11 ✓ “replicated our analysis for this later-adopting cohort. Results in Table E.6 in the Online Appendix continue to show a significant positive effect” |
| C4 | T4 | yes | no_ai_concurrent | Control users (later posts) | Did not receive an AI reply | Users who commented on later posts but did not receive an AI reply |  |  | p. 13 ✓ “users who received AI replies on these later posts still experienced a significant increase in their commenting frequency (Table I.2 in the Online Appendix)” |
| T4 | T4 |  |  | Treated users (later posts) | Received an AI reply | Users who received AI replies on later posts |  |  | p. 13 ✓ “users who received AI replies on these later posts still experienced a significant increase in their commenting frequency” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_CommentedPosts | CommentedPosts | posts per day | up | behaviour |  | other | worker | measured by the daily number of posts from an influencer that a user comments on | p. 9 ✓ “Our outcome variable, CommentedPosts, captures user commenting behavior, measured by the daily number of posts from an influencer that a user comments on.” |
| O_CommentedSponsoredPosts | CommentedSponsoredPosts | posts per day | up | behaviour |  | other | worker | number of sponsored posts a user comments on each day | p. 14 ✓ “we construct two outcome variables: CommentedSponsoredPosts and CommentedNonSponsoredPosts, which capture the number of sponsored and nonsponsored posts a user comments on, respectively.” |
| O_CommentedNonSponsoredPosts | CommentedNonSponsoredPosts | posts per day | up | behaviour |  | other | worker | number of nonsponsored posts a user comments on each day | p. 14 ✓ “we construct two outcome variables: CommentedSponsoredPosts and CommentedNonSponsoredPosts, which capture the number of sponsored and nonsponsored posts a user comments on, respectively.” |
| O_RepostedPosts | RepostedPosts | posts per day | up | behaviour |  | other | worker | number of posts a user reposts from the influencer each day | p. 14 ✓ “we construct the variable RepostedPosts, capturing the number of posts a user reposts from the influencer each day” |
| O_OriginalPosts | Original posts | posts | up | performance | output_count | productivity_time | worker | frequency of original posts produced by the influencer | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts” |
| O_VideoPosts | Video posts | posts | up | performance | output_count | productivity_time | worker | frequency of video posts produced by the influencer | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts, (b) video posts” |
| O_PromotionalPosts | Promotional posts | posts | up | performance | output_count | productivity_time | worker | frequency of promotional posts produced by the influencer | p. 14 ✓ “comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts, (b) video posts, and (c) promotional posts” |
| O_CommentingLikelihood | Commenting likelihood | probability | up | behaviour |  | other | worker | binary variable indicating whether the user commented | p. 10 ✓ “we transform our outcome into a binary variable, and find that receiving an AI reply significantly increases commenting likelihood as well” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_CommentedPosts | full sample |  | ai_vs_no_ai |  | Table 2 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for full sample. | p. 9 ✓ “Table 2 presents the estimation results. Columns (1) and (2) report findings based on the full sample” |
| E2 | T1 | T1 vs C | O_CommentedPosts | full sample |  | ai_vs_no_ai |  | Table 4 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply content relevance. | p. 11 ✓ “Table 4 presents the results when replacing AIReply with AIReplyContentRelevance and AIReplyStyleAlignment in model (1).” |
| E3 | T1 | T1 vs C | O_CommentedPosts | full sample |  | ai_vs_no_ai |  | Table 4 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply style alignment. | p. 11 ✓ “Table 4 presents the results when replacing AIReply with AIReplyContentRelevance and AIReplyStyleAlignment in model (1).” |
| E4 | T1 | T1 vs C | O_CommentedPosts | full sample |  | ai_vs_no_ai |  | Table 4 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply latency. | p. 11 ✓ “We replace AIReply with AIReplyLatency in model (1) and include a squared term of AIReplyLatency to capture potential nonlinearity. As shown in Table 4” |
| E5 | T1 | T1 vs C | O_CommentedPosts | loyal fans vs. non-loyal fans |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for loyal fans vs. non-loyal fans. | p. 12 ✓ “Table 5 presents results from the full sample... receiving an AI reply has a more pronounced positive effect on engagement for fans” |
| E6 | T1 | T1 vs C | O_CommentedPosts | commercialized vs. non-commercialized influencers |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for commercialized vs. non-commercialized influencers. | p. 12 ✓ “Table 5 presents results from the full sample... the effect diminishes for commercialized influencers” |
| E7 | T1 | T1 vs C | O_CommentedPosts | tech vs. non-tech influencers |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for tech vs. non-tech influencers. | p. 12 ✓ “Table 5 presents results from the full sample... receiving an AI reply has a weaker effect for technology influencers compared with nontechnology influencers” |
| E8 | T1 | T1 vs C | O_CommentedPosts | variation in influencer prior reply rate |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in influencer prior reply rate. | p. 13 ✓ “The negative coefficient of the interaction term AIReply × InfluencerPrevReplyRate indicates that the treatment effect is stronger when influencers have low previous reply rates” |
| E9 | T1 | T1 vs C | O_CommentedPosts | influencer replied vs. did not reply in focal post |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for influencer replied vs. did not reply in focal post. | p. 13 ✓ “In addition, the coefficient of AIReply × InfluencerReplied is also negative. When influencer-authored replies are present in the focal post’s comments, AI replies’ engagement boosting effect weakens” |
| E10 | T1 | T1 vs C | O_CommentedPosts | variation in AI reply prevalence |  | interaction |  | Table 5 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in AI reply prevalence. | p. 13 ✓ “Results in column (6) of Table 5 also show that AI reply effectiveness weakens as AI replies become more prevalent in the focal post’s comment section” |
| E11 | T1 | T1 vs C | O_CommentedSponsoredPosts | full sample |  | ai_vs_no_ai |  | Table 6 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedSponsoredPosts, for full sample. | p. 14 ✓ “Results in Table 6 show that the coefficients of AIReply are positive and statistically significant for both types of content” |
| E12 | T1 | T1 vs C | O_CommentedNonSponsoredPosts | full sample |  | ai_vs_no_ai |  | Table 6 | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedNonSponsoredPosts, for full sample. | p. 14 ✓ “Results in Table 6 show that the coefficients of AIReply are positive and statistically significant for both types of content” |
| E13 | T1 | T1 vs C | O_RepostedPosts | full sample |  | ai_vs_no_ai |  | Table 7 | In User Commenting Behavior Tracking, Treated users versus Control users on RepostedPosts, for full sample. | p. 14 ✓ “As shown in Table 7, the coefficients on AIReply are positive and statistically significant across all specifications.” |
| E14 | T2 | T2 vs C2 | O_OriginalPosts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Original posts, for full sample. | p. 15 ✓ “in Table 8 show that adopting the AI agent significantly increases influencers’ content productivity, reflected in higher frequencies of all three post types” |
| E15 | T2 | T2 vs C2 | O_VideoPosts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Video posts, for full sample. | p. 15 ✓ “in Table 8 show that adopting the AI agent significantly increases influencers’ content productivity, reflected in higher frequencies of all three post types” |
| E16 | T2 | T2 vs C2 | O_PromotionalPosts | full sample |  | ai_vs_no_ai |  | Table 8 | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Promotional posts, for full sample. | p. 15 ✓ “in Table 8 show that adopting the AI agent significantly increases influencers’ content productivity, reflected in higher frequencies of all three post types” |
| E17 | T1 | T1 vs C | O_CommentingLikelihood | full sample |  | ai_vs_no_ai |  |  | In User Commenting Behavior Tracking, Treated users versus Control users on Commenting likelihood, for full sample. | p. 10 ✓ “we transform our outcome into a binary variable, and find that receiving an AI reply significantly increases commenting likelihood as well” |
| E18 | T3 | T3 vs C3 | O_CommentedPosts | full sample |  | ai_vs_no_ai |  |  | In User Commenting Behavior Tracking (Later-adopting cohort), Treated users (later cohort) versus Control users (later cohort) on CommentedPosts, for full sample. | p. 11 ✓ “replicated our analysis for this later-adopting cohort. Results in Table E.6 in the Online Appendix continue to show a significant positive effect of receiving an AI reply on subsequent engagement” |
| E19 | T1 | T1 vs C | O_CommentedPosts | posts without human replies |  | ai_vs_no_ai |  |  | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for posts without human replies. | p. 11 ✓ “we conduct a subsample analysis focusing exclusively on posts where no human replies from influencers are present. Table E.7 in the Online Appendix shows that receiving an AI reply significantly increases user commenting behavior” |
| E20 | T1 | T1 vs C | O_CommentedPosts | users receiving a second AI reply |  | ai_vs_no_ai |  |  | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for users receiving a second AI reply. | p. 13 ✓ “we examined whether users who received a second AI reply from the same influencer still demonstrated increased engagement with the focal influencers.” |
| E21 | T4 | T4 vs C4 | O_CommentedPosts | full sample |  | ai_vs_no_ai |  |  | In User Commenting Behavior Tracking (Several months later), Treated users (later posts) versus Control users (later posts) on CommentedPosts, for full sample. | p. 13 ✓ “users who received AI replies on these later posts still experienced a significant increase in their commenting frequency” |
| E22 | T1 | T1 vs C | O_CommentedPosts | AI reply preceded vs. followed human reply |  | interaction |  |  | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for AI reply preceded vs. followed human reply. | p. 13 ✓ “we also conducted subsample analyses comparing treatment effects based on whether the influencer’s human replies precede AI replies.” |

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

### E1 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | Table 2, col (1), row AIReply | Full sample, without user controls |  |  |  |  |  |  | 1403990 | 0.1074*** | 0.1074 | regression_coefficient | posts per day | 0.0207 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |
| E1_2 | main | Table 2, col (2), row AIReply | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.1046*** | 0.1046 | regression_coefficient | posts per day | 0.0206 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” | p. 10 ✓ “In terms of magnitude, based on the full sample estimation, treated users comment on approximately 0.1 more posts per day compared with control users, which translates to a 41% increase relative to the baseline average of 0.255 posts commented per day in the pretreatment period.” |
| E1_3 | robustness | Table 2, col (3), row AIReply | PSM matched sample, without user controls |  |  |  |  |  |  | 199950 | 0.0982*** | 0.0982 | regression_coefficient | posts per day | 0.0236 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |
| E1_4 | robustness | Table 2, col (4), row AIReply | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.0962*** | 0.0962 | regression_coefficient | posts per day | 0.0234 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |
| E1_5 | robustness | Table 2, col (5), row AIReply | CEM matched sample, without user controls |  |  |  |  |  |  | 88040 | 0.1630*** | 0.163 | regression_coefficient | posts per day | 0.0329 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |
| E1_6 | robustness | Table 2, col (6), row AIReply | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.1598*** | 0.1598 | regression_coefficient | posts per day | 0.0325 |  |  | <0.01 |  | user | p. 9 ✓ “AIReply \| 0.1074*** \| 0.1046*** \| 0.0982*** \| 0.0962*** \| 0.1630*** \| 0.1598***” |  |

*Why E1_2 is the main estimate:* Referred to as the main magnitude in the text.

### E2 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply content relevance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 4, col (1), row AIReplyContentRelevance | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.1735*** | 0.1735 | regression_coefficient | posts per day | 0.0332 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyContentRelevance \| 0.1735*** \|  \|  \| 0.1720*** \|  \|  \| 0.2259*** \|  \|  \|” |  |
| E2_2 | robustness | Table 4, col (4), row AIReplyContentRelevance | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.1720*** | 0.172 | regression_coefficient | posts per day | 0.0388 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyContentRelevance \| 0.1735*** \|  \|  \| 0.1720*** \|  \|  \| 0.2259*** \|  \|  \|” |  |
| E2_3 | robustness | Table 4, col (7), row AIReplyContentRelevance | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.2259*** | 0.2259 | regression_coefficient | posts per day | 0.0488 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyContentRelevance \| 0.1735*** \|  \|  \| 0.1720*** \|  \|  \| 0.2259*** \|  \|  \|” |  |

*Why E2_1 is the main estimate:* Full sample estimate preferred by the authors.

### E3 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply style alignment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 4, col (2), row AIReplyStyleAlignment | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.2797*** | 0.2797 | regression_coefficient | posts per day | 0.0711 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyStyleAlignment \|  \| 0.2797*** \|  \|  \| 0.2486*** \|  \|  \| 0.3144*** \|  \|” |  |
| E3_2 | robustness | Table 4, col (5), row AIReplyStyleAlignment | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.2486*** | 0.2486 | regression_coefficient | posts per day | 0.077 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyStyleAlignment \|  \| 0.2797*** \|  \|  \| 0.2486*** \|  \|  \| 0.3144*** \|  \|” |  |
| E3_3 | robustness | Table 4, col (8), row AIReplyStyleAlignment | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.3144*** | 0.3144 | regression_coefficient | posts per day | 0.0751 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyStyleAlignment \|  \| 0.2797*** \|  \|  \| 0.2486*** \|  \|  \| 0.3144*** \|  \|” |  |

*Why E3_1 is the main estimate:* Full sample estimate preferred by the authors.

### E4 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment effect by reply latency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 4, col (3), row AIReplyLatency | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.6505*** | 0.6505 | regression_coefficient | posts per day | 0.2407 |  |  | <0.01 |  | user | p. 11 ✓ “AIReplyLatency \|  \|  \| 0.6505*** \|  \|  \| 0.6953** \|  \|  \| 0.8639** \|” |  |
| E4_2 | robustness | Table 4, col (6), row AIReplyLatency | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.6953** | 0.6953 | regression_coefficient | posts per day | 0.2808 |  |  | <0.05 |  | user | p. 11 ✓ “AIReplyLatency \|  \|  \| 0.6505*** \|  \|  \| 0.6953** \|  \|  \| 0.8639** \|” |  |
| E4_3 | robustness | Table 4, col (9), row AIReplyLatency | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.8639** | 0.8639 | regression_coefficient | posts per day | 0.4008 |  |  | <0.05 |  | user | p. 11 ✓ “AIReplyLatency \|  \|  \| 0.6505*** \|  \|  \| 0.6953** \|  \|  \| 0.8639** \|” |  |

*Why E4_1 is the main estimate:* Full sample estimate preferred by the authors.

### E5 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for loyal fans vs. non-loyal fans.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 5, col (1), row AIReply × UserIsFan | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0988*** | 0.0988 | interaction | posts per day | 0.0379 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × UserIsFan \| 0.0988*** \|  \|  \|  \|  \|  \|” |  |

*Why E5_1 is the main estimate:* Main interaction contrast reported in the table.

### E6 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for commercialized vs. non-commercialized influencers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 5, col (2), row AIReply × InfluencerCommercialized | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.1320*** | 0.132 | interaction | posts per day | 0.0476 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerCommercialized \|  \| 0.1320*** \|  \|  \|  \|  \|” |  |

*Why E6_1 is the main estimate:* Main interaction contrast reported in the table.

### E7 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for tech vs. non-tech influencers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 5, col (3), row AIReply × TechInfluencer | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.2133*** | 0.2133 | interaction | posts per day | 0.041 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × TechInfluencer \|  \|  \| 0.2133*** \|  \|  \|  \|” |  |

*Why E7_1 is the main estimate:* Main interaction contrast reported in the table.

### E8 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in influencer prior reply rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 5, col (4), row AIReply × InfluencerPrevReplyRate | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.2503*** | 0.2503 | interaction | posts per day | 0.0859 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerPrevReplyRate \|  \|  \|  \| 0.2503*** \|  \|  \|” |  |

*Why E8_1 is the main estimate:* Main interaction contrast reported in the table.

### E9 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for influencer replied vs. did not reply in focal post.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 5, col (5), row AIReply × InfluencerReplied | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.1553*** | 0.1553 | interaction | posts per day | 0.0441 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × InfluencerReplied \|  \|  \|  \|  \| 0.1553*** \|  \|” |  |

*Why E9_1 is the main estimate:* Main interaction contrast reported in the table.

### E10 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in AI reply prevalence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 5, col (6), row AIReply × AIReplyPrevalence | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0004*** | 0.0004 | interaction | posts per day | 0.0 |  |  | <0.01 |  | user | p. 12 ✓ “AIReply × AIReplyPrevalence \|  \|  \|  \|  \|  \| 0.0004*** \|” |  |

*Why E10_1 is the main estimate:* Main interaction contrast reported in the table.

### E11 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedSponsoredPosts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 6, col (1), row AIReply | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0461*** | 0.0461 | regression_coefficient | posts per day | 0.0101 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |
| E11_2 | robustness | Table 6, col (2), row AIReply | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.0386*** | 0.0386 | regression_coefficient | posts per day | 0.0116 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |
| E11_3 | robustness | Table 6, col (3), row AIReply | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.0747*** | 0.0747 | regression_coefficient | posts per day | 0.0142 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |

*Why E11_1 is the main estimate:* Full sample estimate preferred by the authors.

### E12 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedNonSponsoredPosts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 6, col (4), row AIReply | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0585*** | 0.0585 | regression_coefficient | posts per day | 0.0129 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |
| E12_2 | robustness | Table 6, col (5), row AIReply | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.0576*** | 0.0576 | regression_coefficient | posts per day | 0.0144 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |
| E12_3 | robustness | Table 6, col (6), row AIReply | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.0850*** | 0.085 | regression_coefficient | posts per day | 0.0214 |  |  | <0.01 |  | user | p. 14 ✓ “AIReply \| 0.0461*** \| 0.0386*** \| 0.0747*** \| 0.0585*** \| 0.0576*** \| 0.0850*** \|” |  |

*Why E12_1 is the main estimate:* Full sample estimate preferred by the authors.

### E13 — In User Commenting Behavior Tracking, Treated users versus Control users on RepostedPosts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | supporting | Table 7, col (1), row AIReply | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0438*** | 0.0438 | regression_coefficient | posts per day | 0.0144 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” |  |
| E13_2 | main | Table 7, col (2), row AIReply | Full sample, with user controls |  |  |  |  |  |  | 1403990 | 0.0403*** | 0.0403 | regression_coefficient | posts per day | 0.0141 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” | p. 14 ✓ “Users who receive an AI reply repost approximately 0.04 more posts per day—an increase of 43% from the pretreatment average of 0.09 posts.” |
| E13_3 | robustness | Table 7, col (3), row AIReply | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.0444*** | 0.0444 | regression_coefficient | posts per day | 0.015 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” |  |
| E13_4 | robustness | Table 7, col (4), row AIReply | PSM matched sample, with user controls |  |  |  |  |  |  | 199950 | 0.0420*** | 0.042 | regression_coefficient | posts per day | 0.0147 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” |  |
| E13_5 | robustness | Table 7, col (5), row AIReply | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.0693*** | 0.0693 | regression_coefficient | posts per day | 0.0192 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” |  |
| E13_6 | robustness | Table 7, col (6), row AIReply | CEM matched sample, with user controls |  |  |  |  |  |  | 88040 | 0.0646*** | 0.0646 | regression_coefficient | posts per day | 0.0185 |  |  | <0.01 |  | user | p. 15 ✓ “AIReply \| 0.0438*** \| 0.0403*** \| 0.0444*** \| 0.0420*** \| 0.0693*** \| 0.0646*** \|” |  |

*Why E13_2 is the main estimate:* Referred to as the main magnitude in the text.

### E14 — In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Original posts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 8, col (1), row AIAgentAdoption | SUNAB estimator |  |  |  |  |  |  | 24034 | 1.3369*** | 1.3369 | difference_in_differences | posts | 0.5097 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |
| E14_2 | supporting | Table 8, col (2), row AIAgentAdoption | CSDID estimator |  |  |  |  |  |  | 24034 | 1.3369*** | 1.3369 | difference_in_differences | posts | 0.5309 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |

*Why E14_1 is the main estimate:* First robust DID estimator presented.

### E15 — In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Video posts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 8, col (3), row AIAgentAdoption | SUNAB estimator |  |  |  |  |  |  | 24034 | 0.6686*** | 0.6686 | difference_in_differences | posts | 0.2528 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |
| E15_2 | supporting | Table 8, col (4), row AIAgentAdoption | CSDID estimator |  |  |  |  |  |  | 24034 | 0.6686*** | 0.6686 | difference_in_differences | posts | 0.2572 |  |  | <0.01 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |

*Why E15_1 is the main estimate:* First robust DID estimator presented.

### E16 — In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Promotional posts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 8, col (5), row AIAgentAdoption | SUNAB estimator |  |  |  |  |  |  | 24034 | 0.1645** | 0.1645 | difference_in_differences | posts | 0.0667 |  |  | <0.05 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |
| E16_2 | supporting | Table 8, col (6), row AIAgentAdoption | CSDID estimator |  |  |  |  |  |  | 24034 | 0.1645** | 0.1645 | difference_in_differences | posts | 0.0708 |  |  | <0.05 |  | influencer | p. 15 ✓ “AIAgentAdoption \| 1.3369*** \| 1.3369*** \| 0.6686*** \| 0.6686*** \| 0.1645** \| 0.1645** \|” |  |

*Why E16_1 is the main estimate:* First robust DID estimator presented.

### E17 — In User Commenting Behavior Tracking, Treated users versus Control users on Commenting likelihood, for full sample.

*No estimate mapped.*

### E18 — In User Commenting Behavior Tracking (Later-adopting cohort), Treated users (later cohort) versus Control users (later cohort) on CommentedPosts, for full sample.

*No estimate mapped.*

### E19 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for posts without human replies.

*No estimate mapped.*

### E20 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for users receiving a second AI reply.

*No estimate mapped.*

### E21 — In User Commenting Behavior Tracking (Several months later), Treated users (later posts) versus Control users (later posts) on CommentedPosts, for full sample.

*No estimate mapped.*

### E22 — In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for AI reply preceded vs. followed human reply.

*No estimate mapped.*

### Estimands without a number

- E17: Results are in Online Appendix Table E.2.
- E18: Results are in Online Appendix Table E.6.
- E19: Results are in Online Appendix Table E.7.
- E20: Results are in Online Appendix Table I.1.
- E21: Results are in Online Appendix Table I.2.
- E22: Results are in Online Appendix G.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row AIReplyLatency2, columns (3), (6), (9): Quadratic effect of AI reply latency
- Table 5, Row AIReply, columns (1) to (6): Base effect of receiving an AI reply in models with interactions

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
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: user engagement] (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study evaluates a natural rollout of an AI agent feature on Weibo. It investigates how users reacting to AI-generated replies changes their engagement behavior on the platform." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "commenting on posts from the same influencer" |
| task_label | "other" [proposed: social media commenting] (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The measured task is user engagement (commenting), but this is a reversed design where the AI actually replaces the influencer for the task of replying to comments. Outcomes are measured on the users (recipients)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control users" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "users who commented on the same post but did not receive a reply" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 21407 (p. 9 ✓) |
| arm_description | "Did not receive an AI reply" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated users" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "users whose comments on a given influencer’s post received an AI reply" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | 1238 (p. 9 ✓) |
| arm_description | "Received an AI reply from the influencer's social AI agent" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "social AI agent on Weibo" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "content creation and posting on Weibo" |
| task_label | "other" [proposed: social media content creation] (p. 15 ✓) |
| soc_major_group | "27" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Measures whether adopting an AI agent for replies frees up time for influencers to create more content." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Non-adopting influencers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "a matched set of nonadopters" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Did not adopt the AI agent" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Adopting influencers" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "adopting influencers" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Adopted the AI agent" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "social AI agent on Weibo" (p. 7 ✓) |
| ai_role | "other" [proposed: automated delegation of a different task (replying) freeing up time for the measured task (content creation)] (p. 14 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 8 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "commenting on posts from the same influencer" |
| task_label | "other" [proposed: social media commenting] (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Robustness check reproducing the main engagement findings on a later cohort of adopters." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control users (later cohort)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "users who did not receive an AI reply in the later cohort" (p. 11 ✓) |
| sample_population_type | "recipients" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Did not receive an AI reply" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treated users (later cohort)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "users who received an AI reply in the later cohort" (p. 11 ✓) |
| sample_population_type | "recipients" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Received an AI reply" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "social AI agent on Weibo" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 10 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "commenting on posts from the same influencer" |
| task_label | "other" [proposed: social media commenting] (p. 13 ✓) |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Robustness check on posts made several months later to verify effects persist after novelty wears off." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Control users (later posts)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "users who did not receive an AI reply on later posts" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Did not receive an AI reply" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Treated users (later posts)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "users who received AI replies on these later posts" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 7 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Received an AI reply" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "social AI agent on Weibo" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 8 ✓) |

## The assembled record and its checks

4 task(s), 8 arm(s), 52 result row(s) (13 reference-arm rows, 29 marked main). Quotes found: 215/215.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | CommentedPosts | full sample |  | supporting |  |  |  |  | 0.1074*** | 0.0207 | <0.01 | Table 2, col (1), row AIReply |
| T1 | C |  | CommentedPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | main | ✓ |  |  |  | 0.1046*** | 0.0206 | <0.01 | Table 2, col (2), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.0982*** | 0.0236 | <0.01 | Table 2, col (3), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.0962*** | 0.0234 | <0.01 | Table 2, col (4), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.1630*** | 0.0329 | <0.01 | Table 2, col (5), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.1598*** | 0.0325 | <0.01 | Table 2, col (6), row AIReply |
| T1 | T1 | C | CommentedPosts | full sample |  | main | ✓ |  |  |  | 0.1735*** | 0.0332 | <0.01 | Table 4, col (1), row AIReplyContentRelevance |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.1720*** | 0.0388 | <0.01 | Table 4, col (4), row AIReplyContentRelevance |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.2259*** | 0.0488 | <0.01 | Table 4, col (7), row AIReplyContentRelevance |
| T1 | T1 | C | CommentedPosts | full sample |  | main | ✓ |  |  |  | 0.2797*** | 0.0711 | <0.01 | Table 4, col (2), row AIReplyStyleAlignment |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.2486*** | 0.077 | <0.01 | Table 4, col (5), row AIReplyStyleAlignment |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.3144*** | 0.0751 | <0.01 | Table 4, col (8), row AIReplyStyleAlignment |
| T1 | T1 | C | CommentedPosts | full sample |  | main | ✓ |  |  |  | 0.6505*** | 0.2407 | <0.01 | Table 4, col (3), row AIReplyLatency |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.6953** | 0.2808 | <0.05 | Table 4, col (6), row AIReplyLatency |
| T1 | T1 | C | CommentedPosts | full sample |  | robustness |  |  |  |  | 0.8639** | 0.4008 | <0.05 | Table 4, col (9), row AIReplyLatency |
| T1 | C |  | CommentedPosts | loyal fans vs. non-loyal fans |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1), row AIReply × UserIsFan |
| T1 | T1 | C | CommentedPosts | loyal fans vs. non-loyal fans |  | main | ✓ |  |  |  | 0.0988*** | 0.0379 | <0.01 | Table 5, col (1), row AIReply × UserIsFan |
| T1 | C |  | CommentedPosts | commercialized vs. non-commercialized influencers |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2), row AIReply × InfluencerCommercialized |
| T1 | T1 | C | CommentedPosts | commercialized vs. non-commercialized influencers |  | main | ✓ |  |  |  | 0.1320*** | 0.0476 | <0.01 | Table 5, col (2), row AIReply × InfluencerCommercialized |
| T1 | C |  | CommentedPosts | tech vs. non-tech influencers |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3), row AIReply × TechInfluencer |
| T1 | T1 | C | CommentedPosts | tech vs. non-tech influencers |  | main | ✓ |  |  |  | 0.2133*** | 0.041 | <0.01 | Table 5, col (3), row AIReply × TechInfluencer |
| T1 | C |  | CommentedPosts | variation in influencer prior reply rate |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (4), row AIReply × InfluencerPrevReplyRate |
| T1 | T1 | C | CommentedPosts | variation in influencer prior reply rate |  | main | ✓ |  |  |  | 0.2503*** | 0.0859 | <0.01 | Table 5, col (4), row AIReply × InfluencerPrevReplyRate |
| T1 | C |  | CommentedPosts | influencer replied vs. did not reply in focal post |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (5), row AIReply × InfluencerReplied |
| T1 | T1 | C | CommentedPosts | influencer replied vs. did not reply in focal post |  | main | ✓ |  |  |  | 0.1553*** | 0.0441 | <0.01 | Table 5, col (5), row AIReply × InfluencerReplied |
| T1 | C |  | CommentedPosts | variation in AI reply prevalence |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6), row AIReply × AIReplyPrevalence |
| T1 | T1 | C | CommentedPosts | variation in AI reply prevalence |  | main | ✓ |  |  |  | 0.0004*** | 0.0 | <0.01 | Table 5, col (6), row AIReply × AIReplyPrevalence |
| T1 | C |  | CommentedSponsoredPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | main | ✓ |  |  |  | 0.0461*** | 0.0101 | <0.01 | Table 6, col (1), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0386*** | 0.0116 | <0.01 | Table 6, col (2), row AIReply |
| T1 | T1 | C | CommentedSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0747*** | 0.0142 | <0.01 | Table 6, col (3), row AIReply |
| T1 | C |  | CommentedNonSponsoredPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | main | ✓ |  |  |  | 0.0585*** | 0.0129 | <0.01 | Table 6, col (4), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0576*** | 0.0144 | <0.01 | Table 6, col (5), row AIReply |
| T1 | T1 | C | CommentedNonSponsoredPosts | full sample |  | robustness |  |  |  |  | 0.0850*** | 0.0214 | <0.01 | Table 6, col (6), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | supporting |  |  |  |  | 0.0438*** | 0.0144 | <0.01 | Table 7, col (1), row AIReply |
| T1 | C |  | RepostedPosts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | main | ✓ |  |  |  | 0.0403*** | 0.0141 | <0.01 | Table 7, col (2), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0444*** | 0.015 | <0.01 | Table 7, col (3), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0420*** | 0.0147 | <0.01 | Table 7, col (4), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0693*** | 0.0192 | <0.01 | Table 7, col (5), row AIReply |
| T1 | T1 | C | RepostedPosts | full sample |  | robustness |  |  |  |  | 0.0646*** | 0.0185 | <0.01 | Table 7, col (6), row AIReply |
| T2 | C2 |  | Original posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1), row AIAgentAdoption |
| T2 | T2 | C2 | Original posts | full sample |  | main | ✓ |  |  |  | 1.3369*** | 0.5097 | <0.01 | Table 8, col (1), row AIAgentAdoption |
| T2 | T2 | C2 | Original posts | full sample |  | supporting |  |  |  |  | 1.3369*** | 0.5309 | <0.01 | Table 8, col (2), row AIAgentAdoption |
| T2 | C2 |  | Video posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (3), row AIAgentAdoption |
| T2 | T2 | C2 | Video posts | full sample |  | main | ✓ |  |  |  | 0.6686*** | 0.2528 | <0.01 | Table 8, col (3), row AIAgentAdoption |
| T2 | T2 | C2 | Video posts | full sample |  | supporting |  |  |  |  | 0.6686*** | 0.2572 | <0.01 | Table 8, col (4), row AIAgentAdoption |
| T2 | C2 |  | Promotional posts | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (5), row AIAgentAdoption |
| T2 | T2 | C2 | Promotional posts | full sample |  | main | ✓ |  |  |  | 0.1645** | 0.0667 | <0.05 | Table 8, col (5), row AIAgentAdoption |
| T2 | T2 | C2 | Promotional posts | full sample |  | supporting |  |  |  |  | 0.1645** | 0.0708 | <0.05 | Table 8, col (6), row AIAgentAdoption |

### Checks: 4 failing, 80 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 22645 does not appear in its quote
- **fail** `tasks[0].results[7]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[10]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[13]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[0].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[0].effect:se` number_on_page_not_in_quote: se = 0.0207 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0332 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0388 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0488 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0711 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0751 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.2407 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.2808 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.4008 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0379 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0476 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0859 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0441 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0101 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0142 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0129 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0144 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 88040 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.0214 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.0144 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 1403990 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.0141 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 199950 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 8 of 8; outcomes 8 of 8
- estimands: 22 in both runs, 0 only here, 0 only in r2
- estimates: 39 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 15/16, arms 60/64
- design cells over 0 runs and the primary: 73 agree, 17 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `study.preregistered`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'other' by 2 of 3 readings; also writing (1)
- `tasks[0].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[1].task_label`: 'writing' by 2 of 3 readings; also other (1)
- `tasks[2].task_label`: 'other' by 2 of 3 readings; also writing (1)
- `tasks[2].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[3].task_label`: 'other' by 2 of 3 readings; also writing (1)
- `tasks[3].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[3].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[3].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
