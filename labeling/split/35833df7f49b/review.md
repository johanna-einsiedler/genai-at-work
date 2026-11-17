# Split extraction, a trial — The Value of AI-Generated Metadata for UGC Platforms: Evidence from a Large-scale Field Experiment (35833df7f49b)

Four passes run 2026-11-18 00:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 170,954 input and 145,450 output tokens, about $2.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Field experiment on AI-generated video titles | Content producers were randomly assigned to a treatment and control group. The treatment group had access to AI-generated titles on the video posting page while uploading their videos. The control group could only write titles themselves. Outcomes like video viewership, viewer engagement, and metadata characteristics were measured. | 2,048,033 content producers on Platform A | p. 12 ✓ “Producers involved in our experiment were randomly assigned to the control and treatment groups. Treatment group producers could access an AI-generated title in the title-setting box on the video posting page after they uploaded the video” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Could only write video titles manually by themselves without AI assistance. | Control group producers | 1023093 | p. 13 ✓ “with 1,024,940 in the treatment group and 1,023,093 in the control group.” | p. 12 ✓ “whereas producers in the control group could only write titles by themselves.” |
| T1 | T1 |  |  | Treatment | Received access to an AI-generated title in the title-setting box on the video posting page after uploading a video. | Treatment group producers | 1024940 | p. 13 ✓ “with 1,024,940 in the treatment group and 1,023,093 in the control group.” | p. 12 ✓ “Treatment group producers could access an AI-generated title in the title-setting box on the video posting page after they uploaded the video” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Number of valid watches | Count | up | performance | other | other | output | Recorded from platform system logs | p. 13 ✓ “Dependent variables, which capture viewers’ video consumption, include viewership metrics such as the number of valid watches (ValidWatchij)” |
| O2 | Total watch duration | Minutes | up | performance | duration | productivity_time (from the kind; the model said other) | output | Recorded from platform system logs | p. 13 ✓ “and viewers’ total watch duration in minutes (WatchDurationij).” |
| O3 | Whether the video has a title | Binary indicator | up | behaviour |  | adoption_usage | worker | Extracted from video metadata | p. 17 ✓ “Specifically, we utilized two binary indicators: Is titleij, which indicates whether video j had a title (either GAI or human-generated)” |
| O4 | Whether the video title included tags | Binary indicator | up | behaviour |  | adoption_usage | worker | Extracted from video metadata | p. 17 ✓ “and Is tagij, which denotes whether the video title included tags.” |
| O5 | AUC to predict user sharing behavior | AUC | up | performance | other | other | output | Estimated from predicted probabilities in recommender system logs | p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| O6 | AUC to predict user liking behavior | AUC | up | performance | other | other | output | Estimated from predicted probabilities in recommender system logs | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029 (p-value<0.01)” |
| O7 | AUC to predict user following behavior | AUC | up | performance | other | other | output | Estimated from predicted probabilities in recommender system logs | p. 22 ✓ “and for follows, it increased from 0.867 to 0.887, a rise of 0.019 ( p-value<0.01).” |
| O8 | Lexical density of the video title | Ratio | up | performance | other | productivity_quality | output | Calculated from the words in the title text | p. 25 ✓ “we used lexical richness... including lexical density (LexicalDensityij)” |
| O9 | Lexical variation of the video title | Ratio | up | performance | other | productivity_quality | output | Calculated from the words in the title text | p. 25 ✓ “we used lexical richness... lexical variation (LexicalVariationij)” |
| O10 | Entropy of the video title | Entropy | up | performance | other | productivity_quality | output | Calculated from the words in the title text | p. 25 ✓ “we used lexical richness... and entropy (Entropyij).” |
| O11 | Herfindahl-Hirschman Index for viewership concentration | Index | down | performance | dispersion | performance_dispersion | output | Calculated based on valid watches of videos | p. 27 ✓ “In our analysis, we used valid watches to calculate HHI.” |
| O12 | Total number of videos produced by each producer | Count | neutral | performance | output_count | productivity_time | worker | Recorded from platform system logs | p. 27 ✓ “we conducted a producer-level t-test comparing both the total number of videos” |
| O13 | Average time gaps between videos | Hours | neutral | performance | duration | productivity_time | worker | Recorded from platform system logs | p. 27 ✓ “we conducted a producer-level t-test comparing both the total number of videos and the average time gaps (in hours) between videos” |
| O14 | Number of watches | Count | up | performance | other | other | output | Recorded from platform system logs | p. 28 ✓ “First, we used the number of watches (Watchij)” |
| O15 | Number of complete watches | Count | up | performance | other | other | output | Recorded from platform system logs | p. 28 ✓ “complete watches (CompleteWatchij)” |
| O16 | Number of likes | Count | up | performance | other | other | output | Recorded from platform system logs | p. 28 ✓ “and the number of likes (Likeij) for video j of producer i as alternative dependent variables for viewership outcomes.” |
| O17 | Number of valid watches (Search-oriented recommendations) | Count | up | performance | other | other | output | Recorded from platform system logs for search-oriented recommendations | p. 38 ✓ “Next, we aggregated the valid watch counts for each video by channel and replicated the analysis in Equation (1) for each channel.” |
| O18 | Total watch duration (Search-oriented recommendations) | Minutes | up | performance | duration | productivity_time (from the kind; the model said other) | output | Recorded from platform system logs for search-oriented recommendations | p. 38 ✓ “Next, we aggregated the valid watch counts for each video by channel and replicated the analysis in Equation (1) for each channel.” |
| O19 | Number of valid watches (Organic recommendations) | Count | up | performance | other | other | output | Recorded from platform system logs for organic recommendations | p. 38 ✓ “Next, we aggregated the valid watch counts for each video by channel and replicated the analysis in Equation (1) for each channel.” |
| O20 | Total watch duration (Organic recommendations) | Minutes | up | performance | duration | productivity_time (from the kind; the model said other) | output | Recorded from platform system logs for organic recommendations | p. 38 ✓ “Next, we aggregated the valid watch counts for each video by channel and replicated the analysis in Equation (1) for each channel.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O1, for Full sample. | p. 16 ✓ “The model estimation results in Table 4 show that AI-generated titles boosted content consumption.” |
| E2 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O2, for Full sample. | p. 16 ✓ “The model estimation results in Table 4 show that AI-generated titles boosted content consumption.” |
| E3 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on O3, for Full sample. | p. 17 ✓ “After re-estimating the OLS Equation (1) with these variables, the results in Table 5 demonstrate that having access to AI-generated titles increased the likelihood of a video having a title” |
| E4 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 5 | In T1, T1 versus C on O4, for Full sample. | p. 17 ✓ “After re-estimating the OLS Equation (1) with these variables, the results in Table 5 demonstrate that having access to AI-generated titles increased the likelihood of a video having a title by 41.4% and enhances the probability of having tags by 72.4%” |
| E5 | T1 | T1 vs C | O1 | Hedonic videos |  | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on O1, for Hedonic videos. | p. 18 ✓ “Results in Table 6 show that utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1%” |
| E6 | T1 | T1 vs C | O2 | Hedonic videos |  | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on O2, for Hedonic videos. | p. 18 ✓ “Results in Table 6 show that utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1%” |
| E7 | T1 | T1 vs C | O1 | Interaction: Utilitarian vs Hedonic videos |  | interaction |  | Table 6 | In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos. | p. 18 ✓ “Results in Table 6 show that utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1%” |
| E8 | T1 | T1 vs C | O2 | Interaction: Utilitarian vs Hedonic videos |  | interaction |  | Table 6 | In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos. | p. 18 ✓ “Results in Table 6 show that utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1%” |
| E9 | T1 | T1 vs C | O1 | HighSkill producers |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on O1, for HighSkill producers. | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches” |
| E10 | T1 | T1 vs C | O2 | HighSkill producers |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on O2, for HighSkill producers. | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches” |
| E11 | T1 | T1 vs C | O1 | Interaction: LowSkill vs HighSkill producers |  | interaction |  | Table 7 | In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers. | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches” |
| E12 | T1 | T1 vs C | O2 | Interaction: LowSkill vs HighSkill producers |  | interaction |  | Table 7 | In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers. | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches” |
| E13 | T1 | T1 vs C | O1 | Compliers (LATE) |  | ai_vs_no_ai |  | Table 8 | In T1, T1 versus C on O1, for Compliers (LATE). | p. 19 ✓ “The main effect results are presented in Table 8. The positive coefficients of Adoptij indicate that adopting AI-generated titles increased valid watches” |
| E14 | T1 | T1 vs C | O2 | Compliers (LATE) |  | ai_vs_no_ai |  | Table 8 | In T1, T1 versus C on O2, for Compliers (LATE). | p. 19 ✓ “The main effect results are presented in Table 8. The positive coefficients of Adoptij indicate that adopting AI-generated titles increased valid watches” |
| E15 | T1 | T1 vs C | O1 | Hedonic videos, Compliers (LATE) |  | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on O1, for Hedonic videos, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E16 | T1 | T1 vs C | O2 | Hedonic videos, Compliers (LATE) |  | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on O2, for Hedonic videos, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E17 | T1 | T1 vs C | O1 | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | interaction |  | Table 9 | In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E18 | T1 | T1 vs C | O2 | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | interaction |  | Table 9 | In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E19 | T1 | T1 vs C | O1 | HighSkill producers, Compliers (LATE) |  | ai_vs_no_ai |  | Table 10 | In T1, T1 versus C on O1, for HighSkill producers, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E20 | T1 | T1 vs C | O2 | HighSkill producers, Compliers (LATE) |  | ai_vs_no_ai |  | Table 10 | In T1, T1 versus C on O2, for HighSkill producers, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E21 | T1 | T1 vs C | O1 | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | interaction |  | Table 10 | In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E22 | T1 | T1 vs C | O2 | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | interaction |  | Table 10 | In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). | p. 20 ✓ “Similarly, the coefficients of the interaction term in Table 9 and Table 10 show this effect was more pronounced for hedonic-content videos and low-skilled producers” |
| E23 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 11 | In T1, T1 versus C on O5, for Full sample. | p. 22 ✓ “The results in Table 11 showed significant improvements. The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| E24 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 11 | In T1, T1 versus C on O6, for Full sample. | p. 22 ✓ “The results in Table 11 showed significant improvements. The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| E25 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 11 | In T1, T1 versus C on O7, for Full sample. | p. 22 ✓ “The results in Table 11 showed significant improvements. The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| E26 | T1 | T1 vs C | O1 | Titled videos (matched sample) |  | ai_vs_no_ai |  | Table 12 | In T1, T1 versus C on O1, for Titled videos (matched sample). | p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9% 22 in valid watches” |
| E27 | T1 | T1 vs C | O2 | Titled videos (matched sample) |  | ai_vs_no_ai |  | Table 12 | In T1, T1 versus C on O2, for Titled videos (matched sample). | p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9% 22 in valid watches” |
| E28 | T1 | T1 vs C | O1 | Similarity = 0 |  | ai_vs_no_ai |  | Table 13 | In T1, T1 versus C on O1, for Similarity = 0. | p. 24 ✓ “However, interestingly, when considering the positive coefficient for T reati, we find that treatment group videos with less than 20.8% 26 and 20.9% similarity (i.e., low overlap with AI-generated titles” |
| E29 | T1 | T1 vs C | O2 | Similarity = 0 |  | ai_vs_no_ai |  | Table 13 | In T1, T1 versus C on O2, for Similarity = 0. | p. 24 ✓ “However, interestingly, when considering the positive coefficient for T reati, we find that treatment group videos with less than 20.8% 26 and 20.9% similarity (i.e., low overlap with AI-generated titles” |
| E30 | T1 | T1 vs C | O1 | Interaction: by textual similarity |  | interaction |  | Table 13 | In T1, T1 versus C on O1, for Interaction: by textual similarity. | p. 24 ✓ “The negative coefficient of the interaction term in Table 13 indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches” |
| E31 | T1 | T1 vs C | O2 | Interaction: by textual similarity |  | interaction |  | Table 13 | In T1, T1 versus C on O2, for Interaction: by textual similarity. | p. 24 ✓ “The negative coefficient of the interaction term in Table 13 indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches” |
| E32 | T1 | T1 vs C | O1 | Titled videos with similarity < 20% (matched sample) |  | ai_vs_no_ai |  | Table 14 | In T1, T1 versus C on O1, for Titled videos with similarity < 20% (matched sample). | p. 25 ✓ “The results in Table 14 show that videos in the treatment group outperformed those in the control group in terms of valid watches and watch duration.” |
| E33 | T1 | T1 vs C | O2 | Titled videos with similarity < 20% (matched sample) |  | ai_vs_no_ai |  | Table 14 | In T1, T1 versus C on O2, for Titled videos with similarity < 20% (matched sample). | p. 25 ✓ “The results in Table 14 show that videos in the treatment group outperformed those in the control group in terms of valid watches and watch duration.” |
| E34 | T1 | T1 vs C | O8 | Similarity = 0 |  | ai_vs_no_ai |  | Table 15 | In T1, T1 versus C on O8, for Similarity = 0. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E35 | T1 | T1 vs C | O9 | Similarity = 0 |  | ai_vs_no_ai |  | Table 15 | In T1, T1 versus C on O9, for Similarity = 0. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E36 | T1 | T1 vs C | O10 | Similarity = 0 |  | ai_vs_no_ai |  | Table 15 | In T1, T1 versus C on O10, for Similarity = 0. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E37 | T1 | T1 vs C | O8 | Interaction: by textual similarity |  | interaction |  | Table 15 | In T1, T1 versus C on O8, for Interaction: by textual similarity. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E38 | T1 | T1 vs C | O9 | Interaction: by textual similarity |  | interaction |  | Table 15 | In T1, T1 versus C on O9, for Interaction: by textual similarity. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E39 | T1 | T1 vs C | O10 | Interaction: by textual similarity |  | interaction |  | Table 15 | In T1, T1 versus C on O10, for Interaction: by textual similarity. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |
| E40 | T1 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Table 19 | In T1, T1 versus C on O11, for Full sample. | p. 27 ✓ “As shown in Table 19, the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group” |
| E41 | T1 | T1 vs C | O17 | Full sample |  | ai_vs_no_ai |  | Table 20 | In T1, T1 versus C on O17, for Full sample. | p. 27 ✓ “As shown in Table 20 and Table 21, the positive coefficients of Treat are qualitatively aligned with the results in Table 4.” |
| E42 | T1 | T1 vs C | O18 | Full sample |  | ai_vs_no_ai |  | Table 20 | In T1, T1 versus C on O18, for Full sample. | p. 27 ✓ “As shown in Table 20 and Table 21, the positive coefficients of Treat are qualitatively aligned with the results in Table 4.” |
| E43 | T1 | T1 vs C | O19 | Full sample |  | ai_vs_no_ai |  | Table 21 | In T1, T1 versus C on O19, for Full sample. | p. 27 ✓ “As shown in Table 20 and Table 21, the positive coefficients of Treat are qualitatively aligned with the results in Table 4.” |
| E44 | T1 | T1 vs C | O20 | Full sample |  | ai_vs_no_ai |  | Table 21 | In T1, T1 versus C on O20, for Full sample. | p. 27 ✓ “As shown in Table 20 and Table 21, the positive coefficients of Treat are qualitatively aligned with the results in Table 4.” |
| E45 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Table 22 | In T1, T1 versus C on O12, for Full sample. | p. 28 ✓ “The results, shown in Table 22, indicate no statistically significant difference in the number of videos produced and time gaps between videos between the two groups.” |
| E46 | T1 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Table 22 | In T1, T1 versus C on O13, for Full sample. | p. 28 ✓ “The results, shown in Table 22, indicate no statistically significant difference in the number of videos produced and time gaps between videos between the two groups.” |
| E47 | T1 | T1 vs C | O14 | Full sample |  | ai_vs_no_ai |  | Table 23 | In T1, T1 versus C on O14, for Full sample. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E48 | T1 | T1 vs C | O15 | Full sample |  | ai_vs_no_ai |  | Table 23 | In T1, T1 versus C on O15, for Full sample. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E49 | T1 | T1 vs C | O16 | Full sample |  | ai_vs_no_ai |  | Table 23 | In T1, T1 versus C on O16, for Full sample. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E50 | T1 | T1 vs C | O14 | HighSkill producers |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O14, for HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E51 | T1 | T1 vs C | O15 | HighSkill producers |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O15, for HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E52 | T1 | T1 vs C | O16 | HighSkill producers |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O16, for HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E53 | T1 | T1 vs C | O14 | Interaction: LowSkill vs HighSkill producers |  | interaction |  | Table 24 | In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E54 | T1 | T1 vs C | O15 | Interaction: LowSkill vs HighSkill producers |  | interaction |  | Table 24 | In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E55 | T1 | T1 vs C | O16 | Interaction: LowSkill vs HighSkill producers |  | interaction |  | Table 24 | In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E56 | T1 | T1 vs C | O14 | Hedonic videos |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O14, for Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E57 | T1 | T1 vs C | O15 | Hedonic videos |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O15, for Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E58 | T1 | T1 vs C | O16 | Hedonic videos |  | ai_vs_no_ai |  | Table 24 | In T1, T1 versus C on O16, for Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E59 | T1 | T1 vs C | O14 | Interaction: Utilitarian vs Hedonic videos |  | interaction |  | Table 24 | In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E60 | T1 | T1 vs C | O15 | Interaction: Utilitarian vs Hedonic videos |  | interaction |  | Table 24 | In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E61 | T1 | T1 vs C | O16 | Interaction: Utilitarian vs Hedonic videos |  | interaction |  | Table 24 | In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos. | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E62 | T1 | T1 vs C | O14 | Compliers (LATE) |  | ai_vs_no_ai |  | Table 25 | In T1, T1 versus C on O14, for Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E63 | T1 | T1 vs C | O15 | Compliers (LATE) |  | ai_vs_no_ai |  | Table 25 | In T1, T1 versus C on O15, for Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E64 | T1 | T1 vs C | O16 | Compliers (LATE) |  | ai_vs_no_ai |  | Table 25 | In T1, T1 versus C on O16, for Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E65 | T1 | T1 vs C | O14 | HighSkill producers, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O14, for HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E66 | T1 | T1 vs C | O15 | HighSkill producers, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O15, for HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E67 | T1 | T1 vs C | O16 | HighSkill producers, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O16, for HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E68 | T1 | T1 vs C | O14 | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E69 | T1 | T1 vs C | O15 | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E70 | T1 | T1 vs C | O16 | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E71 | T1 | T1 vs C | O14 | Hedonic videos, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O14, for Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E72 | T1 | T1 vs C | O15 | Hedonic videos, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O15, for Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E73 | T1 | T1 vs C | O16 | Hedonic videos, Compliers (LATE) |  | ai_vs_no_ai |  | Table 26 | In T1, T1 versus C on O16, for Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E74 | T1 | T1 vs C | O14 | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E75 | T1 | T1 vs C | O15 | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E76 | T1 | T1 vs C | O16 | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | interaction |  | Table 26 | In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). | p. 28 ✓ “The ITT results presented in Table 23 and 24, and LATE results shown in Table 25 and 26 of Online Appendix D.4, are qualitatively consistent with our main findings.” |
| E77 | T1 | T1 vs C | O1 | HighSkill (alternative measure) |  | ai_vs_no_ai |  | Table 27 | In T1, T1 versus C on O1, for HighSkill (alternative measure). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E78 | T1 | T1 vs C | O2 | HighSkill (alternative measure) |  | ai_vs_no_ai |  | Table 27 | In T1, T1 versus C on O2, for HighSkill (alternative measure). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E79 | T1 | T1 vs C | O1 | Interaction: LowSkill (alternative measure) vs HighSkill |  | interaction |  | Table 27 | In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill. | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E80 | T1 | T1 vs C | O2 | Interaction: LowSkill (alternative measure) vs HighSkill |  | interaction |  | Table 27 | In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill. | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E81 | T1 | T1 vs C | O1 | HighSkill (alternative measure), Compliers (LATE) |  | ai_vs_no_ai |  | Table 27 | In T1, T1 versus C on O1, for HighSkill (alternative measure), Compliers (LATE). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E82 | T1 | T1 vs C | O2 | HighSkill (alternative measure), Compliers (LATE) |  | ai_vs_no_ai |  | Table 27 | In T1, T1 versus C on O2, for HighSkill (alternative measure), Compliers (LATE). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E83 | T1 | T1 vs C | O1 | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | interaction |  | Table 27 | In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E84 | T1 | T1 vs C | O2 | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | interaction |  | Table 27 | In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE). | p. 28 ✓ “The ITT and LATE results, presented in Table 27, remain qualitatively consistent with our main findings.” |
| E85 | T1 | T1 vs C | O1 | Compliers (LATE >95% similarity) |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on O1, for Compliers (LATE >95% similarity). | p. 28 ✓ “The LATE results in Table 28, using ValidWatchij as the dependent variable, are qualitatively aligned with our findings.” |
| E86 | T1 | T1 vs C | O1 | Compliers (LATE >90% similarity) |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on O1, for Compliers (LATE >90% similarity). | p. 28 ✓ “The LATE results in Table 28, using ValidWatchij as the dependent variable, are qualitatively aligned with our findings.” |
| E87 | T1 | T1 vs C | O1 | Compliers (LATE >85% similarity) |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on O1, for Compliers (LATE >85% similarity). | p. 28 ✓ “The LATE results in Table 28, using ValidWatchij as the dependent variable, are qualitatively aligned with our findings.” |
| E88 | T1 | T1 vs C | O1 | Compliers (LATE >80% similarity) |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on O1, for Compliers (LATE >80% similarity). | p. 28 ✓ “The LATE results in Table 28, using ValidWatchij as the dependent variable, are qualitatively aligned with our findings.” |
| E89 | T1 | T1 vs C | O1 | Similarity (Levenshtein) = 0 |  | ai_vs_no_ai |  | Table 29 | In T1, T1 versus C on O1, for Similarity (Levenshtein) = 0. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E90 | T1 | T1 vs C | O2 | Similarity (Levenshtein) = 0 |  | ai_vs_no_ai |  | Table 29 | In T1, T1 versus C on O2, for Similarity (Levenshtein) = 0. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E91 | T1 | T1 vs C | O1 | Interaction: by textual similarity (Levenshtein) |  | interaction |  | Table 29 | In T1, T1 versus C on O1, for Interaction: by textual similarity (Levenshtein). | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E92 | T1 | T1 vs C | O2 | Interaction: by textual similarity (Levenshtein) |  | interaction |  | Table 29 | In T1, T1 versus C on O2, for Interaction: by textual similarity (Levenshtein). | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E93 | T1 | T1 vs C | O8 | Similarity (Levenshtein) = 0 |  | ai_vs_no_ai |  | Table 30 | In T1, T1 versus C on O8, for Similarity (Levenshtein) = 0. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E94 | T1 | T1 vs C | O9 | Similarity (Levenshtein) = 0 |  | ai_vs_no_ai |  | Table 30 | In T1, T1 versus C on O9, for Similarity (Levenshtein) = 0. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E95 | T1 | T1 vs C | O10 | Similarity (Levenshtein) = 0 |  | ai_vs_no_ai |  | Table 30 | In T1, T1 versus C on O10, for Similarity (Levenshtein) = 0. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E96 | T1 | T1 vs C | O8 | Interaction: by textual similarity (Levenshtein) |  | interaction |  | Table 30 | In T1, T1 versus C on O8, for Interaction: by textual similarity (Levenshtein). | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E97 | T1 | T1 vs C | O9 | Interaction: by textual similarity (Levenshtein) |  | interaction |  | Table 30 | In T1, T1 versus C on O9, for Interaction: by textual similarity (Levenshtein). | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E98 | T1 | T1 vs C | O10 | Interaction: by textual similarity (Levenshtein) |  | interaction |  | Table 30 | In T1, T1 versus C on O10, for Interaction: by textual similarity (Levenshtein). | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |

