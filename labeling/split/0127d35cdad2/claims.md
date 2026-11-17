# The abstract's claims — When Influencers Delegate Replies: How Social AI Agents Shape User Engagement (0127d35cdad2)

Two calls run 2026-11-17 12:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,644 input and 5,632 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (10,388 characters, ending at heading: 2. Literature Review), 58 sentences.

9 sentences, 4 results: 0 with a number, 4 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 0 none; 1/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | As social media platforms deploy large language model (LLM)-powered agents to help influencers manage social relationships with users, it remains unclear how this dele gation impacts user engagement. |  |  |  |  |  |  |
| A2 | background | Automating interactions provides scalability and efficiency for influencers, but it may weaken the influencer-user relationship if the agents fail to serve as effective social delegates. |  |  |  |  |  |  |
| A3 | method | To explore this question, we empirically investigate the impact on user engagement when influencers delegate social interaction tasks, such as replying to comments, to a social artificial intelligence (AI) agent, an LLM-powered proxy that responds on behalf of an influencer. |  |  |  |  |  |  |
| A4 | method | Leveraging the rollout of a social AI agent feature on a major social media platform, we use a staggered difference-in-differences design to compare engagement behaviors between users who received an AI reply (i.e., a reply from an influen cer’s social AI agent) and those who did not. |  |  |  |  |  |  |
| A5 | result | Our results show that receiving an AI reply sig nificantly increases user commenting on subsequent influencer posts, particularly when AI replies amplify an influencer’s social presence, as reflected in content relevance, stylistic alignment, and reply timeliness. |  | I41 (p. 3): “We find that receiving an AI reply signif icantly increases user engagement, with treated users exhibiting a 41% increase in subsequent commenting activity compared with their counterfactuals in the control group.” I49 (p. 3): “Based on this perspective, we focus on three key reply features that enhance social presence: content relevance (Han et al. 2015 ), style alignment (van Hooijdonk 2021 ), and timeliness (Park and Sundar 2015 ).” I50 (p. 3): “Our empirical analy ses show that AI replies that perform better on these dimensions boost engagement more.” | E1_2, E2_1, E3_1, E4_1 | partial | 41% (I41): exact in E1_2.text_quote; three (I49): not printed | the 41% increase is computed from a baseline not printed in the record |
| A6 | result | We also find heterogeneous effects based on influencer- user relationships: engagement gains are stronger among loyal followers but weaker for commercialized influencers and those in the technology domain. |  | I51 (p. 3): “Moreover, we find heterogeneous effects based on the nature of influencer- user relationships: the effects are stronger for loyal fans and weaker among those interacting with influencers who have commercialized accounts or operate in techni cal domains.” | E5_1, E6_1, E7_1 | consistent |  |  |
| A7 | result | Additionally, reply scarcity amplifies the effect: engagement increases more when influencers rarely replied previously or when fewer AI replies appear under the focal post. |  | I52 (p. 3): “In addition, we identify heterogeneous effects based on reply scarcity: AI replies’ boosting effect on user engagement is stronger when the influencer rarely replied in the past, does not reply to the focal post, or when AI replies are less prevalent under a post.” | E8_1, E9_1, E10_1 | consistent |  |  |
| A8 | result | The engagement boost extends to both sponsored and nonsponsored posts, as well as user reposting behavior, whereas influencers themselves also post more frequently after adopting AI agents. |  | I44 (p. 3): “In addition, the positive effect of receiv ing an AI reply holds for both sponsored and non- sponsored posts from influencers and extends to user reposting behavior, underscoring the broader value of social AI agents in enhancing user engagement.” I45 (p. 3): “Finally, we find that the impact extends beyond user engage ment to influencers themselves, with adoption leading to increased posting frequency.” | E11_1, E12_1, E13_2, E14_1, E15_1, E16_1 | consistent |  |  |
| A9 | other | This study contributes to the literature on AI delegation and influencer engagement by highlighting when and how dele gating social relationship management to social AI agents can enhance user engagement. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Our results show that receiving an AI reply sig nificantly increases user commenting on subsequent influencer posts, particularly when AI replies amplify an influencer’s social presence, as reflected in content relevance, stylistic alignment, and reply timeliness.” — the 41% increase is computed from a baseline not printed in the record

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_2 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for full sample. | 0.1046*** | A5 |
| E2_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment eff | 0.1735*** | A5 |
| E3_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment eff | 0.2797*** | A5 |
| E4_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, estimating the treatment eff | 0.6505*** | A5 |
| E5_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for loyal fans vs. non-loyal | 0.0988*** | A6 |
| E6_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for commercialized vs. non-c | 0.1320*** | A6 |
| E7_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for tech vs. non-tech influe | 0.2133*** | A6 |
| E8_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in influencer  | 0.2503*** | A7 |
| E9_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for influencer replied vs. d | 0.1553*** | A7 |
| E10_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedPosts, for variation in AI reply pr | 0.0004*** | A7 |
| E11_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedSponsoredPosts, for full sample. | 0.0461*** | A8 |
| E12_1 | main | In User Commenting Behavior Tracking, Treated users versus Control users on CommentedNonSponsoredPosts, for full sample. | 0.0585*** | A8 |
| E13_2 | main | In User Commenting Behavior Tracking, Treated users versus Control users on RepostedPosts, for full sample. | 0.0403*** | A8 |
| E14_1 | main | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Original posts, for ful | 1.3369*** | A8 |
| E15_1 | main | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Video posts, for full s | 0.6686*** | A8 |
| E16_1 | main | In Influencer Content Creation Tracking, Adopting influencers versus Non-adopting influencers on Promotional posts, for  | 0.1645** | A8 |