## b. The exhibits as printed

### Table 1 (p. 14) — Variable Definitions

Cells found on the page: 10/10 (table_cells).

| Variable | Description |
|---|---|
| Treatij | Coded as 1 if producer i of video j was assigned to the treatment group, or else as 0. |
| Adoptij | Coded as 1 if the title of video j posted by producer i exactly matches the AI-generated title. |
| ValidWatchij | Number of valid watches for video j of producer i. |
| WatchDurationij | Viewers’ total watch duration (in minutes) for video j of producer i. |
| Utilitarianij | Coded as 1 if video j of producer i is a utilitarian-content video, or else as 0. |
| LowSkilli | Coded as 1 if producer i is a low-skilled producer, or else as 0. |
| Followeri | Number of users that follow producer i. |
| KOLi | Coded as 1 if producer i is a key opinion leader, or else as 0. |
| Experiencei | Tenure of producer i (in years) on the platform. |
| Followingi | Number of users that producer i follows. |
| Multihomei | Coded as 1 if producer i multihomes on other short video platforms, or else as 0. |
| Femalei | Coded as 1 if producer i is female, or else as 0. |
| Provincei | Province location dummies for producer i. |
| PublicVisibleij | Coded as 1 if video j is publicly visible. |
| VideoDurationij | Duration of video j (in minutes). |
| Coverij | Coded as 1 if producer i manually sets a video cover for video j. |
| ContentTypeij | Coded as 1 if video j is composed of videos (i.e., not images), or else as 0. |
| PostDateij | Video posting date dummies. |
| Categoryij | First-level category dummies for video j of producer i. |

*Notes:* Notes: All variables are coded as described in the table. Video metadata variables are collected from the platform’s system logs. The variables WatchDurationij and ValidWatchij measure engagement metrics.

### Table 2 (p. 15) — Summary Statistics of Focal Variables

Cells found on the page: 60/60 (table_cells).

| Variable | Mean | SD | Min | Max |
|---|---|---|---|---|
| Treat | 0.501 | 0.500 | 0 | 1 |
| Adopt | 0.117 | 0.322 | 0 | 1 |
| ValidWatch | 236.543 | 8,718.901 | 0 | 10,504,166 |
| WatchDuration | 249.240 | 10,995.043 | 0 | 16,021,141.428 |
| Utilitarian | 0.067 | 0.251 | 0 | 1 |
| LowSkill | 0.500 | 0.500 | 0 | 1 |
| Follower | 477.066 | 649.083 | 0 | 5,133 |
| KOL | 0.005 | 0.073 | 0 | 1 |
| Experience | 2.209 | 1.763 | 0.003 | 5.631 |
| Following | 2,940.926 | 50,989.248 | 0 | 37,260,268 |
| Multihome | 0.732 | 0.443 | 0 | 1 |
| Female | 0.649 | 0.477 | 0 | 1 |
| PublicVisible | 0.921 | 0.270 | 0 | 1 |
| VideoDuration | 0.466 | 1.020 | 0 | 43.532 |
| Cover | 0.137 | 0.344 | 0 | 1 |
| ContentType | 0.744 | 0.437 | 0 | 1 |

*Notes:* Notes: All variables are calculated based on video-level and producer-level data. SD stands for standard deviation, and Min and Max represent the minimum and maximum values observed for each variable. Values for ValidWatch, WatchDuration, Follower, and Following have been scaled.

### Table 3 (p. 16) — Randomization Check Results

Cells found on the page: 42/42 (table_cells).

| Variable | Treatment Producers | Control Producers | P -value of t-test |
|---|---|---|---|
| ValidWatch | 163.055 | 176.388 | 0.248 |
| WatchDuration | 137.386 | 146.698 | 0.453 |
| Utilitarian | 0.065 | 0.066 | 0.238 |
| LowSkill | 0.627 | 0.627 | 0.652 |
| Follower | 1286.531 | 1261.090 | 0.601 |
| KOL | 0.003 | 0.003 | 0.830 |
| Experience | 2.343 | 2.341 | 0.553 |
| Following | 378.537 | 378.720 | 0.817 |
| Multihome | 0.856 | 0.855 | 0.103 |
| Female | 0.610 | 0.610 | 0.597 |
| PublicVisible | 0.940 | 0.941 | 0.259 |
| VideoDuration | 0.465 | 0.465 | 0.897 |
| Cover | 0.155 | 0.156 | 0.135 |
| ContentType | 0.757 | 0.757 | 0.725 |

*Notes:* Notes: The p-value column represents the significance level from a T -test comparing the treatment and control groups. Values for ValidWatch, WatchDuration, Follower, and Following have been scaled.

### Table 4 (p. 17) — Results of Having Access to AI-generated Titles on Content Consumption

Cells found on the page: 12/12 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.016∗∗∗ | 0.009∗∗∗ |
| Treat (SE) | (0.001) | (0.001) |
| Relative Effect Size | 1.6% | 0.9% |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.297 | 0.322 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 5 (p. 17) — Results of Video Title Characteristics Analysis

Cells found on the page: 14/14 (table_cells).

| Dependent Variable | Is title | Is tag |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.244∗∗∗ | 0.247∗∗∗ |
| Treat (SE) | (0.0003) | (0.0003) |
| Control Baseline (Mean) | 0.590 | 0.341 |
| Relative Effect Size | 41.4% | 72.4% |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.165 | 0.126 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 6 (p. 18) — Heterogeneous Effects of AI-generated Metadata Access on Content Consumption Across Video Types

Cells found on the page: 14/14 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.018∗∗∗ | 0.011∗∗∗ |
| Treat (SE) | (0.001) | (0.001) |
| Treat * Utilitarian | -0.032∗∗∗ | -0.030∗∗∗ |
| Treat * Utilitarian (SE) | (0.004) | (0.004) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.297 | 0.322 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors.Utilitarian is absorbed by the video category dummies in Controls and therefore not reported in the table.

### Table 7 (p. 19) — Heterogeneous Effects of AI-generated Metadata Access on Content Consumption Across Producer Types

Cells found on the page: 18/18 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.004∗∗∗ | -0.001 |
| Treat (SE) | (0.002) | (0.001) |
| LowSkill | -0.783∗∗∗ | -0.755∗∗∗ |
| LowSkill (SE) | (0.002) | (0.001) |
| Treat * LowSkill | 0.016∗∗∗ | 0.013∗∗∗ |
| Treat * LowSkill (SE) | (0.002) | (0.002) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.235 | 0.256 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors.

### Table 8 (p. 20) — Results of Adopting AI-generated Titles on Content Consumption

Cells found on the page: 12/12 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Adopt | 0.069∗∗∗ | 0.040∗∗∗ |
| Adopt (SE) | (0.004) | (0.004) |
| Relative Effect Size | 7.1% | 4.1% |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.297 | 0.322 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors.

### Table 9 (p. 20) — Heterogeneous Effects of Adopting AI-generated Titles on Content Consumption Across Video Types

Cells found on the page: 14/14 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Adopt | 0.078∗∗∗ | 0.049∗∗∗ |
| Adopt (SE) | (0.004) | (0.004) |
| Adopt * Utilitarian | -0.151∗∗∗ | -0.141∗∗∗ |
| Adopt * Utilitarian (SE) | (0.019) | (0.018) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.297 | 0.322 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.Utilitarian is absorbed by the video category dummies in Controls and therefore not reported in the table.

### Table 10 (p. 21) — Heterogeneous Effects of Adopting AI-generated Titles on Content Consumption Across Producer Types

Cells found on the page: 18/18 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Adopt | 0.019∗∗∗ | -0.004 |
| Adopt (SE) | (0.007) | (0.006) |
| Lowskill | -0.785∗∗∗ | -0.756∗∗∗ |
| Lowskill (SE) | (0.002) | (0.001) |
| Adopt * LowSkill | 0.065∗∗∗ | 0.054∗∗∗ |
| Adopt * LowSkill (SE) | (0.008) | (0.007) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.235 | 0.256 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 11 (p. 22) — AUC Comparison

Cells found on the page: 12/12 (table_cells).

| Variable | Treatment Group | Control Group | Difference | P -value |
|---|---|---|---|---|
| Share | 0.848 | 0.823 | 0.026 | <0.01 |
| Like | 0.921 | 0.892 | 0.029 | <0.01 |
| Follow | 0.887 | 0.867 | 0.019 | <0.01 |

### Table 12 (p. 23) — Model Estimation Results for Titled Videos (Matched Sample)

Cells found on the page: 12/12 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | -0.476∗∗∗ | -0.394∗∗∗ |
| Treat (SE) | (0.002) | (0.001) |
| Relative Effect Size | -37.9% | -32.6% |
| Controls | YES | YES |
| Observations | 3,885,089 | 3,885,089 |
| R-square | 0.329 | 0.351 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors. The control baseline used here is calculated based on the matched sample.

### Table 13 (p. 24) — Heterogeneous Estimation Results for Titled Videos (Matched Sample)

Cells found on the page: 14/14 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.213∗∗∗ | 0.178∗∗∗ |
| Treat (SE) | (0.002) | (0.002) |
| Treat * Similarity | -1.026∗∗∗ | -0.852∗∗∗ |
| Treat * Similarity (SE) | (0.003) | (0.002) |
| Controls | YES | YES |
| Observations | 3,885,089 | 3,885,089 |
| R-square | 0.382 | 0.393 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors.

### Table 14 (p. 25) — Model Estimation Results for Titled Videos with Lower Textual Similarity (Matched Sample)

Cells found on the page: 12/12 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.153∗∗∗ | 0.121∗∗∗ |
| Treat (SE) | (0.002) | (0.002) |
| Relative Effect Size | 16.5% | 12.9% |
| Controls | YES | YES |
| Observations | 3,533,720 | 3,533,720 |
| R-square | 0.242 | 0.269 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors. The control baseline used here is calculated based on the matched sample.

### Table 15 (p. 26) — Results of Lexical Richness Analysis (Matched Sample)

Cells found on the page: 24/24 (table_cells).

| Dependent Variable | LexicalDensity | LexicalVariation | Entropy |
|---|---|---|---|
|  | (1) | (2) | (3) |
| Treat | 0.016∗∗∗ | 0.017∗∗∗ | 0.011∗∗∗ |
| Treat (SE) | (0.0002) | (0.0002) | (0.0007) |
| Treat * Similarity | -0.245∗∗∗ | -0.301∗∗∗ | -0.442∗∗∗ |
| Treat * Similarity (SE) | (0.0002) | (0.0002) | (0.0007) |
| Control Baseline (Mean) | 0.509 | 0.812 | 3.889 |
| Controls | YES | YES | YES |
| Observations | 3,885,089 | 3,885,089 | 3,885,089 |
| R-square | 0.621 | 0.674 | 0.803 |

*Notes:* Notes: ∗∗∗p<0.01, ∗∗p<0.05, ∗p<0.1. Values in parentheses are robust standard errors.

### Table 16 (p. 35) — Pearson Correlation Matrix of Focal Variables

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) | (10) | (11) | (12) | (13) | (14) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (1) Treat | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| (2) Adopt | 0.36 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| (3) ValidWatch | 0.00 | -0.01 | 1 |  |  |  |  |  |  |  |  |  |  |  |
| (4) WatchDuration | 0.00 | -0.01 | 0.80 | 1 |  |  |  |  |  |  |  |  |  |  |
| (5) Utilitarian | 0.01 | -0.01 | 0.01 | 0.01 | 1 |  |  |  |  |  |  |  |  |  |
| (6) LowSkill | 0.00 | 0.02 | -0.02 | -0.02 | 0.00 | 1 |  |  |  |  |  |  |  |  |
| (7) Follower | 0.00 | -0.02 | -0.17 | 0.13 | 0.01 | -0.06 | 1 |  |  |  |  |  |  |  |
| (8) KOL | 0.00 | -0.02 | 0.02 | 0.01 | 0.01 | -0.07 | 0.12 | 1 |  |  |  |  |  |  |
| (9) Experience | 0.00 | 0.09 | 0.00 | 0.00 | -0.05 | -0.29 | 0.04 | 0.06 | 1 |  |  |  |  |  |
| (10)Following | 0.00 | 0.08 | 0.01 | -0.01 | 0.02 | -0.42 | -0.01 | 0.00 | 0.15 | 1 |  |  |  |  |
| (11)Multihome | 0.00 | -0.03 | 0.01 | 0.01 | -0.01 | -0.02 | 0.02 | 0.03 | 0.11 | -0.05 | 1 |  |  |  |
| (12)Female | 0.00 | 0.01 | -0.01 | -0.01 | -0.03 | -0.04 | -0.01 | -0.03 | 0.04 | -0.03 | 0.06 | 1 |  |  |
| (13)PublicVisible | 0.00 | -0.04 | 0.01 | 0.01 | 0.03 | -0.06 | 0.01 | 0.02 | -0.03 | 0.06 | -0.01 | -0.09 | 1 |  |
| (14)VideoDuration | 0.00 | 0.02 | 0.03 | 0.04 | 0.05 | -0.01 | 0.03 | 0.01 | 0.06 | 0.05 | 0.00 | -0.06 | 0.02 | 1 |

### Table 17 (p. 36) — Differences in Mean Before and After Matching (PSM, Radius Matching)

Cells found on the page: 60/60 (table_cells).

| Variable | Sample | Mean Treated | Mean Control | %Bias | T -statistics | P -value |
|---|---|---|---|---|---|---|
| Utilitarian | Before-matched | 0.065 | 0.069 | -1.900 | -20.650 | 0.000 |
|  | After-matched | 0.065 | 0.073 | -3.400 | -0.050 | 0.960 |
| LowSkill | Before-matched | 0.523 | 0.471 | 10.200 | 113.610 | 0.000 |
|  | After-matched | 0.523 | 0.528 | -1.000 | -0.010 | 0.989 |
| Ln( Follower ) | Before-matched | 2.975 | 2.710 | 28.700 | 315.750 | 0.000 |
|  | After-matched | 2.975 | 2.905 | 3.800 | 0.110 | 0.911 |
| KOL | Before-matched | 0.004 | 0.008 | -4.500 | -48.470 | 0.000 |
|  | After-matched | 0.004 | 0.005 | -1.100 | -0.020 | 0.986 |
| Experience | Before-matched | 2.642 | 2.072 | 31.900 | 354.270 | 0.000 |
|  | After-matched | 2.642 | 2.505 | 7.700 | 0.110 | 0.915 |
| Ln( Following ) | Before-matched | 2.907 | 2.989 | -8.200 | -89.620 | 0.000 |
|  | After-matched | 2.907 | 2.881 | 2.600 | 0.040 | 0.968 |
| Multihome | Before-matched | 0.720 | 0.768 | -10.900 | -121.070 | 0.000 |
|  | After-matched | 0.720 | 0.735 | -3.400 | -0.050 | 0.962 |
| Female | Before-matched | 0.658 | 0.658 | -0.100 | -1.500 | 0.000 |
|  | After-matched | 0.658 | 0.649 | 1.900 | 0.030 | 0.979 |
| PublicVisible | Before-matched | 0.921 | 0.949 | -11.200 | -126.320 | 0.000 |
|  | After-matched | 0.921 | 0.930 | -3.400 | -0.040 | 0.965 |
| Ln( VideoDuration ) | Before-matched | 0.327 | 0.269 | 16.000 | 177.980 | 0.000 |
|  | After-matched | 0.327 | 0.337 | -2.600 | -0.040 | 0.971 |
| Cover | Before-matched | 0.135 | 0.196 | -16.300 | -178.890 | 0.000 |
|  | After-matched | 0.135 | 0.160 | -6.700 | -0.100 | 0.918 |
| ContentType | Before-matched | 0.828 | 0.660 | 39.200 | 425.900 | 0.000 |
|  | After-matched | 0.828 | 0.850 | -5.100 | -0.080 | 0.934 |

*Notes:* Notes: ***p <0.01; **p <0.05; *p <0.1. %Bias measures the standardized difference in covariate means, scaled by the standard deviation of the sample including both treatment and control groups. The closer it is to zero, the better the balance between the treatment and control groups. Values for Follower and Following have been scaled.

### Table 18 (p. 37) — Differences in Mean Before and After Matching (PSM, Radius Matching)

Cells found on the page: 60/60 (table_cells).

| Variable | Sample | Mean Treated | Mean Control | %Bias | T -statistics | P -value |
|---|---|---|---|---|---|---|
| Utilitarian | Before-matched | 0.065 | 0.069 | -1.900 | -20.650 | 0.000 |
|  | After-matched | 0.066 | 0.069 | -1.100 | -0.040 | 0.966 |
| LowSkill | Before-matched | 0.523 | 0.471 | 10.200 | 113.610 | 0.000 |
|  | After-matched | 0.533 | 0.485 | 9.700 | 0.360 | 0.717 |
| Ln( Follower ) | Before-matched | 2.975 | 2.710 | 28.700 | 315.750 | 0.000 |
|  | After-matched | 2.716 | 2.700 | 1.700 | 0.070 | 0.948 |
| KOL | Before-matched | 0.004 | 0.008 | -4.500 | -48.470 | 0.000 |
|  | After-matched | 0.006 | 0.007 | -1.400 | -0.060 | 0.955 |
| Experience | Before-matched | 2.642 | 2.072 | 31.900 | 354.270 | 0.000 |
|  | After-matched | 2.541 | 2.075 | 25.600 | 0.930 | 0.353 |
| Ln( Following ) | Before-matched | 2.907 | 2.989 | -8.200 | -89.620 | 0.000 |
|  | After-matched | 2.911 | 2.947 | -3.600 | -0.140 | 0.886 |
| Multihome | Before-matched | 0.720 | 0.768 | -10.900 | -121.070 | 0.000 |
|  | After-matched | 0.777 | 0.767 | 2.600 | 0.100 | 0.922 |
| Female | Before-matched | 0.658 | 0.658 | -0.100 | -1.500 | 0.000 |
|  | After-matched | 0.660 | 0.657 | 0.700 | 0.030 | 0.980 |
| PublicVisible | Before-matched | 0.921 | 0.949 | -11.200 | -126.320 | 0.000 |
|  | After-matched | 0.959 | 0.952 | 3.200 | 0.130 | 0.898 |
| Ln( VideoDuration ) | Before-matched | 0.327 | 0.269 | 16.000 | 177.980 | 0.000 |
|  | After-matched | 0.277 | 0.263 | 4.000 | 0.150 | 0.881 |
| Cover | Before-matched | 0.135 | 0.196 | -16.300 | -178.890 | 0.000 |
|  | After-matched | 0.226 | 0.194 | 7.800 | 0.280 | 0.777 |
| ContentType | Before-matched | 0.828 | 0.660 | 39.200 | 425.900 | 0.000 |
|  | After-matched | 0.648 | 0.647 | 0.200 | 0.010 | 0.994 |

*Notes:* Notes: ***p <0.01; **p <0.05; *p <0.1. %Bias measures the standardized difference in covariate means, scaled by the standard deviation of the sample including both treatment and control groups. The closer it is to zero, the better the balance between the treatment and control groups. Values for Follower and Following have been scaled.

### Table 19 (p. 38) — Results of Platform-level HHI Analysis

Cells found on the page: 8/8 (table_cells).

| Treatment Group | Control Group | Difference | P -value |
|---|---|---|---|
| (1) | (2) | (3) | (4) |
| 0.0003 | 0.0002 | -0.0001 | < 0.05 |

*Notes:* Notes: We perform 1000 bootstrap iterations to compute the HHI and p-value.

### Table 20 (p. 38) — Results for Search-Oriented Recommendations

Cells found on the page: 10/10 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.003∗∗∗ | 0.003∗∗∗ |
| Treat (SE) | (0.0003) | (0.0002) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.166 | 0.165 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 21 (p. 39) — Results for Organic Recommendations

Cells found on the page: 10/10 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.015∗∗∗ | 0.009∗∗∗ |
| Treat (SE) | (0.001) | (0.001) |
| Controls | YES | YES |
| Observations | 10,738,984 | 10,738,984 |
| R-square | 0.295 | 0.321 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 22 (p. 39) — Comparison of Video Production Between Treatment and Control Producers

Cells found on the page: 8/8 (table_cells).

| Variable | Treatment Group | Control Group | Difference | P-value |
|---|---|---|---|---|
| NumVideo | 5.246 | 5.240 | 0.006 | 0.660 |
| TimeGap | 51.241 | 51.249 | -0.008 | 0.928 |

### Table 23 (p. 40) — ITT Results Using Alternative Dependent Variables

Cells found on the page: 15/15 (table_cells).

| Dependent Variable | Watch | CompleteWatch | Like |
|---|---|---|---|
|  | (1) | (2) | (3) |
| Treat | 0.015∗∗∗ | 0.007∗∗∗ | 0.021∗∗∗ |
| Treat (SE) | (0.001) | (0.001) | (0.001) |
| Controls | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.313 | 0.252 | 0.297 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 24 (p. 40) — Heterogeneous ITT Results Using Alternative Dependent Variables

Cells found on the page: 42/42 (table_cells).

| Dependent Variable | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Treat | 0.017∗∗∗ | -0.0003 | 0.008 ∗∗∗ | -0.001 | 0.025 ∗∗∗ | 0.011∗∗∗ |
| Treat (SE) | (0.001) | (0.002) | (0.001) | (0.001) | (0.001) | (0.001) |
| LowSkill |  | -0.911∗∗∗ |  | -0.623∗∗∗ |  | -0.849∗∗∗ |
| LowSkill (SE) |  | (0.002) |  | (0.001) |  | (0.001) |
| Treat * Utilitarian | -0.035∗∗∗ |  | -0.013∗∗∗ |  | -0.056∗∗∗ |  |
| Treat * Utilitarian (SE) | (0.004) |  | (0.004) |  | (0.003) |  |
| Treat * LowSkill |  | 0.022∗∗∗ |  | 0.010∗∗∗ |  | 0.014∗∗∗ |
| Treat * LowSkill (SE) |  | (0.002) |  | (0.002) |  | (0.002) |
| Controls | YES | YES | YES | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.313 | 0.252 | 0.252 | 0.190 | 0.297 | 0.258 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.Utilitarian is absorbed by the video category dummies in Controls and therefore not reported in the table.

### Table 25 (p. 40) — LATE Results for Main Effects Using Alternative Dependent Variables

Cells found on the page: 15/15 (table_cells).

| Dependent Variable | Watch | CompleteWatch | Like |
|---|---|---|---|
|  | (1) | (2) | (3) |
| Adopt | 0.063∗∗∗ | 0.029∗∗∗ | 0.091∗∗∗ |
| Adopt (SE) | (0.004) | (0.004) | (0.004) |
| Controls | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.313 | 0.252 | 0.297 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 26 (p. 41) — Heterogeneous LATE Results Using Alternative Dependent Variables

Cells found on the page: 42/42 (table_cells).

| Dependent Variable | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Adopt | 0.073∗∗∗ | -0.0008 | 0.033 ∗∗∗ | -0.006 | 0.107 ∗∗∗ | 0.051∗∗∗ |
| Adopt (SE) | (0.005) | (0.007) | (0.004) | (0.006) | (0.004) | (0.006) |
| LowSkill |  | -0.913∗∗∗ |  | -0.624∗∗∗ |  | -0.852∗∗∗ |
| LowSkill (SE) |  | (0.002) |  | (0.001) |  | (0.001) |
| Adopt * Utilitarian | -0.162∗∗∗ |  | -0.250∗∗∗ |  | -0.058∗∗∗ |  |
| Adopt * Utilitarian (SE) | (0.020) |  | (0.016) |  | (0.018) |  |
| Adopt * LowSkill |  | 0.089∗∗∗ |  | 0.052∗∗∗ |  | 0.042∗∗∗ |
| Adopt * LowSkill (SE) |  | (0.008) |  | (0.007) |  | (0.008) |
| Controls | YES | YES | YES | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.313 | 0.252 | 0.252 | 0.190 | 0.297 | 0.258 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.Utilitarian is absorbed by the video category dummies in Controls and therefore not reported in the table.

### Table 27 (p. 41) — Model Estimation Results Using Alternative Measures for Low-skilled Producers

Cells found on the page: 36/36 (table_cells).

| Dependent Variable | V alidW atch | W atchDuration | V alidW atch | W atchDuration |
|---|---|---|---|---|
|  | (1) | (2) | (3) | (4) |
| Treat | 0.006∗∗∗ | -0.0002 | 0.025 ∗∗∗ | -0.0005 |
| Treat (SE) | (0.001) | (0.001) | (0.006) | (0.005) |
| LowSkill | -0.162∗∗∗ | -0.188∗∗∗ | -0.164∗∗∗ | -0.189∗∗∗ |
| LowSkill (SE) | (0.002) | (0.001) | (0.002) | (0.001) |
| Treat * LowSkill | 0.009∗∗∗ | 0.009∗∗∗ | 0.050∗∗∗ | 0.043∗∗∗ |
| Treat * LowSkill (SE) | (0.002) | (0.002) | (0.000) | (0.008) |
| Controls | YES | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.204 | 0.223 | 0.203 | 0.222 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 28 (p. 42) — Alternative Adoption Thresholds of AI-generated Titles and Effect on Content Consumption, DV = ValidWatch

Cells found on the page: 20/20 (table_cells).

| Similarity Threshold | > 95% | > 90% | > 85% | > 80% |
|---|---|---|---|---|
|  | (1) | (2) | (3) | (4) |
| Adopt | 0.068∗∗∗ | 0.068∗∗∗ | 0.067∗∗∗ | 0.066∗∗∗ |
| Adopt (SE) | (0.004) | (0.004) | (0.004) | (0.004) |
| Controls | YES | YES | YES | YES |
| Observations | 10,738,984 | 10,738,984 | 10,738,984 | 10,738,984 |
| R-square | 0.295 | 0.295 | 0.295 | 0.295 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 29 (p. 42) — Model Estimation Results Using Levenshtein Algorithm (Matched Sample)

Cells found on the page: 14/14 (table_cells).

| Dependent Variable | ValidWatch | WatchDuration |
|---|---|---|
|  | (1) | (2) |
| Treat | 0.251∗∗∗ | 0.208∗∗∗ |
| Treat (SE) | (0.002) | (0.002) |
| Treat * Similarity | -1.062∗∗∗ | -0.880∗∗∗ |
| Treat * Similarity (SE) | (0.003) | (0.002) |
| Controls | YES | YES |
| Observations | 3,885,089 | 3,885,089 |
| R-square | 0.385 | 0.396 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Table 30 (p. 42) — Results of Lexical Richness Analysis Using Levenshtein Algorithm (Matched Sample)

Cells found on the page: 21/21 (table_cells).

| Dependent Variable | LexicalDensity | LexicalVariation | Entropy |
|---|---|---|---|
|  | (1) | (2) | (3) |
| Treat | 0.031∗∗∗ | 0.034∗∗∗ | 0.030∗∗∗ |
| Treat (SE) | (0.0002) | (0.0002) | (0.001) |
| Treat * Similarity | -0.263∗∗∗ | -0.322∗∗∗ | -0.464∗∗∗ |
| Treat * Similarity (SE) | (0.0003) | (0.0002) | (0.001) |
| Controls | YES | YES | YES |
| Observations | 3,885,089 | 3,885,089 | 3,885,089 |
| R-square | 0.634 | 0.689 | 0.802 |

*Notes:* Notes: ∗∗∗p<0.01; ∗∗p<0.05; ∗p<0.1. Values in parentheses are robust standard errors.

### Figure 1 (p. 4) — Viewer Interface for Watching Videos on Platform A



### Figure 2 (p. 10) — Recommender System Workflow on Platform A



### Figure 3 (p. 11) — Using AI-generated titles on producers’ video posting page



### Figure 4 (p. 12) — Process of Generating Titles



### Numbers stated in the text

- p. 2 ✓ “Market research 2 shows that after adopting GAI, 75% of marketers reported higher content production, while 79% observed improvements in content quality” — market research on GAI outcome
- p. 2 ✓ “Research on YouTube (Hoiles et al. 2017) has shown that improved video metadata correlated with a 25% increase in video search visibility.” — effect of metadata on visibility
- p. 2 ✓ “A Nielsen report indicates that books with complete metadata related to 2.2 times higher sales than those with incomplete metadata.” — effect of metadata on sales
- p. 2 ✓ “Malik and Tian (2017) observe that only 42,000 (i.e., 0.26%) of 1.6 million YouTube videos had complete metadata.” — sample metadata completeness
- p. 2 ✓ “Similarly, a dataset of over 50,000 IMDb movies showed that less than 25% had complete metadata.” — sample metadata completeness
- p. 3 ✓ “In our dataset (see Section 3.3 for details), only 60.7% of videos had titles during the pre-treatment period.” — sample metadata completeness
- p. 4 ✓ “Our study covered the treatment period from August 8 th to 21 st, 2023 and included 2,048,033 producers, each of whom posted at least one video.” — sample size
- p. 4 ✓ “First, we find that access to AI-generated video titles significantly boosted video consumption, increasing valid watches9 by 1.6%, and watch duration by 0.9” — effect of access to AI titles on consumption
- p. 4 ✓ “When producers adopted these titles, the increase jumped to 7.1% and 4.1% respectively.” — effect of adopting AI titles on consumption
- p. 5 ✓ “We find that access to AI-generated titles increased the likelihood of a video having a title by 41.4% and tags by 72.4%.” — effect of access to AI titles on metadata completeness
- p. 5 ✓ “Specifically, utilitarian-content videos (e.g., news and reviews) in the treatment group saw a relative decrease of 3.1% in valid watches and 3.0% in watch duration compared to hedonic-content videos.” — heterogeneous effect by video type
- p. 5 ✓ “In contrast, low-skilled producers experienced an additional increase of 1.6% in valid watches, and 1.3% in watch duration.” — heterogeneous effect by producer skill
- p. 5 ✓ “To validate this hypothesis, we analyzed an additional dataset of 93,618,096 recommendation sessions of the videos produced during our experiment.” — dataset size for mechanism analysis
- p. 5 ✓ “Interestingly, we find that when videos already had human-generated titles, access to AI-generated titles decreased content consumption, with declines of 37.9% in valid watches and 32.6% in watch duration.” — effect of access to AI titles on human-titled videos
- p. 5 ✓ “Specifically, each 10% decrease in textual similarity between AI-generated titles and actual titles adopted by the producers increased the video valid watch by 9.8% in valid watches and watch duration by 9.2%.” — effect of textual similarity on consumption
- p. 5 ✓ “Moreover, lower similarity scores were also associated with richer linguistic attributes, where a 10% decrease in similarity correlated with a 4.8% increase in lexical density, 3.7% in lexical variation, and 1.1% in entropy.” — effect of textual similarity on linguistic richness
- p. 5 ✓ “Additionally, we surveyed 1,925 treatment group users with open-ended questions on the usage of AI-generated titles.” — survey sample size
- p. 9 ✓ “We collaborated with one of the largest short-video platforms in Asia (Platform A), which has over 300 million daily active users.” — platform scale
- p. 11 ✓ “In our study, organic recommendations drove the vast majority of video discovery, and search-oriented recommendations only accounted for less than 1% of total viewership.” — viewership share by recommendation type
- p. 11 ✓ “In our dataset (details are presented in Section 3.3), only 60.7% of videos had titles during the pre-treatment period.” — sample metadata completeness
- p. 13 ✓ “Our study included 2 , 048, 033 producers who posted at least one video during our treatment period, with 1,024,940 in the treatment group and 1,023,093 in the control group.” — sample size and arm assignment
- p. 13 ✓ “During the treatment period, producers in the treatment group uploaded 5,377,560 videos, while those in the control group posted 5,361,424 videos.” — videos uploaded by arm
- p. 13 ✓ “During the pre-treatment period, only 60.7% of videos had titles, which indicates that metadata sparsity is prevalent on Platform A.” — sample metadata completeness
- p. 15 ✓ “To verify the randomization effectiveness, we compared treatment producers ( N=1,024,940) and control producers ( N=1,023,093) on their pre-treatment video engagement outcomes, producer characteristics, and video attributes.” — sample size per arm for randomization check
- p. 16 ✓ “Specifically, column (1) indicates an increase of 1.6% 16 in valid watches in the treatment group compared to the control group ( β1 = 0.016, p-value < 0.01” — ITT effect on valid watches
- p. 16 ✓ “Results in column (2) indicate that treatment group videos enhanced watch duration by 0.9% from the control group (β1 = 0.009, p-value < 0.01).” — ITT effect on watch duration
- p. 16 ✓ “Given our sample covers 2% of total platform users, who posted over 10 million videos during our experiment, this result translates to billions of additional valid watches and billions of extra minutes in watch duration across the platform, demonstrating significant economic benefits.” — sample coverage and total videos
- p. 17 ✓ “After re-estimating the OLS Equation (1) with these variables, the results in Table 5 demonstrate that having access to AI-generated titles increased the likelihood of a video having a title by 41.4% and enhances the probability of having tags by 72.4%.” — effect on title and tag completeness
- p. 18 ✓ “During the pre-treatment period, 61.3% of utilitarian videos had titles, compared to 57.3% of hedonic videos.” — metadata completeness by video type
- p. 18 ✓ “Similarly, 65.3% of videos from low-skilled producers had titles, compared to 70.5% of those from high-skilled producers.” — metadata completeness by producer skill
- p. 18 ✓ “Results in Table 6 show that utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1% (p-value<0.01), and watch duration by 3.0% (p-value<0.01) than hedonic-content videos.” — heterogeneous effect by video type
- p. 18 ✓ “Overall, utilitarian-content videos in the treatment group showed a 1.4%18 decrease in valid watches, and a 1.9% decrease in watch duration, which is likely due to the more detailed human-generated metadata already associated with utilitarian-content videos” — net effect on utilitarian videos
- p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches ( p-value<0.01), and 1.31% in watch duration ( p-value<0.01) due to the access to AI-generated titles.” — heterogeneous effect by producer skill
- p. 19 ✓ “This is evidenced by a high first-stage F -statistic of 1,700,000.” — F-statistic for IV relevance
- p. 19 ✓ “The positive coefficients ofAdoptij indicate that adopting AI-generated titles increased valid watches by 7.1% ( p-value<0.01), and watch duration by 4.1% (p-value<0.01).” — LATE effect on consumption
- p. 20 ✓ “Specifically, utilitarian-content videos showed a relative decrease of 14.0% in valid watches (p-value<0.01), and 13.2% in watch duration (p-value<0.01) compared with hedonic-content videos.” — heterogeneous LATE effect by video type
- p. 20 ✓ “In contrast, low-skilled producers, relative to high-skilled ones, received an incremental increase of 6.7% in valid watches ( p-value<0.01), and 5.5% in watch duration ( p-value<0.01) due to the adoption of AI-generated titles.” — heterogeneous LATE effect by producer skill
- p. 20 ✓ “However, the net effect was negative for utilitarian-content videos, with a decrease of 1.2% in valid watches, and 8.8% in watch duration.” — net LATE effect on utilitarian videos
- p. 21 ✓ “It included 93,618,096 records with details on predicted engagement probabilities (i.e., like videos, share videos, and follow producers) and actual viewer behaviors for each user-video pair.” — dataset size for mechanism analysis
- p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group, an improvement of 0.026 ( p-value<0.01).” — effect on AUC for shares
- p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029 (p-value<0.01), and for follows, it increased from 0.867 to 0.887, a rise of 0.019 ( p-value<0.01).” — effect on AUC for likes and follows
- p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9% 22 in valid watches and 32.6% in watch duration compared to the control group” — effect of access to AI titles for already titled videos
- p. 24 ✓ “The negative coefficient of the interaction term in Table 13 indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches 25, and a 8.2% decrease in watch duration” — effect of similarity on consumption
- p. 24 ✓ “However, interestingly, when considering the positive coefficient for T reati, we find that treatment group videos with less than 20.8% 26 and 20.9% similarity (i.e., low overlap with AI-generated titles) outperformed the control group in both valid watches and watch duration” — threshold of similarity for positive outcomes
- p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” — effect of similarity on lexical richness
- p. 26 ✓ “To investigate why AI-generated titles led to high-quality but dissimilar titles, we surveyed 1,925 treatment group users in August.” — survey sample size
- p. 27 ✓ “As shown in Table 19, the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group, representing a 50% reduction in platform-level HHI.” — effect on HHI
- p. 38 ✓ “The results, presented in Table 20 and 21, show a 0.3% increase in both valid watches and watch duration for treatment group videos in the search-oriented channel, and a stronger 1.5% increase in valid watches with a 0.9% increase in watch duration in the organic channel.” — effect across recommendation channels
- p. 35 ✓ “From the total of 10,738,984 videos, we first excluded 3,444,235 videos which do not have titles from both the treatment and control groups.” — sample filtering steps
- p. 35 ✓ “Additionally, we removed 2,226,922 titled videos (51.56%) in our treatment group that do not receive AI-generated titles due to algorithmic limitations.” — sample filtering steps
- p. 35 ✓ “The filtered sample consisted of 2,092,219 videos in the treatment group and 2,975,608 in the control group.” — filtered sample size
- p. 35 ✓ “Next, we obtained a new sample after discarding unmatched units (3,885,089 videos are matched).” — matched sample size
- p. 36 ✓ “From the 2,092,219 titled videos in the treatment group and 2,975,608 in the control group (as described in Online Appendix B), we first excluded 1,532,819 treatment videos with cosine similarity to AI-generated titles higher than 20%.” — sample filtering for similarity analysis
- p. 36 ✓ “This filtering resulted in 559,400 videos in the treatment group and 2,975,608 in the control group.” — filtered sample size for similarity analysis
- p. 36 ✓ “After discarding unmatched units, the final matched sample included 3,533,720 videos.” — matched sample size for similarity analysis
- p. 38 ✓ “The results in Table 19 show that the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group ( p < 0.05), representing a 50% reduction in platform-level HHI.” — effect on platform HHI
- p. 29 ✓ “Specifically, access to AI-generated video titles increased valid watches by 1.6% and watch duration by 0.9%.” — ITT effect on consumption
- p. 29 ✓ “Specifically, utilitarian-content videos in the treatment group saw a relative decrease of 3.1% in valid watches and 3.0% in watch duration compared to hedonic-content videos.” — heterogeneous ITT effect by video type
- p. 29 ✓ “In contrast, low-skilled producers experienced an additional increase of 1.6% in valid watches, and 1.3% in watch duration.” — heterogeneous ITT effect by producer skill

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on O1, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 4, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.016*** | 0.016 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 17 ✓ “Treat \| 0.016∗∗∗” | p. 4 ✓ “First, we find that access to AI-generated video titles significantly boosted video consumption, increasing valid watches9 by 1.6%, and watch duration by 0.9” |

*Why est_1 is the main estimate:* Reported in the main text as the primary estimate of the ITT effect on valid watches.

### E2 — In T1, T1 versus C on O2, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 4, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 17 ✓ “Treat \| 0.009∗∗∗” | p. 16 ✓ “Results in column (2) indicate that treatment group videos enhanced watch duration by 0.9% from the control group (β1 = 0.009, p-value < 0.01).” |

*Why est_2 is the main estimate:* Reported in the main text as the primary estimate of the ITT effect on watch duration.

### E3 — In T1, T1 versus C on O3, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 5, col (1), row Treat | OLS regression with controls |  | 0.59 |  |  |  |  | 10738984 | 0.244*** | 0.244 | regression_coefficient |  | 0.0003 |  |  |  |  |  | p. 17 ✓ “Treat \| 0.244∗∗∗” | p. 5 ✓ “We find that access to AI-generated titles increased the likelihood of a video having a title by 41.4% and tags by 72.4%.” |

*Why est_3 is the main estimate:* Reported in the main text as the primary estimate for metadata completeness on titles.

### E4 — In T1, T1 versus C on O4, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 5, col (2), row Treat | OLS regression with controls |  | 0.341 |  |  |  |  | 10738984 | 0.247*** | 0.247 | regression_coefficient |  | 0.0003 |  |  |  |  |  | p. 17 ✓ “Treat \| 0.247∗∗∗” | p. 5 ✓ “We find that access to AI-generated titles increased the likelihood of a video having a title by 41.4% and tags by 72.4%.” |

*Why est_4 is the main estimate:* Reported in the main text as the primary estimate for metadata completeness on tags.

### E5 — In T1, T1 versus C on O1, for Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 6, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.018*** | 0.018 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 18 ✓ “Treat \| 0.018∗∗∗” |  |

*Why est_5 is the main estimate:* Primary estimate of heterogeneous effects for hedonic videos.

### E6 — In T1, T1 versus C on O2, for Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 6, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.011*** | 0.011 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 18 ✓ “Treat \| 0.011∗∗∗” |  |

*Why est_6 is the main estimate:* Primary estimate of heterogeneous effects for hedonic videos on watch duration.

### E7 — In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 6, col (1), row Treat * Utilitarian | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.032*** | -0.032 | interaction |  | 0.004 |  |  |  |  |  | p. 18 ✓ “Treat * Utilitarian \| -0.032∗∗∗” | p. 5 ✓ “Specifically, utilitarian-content videos (e.g., news and reviews) in the treatment group saw a relative decrease of 3.1% in valid watches and 3.0% in watch duration compared to hedonic-content videos.” |

*Why est_7 is the main estimate:* Primary estimate of heterogeneous ITT effect interaction by video type.

### E8 — In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 6, col (2), row Treat * Utilitarian | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.030*** | -0.03 | interaction |  | 0.004 |  |  |  |  |  | p. 18 ✓ “Treat * Utilitarian -0.032∗∗∗ -0” | p. 5 ✓ “Specifically, utilitarian-content videos (e.g., news and reviews) in the treatment group saw a relative decrease of 3.1% in valid watches and 3.0% in watch duration compared to hedonic-content videos.” |

*Why est_8 is the main estimate:* Primary estimate of heterogeneous ITT effect interaction by video type on watch duration.

### E9 — In T1, T1 versus C on O1, for HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 7, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.004*** | 0.004 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 19 ✓ “Treat \| 0.004∗∗∗” |  |

*Why est_9 is the main estimate:* Primary estimate of heterogeneous effects for high-skilled producers.

### E10 — In T1, T1 versus C on O2, for HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 7, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.001 | -0.001 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 19 ✓ “Treat \| -0.001” |  |

*Why est_10 is the main estimate:* Primary estimate of heterogeneous effects for high-skilled producers on watch duration.

### E11 — In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 7, col (1), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.016*** | 0.016 | interaction |  | 0.002 |  |  |  |  |  | p. 19 ✓ “Treat * LowSkill \| 0.016∗∗∗” | p. 5 ✓ “In contrast, low-skilled producers experienced an additional increase of 1.6% in valid watches, and 1.3% in watch duration.” |

*Why est_11 is the main estimate:* Primary estimate of heterogeneous ITT effect interaction by producer skill level.

### E12 — In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 7, col (2), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.013*** | 0.013 | interaction |  | 0.002 |  |  |  |  |  | p. 19 ✓ “Treat * LowSkill \| 0.013∗∗∗” | p. 5 ✓ “In contrast, low-skilled producers experienced an additional increase of 1.6% in valid watches, and 1.3% in watch duration.” |

*Why est_12 is the main estimate:* Primary estimate of heterogeneous ITT effect interaction by producer skill level on watch duration.

### E13 — In T1, T1 versus C on O1, for Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 8, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.069*** | 0.069 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 20 ✓ “Adopt \| 0.069∗∗∗” | p. 4 ✓ “When producers adopted these titles, the increase jumped to 7.1% and 4.1% respectively.” |

*Why est_13 is the main estimate:* Primary LATE estimate for valid watches.

### E14 — In T1, T1 versus C on O2, for Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 8, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.040*** | 0.04 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 20 ✓ “Adopt \| 0.040∗∗∗” | p. 4 ✓ “When producers adopted these titles, the increase jumped to 7.1% and 4.1% respectively.” |

*Why est_14 is the main estimate:* Primary LATE estimate for watch duration.

### E15 — In T1, T1 versus C on O1, for Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 9, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.078*** | 0.078 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 20 ✓ “Adopt \| 0.078∗∗∗” |  |

*Why est_15 is the main estimate:* Primary LATE estimate for hedonic videos.

### E16 — In T1, T1 versus C on O2, for Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 9, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.049*** | 0.049 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 20 ✓ “Adopt \| 0.049∗∗∗” |  |

*Why est_16 is the main estimate:* Primary LATE estimate for hedonic videos on watch duration.

### E17 — In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 9, col (1), row Adopt * Utilitarian | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.151*** | -0.151 | interaction |  | 0.019 |  |  |  |  |  | p. 20 ✓ “Adopt * Utilitarian \| -0.151∗∗∗” | p. 20 ✓ “Specifically, utilitarian-content videos showed a relative decrease of 14.0% in valid watches (p-value<0.01), and 13.2% in watch duration (p-value<0.01) compared with hedonic-content videos.” |

*Why est_17 is the main estimate:* Primary LATE interaction effect for video type.

### E18 — In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 9, col (2), row Adopt * Utilitarian | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.141*** | -0.141 | interaction |  | 0.018 |  |  |  |  |  | p. 20 ✓ “Adopt * Utilitarian -0.151∗∗∗ -0.141” | p. 20 ✓ “Specifically, utilitarian-content videos showed a relative decrease of 14.0% in valid watches (p-value<0.01), and 13.2% in watch duration (p-value<0.01) compared with hedonic-content videos.” |

*Why est_18 is the main estimate:* Primary LATE interaction effect for video type on watch duration.

### E19 — In T1, T1 versus C on O1, for HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 10, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.019*** | 0.019 | regression_coefficient |  | 0.007 |  |  |  |  |  | p. 21 ✓ “Adopt \| 0.019∗∗∗” |  |

*Why est_19 is the main estimate:* Primary LATE estimate for high skill producers.

### E20 — In T1, T1 versus C on O2, for HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 10, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.004 | -0.004 | regression_coefficient |  | 0.006 |  |  |  |  |  | p. 21 ✓ “Adopt \| -0.004” |  |

*Why est_20 is the main estimate:* Primary LATE estimate for high skill producers on watch duration.

### E21 — In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 10, col (1), row Adopt * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.065*** | 0.065 | interaction |  | 0.008 |  |  |  |  |  | p. 21 ✓ “Adopt * LowSkill \| 0.065∗∗∗” | p. 20 ✓ “In contrast, low-skilled producers, relative to high-skilled ones, received an incremental increase of 6.7% in valid watches ( p-value<0.01), and 5.5% in watch duration ( p-value<0.01) due to the adoption of AI-generated titles.” |

*Why est_21 is the main estimate:* Primary LATE interaction effect for producer skill.

### E22 — In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 10, col (2), row Adopt * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.054*** | 0.054 | interaction |  | 0.007 |  |  |  |  |  | p. 21 ✓ “Adopt * LowSkill \| 0.054∗∗∗” | p. 20 ✓ “In contrast, low-skilled producers, relative to high-skilled ones, received an incremental increase of 6.7% in valid watches ( p-value<0.01), and 5.5% in watch duration ( p-value<0.01) due to the adoption of AI-generated titles.” |

*Why est_22 is the main estimate:* Primary LATE interaction effect for producer skill on watch duration.

### E23 — In T1, T1 versus C on O5, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 11, col Difference, row Share | Difference of means |  | 0.823 |  |  | 0.848 |  |  | 0.026 | 0.026 | mean_difference |  |  |  |  | <0.01 |  |  | p. 22 ✓ “Share \| 0.848 \| 0.823 \| 0.026” | p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group, an improvement of 0.026 ( p-value<0.01).” |

*Why est_23 is the main estimate:* Primary estimate of the effect on AUC for predicting sharing behavior.

### E24 — In T1, T1 versus C on O6, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 11, col Difference, row Like | Difference of means |  | 0.892 |  |  | 0.921 |  |  | 0.029 | 0.029 |  |  |  |  |  | <0.01 |  |  | p. 22 ✓ “Like \| 0.921 \| 0.892 \| 0.029” | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029 (p-value<0.01), and for follows, it increased from 0.867 to 0.887, a rise of 0.019 ( p-value<0.01).” |

*Why est_24 is the main estimate:* Primary estimate of the effect on AUC for predicting liking behavior.

### E25 — In T1, T1 versus C on O7, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 11, col Difference, row Follow | Difference of means |  | 0.867 |  |  | 0.887 |  |  | 0.019 | 0.019 |  |  |  |  |  | <0.01 |  |  | p. 22 ✓ “Follow \| 0.887 \| 0.867 \| 0.019” | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029 (p-value<0.01), and for follows, it increased from 0.867 to 0.887, a rise of 0.019 ( p-value<0.01).” |

*Why est_25 is the main estimate:* Primary estimate of the effect on AUC for predicting following behavior.

### E26 — In T1, T1 versus C on O1, for Titled videos (matched sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 12, col (1), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.476*** | -0.476 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 23 ✓ “Treat \| -0.476∗∗∗” | p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9% 22 in valid watches and 32.6% in watch duration compared to the control group” |

*Why est_26 is the main estimate:* Primary estimate for the matched sample of titled videos.

### E27 — In T1, T1 versus C on O2, for Titled videos (matched sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 12, col (2), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.394*** | -0.394 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 23 ✓ “Treat \| -0.394∗∗∗” | p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9% 22 in valid watches and 32.6% in watch duration compared to the control group” |

*Why est_27 is the main estimate:* Primary estimate for the matched sample of titled videos on watch duration.

### E28 — In T1, T1 versus C on O1, for Similarity = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 13, col (1), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.213*** | 0.213 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 24 ✓ “Treat \| 0.213∗∗∗” | p. 24 ✓ “However, interestingly, when considering the positive coefficient for T reati, we find that treatment group videos with less than 20.8% 26 and 20.9% similarity (i.e., low overlap with AI-generated titles) outperformed the control group in both valid watches and watch duration” |

*Why est_28 is the main estimate:* Primary estimate for the heterogeneous effect on titled videos based on similarity.

### E29 — In T1, T1 versus C on O2, for Similarity = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 13, col (2), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.178*** | 0.178 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 24 ✓ “Treat \| 0.178∗∗∗” | p. 24 ✓ “However, interestingly, when considering the positive coefficient for T reati, we find that treatment group videos with less than 20.8% 26 and 20.9% similarity (i.e., low overlap with AI-generated titles) outperformed the control group in both valid watches and watch duration” |

*Why est_29 is the main estimate:* Primary estimate for the heterogeneous effect on titled videos based on similarity for watch duration.

### E30 — In T1, T1 versus C on O1, for Interaction: by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 13, col (1), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -1.026*** | -1.026 | interaction |  | 0.003 |  |  |  |  |  | p. 24 ✓ “Treat * Similarity \| -1.026∗∗∗” | p. 24 ✓ “The negative coefficient of the interaction term in Table 13 indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches 25, and a 8.2% decrease in watch duration” |

*Why est_30 is the main estimate:* Primary estimate for the interaction of similarity and treatment.

### E31 — In T1, T1 versus C on O2, for Interaction: by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 13, col (2), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.852*** | -0.852 | interaction |  | 0.002 |  |  |  |  |  | p. 24 ✓ “Treat * Similarity \| -0.852∗∗∗” | p. 24 ✓ “The negative coefficient of the interaction term in Table 13 indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches 25, and a 8.2% decrease in watch duration” |

*Why est_31 is the main estimate:* Primary estimate for the interaction of similarity and treatment on watch duration.

### E32 — In T1, T1 versus C on O1, for Titled videos with similarity < 20% (matched sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 14, col (1), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3533720 | 0.153*** | 0.153 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 25 ✓ “Treat \| 0.153∗∗∗” |  |

*Why est_32 is the main estimate:* Primary estimate using the sub-sample of videos with lower textual similarity.

### E33 — In T1, T1 versus C on O2, for Titled videos with similarity < 20% (matched sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 14, col (2), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3533720 | 0.121*** | 0.121 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 25 ✓ “Treat \| 0.121∗∗∗” |  |

*Why est_33 is the main estimate:* Primary estimate using the sub-sample of videos with lower textual similarity on watch duration.

### E34 — In T1, T1 versus C on O8, for Similarity = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 15, col (1), row Treat | OLS regression with controls on matched sample |  | 0.509 |  |  |  |  | 3885089 | 0.016*** | 0.016 | regression_coefficient |  | 0.0002 |  |  |  |  |  | p. 26 ✓ “Treat \| 0.016∗∗∗” |  |

*Why est_34 is the main estimate:* Primary estimate on lexical richness attributes.

### E35 — In T1, T1 versus C on O9, for Similarity = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 15, col (2), row Treat | OLS regression with controls on matched sample |  | 0.812 |  |  |  |  | 3885089 | 0.017*** | 0.017 | regression_coefficient |  | 0.0002 |  |  |  |  |  | p. 26 ✓ “Treat \| 0.017∗∗∗” |  |

*Why est_35 is the main estimate:* Primary estimate on lexical richness attributes.

### E36 — In T1, T1 versus C on O10, for Similarity = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 15, col (3), row Treat | OLS regression with controls on matched sample |  | 3.889 |  |  |  |  | 3885089 | 0.011*** | 0.011 | regression_coefficient |  | 0.0007 |  |  |  |  |  | p. 26 ✓ “Treat \| 0.011∗∗∗” |  |

*Why est_36 is the main estimate:* Primary estimate on lexical richness attributes.

### E37 — In T1, T1 versus C on O8, for Interaction: by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 15, col (1), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.245*** | -0.245 | interaction |  | 0.0002 |  |  |  |  |  | p. 26 ✓ “Treat * Similarity \| -0.245∗∗∗” | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |

*Why est_37 is the main estimate:* Primary estimate of the interaction of textual similarity and treatment for lexical richness.

### E38 — In T1, T1 versus C on O9, for Interaction: by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 15, col (2), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.301*** | -0.301 | interaction |  | 0.0002 |  |  |  |  |  | p. 26 ✓ “Treat * Similarity \| -0.301∗∗∗” | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |

*Why est_38 is the main estimate:* Primary estimate of the interaction of textual similarity and treatment for lexical richness.

### E39 — In T1, T1 versus C on O10, for Interaction: by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 15, col (3), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.442*** | -0.442 | interaction |  | 0.0007 |  |  |  |  |  | p. 26 ✓ “Treat * Similarity \| -0.442∗∗∗” | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%,27 3.7%, and 1.1% decrease in lexical density, lexical variation, and entropy, respectively” |

*Why est_39 is the main estimate:* Primary estimate of the interaction of textual similarity and treatment for lexical richness.

### E40 — In T1, T1 versus C on O11, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 19, col Difference | Difference of means (Bootstrap HHI) |  | 0.0003 |  |  | 0.0002 |  |  | -0.0001 | -0.0001 | mean_difference |  |  |  |  | < 0.05 |  |  | p. 38 ✓ “0.0003 \| 0.0002 \| -0.0001” | p. 27 ✓ “As shown in Table 19, the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group, representing a 50% reduction in platform-level HHI.” |

*Why est_40 is the main estimate:* Discussed in the main text as a measure of diversity, but located in an appendix table.

### E41 — In T1, T1 versus C on O17, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 20, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.003*** | 0.003 | regression_coefficient |  | 0.0003 |  |  |  |  |  | p. 38 ✓ “Treat \| 0.003∗∗∗” |  |

*Why est_41 is the main estimate:* Additional robustness check on recommendation channel.

### E42 — In T1, T1 versus C on O18, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 20, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.003*** | 0.003 | regression_coefficient |  | 0.0002 |  |  |  |  |  | p. 38 ✓ “Treat \| 0.003∗∗∗” |  |

*Why est_42 is the main estimate:* Additional robustness check on recommendation channel.

### E43 — In T1, T1 versus C on O19, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 21, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.015*** | 0.015 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 39 ✓ “Treat \| 0.015∗∗∗” |  |

*Why est_43 is the main estimate:* Additional robustness check on recommendation channel.

### E44 — In T1, T1 versus C on O20, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 21, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 39 ✓ “Treat \| 0.009∗∗∗” |  |

*Why est_44 is the main estimate:* Additional robustness check on recommendation channel.

### E45 — In T1, T1 versus C on O12, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 22, col Difference, row NumVideo | Difference of means |  | 5.24 |  |  | 5.246 |  |  | 0.006 | 0.006 | mean_difference |  |  |  | 0.66 |  |  |  | p. 39 ✓ “NumVideo \| 5.246 \| 5.240 \| 0.006” |  |

*Why est_45 is the main estimate:* Check to show production behavior did not change.

### E46 — In T1, T1 versus C on O13, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 22, col Difference, row TimeGap | Difference of means |  | 51.249 |  |  | 51.241 |  |  | -0.008 | -0.008 | mean_difference |  |  |  | 0.928 |  |  |  | p. 39 ✓ “TimeGap \| 51.241 \| 51.249 \| -0.008” |  |

*Why est_46 is the main estimate:* Check to show production behavior did not change.

### E47 — In T1, T1 versus C on O14, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 23, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.015*** | 0.015 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.015∗∗∗” |  |

*Why est_47 is the main estimate:* Additional dependent variables robustness check.

### E48 — In T1, T1 versus C on O15, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 23, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.007*** | 0.007 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.007∗∗∗” |  |

*Why est_48 is the main estimate:* Additional dependent variables robustness check.

### E49 — In T1, T1 versus C on O16, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 23, col (3), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.021*** | 0.021 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.021∗∗∗” |  |

*Why est_49 is the main estimate:* Additional dependent variables robustness check.

### E50 — In T1, T1 versus C on O14, for HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 24, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.0003 | -0.0003 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 40 ✓ “Treat \| -0.0003” |  |

*Why est_50 is the main estimate:* Additional dependent variables robustness check.

### E51 — In T1, T1 versus C on O15, for HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 24, col (4), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.001 | -0.001 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| -0.001” |  |

*Why est_51 is the main estimate:* Additional dependent variables robustness check.

### E52 — In T1, T1 versus C on O16, for HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 24, col (6), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.011*** | 0.011 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.011∗∗∗” |  |

*Why est_52 is the main estimate:* Additional dependent variables robustness check.

### E53 — In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 24, col (2), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.022*** | 0.022 | interaction |  | 0.002 |  |  |  |  |  | p. 40 ✓ “Treat * LowSkill \| 0.022∗∗∗” |  |

*Why est_53 is the main estimate:* Additional dependent variables robustness check.

### E54 — In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 24, col (4), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.010*** | 0.01 | interaction |  | 0.002 |  |  |  |  |  | p. 40 ✓ “Treat * LowSkill \| 0.010∗∗∗” |  |

*Why est_54 is the main estimate:* Additional dependent variables robustness check.

### E55 — In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 24, col (6), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.014*** | 0.014 | interaction |  | 0.002 |  |  |  |  |  | p. 40 ✓ “Treat * LowSkill \| 0.014∗∗∗” |  |

*Why est_55 is the main estimate:* Additional dependent variables robustness check.

### E56 — In T1, T1 versus C on O14, for Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 24, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.017*** | 0.017 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.017∗∗∗” |  |

*Why est_56 is the main estimate:* Additional dependent variables robustness check.

### E57 — In T1, T1 versus C on O15, for Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 24, col (3), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.008*** | 0.008 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.008 ∗∗∗” |  |

*Why est_57 is the main estimate:* Additional dependent variables robustness check.

### E58 — In T1, T1 versus C on O16, for Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table 24, col (5), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.025*** | 0.025 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 40 ✓ “Treat \| 0.025 ∗∗∗” |  |

*Why est_58 is the main estimate:* Additional dependent variables robustness check.

### E59 — In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 24, col (1), row Treat * Utilitarian | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.035*** | -0.035 | interaction |  | 0.004 |  |  |  |  |  | p. 40 ✓ “Treat * Utilitarian \| -0.035∗∗∗” |  |

*Why est_59 is the main estimate:* Additional dependent variables robustness check.

### E60 — In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table 24, col (3), row Treat * Utilitarian | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.013*** | -0.013 | interaction |  | 0.004 |  |  |  |  |  | p. 40 ✓ “Treat * Utilitarian -0.035∗∗∗ -0.013” |  |

*Why est_60 is the main estimate:* Additional dependent variables robustness check.

### E61 — In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table 24, col (5), row Treat * Utilitarian | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.056*** | -0.056 | interaction |  | 0.003 |  |  |  |  |  | p. 40 ✓ “Treat * Utilitarian -0.035” |  |

*Why est_61 is the main estimate:* Additional dependent variables robustness check.

### E62 — In T1, T1 versus C on O14, for Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table 25, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.063*** | 0.063 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 40 ✓ “Adopt \| 0.063∗∗∗” |  |

*Why est_62 is the main estimate:* Additional dependent variables robustness check for LATE.

### E63 — In T1, T1 versus C on O15, for Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table 25, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.029*** | 0.029 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 40 ✓ “Adopt \| 0.029∗∗∗” |  |

*Why est_63 is the main estimate:* Additional dependent variables robustness check for LATE.

### E64 — In T1, T1 versus C on O16, for Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table 25, col (3), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.091*** | 0.091 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 40 ✓ “Adopt \| 0.091∗∗∗” |  |

*Why est_64 is the main estimate:* Additional dependent variables robustness check for LATE.

### E65 — In T1, T1 versus C on O14, for HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table 26, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.0008 | -0.0008 | regression_coefficient |  | 0.007 |  |  |  |  |  | p. 41 ✓ “Adopt \| -0.0008” |  |

*Why est_65 is the main estimate:* Additional dependent variables robustness check for LATE.

### E66 — In T1, T1 versus C on O15, for HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table 26, col (4), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.006 | -0.006 | regression_coefficient |  | 0.006 |  |  |  |  |  | p. 41 ✓ “Adopt \| -0.006” |  |

*Why est_66 is the main estimate:* Additional dependent variables robustness check for LATE.

### E67 — In T1, T1 versus C on O16, for HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table 26, col (6), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.051*** | 0.051 | regression_coefficient |  | 0.006 |  |  |  |  |  | p. 41 ✓ “Adopt \| 0.051∗∗∗” |  |

*Why est_67 is the main estimate:* Additional dependent variables robustness check for LATE.

### E68 — In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table 26, col (2), row Adopt * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.089*** | 0.089 | interaction |  | 0.008 |  |  |  |  |  | p. 41 ✓ “Adopt * LowSkill \| 0.089∗∗∗” |  |

*Why est_68 is the main estimate:* Additional dependent variables robustness check for LATE.

### E69 — In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 26, col (4), row Adopt * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.052*** | 0.052 | interaction |  | 0.007 |  |  |  |  |  | p. 41 ✓ “Adopt * LowSkill \| 0.052∗∗∗” |  |

*Why est_69 is the main estimate:* Additional dependent variables robustness check for LATE.

### E70 — In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 26, col (6), row Adopt * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.042*** | 0.042 | interaction |  | 0.008 |  |  |  |  |  | p. 41 ✓ “Adopt * LowSkill \| 0.042∗∗∗” |  |

*Why est_70 is the main estimate:* Additional dependent variables robustness check for LATE.

### E71 — In T1, T1 versus C on O14, for Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 26, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.073*** | 0.073 | regression_coefficient |  | 0.005 |  |  |  |  |  | p. 41 ✓ “Adopt \| 0.073∗∗∗” |  |

*Why est_71 is the main estimate:* Additional dependent variables robustness check for LATE.

### E72 — In T1, T1 versus C on O15, for Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 26, col (3), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.033*** | 0.033 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 41 ✓ “Adopt \| 0.033 ∗∗∗” |  |

*Why est_72 is the main estimate:* Additional dependent variables robustness check for LATE.

### E73 — In T1, T1 versus C on O16, for Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table 26, col (5), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.107*** | 0.107 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 41 ✓ “Adopt \| 0.107 ∗∗∗” |  |

*Why est_73 is the main estimate:* Additional dependent variables robustness check for LATE.

### E74 — In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table 26, col (1), row Adopt * Utilitarian | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.162*** | -0.162 | interaction |  | 0.02 |  |  |  |  |  | p. 41 ✓ “Adopt * Utilitarian \| -0.162∗∗∗” |  |

*Why est_74 is the main estimate:* Additional dependent variables robustness check for LATE.

### E75 — In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table 26, col (3), row Adopt * Utilitarian | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.250*** | -0.25 | interaction |  | 0.016 |  |  |  |  |  | p. 41 ✓ “Adopt * Utilitarian -0.162∗∗∗ -0.250” |  |

*Why est_75 is the main estimate:* Additional dependent variables robustness check for LATE.

### E76 — In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table 26, col (5), row Adopt * Utilitarian | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.058*** | -0.058 | interaction |  | 0.018 |  |  |  |  |  | p. 41 ✓ “Adopt * Utilitarian -0.162∗∗∗ -0.250” |  |

*Why est_76 is the main estimate:* Additional dependent variables robustness check for LATE.

### E77 — In T1, T1 versus C on O1, for HighSkill (alternative measure).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table 27, col (1), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.006*** | 0.006 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 41 ✓ “Treat \| 0.006∗∗∗” |  |

*Why est_77 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E78 — In T1, T1 versus C on O2, for HighSkill (alternative measure).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table 27, col (2), row Treat | OLS regression with controls |  |  |  |  |  |  | 10738984 | -0.0002 | -0.0002 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 41 ✓ “Treat \| -0.0002” |  |

*Why est_78 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E79 — In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table 27, col (1), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | interaction |  | 0.002 |  |  |  |  |  | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗” |  |

*Why est_79 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E80 — In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table 27, col (2), row Treat * LowSkill | OLS regression with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | interaction |  | 0.002 |  |  |  |  |  | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗” |  |

*Why est_80 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E81 — In T1, T1 versus C on O1, for HighSkill (alternative measure), Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table 27, col (3), row Treat | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.025*** | 0.025 | regression_coefficient |  | 0.006 |  |  |  |  |  | p. 41 ✓ “Treat \| 0.025 ∗∗∗” |  |

*Why est_81 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E82 — In T1, T1 versus C on O2, for HighSkill (alternative measure), Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table 27, col (4), row Treat | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | -0.0005 | -0.0005 | regression_coefficient |  | 0.005 |  |  |  |  |  | p. 41 ✓ “Treat \| -0.0005” |  |

*Why est_82 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E83 — In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table 27, col (3), row Treat * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.050*** | 0.05 | interaction |  | 0.0 |  |  |  |  |  | p. 41 ✓ “Treat * LowSkill \| 0.050∗∗∗” |  |

*Why est_83 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E84 — In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table 27, col (4), row Treat * LowSkill | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.043*** | 0.043 | interaction |  | 0.008 |  |  |  |  |  | p. 41 ✓ “Treat * LowSkill \| 0.043∗∗∗” |  |

*Why est_84 is the main estimate:* Robustness check with an alternative measure for low-skilled producers.

### E85 — In T1, T1 versus C on O1, for Compliers (LATE >95% similarity).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table 28, col (1), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.068*** | 0.068 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 42 ✓ “Adopt \| 0.068∗∗∗” |  |

*Why est_85 is the main estimate:* Robustness check on alternative adoption thresholds.

### E86 — In T1, T1 versus C on O1, for Compliers (LATE >90% similarity).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table 28, col (2), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.068*** | 0.068 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 42 ✓ “Adopt \| 0.068∗∗∗” |  |

*Why est_86 is the main estimate:* Robustness check on alternative adoption thresholds.

### E87 — In T1, T1 versus C on O1, for Compliers (LATE >85% similarity).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table 28, col (3), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.067*** | 0.067 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 42 ✓ “Adopt \| 0.067∗∗∗” |  |

*Why est_87 is the main estimate:* Robustness check on alternative adoption thresholds.

### E88 — In T1, T1 versus C on O1, for Compliers (LATE >80% similarity).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table 28, col (4), row Adopt | 2SLS regression with controls |  |  |  |  |  |  | 10738984 | 0.066*** | 0.066 | regression_coefficient |  | 0.004 |  |  |  |  |  | p. 42 ✓ “Adopt \| 0.066∗∗∗” |  |

*Why est_88 is the main estimate:* Robustness check on alternative adoption thresholds.

### E89 — In T1, T1 versus C on O1, for Similarity (Levenshtein) = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table 29, col (1), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.251*** | 0.251 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 42 ✓ “Treat \| 0.251∗∗∗” |  |

*Why est_89 is the main estimate:* Robustness check using the Levenshtein algorithm for textual similarity.

### E90 — In T1, T1 versus C on O2, for Similarity (Levenshtein) = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table 29, col (2), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.208*** | 0.208 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 42 ✓ “Treat \| 0.208∗∗∗” |  |

*Why est_90 is the main estimate:* Robustness check using the Levenshtein algorithm for textual similarity.

### E91 — In T1, T1 versus C on O1, for Interaction: by textual similarity (Levenshtein).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table 29, col (1), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -1.062*** | -1.062 | interaction |  | 0.003 |  |  |  |  |  | p. 42 ✓ “Treat * Similarity \| -1.062∗∗∗” |  |

*Why est_91 is the main estimate:* Robustness check using the Levenshtein algorithm for textual similarity.

### E92 — In T1, T1 versus C on O2, for Interaction: by textual similarity (Levenshtein).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table 29, col (2), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.880*** | -0.88 | interaction |  | 0.002 |  |  |  |  |  | p. 42 ✓ “Treat * Similarity \| -0.880∗∗∗” |  |

*Why est_92 is the main estimate:* Robustness check using the Levenshtein algorithm for textual similarity.

### E93 — In T1, T1 versus C on O8, for Similarity (Levenshtein) = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table 30, col (1), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.031*** | 0.031 | regression_coefficient |  | 0.0002 |  |  |  |  |  | p. 42 ✓ “Treat \| 0.031∗∗∗” |  |

*Why est_93 is the main estimate:* Robustness check on lexical richness attributes.

### E94 — In T1, T1 versus C on O9, for Similarity (Levenshtein) = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table 30, col (2), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.034*** | 0.034 | regression_coefficient |  | 0.0002 |  |  |  |  |  | p. 42 ✓ “Treat \| 0.034∗∗∗” |  |

*Why est_94 is the main estimate:* Robustness check on lexical richness attributes.

### E95 — In T1, T1 versus C on O10, for Similarity (Levenshtein) = 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table 30, col (3), row Treat | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | 0.030*** | 0.03 | regression_coefficient |  | 0.001 |  |  |  |  |  | p. 42 ✓ “Treat \| 0.030∗∗∗” |  |

*Why est_95 is the main estimate:* Robustness check on lexical richness attributes.

### E96 — In T1, T1 versus C on O8, for Interaction: by textual similarity (Levenshtein).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table 30, col (1), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.263*** | -0.263 | interaction |  | 0.0003 |  |  |  |  |  | p. 42 ✓ “Treat * Similarity \| -0.263∗∗∗” |  |

*Why est_96 is the main estimate:* Robustness check on lexical richness attributes interaction.

### E97 — In T1, T1 versus C on O9, for Interaction: by textual similarity (Levenshtein).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table 30, col (2), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.322*** | -0.322 | interaction |  | 0.0002 |  |  |  |  |  | p. 42 ✓ “Treat * Similarity \| -0.322∗∗∗” |  |

*Why est_97 is the main estimate:* Robustness check on lexical richness attributes interaction.

### E98 — In T1, T1 versus C on O10, for Interaction: by textual similarity (Levenshtein).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table 30, col (3), row Treat * Similarity | OLS regression with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.464*** | -0.464 | interaction |  | 0.001 |  |  |  |  |  | p. 42 ✓ “Treat * Similarity \| -0.464∗∗∗” |  |

*Why est_98 is the main estimate:* Robustness check on lexical richness attributes interaction.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 15 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2023 (p. 4 ✓) |
| period_end_month | 8 |
| sample_size | 2048033 (p. 4 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 27 ✓) |
| focus_dimension | ["supply"] (p. 15 ✓) |
| study_notes | "Platform A is a leading short-video platform in Asia." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Video title generation" |
| task_label | "summarizing_synthesis" (p. 4 ✓) |
| soc_major_group | "27" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Producers uploading videos could either generate titles manually or use an AI tool." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "producers in the control group" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1023093 (p. 13 ✓) |
| arm_description | "Could only write video titles manually by themselves without AI assistance." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Treatment group producers" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1024940 (p. 13 ✓) |
| arm_description | "Received access to an AI-generated title in the title-setting box on the video posting page after uploading a video." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 196 result row(s) (98 reference-arm rows, 196 marked main). Quotes found: 334/334.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of valid watches | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Full sample |  | main | ✓ |  |  |  | 0.016*** | 0.001 |  | Table 4, col (1), row Treat |
| T1 | C |  | Total watch duration | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Full sample |  | main | ✓ |  |  |  | 0.009*** | 0.001 |  | Table 4, col (2), row Treat |
| T1 | C |  | Whether the video has a title | Full sample |  | reference | ✓ |  | 0.59 |  |  |  |  | Table 5, col (1), row Treat |
| T1 | T1 | C | Whether the video has a title | Full sample |  | main | ✓ |  |  |  | 0.244*** | 0.0003 |  | Table 5, col (1), row Treat |
| T1 | C |  | Whether the video title included tags | Full sample |  | reference | ✓ |  | 0.341 |  |  |  |  | Table 5, col (2), row Treat |
| T1 | T1 | C | Whether the video title included tags | Full sample |  | main | ✓ |  |  |  | 0.247*** | 0.0003 |  | Table 5, col (2), row Treat |
| T1 | C |  | Number of valid watches | Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Hedonic videos |  | main | ✓ |  |  |  | 0.018*** | 0.001 |  | Table 6, col (1), row Treat |
| T1 | C |  | Total watch duration | Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Hedonic videos |  | main | ✓ |  |  |  | 0.011*** | 0.001 |  | Table 6, col (2), row Treat |
| T1 | C |  | Number of valid watches | Interaction: Utilitarian vs Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Number of valid watches | Interaction: Utilitarian vs Hedonic videos |  | main | ✓ |  |  |  | -0.032*** | 0.004 |  | Table 6, col (1), row Treat * Utilitarian |
| T1 | C |  | Total watch duration | Interaction: Utilitarian vs Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row Treat * Utilitarian |
| T1 | T1 | C | Total watch duration | Interaction: Utilitarian vs Hedonic videos |  | main | ✓ |  |  |  | -0.030*** | 0.004 |  | Table 6, col (2), row Treat * Utilitarian |
| T1 | C |  | Number of valid watches | HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | HighSkill producers |  | main | ✓ |  |  |  | 0.004*** | 0.002 |  | Table 7, col (1), row Treat |
| T1 | C |  | Total watch duration | HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2), row Treat |
| T1 | T1 | C | Total watch duration | HighSkill producers |  | main | ✓ |  |  |  | -0.001 | 0.001 |  | Table 7, col (2), row Treat |
| T1 | C |  | Number of valid watches | Interaction: LowSkill vs HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1), row Treat * LowSkill |
| T1 | T1 | C | Number of valid watches | Interaction: LowSkill vs HighSkill producers |  | main | ✓ |  |  |  | 0.016*** | 0.002 |  | Table 7, col (1), row Treat * LowSkill |
| T1 | C |  | Total watch duration | Interaction: LowSkill vs HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2), row Treat * LowSkill |
| T1 | T1 | C | Total watch duration | Interaction: LowSkill vs HighSkill producers |  | main | ✓ |  |  |  | 0.013*** | 0.002 |  | Table 7, col (2), row Treat * LowSkill |
| T1 | C |  | Number of valid watches | Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1), row Adopt |
| T1 | T1 | C | Number of valid watches | Compliers (LATE) |  | main | ✓ |  |  |  | 0.069*** | 0.004 |  | Table 8, col (1), row Adopt |
| T1 | C |  | Total watch duration | Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2), row Adopt |
| T1 | T1 | C | Total watch duration | Compliers (LATE) |  | main | ✓ |  |  |  | 0.040*** | 0.004 |  | Table 8, col (2), row Adopt |
| T1 | C |  | Number of valid watches | Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1), row Adopt |
| T1 | T1 | C | Number of valid watches | Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | 0.078*** | 0.004 |  | Table 9, col (1), row Adopt |
| T1 | C |  | Total watch duration | Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (2), row Adopt |
| T1 | T1 | C | Total watch duration | Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | 0.049*** | 0.004 |  | Table 9, col (2), row Adopt |
| T1 | C |  | Number of valid watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1), row Adopt * Utilitarian |
| T1 | T1 | C | Number of valid watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | -0.151*** | 0.019 |  | Table 9, col (1), row Adopt * Utilitarian |
| T1 | C |  | Total watch duration | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (2), row Adopt * Utilitarian |
| T1 | T1 | C | Total watch duration | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | -0.141*** | 0.018 |  | Table 9, col (2), row Adopt * Utilitarian |
| T1 | C |  | Number of valid watches | HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (1), row Adopt |
| T1 | T1 | C | Number of valid watches | HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.019*** | 0.007 |  | Table 10, col (1), row Adopt |
| T1 | C |  | Total watch duration | HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (2), row Adopt |
| T1 | T1 | C | Total watch duration | HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | -0.004 | 0.006 |  | Table 10, col (2), row Adopt |
| T1 | C |  | Number of valid watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (1), row Adopt * LowSkill |
| T1 | T1 | C | Number of valid watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.065*** | 0.008 |  | Table 10, col (1), row Adopt * LowSkill |
| T1 | C |  | Total watch duration | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (2), row Adopt * LowSkill |
| T1 | T1 | C | Total watch duration | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.054*** | 0.007 |  | Table 10, col (2), row Adopt * LowSkill |
| T1 | C |  | AUC to predict user sharing behavior | Full sample |  | reference | ✓ |  | 0.823 |  |  |  |  | Table 11, col Difference, row Share |
| T1 | T1 | C | AUC to predict user sharing behavior | Full sample |  | main | ✓ |  | 0.848 |  | 0.026 |  | <0.01 | Table 11, col Difference, row Share |
| T1 | C |  | AUC to predict user liking behavior | Full sample |  | reference | ✓ |  | 0.892 |  |  |  |  | Table 11, col Difference, row Like |
| T1 | T1 | C | AUC to predict user liking behavior | Full sample |  | main | ✓ |  | 0.921 |  | 0.029 |  | <0.01 | Table 11, col Difference, row Like |
| T1 | C |  | AUC to predict user following behavior | Full sample |  | reference | ✓ |  | 0.867 |  |  |  |  | Table 11, col Difference, row Follow |
| T1 | T1 | C | AUC to predict user following behavior | Full sample |  | main | ✓ |  | 0.887 |  | 0.019 |  | <0.01 | Table 11, col Difference, row Follow |
| T1 | C |  | Number of valid watches | Titled videos (matched sample) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Titled videos (matched sample) |  | main | ✓ |  |  |  | -0.476*** | 0.002 |  | Table 12, col (1), row Treat |
| T1 | C |  | Total watch duration | Titled videos (matched sample) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Titled videos (matched sample) |  | main | ✓ |  |  |  | -0.394*** | 0.001 |  | Table 12, col (2), row Treat |
| T1 | C |  | Number of valid watches | Similarity = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Similarity = 0 |  | main | ✓ |  |  |  | 0.213*** | 0.002 |  | Table 13, col (1), row Treat |
| T1 | C |  | Total watch duration | Similarity = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Similarity = 0 |  | main | ✓ |  |  |  | 0.178*** | 0.002 |  | Table 13, col (2), row Treat |
| T1 | C |  | Number of valid watches | Interaction: by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (1), row Treat * Similarity |
| T1 | T1 | C | Number of valid watches | Interaction: by textual similarity |  | main | ✓ |  |  |  | -1.026*** | 0.003 |  | Table 13, col (1), row Treat * Similarity |
| T1 | C |  | Total watch duration | Interaction: by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (2), row Treat * Similarity |
| T1 | T1 | C | Total watch duration | Interaction: by textual similarity |  | main | ✓ |  |  |  | -0.852*** | 0.002 |  | Table 13, col (2), row Treat * Similarity |
| T1 | C |  | Number of valid watches | Titled videos with similarity < 20% (matched sample) |  | reference | ✓ |  |  |  |  |  |  | Table 14, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Titled videos with similarity < 20% (matched sample) |  | main | ✓ |  |  |  | 0.153*** | 0.002 |  | Table 14, col (1), row Treat |
| T1 | C |  | Total watch duration | Titled videos with similarity < 20% (matched sample) |  | reference | ✓ |  |  |  |  |  |  | Table 14, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Titled videos with similarity < 20% (matched sample) |  | main | ✓ |  |  |  | 0.121*** | 0.002 |  | Table 14, col (2), row Treat |
| T1 | C |  | Lexical density of the video title | Similarity = 0 |  | reference | ✓ |  | 0.509 |  |  |  |  | Table 15, col (1), row Treat |
| T1 | T1 | C | Lexical density of the video title | Similarity = 0 |  | main | ✓ |  |  |  | 0.016*** | 0.0002 |  | Table 15, col (1), row Treat |
| T1 | C |  | Lexical variation of the video title | Similarity = 0 |  | reference | ✓ |  | 0.812 |  |  |  |  | Table 15, col (2), row Treat |
| T1 | T1 | C | Lexical variation of the video title | Similarity = 0 |  | main | ✓ |  |  |  | 0.017*** | 0.0002 |  | Table 15, col (2), row Treat |
| T1 | C |  | Entropy of the video title | Similarity = 0 |  | reference | ✓ |  | 3.889 |  |  |  |  | Table 15, col (3), row Treat |
| T1 | T1 | C | Entropy of the video title | Similarity = 0 |  | main | ✓ |  |  |  | 0.011*** | 0.0007 |  | Table 15, col (3), row Treat |
| T1 | C |  | Lexical density of the video title | Interaction: by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 15, col (1), row Treat * Similarity |
| T1 | T1 | C | Lexical density of the video title | Interaction: by textual similarity |  | main | ✓ |  |  |  | -0.245*** | 0.0002 |  | Table 15, col (1), row Treat * Similarity |
| T1 | C |  | Lexical variation of the video title | Interaction: by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 15, col (2), row Treat * Similarity |
| T1 | T1 | C | Lexical variation of the video title | Interaction: by textual similarity |  | main | ✓ |  |  |  | -0.301*** | 0.0002 |  | Table 15, col (2), row Treat * Similarity |
| T1 | C |  | Entropy of the video title | Interaction: by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 15, col (3), row Treat * Similarity |
| T1 | T1 | C | Entropy of the video title | Interaction: by textual similarity |  | main | ✓ |  |  |  | -0.442*** | 0.0007 |  | Table 15, col (3), row Treat * Similarity |
| T1 | C |  | Herfindahl-Hirschman Index for viewership concentration | Full sample |  | reference | ✓ |  | 0.0003 |  |  |  |  | Table 19, col Difference |
| T1 | T1 | C | Herfindahl-Hirschman Index for viewership concentration | Full sample |  | main | ✓ |  | 0.0002 |  | -0.0001 |  | < 0.05 | Table 19, col Difference |
| T1 | C |  | Number of valid watches (Search-oriented recommendations) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 20, col (1), row Treat |
| T1 | T1 | C | Number of valid watches (Search-oriented recommendations) | Full sample |  | main | ✓ |  |  |  | 0.003*** | 0.0003 |  | Table 20, col (1), row Treat |
| T1 | C |  | Total watch duration (Search-oriented recommendations) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 20, col (2), row Treat |
| T1 | T1 | C | Total watch duration (Search-oriented recommendations) | Full sample |  | main | ✓ |  |  |  | 0.003*** | 0.0002 |  | Table 20, col (2), row Treat |
| T1 | C |  | Number of valid watches (Organic recommendations) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 21, col (1), row Treat |
| T1 | T1 | C | Number of valid watches (Organic recommendations) | Full sample |  | main | ✓ |  |  |  | 0.015*** | 0.001 |  | Table 21, col (1), row Treat |
| T1 | C |  | Total watch duration (Organic recommendations) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 21, col (2), row Treat |
| T1 | T1 | C | Total watch duration (Organic recommendations) | Full sample |  | main | ✓ |  |  |  | 0.009*** | 0.001 |  | Table 21, col (2), row Treat |
| T1 | C |  | Total number of videos produced by each producer | Full sample |  | reference | ✓ |  | 5.24 |  |  |  |  | Table 22, col Difference, row NumVideo |
| T1 | T1 | C | Total number of videos produced by each producer | Full sample |  | main | ✓ |  | 5.246 |  | 0.006 |  | 0.66 | Table 22, col Difference, row NumVideo |
| T1 | C |  | Average time gaps between videos | Full sample |  | reference | ✓ |  | 51.249 |  |  |  |  | Table 22, col Difference, row TimeGap |
| T1 | T1 | C | Average time gaps between videos | Full sample |  | main | ✓ |  | 51.241 |  | -0.008 |  | 0.928 | Table 22, col Difference, row TimeGap |
| T1 | C |  | Number of watches | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (1), row Treat |
| T1 | T1 | C | Number of watches | Full sample |  | main | ✓ |  |  |  | 0.015*** | 0.001 |  | Table 23, col (1), row Treat |
| T1 | C |  | Number of complete watches | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (2), row Treat |
| T1 | T1 | C | Number of complete watches | Full sample |  | main | ✓ |  |  |  | 0.007*** | 0.001 |  | Table 23, col (2), row Treat |
| T1 | C |  | Number of likes | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (3), row Treat |
| T1 | T1 | C | Number of likes | Full sample |  | main | ✓ |  |  |  | 0.021*** | 0.001 |  | Table 23, col (3), row Treat |
| T1 | C |  | Number of watches | HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (2), row Treat |
| T1 | T1 | C | Number of watches | HighSkill producers |  | main | ✓ |  |  |  | -0.0003 | 0.002 |  | Table 24, col (2), row Treat |
| T1 | C |  | Number of complete watches | HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (4), row Treat |
| T1 | T1 | C | Number of complete watches | HighSkill producers |  | main | ✓ |  |  |  | -0.001 | 0.001 |  | Table 24, col (4), row Treat |
| T1 | C |  | Number of likes | HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (6), row Treat |
| T1 | T1 | C | Number of likes | HighSkill producers |  | main | ✓ |  |  |  | 0.011*** | 0.001 |  | Table 24, col (6), row Treat |
| T1 | C |  | Number of watches | Interaction: LowSkill vs HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (2), row Treat * LowSkill |
| T1 | T1 | C | Number of watches | Interaction: LowSkill vs HighSkill producers |  | main | ✓ |  |  |  | 0.022*** | 0.002 |  | Table 24, col (2), row Treat * LowSkill |
| T1 | C |  | Number of complete watches | Interaction: LowSkill vs HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (4), row Treat * LowSkill |
| T1 | T1 | C | Number of complete watches | Interaction: LowSkill vs HighSkill producers |  | main | ✓ |  |  |  | 0.010*** | 0.002 |  | Table 24, col (4), row Treat * LowSkill |
| T1 | C |  | Number of likes | Interaction: LowSkill vs HighSkill producers |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (6), row Treat * LowSkill |
| T1 | T1 | C | Number of likes | Interaction: LowSkill vs HighSkill producers |  | main | ✓ |  |  |  | 0.014*** | 0.002 |  | Table 24, col (6), row Treat * LowSkill |
| T1 | C |  | Number of watches | Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (1), row Treat |
| T1 | T1 | C | Number of watches | Hedonic videos |  | main | ✓ |  |  |  | 0.017*** | 0.001 |  | Table 24, col (1), row Treat |
| T1 | C |  | Number of complete watches | Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (3), row Treat |
| T1 | T1 | C | Number of complete watches | Hedonic videos |  | main | ✓ |  |  |  | 0.008*** | 0.001 |  | Table 24, col (3), row Treat |
| T1 | C |  | Number of likes | Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (5), row Treat |
| T1 | T1 | C | Number of likes | Hedonic videos |  | main | ✓ |  |  |  | 0.025*** | 0.001 |  | Table 24, col (5), row Treat |
| T1 | C |  | Number of watches | Interaction: Utilitarian vs Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Number of watches | Interaction: Utilitarian vs Hedonic videos |  | main | ✓ |  |  |  | -0.035*** | 0.004 |  | Table 24, col (1), row Treat * Utilitarian |
| T1 | C |  | Number of complete watches | Interaction: Utilitarian vs Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (3), row Treat * Utilitarian |
| T1 | T1 | C | Number of complete watches | Interaction: Utilitarian vs Hedonic videos |  | main | ✓ |  |  |  | -0.013*** | 0.004 |  | Table 24, col (3), row Treat * Utilitarian |
| T1 | C |  | Number of likes | Interaction: Utilitarian vs Hedonic videos |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (5), row Treat * Utilitarian |
| T1 | T1 | C | Number of likes | Interaction: Utilitarian vs Hedonic videos |  | main | ✓ |  |  |  | -0.056*** | 0.003 |  | Table 24, col (5), row Treat * Utilitarian |
| T1 | C |  | Number of watches | Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 25, col (1), row Adopt |
| T1 | T1 | C | Number of watches | Compliers (LATE) |  | main | ✓ |  |  |  | 0.063*** | 0.004 |  | Table 25, col (1), row Adopt |
| T1 | C |  | Number of complete watches | Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 25, col (2), row Adopt |
| T1 | T1 | C | Number of complete watches | Compliers (LATE) |  | main | ✓ |  |  |  | 0.029*** | 0.004 |  | Table 25, col (2), row Adopt |
| T1 | C |  | Number of likes | Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 25, col (3), row Adopt |
| T1 | T1 | C | Number of likes | Compliers (LATE) |  | main | ✓ |  |  |  | 0.091*** | 0.004 |  | Table 25, col (3), row Adopt |
| T1 | C |  | Number of watches | HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (2), row Adopt |
| T1 | T1 | C | Number of watches | HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | -0.0008 | 0.007 |  | Table 26, col (2), row Adopt |
| T1 | C |  | Number of complete watches | HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (4), row Adopt |
| T1 | T1 | C | Number of complete watches | HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | -0.006 | 0.006 |  | Table 26, col (4), row Adopt |
| T1 | C |  | Number of likes | HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (6), row Adopt |
| T1 | T1 | C | Number of likes | HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.051*** | 0.006 |  | Table 26, col (6), row Adopt |
| T1 | C |  | Number of watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (2), row Adopt * LowSkill |
| T1 | T1 | C | Number of watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.089*** | 0.008 |  | Table 26, col (2), row Adopt * LowSkill |
| T1 | C |  | Number of complete watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (4), row Adopt * LowSkill |
| T1 | T1 | C | Number of complete watches | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.052*** | 0.007 |  | Table 26, col (4), row Adopt * LowSkill |
| T1 | C |  | Number of likes | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (6), row Adopt * LowSkill |
| T1 | T1 | C | Number of likes | Interaction: LowSkill vs HighSkill producers, Compliers (LATE) |  | main | ✓ |  |  |  | 0.042*** | 0.008 |  | Table 26, col (6), row Adopt * LowSkill |
| T1 | C |  | Number of watches | Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (1), row Adopt |
| T1 | T1 | C | Number of watches | Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | 0.073*** | 0.005 |  | Table 26, col (1), row Adopt |
| T1 | C |  | Number of complete watches | Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (3), row Adopt |
| T1 | T1 | C | Number of complete watches | Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | 0.033*** | 0.004 |  | Table 26, col (3), row Adopt |
| T1 | C |  | Number of likes | Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (5), row Adopt |
| T1 | T1 | C | Number of likes | Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | 0.107*** | 0.004 |  | Table 26, col (5), row Adopt |
| T1 | C |  | Number of watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (1), row Adopt * Utilitarian |
| T1 | T1 | C | Number of watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | -0.162*** | 0.02 |  | Table 26, col (1), row Adopt * Utilitarian |
| T1 | C |  | Number of complete watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (3), row Adopt * Utilitarian |
| T1 | T1 | C | Number of complete watches | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | -0.250*** | 0.016 |  | Table 26, col (3), row Adopt * Utilitarian |
| T1 | C |  | Number of likes | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (5), row Adopt * Utilitarian |
| T1 | T1 | C | Number of likes | Interaction: Utilitarian vs Hedonic videos, Compliers (LATE) |  | main | ✓ |  |  |  | -0.058*** | 0.018 |  | Table 26, col (5), row Adopt * Utilitarian |
| T1 | C |  | Number of valid watches | HighSkill (alternative measure) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | HighSkill (alternative measure) |  | main | ✓ |  |  |  | 0.006*** | 0.001 |  | Table 27, col (1), row Treat |
| T1 | C |  | Total watch duration | HighSkill (alternative measure) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (2), row Treat |
| T1 | T1 | C | Total watch duration | HighSkill (alternative measure) |  | main | ✓ |  |  |  | -0.0002 | 0.001 |  | Table 27, col (2), row Treat |
| T1 | C |  | Number of valid watches | Interaction: LowSkill (alternative measure) vs HighSkill |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (1), row Treat * LowSkill |
| T1 | T1 | C | Number of valid watches | Interaction: LowSkill (alternative measure) vs HighSkill |  | main | ✓ |  |  |  | 0.009*** | 0.002 |  | Table 27, col (1), row Treat * LowSkill |
| T1 | C |  | Total watch duration | Interaction: LowSkill (alternative measure) vs HighSkill |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (2), row Treat * LowSkill |
| T1 | T1 | C | Total watch duration | Interaction: LowSkill (alternative measure) vs HighSkill |  | main | ✓ |  |  |  | 0.009*** | 0.002 |  | Table 27, col (2), row Treat * LowSkill |
| T1 | C |  | Number of valid watches | HighSkill (alternative measure), Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (3), row Treat |
| T1 | T1 | C | Number of valid watches | HighSkill (alternative measure), Compliers (LATE) |  | main | ✓ |  |  |  | 0.025*** | 0.006 |  | Table 27, col (3), row Treat |
| T1 | C |  | Total watch duration | HighSkill (alternative measure), Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (4), row Treat |
| T1 | T1 | C | Total watch duration | HighSkill (alternative measure), Compliers (LATE) |  | main | ✓ |  |  |  | -0.0005 | 0.005 |  | Table 27, col (4), row Treat |
| T1 | C |  | Number of valid watches | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (3), row Treat * LowSkill |
| T1 | T1 | C | Number of valid watches | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | main | ✓ |  |  |  | 0.050*** | 0.0 |  | Table 27, col (3), row Treat * LowSkill |
| T1 | C |  | Total watch duration | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (4), row Treat * LowSkill |
| T1 | T1 | C | Total watch duration | Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE) |  | main | ✓ |  |  |  | 0.043*** | 0.008 |  | Table 27, col (4), row Treat * LowSkill |
| T1 | C |  | Number of valid watches | Compliers (LATE >95% similarity) |  | reference | ✓ |  |  |  |  |  |  | Table 28, col (1), row Adopt |
| T1 | T1 | C | Number of valid watches | Compliers (LATE >95% similarity) |  | main | ✓ |  |  |  | 0.068*** | 0.004 |  | Table 28, col (1), row Adopt |
| T1 | C |  | Number of valid watches | Compliers (LATE >90% similarity) |  | reference | ✓ |  |  |  |  |  |  | Table 28, col (2), row Adopt |
| T1 | T1 | C | Number of valid watches | Compliers (LATE >90% similarity) |  | main | ✓ |  |  |  | 0.068*** | 0.004 |  | Table 28, col (2), row Adopt |
| T1 | C |  | Number of valid watches | Compliers (LATE >85% similarity) |  | reference | ✓ |  |  |  |  |  |  | Table 28, col (3), row Adopt |
| T1 | T1 | C | Number of valid watches | Compliers (LATE >85% similarity) |  | main | ✓ |  |  |  | 0.067*** | 0.004 |  | Table 28, col (3), row Adopt |
| T1 | C |  | Number of valid watches | Compliers (LATE >80% similarity) |  | reference | ✓ |  |  |  |  |  |  | Table 28, col (4), row Adopt |
| T1 | T1 | C | Number of valid watches | Compliers (LATE >80% similarity) |  | main | ✓ |  |  |  | 0.066*** | 0.004 |  | Table 28, col (4), row Adopt |
| T1 | C |  | Number of valid watches | Similarity (Levenshtein) = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (1), row Treat |
| T1 | T1 | C | Number of valid watches | Similarity (Levenshtein) = 0 |  | main | ✓ |  |  |  | 0.251*** | 0.002 |  | Table 29, col (1), row Treat |
| T1 | C |  | Total watch duration | Similarity (Levenshtein) = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (2), row Treat |
| T1 | T1 | C | Total watch duration | Similarity (Levenshtein) = 0 |  | main | ✓ |  |  |  | 0.208*** | 0.002 |  | Table 29, col (2), row Treat |
| T1 | C |  | Number of valid watches | Interaction: by textual similarity (Levenshtein) |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (1), row Treat * Similarity |
| T1 | T1 | C | Number of valid watches | Interaction: by textual similarity (Levenshtein) |  | main | ✓ |  |  |  | -1.062*** | 0.003 |  | Table 29, col (1), row Treat * Similarity |
| T1 | C |  | Total watch duration | Interaction: by textual similarity (Levenshtein) |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (2), row Treat * Similarity |
| T1 | T1 | C | Total watch duration | Interaction: by textual similarity (Levenshtein) |  | main | ✓ |  |  |  | -0.880*** | 0.002 |  | Table 29, col (2), row Treat * Similarity |
| T1 | C |  | Lexical density of the video title | Similarity (Levenshtein) = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (1), row Treat |
| T1 | T1 | C | Lexical density of the video title | Similarity (Levenshtein) = 0 |  | main | ✓ |  |  |  | 0.031*** | 0.0002 |  | Table 30, col (1), row Treat |
| T1 | C |  | Lexical variation of the video title | Similarity (Levenshtein) = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (2), row Treat |
| T1 | T1 | C | Lexical variation of the video title | Similarity (Levenshtein) = 0 |  | main | ✓ |  |  |  | 0.034*** | 0.0002 |  | Table 30, col (2), row Treat |
| T1 | C |  | Entropy of the video title | Similarity (Levenshtein) = 0 |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (3), row Treat |
| T1 | T1 | C | Entropy of the video title | Similarity (Levenshtein) = 0 |  | main | ✓ |  |  |  | 0.030*** | 0.001 |  | Table 30, col (3), row Treat |
| T1 | C |  | Lexical density of the video title | Interaction: by textual similarity (Levenshtein) |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (1), row Treat * Similarity |
| T1 | T1 | C | Lexical density of the video title | Interaction: by textual similarity (Levenshtein) |  | main | ✓ |  |  |  | -0.263*** | 0.0003 |  | Table 30, col (1), row Treat * Similarity |
| T1 | C |  | Lexical variation of the video title | Interaction: by textual similarity (Levenshtein) |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (2), row Treat * Similarity |
| T1 | T1 | C | Lexical variation of the video title | Interaction: by textual similarity (Levenshtein) |  | main | ✓ |  |  |  | -0.322*** | 0.0002 |  | Table 30, col (2), row Treat * Similarity |
| T1 | C |  | Entropy of the video title | Interaction: by textual similarity (Levenshtein) |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (3), row Treat * Similarity |
| T1 | T1 | C | Entropy of the video title | Interaction: by textual similarity (Levenshtein) |  | main | ✓ |  |  |  | -0.464*** | 0.001 |  | Table 30, col (3), row Treat * Similarity |

### Checks: 7 failing, 319 warnings

- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 0.59 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 0.341 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 0.509 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.812 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 3.889 does not appear in its quote
- **fail** `tasks[0].results[121].effect:effect_value` number_not_in_quote: effect_value = -0.056 does not appear in its quote
- **fail** `tasks[0].results[151].effect:effect_value` number_not_in_quote: effect_value = -0.058 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 10738984 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0003 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0003 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 10738984 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 10738984 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 10738984 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 10738984 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 3533720 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 3533720 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.0002 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 20 of 20
- estimands: 98 in both runs, 0 only here, 0 only in r2
- estimates: 98 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 3/4, arms 13/16
- design cells over 0 runs and the primary: 26 agree, 6 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality',) (1), ('other',) (1), () (1)
- `tasks[0].task_label`: 'writing' by 2 of 3 readings; also summarizing_synthesis (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].ai_role`: 3 readings, no majority: open_ended_assistance (1), other (1), human_review (1)
