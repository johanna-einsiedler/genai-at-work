# Split extraction, a trial — The Value of AI-Generated Metadata for UGC Platforms: Evidence from a Large-scale Field Experiment (35833df7f49b)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 198,749 input and 125,976 output tokens, about $1.91. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Content production on Platform A | Content producers created and uploaded short videos on Platform A, with viewership and engagement tracked. | 2,048,033 producers on Platform A | p. 4 ✓ “In our experiment, users were randomly assigned to either the treatment or the control condition. Content producers in the treatment group received access to AI-generated titles on the video posting page” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Could only write titles by themselves without access to AI generation. | Control group producers | 1023093 | p. 13 ✓ “Our study included 2,048,033 producers who posted at least one video during our treatment period, with 1,024,940 in the treatment group and 1,023,093 in the control group.” | p. 12 ✓ “In contrast, control group producers could not access such a tool to generate titles via AI (see Figure 3(a)).” |
| T1 | T1 |  |  | Treatment | Received access to AI-generated titles on the video posting page after uploading a video. | Treatment group producers | 1024940 | p. 13 ✓ “Our study included 2,048,033 producers who posted at least one video during our treatment period, with 1,024,940 in the treatment group and 1,023,093 in the control group.” | p. 12 ✓ “Treatment group producers could access an AI-generated title in the title-setting box on the video posting page after they uploaded the video” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Valid watches | Count | up | performance | other | productivity_quality | output | Count of valid watches recorded by the platform's system logs. | p. 14 ✓ “Number of valid watches for video j of producer i.” |
| O2 | Watch duration | Minutes | up | performance | other | productivity_quality | output | Total watch duration by viewers for the video. | p. 14 ✓ “Viewers’ total watch duration (in minutes) for video j of producer i.” |
| O3 | Presence of a title | Probability | up | behaviour |  | other | worker | Binary indicator for whether the video had a title. | p. 17 ✓ “Is titleij, which indicates whether video j had a title (either GAI or human-generated)” |
| O4 | Presence of tags | Probability | up | behaviour |  | other | worker | Binary indicator for whether the title included tags. | p. 17 ✓ “Is tagij, which denotes whether the video title included tags.” |
| O5 | Share prediction AUC | AUC | up | performance | other | other | output | Area Under the ROC Curve for predicting viewer sharing behaviors. | p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| O6 | Like prediction AUC | AUC | up | performance | other | other | output | Area Under the ROC Curve for predicting viewer liking behaviors. | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921” |
| O7 | Follow prediction AUC | AUC | up | performance | other | other | output | Area Under the ROC Curve for predicting viewer following behaviors. | p. 22 ✓ “and for follows, it increased from 0.867 to 0.887” |
| O8 | Lexical density | Proportion | up | performance | other | productivity_quality | output | Proportion of content words to the total number of words in a text. | p. 25 ✓ “Lexical density is the proportion of content words (such as nouns, verbs, and adjectives) to the total number of words in a text.” |
| O9 | Lexical variation | Ratio | up | performance | other | productivity_quality | output | Ratio of unique words to the total number of words. | p. 25 ✓ “Lexical variation is the ratio of unique words to the total number of words.” |
| O10 | Entropy | Score | up | performance | other | productivity_quality | output | Computed score quantifying text unpredictability. | p. 25 ✓ “Entropy quantifies text unpredictability, computed as:” |
| O11 | Herfindahl-Hirschman Index | Index | down | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Index of viewership concentration calculated based on valid watches. | p. 27 ✓ “In our analysis, we used valid watches to calculate HHI.” |
| O12 | Valid watches from search recommendations | Count | up | performance | other | productivity_quality | output | Count of valid watches aggregated for the search-oriented recommendation channel. | p. 38 ✓ “Table 20 Results for Search-Oriented Recommendations” |
| O13 | Watch duration from search recommendations | Minutes | up | performance | other | productivity_quality | output | Total watch duration aggregated for the search-oriented recommendation channel. | p. 38 ✓ “we aggregated the valid watch counts for each video by channel and replicated the analysis” |
| O14 | Valid watches from organic recommendations | Count | up | performance | other | productivity_quality | output | Count of valid watches aggregated for the organic recommendation channel. | p. 39 ✓ “Table 21 Results for Organic Recommendations” |
| O15 | Watch duration from organic recommendations | Minutes | up | performance | other | productivity_quality | output | Total watch duration aggregated for the organic recommendation channel. | p. 11 ✓ “organic recommendations drove the vast majority of video discovery” |
| O16 | Number of videos | Count | up | performance | output_count | productivity_time | worker | Total number of videos produced by each producer. | p. 27 ✓ “total number of videos and the average time gaps (in hours) between videos” |
| O17 | Time gaps between videos | Hours | down | performance | duration | productivity_time | worker | Average time gaps between videos produced by each producer. | p. 39 ✓ “and average time gaps (in hours) between videos produced by each producer in the treatment and control groups” |
| O18 | Watches | Count | up | performance | other | productivity_quality | output | Number of watches for the video. | p. 28 ✓ “we used the number of watches( W atchij), complete watches30 (CompleteW atchij), and the number of likes” |
| O19 | Complete watches | Count | up | performance | other | productivity_quality | output | Count of complete watches where duration matches full video length. | p. 28 ✓ “A complete watch is coded as 1 when the watch duration exactly matches the full video duration.” |
| O20 | Likes | Count | up | performance | other | productivity_quality | output | Number of likes for the video. | p. 28 ✓ “and the number of likes (Likeij) for video j of producer i as alternative dependent variables” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 8, Table 28 | In Content production on Platform A, Treatment versus Control on Valid watches, for full sample. | p. 16 ✓ “The model estimation results in Table 4 show that AI-generated titles boosted content consumption.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table 8 | In Content production on Platform A, Treatment versus Control on Watch duration, for full sample. | p. 16 ✓ “Results in column (2) indicate that treatment group videos enhanced watch duration by 0.9% from the control group” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Content production on Platform A, Treatment versus Control on Presence of a title, for full sample. | p. 17 ✓ “the results in Table 5 demonstrate that having access to AI-generated titles increased the likelihood of a video having a title by 41.4%” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5 | In Content production on Platform A, Treatment versus Control on Presence of tags, for full sample. | p. 17 ✓ “and enhances the probability of having tags by 72.4%” |
| E5 | T1 | T1 vs C | O1 | utilitarian |  | ai_vs_no_ai |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian. | p. 18 ✓ “Overall, utilitarian-content videos in the treatment group showed a 1.4%18 decrease in valid watches” |
| E6 | T1 | T1 vs C | O1 | hedonic |  | ai_vs_no_ai |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Valid watches, for hedonic. | p. 18 ✓ “Table 6 Heterogeneous Effects of AI-generated Metadata Access on Content Consumption Across Video Types” |
| E7 | T1 | T1 vs C | O1 | utilitarian vs hedonic |  | interaction |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian vs hedonic. | p. 18 ✓ “utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1%” |
| E8 | T1 | T1 vs C | O2 | utilitarian |  | ai_vs_no_ai |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian. | p. 18 ✓ “and a 1.9% decrease in watch duration” |
| E9 | T1 | T1 vs C | O2 | hedonic |  | ai_vs_no_ai |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Watch duration, for hedonic. | p. 20 ✓ “Table 9 Heterogeneous Effects of Adopting AI-generated Titles on Content Consumption Across Video Types” |
| E10 | T1 | T1 vs C | O2 | utilitarian vs hedonic |  | interaction |  | Table 6, Table 9 | In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian vs hedonic. | p. 18 ✓ “and watch duration by 3.0% (p-value<0.01) than hedonic-content videos.” |
| E11 | T1 | T1 vs C | O1 | low-skilled |  | ai_vs_no_ai |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled. | p. 19 ✓ “Table 7 Heterogeneous Effects of AI-generated Metadata Access on Content Consumption Across Producer Types” |
| E12 | T1 | T1 vs C | O1 | high-skilled |  | ai_vs_no_ai |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled. | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones” |
| E13 | T1 | T1 vs C | O1 | low-skilled vs high-skilled |  | interaction |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled vs high-skilled. | p. 18 ✓ “experienced an increase of 1.61% in valid watches ( p-value<0.01)” |
| E14 | T1 | T1 vs C | O2 | low-skilled |  | ai_vs_no_ai |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled. | p. 21 ✓ “Table 10 Heterogeneous Effects of Adopting AI-generated Titles on Content Consumption Across Producer Types” |
| E15 | T1 | T1 vs C | O2 | high-skilled |  | ai_vs_no_ai |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled. | p. 18 ✓ “compared to high-skilled ones, experienced an increase of” |
| E16 | T1 | T1 vs C | O2 | low-skilled vs high-skilled |  | interaction |  | Table 7, Table 10 | In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled vs high-skilled. | p. 18 ✓ “and 1.31% in watch duration ( p-value<0.01) due to the access to AI-generated titles.” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 11 | In Content production on Platform A, Treatment versus Control on Share prediction AUC, for full sample. | p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group” |
| E18 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 11 | In Content production on Platform A, Treatment versus Control on Like prediction AUC, for full sample. | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029” |
| E19 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 11 | In Content production on Platform A, Treatment versus Control on Follow prediction AUC, for full sample. | p. 22 ✓ “and for follows, it increased from 0.867 to 0.887, a rise of 0.019” |
| E20 | T1 | T1 vs C | O1 | titled videos |  | ai_vs_no_ai |  | Table 12 | In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos. | p. 23 ✓ “Interestingly, the results in Table 12 show that videos in the treatment group experienced a decrease of 37.9%” |
| E21 | T1 | T1 vs C | O2 | titled videos |  | ai_vs_no_ai |  | Table 12 | In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos. | p. 23 ✓ “in valid watches and 32.6% in watch duration compared to the control group.” |
| E22 | T1 | T1 vs C | O1 | by textual similarity |  | interaction |  | Table 13 | In Content production on Platform A, Treatment versus Control on Valid watches, for by textual similarity. | p. 24 ✓ “indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches” |
| E23 | T1 | T1 vs C | O2 | by textual similarity |  | interaction |  | Table 13 | In Content production on Platform A, Treatment versus Control on Watch duration, for by textual similarity. | p. 24 ✓ “and a 8.2% decrease in watch duration.” |
| E24 | T1 | T1 vs C | O1 | titled videos with low similarity |  | ai_vs_no_ai |  | Table 14 | In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos with low similarity. | p. 25 ✓ “The results in Table 14 show that videos in the treatment group outperformed those in the control group in terms of valid watches” |
| E25 | T1 | T1 vs C | O2 | titled videos with low similarity |  | ai_vs_no_ai |  | Table 14 | In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos with low similarity. | p. 25 ✓ “Table 14 Model Estimation Results for Titled Videos with Lower Textual Similarity (Matched Sample” |
| E26 | T1 | T1 vs C | O8 | by textual similarity |  | interaction |  | Table 15 | In Content production on Platform A, Treatment versus Control on Lexical density, for by textual similarity. | p. 26 ✓ “The results in Table 15 show that each 10% increase in similarity score related to a 4.8%” |
| E27 | T1 | T1 vs C | O8 | titled videos |  | ai_vs_no_ai |  | Table 15 | In Content production on Platform A, Treatment versus Control on Lexical density, for titled videos. | p. 26 ✓ “Table 15 Results of Lexical Richness Analysis (Matched Sample” |
| E28 | T1 | T1 vs C | O9 | by textual similarity |  | interaction |  | Table 15 | In Content production on Platform A, Treatment versus Control on Lexical variation, for by textual similarity. | p. 26 ✓ “3.7%, and 1.1% decrease in lexical density, lexical variation” |
| E29 | T1 | T1 vs C | O9 | titled videos |  | ai_vs_no_ai |  | Table 15 | In Content production on Platform A, Treatment versus Control on Lexical variation, for titled videos. | p. 26 ✓ “Table 15 Results of Lexical Richness Analysis (Matched Sample” |
| E30 | T1 | T1 vs C | O10 | by textual similarity |  | interaction |  | Table 15 | In Content production on Platform A, Treatment versus Control on Entropy, for by textual similarity. | p. 26 ✓ “and entropy, respectively.” |
| E31 | T1 | T1 vs C | O10 | titled videos |  | ai_vs_no_ai |  | Table 15 | In Content production on Platform A, Treatment versus Control on Entropy, for titled videos. | p. 26 ✓ “Table 15 Results of Lexical Richness Analysis (Matched Sample” |
| E32 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 19 | In Content production on Platform A, Treatment versus Control on Herfindahl-Hirschman Index, for full sample. | p. 27 ✓ “the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group” |
| E33 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 20 | In Content production on Platform A, Treatment versus Control on Valid watches from search recommendations, for full sample. | p. 38 ✓ “The results, presented in Table 20 and 21, show a 0.3% increase in both valid watches” |
| E34 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 20 | In Content production on Platform A, Treatment versus Control on Watch duration from search recommendations, for full sample. | p. 38 ✓ “and watch duration for treatment group videos in the search-oriented channel” |
| E35 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 21 | In Content production on Platform A, Treatment versus Control on Valid watches from organic recommendations, for full sample. | p. 38 ✓ “and a stronger 1.5% increase in valid watches” |
| E36 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 21 | In Content production on Platform A, Treatment versus Control on Watch duration from organic recommendations, for full sample. | p. 38 ✓ “with a 0.9% increase in watch duration in the organic channel.” |
| E37 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 22 | In Content production on Platform A, Treatment versus Control on Number of videos, for full sample. | p. 39 ✓ “As shown in Table 22, there is no statistically significant difference in the number of videos produced” |
| E38 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table 22 | In Content production on Platform A, Treatment versus Control on Time gaps between videos, for full sample. | p. 39 ✓ “and the time gaps between videos (p-value > 0.1) across the two groups.” |
| E39 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table 23, Table 25 | In Content production on Platform A, Treatment versus Control on Watches, for full sample. | p. 41 ✓ “The ITT and LATE results in Table 27 are qualitatively consistent with our main findings” |
| E40 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Table 23, Table 25 | In Content production on Platform A, Treatment versus Control on Complete watches, for full sample. | p. 40 ✓ “Table 23 ITT Results Using Alternative Dependent Variables” |
| E41 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Table 23, Table 25 | In Content production on Platform A, Treatment versus Control on Likes, for full sample. | p. 40 ✓ “Table 25 LATE Results for Main Effects Using Alternative Dependent Variables” |
| E42 | T1 | T1 vs C | O18 | utilitarian |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for utilitarian. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E43 | T1 | T1 vs C | O18 | hedonic |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for hedonic. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E44 | T1 | T1 vs C | O18 | utilitarian vs hedonic |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for utilitarian vs hedonic. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E45 | T1 | T1 vs C | O19 | utilitarian |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for utilitarian. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E46 | T1 | T1 vs C | O19 | hedonic |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for hedonic. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E47 | T1 | T1 vs C | O19 | utilitarian vs hedonic |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for utilitarian vs hedonic. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E48 | T1 | T1 vs C | O20 | utilitarian |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for utilitarian. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E49 | T1 | T1 vs C | O20 | hedonic |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for hedonic. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E50 | T1 | T1 vs C | O20 | utilitarian vs hedonic |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for utilitarian vs hedonic. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E51 | T1 | T1 vs C | O18 | low-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for low-skilled. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E52 | T1 | T1 vs C | O18 | high-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for high-skilled. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E53 | T1 | T1 vs C | O18 | low-skilled vs high-skilled |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Watches, for low-skilled vs high-skilled. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E54 | T1 | T1 vs C | O19 | low-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for low-skilled. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E55 | T1 | T1 vs C | O19 | high-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for high-skilled. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E56 | T1 | T1 vs C | O19 | low-skilled vs high-skilled |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Complete watches, for low-skilled vs high-skilled. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E57 | T1 | T1 vs C | O20 | low-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for low-skilled. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E58 | T1 | T1 vs C | O20 | high-skilled |  | ai_vs_no_ai |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for high-skilled. | p. 40 ✓ “Table 24 Heterogeneous ITT Results Using Alternative Dependent Variables” |
| E59 | T1 | T1 vs C | O20 | low-skilled vs high-skilled |  | interaction |  | Table 24, Table 26 | In Content production on Platform A, Treatment versus Control on Likes, for low-skilled vs high-skilled. | p. 41 ✓ “Table 26 Heterogeneous LATE Results Using Alternative Dependent Variables” |
| E60 | T1 | T1 vs C | O1 | low-skilled (by videos) |  | ai_vs_no_ai |  | Table 27 | In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled (by videos). | p. 41 ✓ “Table 27 Model Estimation Results Using Alternative Measures for Low-skilled Producers” |
| E61 | T1 | T1 vs C | O1 | high-skilled (by videos) |  | ai_vs_no_ai |  | Table 27 | In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled (by videos). | p. 41 ✓ “The ITT and LATE results in Table 27 are qualitatively consistent with our main findings.” |
| E62 | T1 | T1 vs C | O1 | low-skilled (by videos) vs high-skilled (by videos) |  | interaction |  | Table 27 | In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled (by videos) vs high-skilled (by videos). | p. 41 ✓ “Table 27 Model Estimation Results Using Alternative Measures for Low-skilled Producers” |
| E63 | T1 | T1 vs C | O2 | low-skilled (by videos) |  | ai_vs_no_ai |  | Table 27 | In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled (by videos). | p. 41 ✓ “The ITT and LATE results in Table 27 are qualitatively consistent with our main findings.” |
| E64 | T1 | T1 vs C | O2 | high-skilled (by videos) |  | ai_vs_no_ai |  | Table 27 | In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled (by videos). | p. 41 ✓ “Table 27 Model Estimation Results Using Alternative Measures for Low-skilled Producers” |
| E65 | T1 | T1 vs C | O2 | low-skilled (by videos) vs high-skilled (by videos) |  | interaction |  | Table 27 | In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled (by videos) vs high-skilled (by videos). | p. 41 ✓ “The ITT and LATE results in Table 27 are qualitatively consistent with our main findings.” |
| E66 | T1 | T1 vs C | O1 | by Levenshtein similarity |  | interaction |  | Table 29 | In Content production on Platform A, Treatment versus Control on Valid watches, for by Levenshtein similarity. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E67 | T1 | T1 vs C | O1 | titled videos |  | ai_vs_no_ai |  | Table 29 | In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos. | p. 42 ✓ “Table 29 Model Estimation Results Using Levenshtein Algorithm (Matched Sample” |
| E68 | T1 | T1 vs C | O2 | by Levenshtein similarity |  | interaction |  | Table 29 | In Content production on Platform A, Treatment versus Control on Watch duration, for by Levenshtein similarity. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E69 | T1 | T1 vs C | O2 | titled videos |  | ai_vs_no_ai |  | Table 29 | In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos. | p. 42 ✓ “Table 29 Model Estimation Results Using Levenshtein Algorithm (Matched Sample” |
| E70 | T1 | T1 vs C | O8 | by Levenshtein similarity |  | interaction |  | Table 30 | In Content production on Platform A, Treatment versus Control on Lexical density, for by Levenshtein similarity. | p. 42 ✓ “Table 30 Results of Lexical Richness Analysis Using Levenshtein Algorithm (Matched Sample” |
| E71 | T1 | T1 vs C | O8 | titled videos |  | ai_vs_no_ai |  | Table 30 | In Content production on Platform A, Treatment versus Control on Lexical density, for titled videos. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E72 | T1 | T1 vs C | O9 | by Levenshtein similarity |  | interaction |  | Table 30 | In Content production on Platform A, Treatment versus Control on Lexical variation, for by Levenshtein similarity. | p. 42 ✓ “Table 30 Results of Lexical Richness Analysis Using Levenshtein Algorithm (Matched Sample” |
| E73 | T1 | T1 vs C | O9 | titled videos |  | ai_vs_no_ai |  | Table 30 | In Content production on Platform A, Treatment versus Control on Lexical variation, for titled videos. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |
| E74 | T1 | T1 vs C | O10 | by Levenshtein similarity |  | interaction |  | Table 30 | In Content production on Platform A, Treatment versus Control on Entropy, for by Levenshtein similarity. | p. 42 ✓ “Table 30 Results of Lexical Richness Analysis Using Levenshtein Algorithm (Matched Sample” |
| E75 | T1 | T1 vs C | O10 | titled videos |  | ai_vs_no_ai |  | Table 30 | In Content production on Platform A, Treatment versus Control on Entropy, for titled videos. | p. 28 ✓ “The regression results for viewership outcomes and title lexical richness, presented in Tables 29 and 30, are qualitatively consistent with our findings.” |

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

### E1 — In Content production on Platform A, Treatment versus Control on Valid watches, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T4_C1 | main | Table 4, col (1), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.016∗∗∗ | 0.016 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 16 ✓ “Specifically, column (1) indicates an increase of 1.6% 16 in valid watches in the treatment group compared to the control group” | p. 16 ✓ “Specifically, column (1) indicates an increase of 1.6% 16 in valid watches in the treatment group compared to the control group ( β1 = 0.016, p-value < 0.01” |
| E1_T8_C1 | supporting | Table 8, col (1), row Adopt | 2SLS IV estimation with controls |  |  |  |  |  |  | 10738984 | 0.069∗∗∗ | 0.069 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 19 ✓ “The positive coefficients ofAdoptij indicate that adopting AI-generated titles increased valid watches by 7.1%” | p. 19 ✓ “The positive coefficients ofAdoptij indicate that adopting AI-generated titles increased valid watches by 7.1% ( p-value<0.01), and watch duration by 4.1% (p-value<0.01).” |
| E1_T28_C1 | robustness | Table 28, col (1), row Adopt | 2SLS IV estimation with alternative similarity threshold > 95% |  |  |  |  |  |  | 10738984 | 0.068∗∗∗ | 0.068 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 42 ✗ “0.068∗∗∗” |  |
| E1_T28_C2 | robustness | Table 28, col (2), row Adopt | 2SLS IV estimation with alternative similarity threshold > 90% |  |  |  |  |  |  | 10738984 | 0.068∗∗∗ | 0.068 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 42 ✗ “0.068∗∗∗” |  |
| E1_T28_C3 | robustness | Table 28, col (3), row Adopt | 2SLS IV estimation with alternative similarity threshold > 85% |  |  |  |  |  |  | 10738984 | 0.067∗∗∗ | 0.067 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 42 ✗ “0.067∗∗∗” |  |
| E1_T28_C4 | robustness | Table 28, col (4), row Adopt | 2SLS IV estimation with alternative similarity threshold > 80% |  |  |  |  |  |  | 10738984 | 0.066∗∗∗ | 0.066 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 42 ✗ “0.066∗∗∗” |  |

*Why E1_T4_C1 is the main estimate:* Main ITT estimation of the treatment on valid watches.

### E2 — In Content production on Platform A, Treatment versus Control on Watch duration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T4_C2 | main | Table 4, col (2), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.009∗∗∗ | 0.009 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 16 ✓ “Results in column (2) indicate that treatment group videos enhanced watch duration by 0.9% from the control group” | p. 16 ✓ “Results in column (2) indicate that treatment group videos enhanced watch duration by 0.9% from the control group (β1 = 0.009, p-value < 0.01).” |
| E2_T8_C2 | supporting | Table 8, col (2), row Adopt | 2SLS IV estimation with controls |  |  |  |  |  |  | 10738984 | 0.040∗∗∗ | 0.04 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 19 ✓ “and watch duration by 4.1%” | p. 19 ✓ “The positive coefficients ofAdoptij indicate that adopting AI-generated titles increased valid watches by 7.1% ( p-value<0.01), and watch duration by 4.1% (p-value<0.01).” |

*Why E2_T4_C2 is the main estimate:* Main ITT estimation of the treatment on watch duration.

### E3 — In Content production on Platform A, Treatment versus Control on Presence of a title, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T5_C1 | main | Table 5, col (1), row Treat | OLS with controls |  | 0.59 |  |  |  |  | 10738984 | 0.244∗∗∗ | 0.244 | regression_coefficient | Probability | 0.0003 |  |  |  |  | robust | p. 17 ✗ “0.244∗∗∗” | p. 17 ✓ “the results in Table 5 demonstrate that having access to AI-generated titles increased the likelihood of a video having a title by 41.4%” |

*Why E3_T5_C1 is the main estimate:* Main ITT estimation of the treatment on title presence.

### E4 — In Content production on Platform A, Treatment versus Control on Presence of tags, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T5_C2 | main | Table 5, col (2), row Treat | OLS with controls |  | 0.341 |  |  |  |  | 10738984 | 0.247∗∗∗ | 0.247 | regression_coefficient | Probability | 0.0003 |  |  |  |  | robust | p. 17 ✗ “0.247∗∗∗” | p. 17 ✓ “and enhances the probability of having tags by 72.4%.” |

*Why E4_T5_C2 is the main estimate:* Main ITT estimation of the treatment on tags presence.

### E5 — In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Text_ITT | main | text | Net effect derived from OLS interaction model |  |  |  |  |  |  |  | -1.4 | -1.4 | mean_difference | percent |  |  |  |  |  |  | p. 18 ✓ “Overall, utilitarian-content videos in the treatment group showed a 1.4%18 decrease in valid watches” |  |
| E5_Text_LATE | supporting | text | Net effect derived from IV interaction model |  |  |  |  |  |  |  | -1.2 | -1.2 | mean_difference | percent |  |  |  |  |  |  | p. 20 ✓ “However, the net effect was negative for utilitarian-content videos, with a decrease of 1.2% in valid watches” |  |

*Why E5_Text_ITT is the main estimate:* Reported net subgroup effect in the text.

### E6 — In Content production on Platform A, Treatment versus Control on Valid watches, for hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T6_C1 | main | Table 6, col (1), row Treat | OLS interaction model |  |  |  |  |  |  | 10738984 | 0.018∗∗∗ | 0.018 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 18 ✗ “0.018∗∗∗” |  |
| E6_T9_C1 | supporting | Table 9, col (1), row Adopt | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | 0.078∗∗∗ | 0.078 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 20 ✗ “0.078∗∗∗” |  |

*Why E6_T6_C1 is the main estimate:* Main ITT estimation of the treatment on hedonic videos (baseline group of the interaction).

### E7 — In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian vs hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T6_C1 | main | Table 6, col (1), row Treat * Utilitarian | OLS interaction model |  |  |  |  |  |  | 10738984 | -0.032∗∗∗ | -0.032 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 18 ✗ “-0.032∗∗∗” | p. 18 ✓ “utilitarian-content videos in the treatment group experienced a relative decrease in valid watches by 3.1% (p-value<0.01)” |
| E7_T9_C1 | supporting | Table 9, col (1), row Adopt * Utilitarian | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | -0.151∗∗∗ | -0.151 | regression_coefficient | log points | 0.019 |  |  |  |  | robust | p. 20 ✗ “-0.151∗∗∗” | p. 20 ✓ “Specifically, utilitarian-content videos showed a relative decrease of 14.0% in valid watches (p-value<0.01), and 13.2% in watch duration (p-value<0.01) compared with hedonic-content videos.” |

*Why E7_T6_C1 is the main estimate:* Main ITT estimation of the interaction between treatment and utilitarian videos.

### E8 — In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Text_ITT | main | text | Net effect derived from OLS interaction model |  |  |  |  |  |  |  | -1.9 | -1.9 | mean_difference | percent |  |  |  |  |  |  | p. 18 ✓ “and a 1.9% decrease in watch duration” |  |
| E8_Text_LATE | supporting | text | Net effect derived from IV interaction model |  |  |  |  |  |  |  | -8.8 | -8.8 | mean_difference | percent |  |  |  |  |  |  | p. 20 ✓ “and 8.8% in watch duration.” |  |

*Why E8_Text_ITT is the main estimate:* Reported net subgroup effect in the text.

### E9 — In Content production on Platform A, Treatment versus Control on Watch duration, for hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T6_C2 | main | Table 6, col (2), row Treat | OLS interaction model |  |  |  |  |  |  | 10738984 | 0.011∗∗∗ | 0.011 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 18 ✗ “0.011∗∗∗” |  |
| E9_T9_C2 | supporting | Table 9, col (2), row Adopt | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | 0.049∗∗∗ | 0.049 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 20 ✗ “0.049∗∗∗” |  |

*Why E9_T6_C2 is the main estimate:* Main ITT estimation of the treatment on hedonic videos (baseline group of the interaction).

### E10 — In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian vs hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T6_C2 | main | Table 6, col (2), row Treat * Utilitarian | OLS interaction model |  |  |  |  |  |  | 10738984 | -0.030∗∗∗ | -0.03 | regression_coefficient | log points | 0.004 |  |  |  |  | robust | p. 18 ✗ “-0.030∗∗∗” | p. 18 ✓ “and watch duration by 3.0% (p-value<0.01) than hedonic-content videos.” |
| E10_T9_C2 | supporting | Table 9, col (2), row Adopt * Utilitarian | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | -0.141∗∗∗ | -0.141 | regression_coefficient | log points | 0.018 |  |  |  |  | robust | p. 20 ✗ “-0.141∗∗∗” | p. 20 ✓ “and 13.2% in watch duration (p-value<0.01) compared with hedonic-content videos.” |

*Why E10_T6_C2 is the main estimate:* Main ITT estimation of the interaction between treatment and utilitarian videos.

### E11 — In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled.

*No estimate mapped.*

### E12 — In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T7_C1 | main | Table 7, col (1), row Treat | OLS interaction model |  |  |  |  |  |  | 10738984 | 0.004∗∗∗ | 0.004 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 19 ✗ “0.004∗∗∗” |  |
| E12_T10_C1 | supporting | Table 10, col (1), row Adopt | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | 0.019∗∗∗ | 0.019 | regression_coefficient | log points | 0.007 |  |  |  |  | robust | p. 21 ✗ “0.019∗∗∗” |  |

*Why E12_T7_C1 is the main estimate:* Main ITT estimation of the treatment on high-skilled producers (baseline group of the interaction).

### E13 — In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled vs high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T7_C1 | main | Table 7, col (1), row Treat * LowSkill | OLS interaction model |  |  |  |  |  |  | 10738984 | 0.016∗∗∗ | 0.016 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 19 ✗ “0.016∗∗∗” | p. 18 ✓ “In contrast, Table 7 shows that low-skilled producers, compared to high-skilled ones, experienced an increase of 1.61% in valid watches ( p-value<0.01)” |
| E13_T10_C1 | supporting | Table 10, col (1), row Adopt * LowSkill | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | 0.065∗∗∗ | 0.065 | regression_coefficient | log points | 0.008 |  |  |  |  | robust | p. 21 ✗ “0.065∗∗∗” | p. 20 ✓ “In contrast, low-skilled producers, relative to high-skilled ones, received an incremental increase of 6.7% in valid watches ( p-value<0.01)” |

*Why E13_T7_C1 is the main estimate:* Main ITT estimation of the interaction between treatment and low-skilled producers.

### E14 — In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled.

*No estimate mapped.*

### E15 — In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_T7_C2 | main | Table 7, col (2), row Treat | OLS interaction model |  |  |  |  |  |  | 10738984 | -0.001 | -0.001 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 19 ✗ “-0.001” |  |
| E15_T10_C2 | supporting | Table 10, col (2), row Adopt | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | -0.004 | -0.004 | regression_coefficient | log points | 0.006 |  |  |  |  | robust | p. 21 ✗ “-0.004” |  |

*Why E15_T7_C2 is the main estimate:* Main ITT estimation of the treatment on high-skilled producers (baseline group of the interaction).

### E16 — In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled vs high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T7_C2 | main | Table 7, col (2), row Treat * LowSkill | OLS interaction model |  |  |  |  |  |  | 10738984 | 0.013∗∗∗ | 0.013 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 19 ✗ “0.013∗∗∗” | p. 18 ✓ “and 1.31% in watch duration ( p-value<0.01) due to the access to AI-generated titles.” |
| E16_T10_C2 | supporting | Table 10, col (2), row Adopt * LowSkill | 2SLS IV interaction model |  |  |  |  |  |  | 10738984 | 0.054∗∗∗ | 0.054 | regression_coefficient | log points | 0.007 |  |  |  |  | robust | p. 21 ✗ “0.054∗∗∗” | p. 20 ✓ “and 5.5% in watch duration ( p-value<0.01) due to the adoption of AI-generated titles.” |

*Why E16_T7_C2 is the main estimate:* Main ITT estimation of the interaction between treatment and low-skilled producers.

### E17 — In Content production on Platform A, Treatment versus Control on Share prediction AUC, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_T11_R1 | main | Table 11, col Difference, row Share | Bootstrap estimation of AUC differences |  | 0.823 |  |  | 0.848 |  |  | 0.026 | 0.026 | mean_difference | AUC |  |  |  | <0.01 |  |  | p. 22 ✗ “0.026” | p. 22 ✓ “The AUC for shares increased from 0.823 in the control group to 0.848 in the treatment group, an improvement of 0.026 ( p-value<0.01).” |

*Why E17_T11_R1 is the main estimate:* Main ITT estimation of mechanism mapping treatment to AUC.

### E18 — In Content production on Platform A, Treatment versus Control on Like prediction AUC, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_T11_R2 | main | Table 11, col Difference, row Like | Bootstrap estimation of AUC differences |  | 0.892 |  |  | 0.921 |  |  | 0.029 | 0.029 | mean_difference | AUC |  |  |  | <0.01 |  |  | p. 22 ✗ “0.029” | p. 22 ✓ “For likes, the AUC rose from 0.892 to 0.921, an increase of 0.029 (p-value<0.01)” |

*Why E18_T11_R2 is the main estimate:* Main ITT estimation of mechanism mapping treatment to AUC.

### E19 — In Content production on Platform A, Treatment versus Control on Follow prediction AUC, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_T11_R3 | main | Table 11, col Difference, row Follow | Bootstrap estimation of AUC differences |  | 0.867 |  |  | 0.887 |  |  | 0.019 | 0.019 | mean_difference | AUC |  |  |  | <0.01 |  |  | p. 22 ✗ “0.019” | p. 22 ✓ “and for follows, it increased from 0.867 to 0.887, a rise of 0.019 ( p-value<0.01).” |

*Why E19_T11_R3 is the main estimate:* Main ITT estimation of mechanism mapping treatment to AUC.

### E20 — In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_T12_C1 | main | Table 12, col (1), row Treat | OLS with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.476∗∗∗ | -0.476 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 23 ✗ “-0.476∗∗∗” | p. 23 ✓ “videos in the treatment group experienced a decrease of 37.9% 22 in valid watches” |

*Why E20_T12_C1 is the main estimate:* Main ITT estimation of the treatment on titled videos.

### E21 — In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_T12_C2 | main | Table 12, col (2), row Treat | OLS with controls on matched sample |  |  |  |  |  |  | 3885089 | -0.394∗∗∗ | -0.394 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 23 ✗ “-0.394∗∗∗” | p. 23 ✓ “and 32.6% in watch duration compared to the control group” |

*Why E21_T12_C2 is the main estimate:* Main ITT estimation of the treatment on titled videos.

### E22 — In Content production on Platform A, Treatment versus Control on Valid watches, for by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_T13_C1 | main | Table 13, col (1), row Treat * Similarity | OLS interaction model on matched sample |  |  |  |  |  |  | 3885089 | -1.026∗∗∗ | -1.026 | regression_coefficient | log points | 0.003 |  |  |  |  | robust | p. 24 ✗ “-1.026∗∗∗” | p. 24 ✓ “indicates that a 10% increase in similarity between AI- and human-generated titles led to an 9.8% decrease in valid watches 25” |

*Why E22_T13_C1 is the main estimate:* Main ITT estimation of textual similarity moderating treatment.

### E23 — In Content production on Platform A, Treatment versus Control on Watch duration, for by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_T13_C2 | main | Table 13, col (2), row Treat * Similarity | OLS interaction model on matched sample |  |  |  |  |  |  | 3885089 | -0.852∗∗∗ | -0.852 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 24 ✗ “-0.852∗∗∗” | p. 24 ✓ “and a 8.2% decrease in watch duration” |

*Why E23_T13_C2 is the main estimate:* Main ITT estimation of textual similarity moderating treatment.

### E24 — In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos with low similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_T14_C1 | main | Table 14, col (1), row Treat | OLS with controls on low similarity matched sample |  |  |  |  |  |  | 3533720 | 0.153∗∗∗ | 0.153 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 25 ✗ “0.153∗∗∗” |  |

*Why E24_T14_C1 is the main estimate:* Main ITT estimation of the treatment on titled videos with low similarity.

### E25 — In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos with low similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_T14_C2 | main | Table 14, col (2), row Treat | OLS with controls on low similarity matched sample |  |  |  |  |  |  | 3533720 | 0.121∗∗∗ | 0.121 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 25 ✗ “0.121∗∗∗” |  |

*Why E25_T14_C2 is the main estimate:* Main ITT estimation of the treatment on titled videos with low similarity.

### E26 — In Content production on Platform A, Treatment versus Control on Lexical density, for by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_T15_C1 | main | Table 15, col (1), row Treat * Similarity | OLS interaction model on matched sample |  | 0.509 |  |  |  |  | 3885089 | -0.245∗∗∗ | -0.245 | regression_coefficient | Proportion | 0.0002 |  |  |  |  | robust | p. 26 ✗ “-0.245∗∗∗” | p. 5 ✓ “a 10% decrease in similarity correlated with a 4.8% increase in lexical density” |

*Why E26_T15_C1 is the main estimate:* Main ITT estimation of textual similarity moderating treatment.

### E27 — In Content production on Platform A, Treatment versus Control on Lexical density, for titled videos.

*No estimate mapped.*

### E28 — In Content production on Platform A, Treatment versus Control on Lexical variation, for by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_T15_C2 | main | Table 15, col (2), row Treat * Similarity | OLS interaction model on matched sample |  | 0.812 |  |  |  |  | 3885089 | -0.301∗∗∗ | -0.301 | regression_coefficient | Ratio | 0.0002 |  |  |  |  | robust | p. 26 ✗ “-0.301∗∗∗” | p. 5 ✓ “3.7% in lexical variation” |

*Why E28_T15_C2 is the main estimate:* Main ITT estimation of textual similarity moderating treatment.

### E29 — In Content production on Platform A, Treatment versus Control on Lexical variation, for titled videos.

*No estimate mapped.*

### E30 — In Content production on Platform A, Treatment versus Control on Entropy, for by textual similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_T15_C3 | main | Table 15, col (3), row Treat * Similarity | OLS interaction model on matched sample |  | 3.889 |  |  |  |  | 3885089 | -0.442∗∗∗ | -0.442 | regression_coefficient | Score | 0.0007 |  |  |  |  | robust | p. 26 ✗ “-0.442∗∗∗” | p. 5 ✓ “and 1.1% in entropy.” |

*Why E30_T15_C3 is the main estimate:* Main ITT estimation of textual similarity moderating treatment.

### E31 — In Content production on Platform A, Treatment versus Control on Entropy, for titled videos.

*No estimate mapped.*

### E32 — In Content production on Platform A, Treatment versus Control on Herfindahl-Hirschman Index, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_T19 | main | Table 19, col (3), row 0.0003 | Bootstrap calculation of HHI difference |  | 0.0002 |  |  | 0.0003 |  |  | -0.0001 | -0.0001 | mean_difference | Index |  |  |  | < 0.05 |  |  | p. 38 ✗ “-0.0001” | p. 38 ✓ “the treatment group with access to AI-generated titles had a significantly lower HHI of 0.0002 compared to 0.0003 in the control group” |

*Why E32_T19 is the main estimate:* Main ITT estimation of platform level outcome.

### E33 — In Content production on Platform A, Treatment versus Control on Valid watches from search recommendations, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_T20_C1 | main | Table 20, col (1), row Treat | OLS with controls for search-oriented recommendations |  |  |  |  |  |  | 10738984 | 0.003∗∗∗ | 0.003 | regression_coefficient | log points | 0.0003 |  |  |  |  | robust | p. 38 ✗ “0.003∗∗∗” | p. 38 ✓ “show a 0.3% increase in both valid watches” |

*Why E33_T20_C1 is the main estimate:* Main ITT estimation for search channel.

### E34 — In Content production on Platform A, Treatment versus Control on Watch duration from search recommendations, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_T20_C2 | main | Table 20, col (2), row Treat | OLS with controls for search-oriented recommendations |  |  |  |  |  |  | 10738984 | 0.003∗∗∗ | 0.003 | regression_coefficient | log points | 0.0002 |  |  |  |  | robust | p. 38 ✗ “0.003∗∗∗” | p. 38 ✓ “and watch duration for treatment group videos in the search-oriented channel” |

*Why E34_T20_C2 is the main estimate:* Main ITT estimation for search channel.

### E35 — In Content production on Platform A, Treatment versus Control on Valid watches from organic recommendations, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_T21_C1 | main | Table 21, col (1), row Treat | OLS with controls for organic recommendations |  |  |  |  |  |  | 10738984 | 0.015∗∗∗ | 0.015 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 39 ✗ “0.015∗∗∗” | p. 38 ✓ “and a stronger 1.5% increase in valid watches” |

*Why E35_T21_C1 is the main estimate:* Main ITT estimation for organic channel.

### E36 — In Content production on Platform A, Treatment versus Control on Watch duration from organic recommendations, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_T21_C2 | main | Table 21, col (2), row Treat | OLS with controls for organic recommendations |  |  |  |  |  |  | 10738984 | 0.009∗∗∗ | 0.009 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 39 ✗ “0.009∗∗∗” | p. 38 ✓ “with a 0.9% increase in watch duration in the organic channel.” |

*Why E36_T21_C2 is the main estimate:* Main ITT estimation for organic channel.

### E37 — In Content production on Platform A, Treatment versus Control on Number of videos, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_T22 | main | Table 22, col Difference, row NumVideo | Mean difference in production metrics |  | 5.24 |  |  | 5.246 |  |  | 0.006 | 0.006 | mean_difference | Count |  |  | 0.66 |  |  |  | p. 39 ✗ “0.006” |  |

*Why E37_T22 is the main estimate:* Main estimation of the impact on content production.

### E38 — In Content production on Platform A, Treatment versus Control on Time gaps between videos, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38 | main | Table 22, col Difference, row TimeGap | Difference in means |  | 51.249 |  |  | 51.241 |  |  | -0.008 | -0.008 | mean_difference | Hours |  |  | 0.928 | 0.928 |  |  | p. 39 ✓ “TimeGap \| 51.241 \| 51.249 \| -0.008 \| 0.928” |  |

*Why est_E38 is the main estimate:* Only estimate reported

### E39 — In Content production on Platform A, Treatment versus Control on Watches, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | Table 23, col (1), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.015*** | 0.015 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.015∗∗∗ \| 0.007∗∗∗ \| 0.021∗∗∗” |  |
| est_E39_2 | supporting | Table 25, col (1), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.063*** | 0.063 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 40 ✓ “Adopt \| 0.063∗∗∗ \| 0.029∗∗∗ \| 0.091∗∗∗” |  |

*Why est_E39_1 is the main estimate:* Primary ITT estimate

### E40 — In Content production on Platform A, Treatment versus Control on Complete watches, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_1 | main | Table 23, col (2), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.007*** | 0.007 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.015∗∗∗ \| 0.007∗∗∗ \| 0.021∗∗∗” |  |
| est_E40_2 | supporting | Table 25, col (2), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.029*** | 0.029 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 40 ✓ “Adopt \| 0.063∗∗∗ \| 0.029∗∗∗ \| 0.091∗∗∗” |  |

*Why est_E40_1 is the main estimate:* Primary ITT estimate

### E41 — In Content production on Platform A, Treatment versus Control on Likes, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | Table 23, col (3), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.021*** | 0.021 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.015∗∗∗ \| 0.007∗∗∗ \| 0.021∗∗∗” |  |
| est_E41_2 | supporting | Table 25, col (3), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.091*** | 0.091 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 40 ✓ “Adopt \| 0.063∗∗∗ \| 0.029∗∗∗ \| 0.091∗∗∗” |  |

*Why est_E41_1 is the main estimate:* Primary ITT estimate

### E42 — In Content production on Platform A, Treatment versus Control on Watches, for utilitarian.

*No estimate mapped.*

### E43 — In Content production on Platform A, Treatment versus Control on Watches, for hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | Table 24, col (1), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.017*** | 0.017 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E43_2 | supporting | Table 26, col (1), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.073*** | 0.073 | regression_coefficient | log points | 0.005 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E43_1 is the main estimate:* Primary ITT estimate

### E44 — In Content production on Platform A, Treatment versus Control on Watches, for utilitarian vs hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_1 | main | Table 24, col (1), row Treat * Utilitarian | OLS with controls |  |  |  |  |  |  | 10738984 | -0.035*** | -0.035 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * Utilitarian \| -0.035∗∗∗ \| \| -0.013∗∗∗ \| \| -0.056∗∗∗ \|” |  |
| est_E44_2 | supporting | Table 26, col (1), row Adopt * Utilitarian | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.162*** | -0.162 | regression_coefficient | log points | 0.02 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * Utilitarian \| -0.162∗∗∗ \| \| -0.250∗∗∗ \| \| -0.058∗∗∗ \|” |  |

*Why est_E44_1 is the main estimate:* Primary ITT estimate

### E45 — In Content production on Platform A, Treatment versus Control on Complete watches, for utilitarian.

*No estimate mapped.*

### E46 — In Content production on Platform A, Treatment versus Control on Complete watches, for hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | Table 24, col (3), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.008*** | 0.008 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E46_2 | supporting | Table 26, col (3), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.033*** | 0.033 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E46_1 is the main estimate:* Primary ITT estimate

### E47 — In Content production on Platform A, Treatment versus Control on Complete watches, for utilitarian vs hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_1 | main | Table 24, col (3), row Treat * Utilitarian | OLS with controls |  |  |  |  |  |  | 10738984 | -0.013*** | -0.013 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * Utilitarian \| -0.035∗∗∗ \| \| -0.013∗∗∗ \| \| -0.056∗∗∗ \|” |  |
| est_E47_2 | supporting | Table 26, col (3), row Adopt * Utilitarian | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.250*** | -0.25 | regression_coefficient | log points | 0.016 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * Utilitarian \| -0.162∗∗∗ \| \| -0.250∗∗∗ \| \| -0.058∗∗∗ \|” |  |

*Why est_E47_1 is the main estimate:* Primary ITT estimate

### E48 — In Content production on Platform A, Treatment versus Control on Likes, for utilitarian.

*No estimate mapped.*

### E49 — In Content production on Platform A, Treatment versus Control on Likes, for hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_1 | main | Table 24, col (5), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.025*** | 0.025 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E49_2 | supporting | Table 26, col (5), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.107*** | 0.107 | regression_coefficient | log points | 0.004 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E49_1 is the main estimate:* Primary ITT estimate

### E50 — In Content production on Platform A, Treatment versus Control on Likes, for utilitarian vs hedonic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_1 | main | Table 24, col (5), row Treat * Utilitarian | OLS with controls |  |  |  |  |  |  | 10738984 | -0.056*** | -0.056 | regression_coefficient | log points | 0.003 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * Utilitarian \| -0.035∗∗∗ \| \| -0.013∗∗∗ \| \| -0.056∗∗∗ \|” |  |
| est_E50_2 | supporting | Table 26, col (5), row Adopt * Utilitarian | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.058*** | -0.058 | regression_coefficient | log points | 0.018 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * Utilitarian \| -0.162∗∗∗ \| \| -0.250∗∗∗ \| \| -0.058∗∗∗ \|” |  |

*Why est_E50_1 is the main estimate:* Primary ITT estimate

### E51 — In Content production on Platform A, Treatment versus Control on Watches, for low-skilled.

*No estimate mapped.*

### E52 — In Content production on Platform A, Treatment versus Control on Watches, for high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_1 | main | Table 24, col (2), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | -0.0003 | -0.0003 | regression_coefficient | log points | 0.002 |  |  |  |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E52_2 | supporting | Table 26, col (2), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.0008 | -0.0008 | regression_coefficient | log points | 0.007 |  |  |  |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E52_1 is the main estimate:* Primary ITT estimate

### E53 — In Content production on Platform A, Treatment versus Control on Watches, for low-skilled vs high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_1 | main | Table 24, col (2), row Treat * LowSkill | OLS with controls |  |  |  |  |  |  | 10738984 | 0.022*** | 0.022 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * LowSkill \| \| 0.022∗∗∗ \| \| 0.010∗∗∗ \| \| 0.014∗∗∗ \|” |  |
| est_E53_2 | supporting | Table 26, col (2), row Adopt * LowSkill | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.089*** | 0.089 | regression_coefficient | log points | 0.008 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * LowSkill \| \| 0.089∗∗∗ \| \| 0.052∗∗∗ \| \| 0.042∗∗∗ \|” |  |

*Why est_E53_1 is the main estimate:* Primary ITT estimate

### E54 — In Content production on Platform A, Treatment versus Control on Complete watches, for low-skilled.

*No estimate mapped.*

### E55 — In Content production on Platform A, Treatment versus Control on Complete watches, for high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_1 | main | Table 24, col (4), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | -0.001 | -0.001 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E55_2 | supporting | Table 26, col (4), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.006 | -0.006 | regression_coefficient | log points | 0.006 |  |  |  |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E55_1 is the main estimate:* Primary ITT estimate

### E56 — In Content production on Platform A, Treatment versus Control on Complete watches, for low-skilled vs high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_1 | main | Table 24, col (4), row Treat * LowSkill | OLS with controls |  |  |  |  |  |  | 10738984 | 0.010*** | 0.01 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * LowSkill \| \| 0.022∗∗∗ \| \| 0.010∗∗∗ \| \| 0.014∗∗∗ \|” |  |
| est_E56_2 | supporting | Table 26, col (4), row Adopt * LowSkill | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.052*** | 0.052 | regression_coefficient | log points | 0.007 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * LowSkill \| \| 0.089∗∗∗ \| \| 0.052∗∗∗ \| \| 0.042∗∗∗ \|” |  |

*Why est_E56_1 is the main estimate:* Primary ITT estimate

### E57 — In Content production on Platform A, Treatment versus Control on Likes, for low-skilled.

*No estimate mapped.*

### E58 — In Content production on Platform A, Treatment versus Control on Likes, for high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_1 | main | Table 24, col (6), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.011*** | 0.011 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat \| 0.017∗∗∗ \| -0.0003 \| 0.008 ∗∗∗ \| -0.001 \| 0.025 ∗∗∗ \| 0.011∗∗∗” |  |
| est_E58_2 | supporting | Table 26, col (6), row Adopt | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.051*** | 0.051 | regression_coefficient | log points | 0.006 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt \| 0.073∗∗∗ \| -0.0008 \| 0.033 ∗∗∗ \| -0.006 \| 0.107 ∗∗∗ \| 0.051∗∗∗” |  |

*Why est_E58_1 is the main estimate:* Primary ITT estimate

### E59 — In Content production on Platform A, Treatment versus Control on Likes, for low-skilled vs high-skilled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_1 | main | Table 24, col (6), row Treat * LowSkill | OLS with controls |  |  |  |  |  |  | 10738984 | 0.014*** | 0.014 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 40 ✓ “Treat * LowSkill \| \| 0.022∗∗∗ \| \| 0.010∗∗∗ \| \| 0.014∗∗∗ \|” |  |
| est_E59_2 | supporting | Table 26, col (6), row Adopt * LowSkill | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.042*** | 0.042 | regression_coefficient | log points | 0.008 |  |  | <0.01 |  | robust | p. 41 ✓ “Adopt * LowSkill \| \| 0.089∗∗∗ \| \| 0.052∗∗∗ \| \| 0.042∗∗∗ \|” |  |

*Why est_E59_1 is the main estimate:* Primary ITT estimate

### E60 — In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled (by videos).

*No estimate mapped.*

### E61 — In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled (by videos).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_1 | main | Table 27, col (1), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | 0.006*** | 0.006 | regression_coefficient | log points | 0.001 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat \| 0.006∗∗∗ \| -0.0002 \| 0.025 ∗∗∗ \| -0.0005 \|” |  |
| est_E61_2 | supporting | Table 27, col (3), row Treat | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.025*** | 0.025 | regression_coefficient | log points | 0.006 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat \| 0.006∗∗∗ \| -0.0002 \| 0.025 ∗∗∗ \| -0.0005 \|” |  |

*Why est_E61_1 is the main estimate:* Primary ITT estimate

### E62 — In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled (by videos) vs high-skilled (by videos).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_1 | main | Table 27, col (1), row Treat * LowSkill | OLS with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗ \| 0.009∗∗∗ \| 0.050∗∗∗ \| 0.043∗∗∗” |  |
| est_E62_2 | supporting | Table 27, col (3), row Treat * LowSkill | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.050*** | 0.05 | regression_coefficient | log points | 0.0 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗ \| 0.009∗∗∗ \| 0.050∗∗∗ \| 0.043∗∗∗” |  |

*Why est_E62_1 is the main estimate:* Primary ITT estimate

### E63 — In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled (by videos).

*No estimate mapped.*

### E64 — In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled (by videos).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_1 | main | Table 27, col (2), row Treat | OLS with controls |  |  |  |  |  |  | 10738984 | -0.0002 | -0.0002 | regression_coefficient | log points | 0.001 |  |  |  |  | robust | p. 41 ✓ “Treat \| 0.006∗∗∗ \| -0.0002 \| 0.025 ∗∗∗ \| -0.0005 \|” |  |
| est_E64_2 | supporting | Table 27, col (4), row Treat | 2SLS with controls |  |  |  |  |  |  | 10738984 | -0.0005 | -0.0005 | regression_coefficient | log points | 0.005 |  |  |  |  | robust | p. 41 ✓ “Treat \| 0.006∗∗∗ \| -0.0002 \| 0.025 ∗∗∗ \| -0.0005 \|” |  |

*Why est_E64_1 is the main estimate:* Primary ITT estimate

### E65 — In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled (by videos) vs high-skilled (by videos).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_1 | main | Table 27, col (2), row Treat * LowSkill | OLS with controls |  |  |  |  |  |  | 10738984 | 0.009*** | 0.009 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗ \| 0.009∗∗∗ \| 0.050∗∗∗ \| 0.043∗∗∗” |  |
| est_E65_2 | supporting | Table 27, col (4), row Treat * LowSkill | 2SLS with controls |  |  |  |  |  |  | 10738984 | 0.043*** | 0.043 | regression_coefficient | log points | 0.008 |  |  | <0.01 |  | robust | p. 41 ✓ “Treat * LowSkill \| 0.009∗∗∗ \| 0.009∗∗∗ \| 0.050∗∗∗ \| 0.043∗∗∗” |  |

*Why est_E65_1 is the main estimate:* Primary ITT estimate

### E66 — In Content production on Platform A, Treatment versus Control on Valid watches, for by Levenshtein similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66 | main | Table 29, col (1), row Treat * Similarity | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | -1.062*** | -1.062 | regression_coefficient | log points | 0.003 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat * Similarity \| -1.062∗∗∗ \| -0.880∗∗∗ \|” |  |

*Why est_E66 is the main estimate:* Only estimate reported

### E67 — In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67 | main | Table 29, col (1), row Treat | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | 0.251*** | 0.251 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat \| 0.251∗∗∗ \| 0.208∗∗∗ \|” |  |

*Why est_E67 is the main estimate:* Only estimate reported

### E68 — In Content production on Platform A, Treatment versus Control on Watch duration, for by Levenshtein similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68 | main | Table 29, col (2), row Treat * Similarity | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | -0.880*** | -0.88 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat * Similarity \| -1.062∗∗∗ \| -0.880∗∗∗ \|” |  |

*Why est_E68 is the main estimate:* Only estimate reported

### E69 — In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69 | main | Table 29, col (2), row Treat | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | 0.208*** | 0.208 | regression_coefficient | log points | 0.002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat \| 0.251∗∗∗ \| 0.208∗∗∗ \|” |  |

*Why est_E69 is the main estimate:* Only estimate reported

### E70 — In Content production on Platform A, Treatment versus Control on Lexical density, for by Levenshtein similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70 | main | Table 30, col (1), row Treat * Similarity | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | -0.263*** | -0.263 | regression_coefficient | outcome units | 0.0003 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat * Similarity \| -0.263∗∗∗ \| -0.322∗∗∗ \| -0.464∗∗∗ \|” |  |

*Why est_E70 is the main estimate:* Only estimate reported

### E71 — In Content production on Platform A, Treatment versus Control on Lexical density, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71 | main | Table 30, col (1), row Treat | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | 0.031*** | 0.031 | regression_coefficient | outcome units | 0.0002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat \| 0.031∗∗∗ \| 0.034∗∗∗ \| 0.030∗∗∗ \|” |  |

*Why est_E71 is the main estimate:* Only estimate reported

### E72 — In Content production on Platform A, Treatment versus Control on Lexical variation, for by Levenshtein similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72 | main | Table 30, col (2), row Treat * Similarity | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | -0.322*** | -0.322 | regression_coefficient | outcome units | 0.0002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat * Similarity \| -0.263∗∗∗ \| -0.322∗∗∗ \| -0.464∗∗∗ \|” |  |

*Why est_E72 is the main estimate:* Only estimate reported

### E73 — In Content production on Platform A, Treatment versus Control on Lexical variation, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | Table 30, col (2), row Treat | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | 0.034*** | 0.034 | regression_coefficient | outcome units | 0.0002 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat \| 0.031∗∗∗ \| 0.034∗∗∗ \| 0.030∗∗∗ \|” |  |

*Why est_E73 is the main estimate:* Only estimate reported

### E74 — In Content production on Platform A, Treatment versus Control on Entropy, for by Levenshtein similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74 | main | Table 30, col (3), row Treat * Similarity | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | -0.464*** | -0.464 | regression_coefficient | outcome units | 0.001 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat * Similarity \| -0.263∗∗∗ \| -0.322∗∗∗ \| -0.464∗∗∗ \|” |  |

*Why est_E74 is the main estimate:* Only estimate reported

### E75 — In Content production on Platform A, Treatment versus Control on Entropy, for titled videos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | Table 30, col (3), row Treat | OLS on matched sample with controls |  |  |  |  |  |  | 3885089 | 0.030*** | 0.03 | regression_coefficient | outcome units | 0.001 |  |  | <0.01 |  | robust | p. 42 ✓ “Treat \| 0.031∗∗∗ \| 0.034∗∗∗ \| 0.030∗∗∗ \|” |  |

*Why est_E75 is the main estimate:* Only estimate reported

### Estimands without a number

- E11: The table prints the interaction coefficient and the main effect for high-skilled, but not the net effect for low-skilled.
- E14: The table prints the interaction coefficient and the main effect for high-skilled, but not the net effect for low-skilled.
- E27: The table prints the interaction with similarity and the effect at 0 similarity, but not the average effect for titled videos.
- E29: The table prints the interaction with similarity and the effect at 0 similarity, but not the average effect for titled videos.
- E31: The table prints the interaction with similarity and the effect at 0 similarity, but not the average effect for titled videos.
- E42: The table reports the main effect for hedonic videos and the interaction term for utilitarian videos, but the net effect for utilitarian videos is not printed.
- E45: The table reports the main effect for hedonic videos and the interaction term for utilitarian videos, but the net effect for utilitarian videos is not printed.
- E48: The table reports the main effect for hedonic videos and the interaction term for utilitarian videos, but the net effect for utilitarian videos is not printed.
- E51: The table reports the main effect for high-skilled producers and the interaction term for low-skilled producers, but the net effect for low-skilled producers is not printed.
- E54: The table reports the main effect for high-skilled producers and the interaction term for low-skilled producers, but the net effect for low-skilled producers is not printed.
- E57: The table reports the main effect for high-skilled producers and the interaction term for low-skilled producers, but the net effect for low-skilled producers is not printed.
- E60: The table reports the main effect for high-skilled producers and the interaction term for low-skilled producers, but the net effect for low-skilled producers is not printed.
- E63: The table reports the main effect for high-skilled producers and the interaction term for low-skilled producers, but the net effect for low-skilled producers is not printed.

### Effect estimates in the exhibits that belong to no estimand

- Table 13, row Treat, columns (1) and (2): Effect of treatment on titled videos when textual similarity is exactly zero.
- Table 15, row Treat, columns (1), (2), and (3): Effect of treatment on lexical richness when textual similarity is exactly zero.
- Table 29, row Treat, columns (1) and (2): Effect of treatment on titled videos when Levenshtein textual similarity is exactly zero.
- Table 30, row Treat, columns (1), (2), and (3): Effect of treatment on lexical richness when Levenshtein textual similarity is exactly zero.

*Pass c was asked in 2 request(s) of 37, 38 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "other" [proposed: producer-video level] (p. 15 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 14 ✓) |
| period_start_year | 2023 (p. 12 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 12 ✓) |
| period_end_month | 8 |
| sample_size | 2048033 (p. 13 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: user-content matching] (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 18 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "A large-scale randomized field experiment testing the effect of AI-generated titles on content consumption, and how users interact with the generated metadata." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Content production on Platform A" |
| task_label | "writing_editing" (p. 4 ✓) |
| soc_major_group | "27" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Generating video titles (metadata) for short videos uploaded on a UGC platform." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "control group producers" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["Asia"] (p. 3 ✓) |
| n_arm | 1023093 (p. 13 ✓) |
| arm_description | "Could only write titles by themselves without access to AI generation." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "treatment group producers" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["Asia"] (p. 3 ✓) |
| n_arm | 1024940 (p. 13 ✓) |
| arm_description | "Received access to AI-generated titles on the video posting page after uploading a video." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 11 ✓) |
| ai_role | "human_review" (p. 4 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 157 result row(s) (60 reference-arm rows, 122 marked main). Quotes found: 296/296.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Valid watches | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1), row Treat |
| T1 | T1 | C | Valid watches | full sample |  | main | ✓ |  |  |  | 0.016∗∗∗ | 0.001 |  | Table 4, col (1), row Treat |
| T1 | T1 | C | Valid watches | full sample |  | supporting |  |  |  |  | 0.069∗∗∗ | 0.004 |  | Table 8, col (1), row Adopt |
| T1 | T1 | C | Valid watches | full sample |  | robustness |  |  |  |  | 0.068∗∗∗ | 0.004 |  | Table 28, col (1), row Adopt |
| T1 | T1 | C | Valid watches | full sample |  | robustness |  |  |  |  | 0.068∗∗∗ | 0.004 |  | Table 28, col (2), row Adopt |
| T1 | T1 | C | Valid watches | full sample |  | robustness |  |  |  |  | 0.067∗∗∗ | 0.004 |  | Table 28, col (3), row Adopt |
| T1 | T1 | C | Valid watches | full sample |  | robustness |  |  |  |  | 0.066∗∗∗ | 0.004 |  | Table 28, col (4), row Adopt |
| T1 | C |  | Watch duration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2), row Treat |
| T1 | T1 | C | Watch duration | full sample |  | main | ✓ |  |  |  | 0.009∗∗∗ | 0.001 |  | Table 4, col (2), row Treat |
| T1 | T1 | C | Watch duration | full sample |  | supporting |  |  |  |  | 0.040∗∗∗ | 0.004 |  | Table 8, col (2), row Adopt |
| T1 | C |  | Presence of a title | full sample |  | reference | ✓ |  | 0.59 |  |  |  |  | Table 5, col (1), row Treat |
| T1 | T1 | C | Presence of a title | full sample |  | main | ✓ |  |  |  | 0.244∗∗∗ | 0.0003 |  | Table 5, col (1), row Treat |
| T1 | C |  | Presence of tags | full sample |  | reference | ✓ |  | 0.341 |  |  |  |  | Table 5, col (2), row Treat |
| T1 | T1 | C | Presence of tags | full sample |  | main | ✓ |  |  |  | 0.247∗∗∗ | 0.0003 |  | Table 5, col (2), row Treat |
| T1 | C |  | Valid watches | utilitarian |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Valid watches | utilitarian |  | main | ✓ |  |  |  | -1.4 |  |  | text |
| T1 | T1 | C | Valid watches | utilitarian |  | supporting |  |  |  |  | -1.2 |  |  | text |
| T1 | C |  | Valid watches | hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row Treat |
| T1 | T1 | C | Valid watches | hedonic |  | main | ✓ |  |  |  | 0.018∗∗∗ | 0.001 |  | Table 6, col (1), row Treat |
| T1 | T1 | C | Valid watches | hedonic |  | supporting |  |  |  |  | 0.078∗∗∗ | 0.004 |  | Table 9, col (1), row Adopt |
| T1 | C |  | Valid watches | utilitarian vs hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Valid watches | utilitarian vs hedonic |  | main | ✓ |  |  |  | -0.032∗∗∗ | 0.004 |  | Table 6, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Valid watches | utilitarian vs hedonic |  | supporting |  |  |  |  | -0.151∗∗∗ | 0.019 |  | Table 9, col (1), row Adopt * Utilitarian |
| T1 | C |  | Watch duration | utilitarian |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Watch duration | utilitarian |  | main | ✓ |  |  |  | -1.9 |  |  | text |
| T1 | T1 | C | Watch duration | utilitarian |  | supporting |  |  |  |  | -8.8 |  |  | text |
| T1 | C |  | Watch duration | hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row Treat |
| T1 | T1 | C | Watch duration | hedonic |  | main | ✓ |  |  |  | 0.011∗∗∗ | 0.001 |  | Table 6, col (2), row Treat |
| T1 | T1 | C | Watch duration | hedonic |  | supporting |  |  |  |  | 0.049∗∗∗ | 0.004 |  | Table 9, col (2), row Adopt |
| T1 | C |  | Watch duration | utilitarian vs hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2), row Treat * Utilitarian |
| T1 | T1 | C | Watch duration | utilitarian vs hedonic |  | main | ✓ |  |  |  | -0.030∗∗∗ | 0.004 |  | Table 6, col (2), row Treat * Utilitarian |
| T1 | T1 | C | Watch duration | utilitarian vs hedonic |  | supporting |  |  |  |  | -0.141∗∗∗ | 0.018 |  | Table 9, col (2), row Adopt * Utilitarian |
| T1 | C |  | Valid watches | high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1), row Treat |
| T1 | T1 | C | Valid watches | high-skilled |  | main | ✓ |  |  |  | 0.004∗∗∗ | 0.002 |  | Table 7, col (1), row Treat |
| T1 | T1 | C | Valid watches | high-skilled |  | supporting |  |  |  |  | 0.019∗∗∗ | 0.007 |  | Table 10, col (1), row Adopt |
| T1 | C |  | Valid watches | low-skilled vs high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1), row Treat * LowSkill |
| T1 | T1 | C | Valid watches | low-skilled vs high-skilled |  | main | ✓ |  |  |  | 0.016∗∗∗ | 0.002 |  | Table 7, col (1), row Treat * LowSkill |
| T1 | T1 | C | Valid watches | low-skilled vs high-skilled |  | supporting |  |  |  |  | 0.065∗∗∗ | 0.008 |  | Table 10, col (1), row Adopt * LowSkill |
| T1 | C |  | Watch duration | high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2), row Treat |
| T1 | T1 | C | Watch duration | high-skilled |  | main | ✓ |  |  |  | -0.001 | 0.001 |  | Table 7, col (2), row Treat |
| T1 | T1 | C | Watch duration | high-skilled |  | supporting |  |  |  |  | -0.004 | 0.006 |  | Table 10, col (2), row Adopt |
| T1 | C |  | Watch duration | low-skilled vs high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watch duration | low-skilled vs high-skilled |  | main | ✓ |  |  |  | 0.013∗∗∗ | 0.002 |  | Table 7, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watch duration | low-skilled vs high-skilled |  | supporting |  |  |  |  | 0.054∗∗∗ | 0.007 |  | Table 10, col (2), row Adopt * LowSkill |
| T1 | C |  | Share prediction AUC | full sample |  | reference | ✓ |  | 0.823 |  |  |  |  | Table 11, col Difference, row Share |
| T1 | T1 | C | Share prediction AUC | full sample |  | main | ✓ |  | 0.848 |  | 0.026 |  | <0.01 | Table 11, col Difference, row Share |
| T1 | C |  | Like prediction AUC | full sample |  | reference | ✓ |  | 0.892 |  |  |  |  | Table 11, col Difference, row Like |
| T1 | T1 | C | Like prediction AUC | full sample |  | main | ✓ |  | 0.921 |  | 0.029 |  | <0.01 | Table 11, col Difference, row Like |
| T1 | C |  | Follow prediction AUC | full sample |  | reference | ✓ |  | 0.867 |  |  |  |  | Table 11, col Difference, row Follow |
| T1 | T1 | C | Follow prediction AUC | full sample |  | main | ✓ |  | 0.887 |  | 0.019 |  | <0.01 | Table 11, col Difference, row Follow |
| T1 | C |  | Valid watches | titled videos |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (1), row Treat |
| T1 | T1 | C | Valid watches | titled videos |  | main | ✓ |  |  |  | -0.476∗∗∗ | 0.002 |  | Table 12, col (1), row Treat |
| T1 | C |  | Watch duration | titled videos |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2), row Treat |
| T1 | T1 | C | Watch duration | titled videos |  | main | ✓ |  |  |  | -0.394∗∗∗ | 0.001 |  | Table 12, col (2), row Treat |
| T1 | C |  | Valid watches | by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (1), row Treat * Similarity |
| T1 | T1 | C | Valid watches | by textual similarity |  | main | ✓ |  |  |  | -1.026∗∗∗ | 0.003 |  | Table 13, col (1), row Treat * Similarity |
| T1 | C |  | Watch duration | by textual similarity |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (2), row Treat * Similarity |
| T1 | T1 | C | Watch duration | by textual similarity |  | main | ✓ |  |  |  | -0.852∗∗∗ | 0.002 |  | Table 13, col (2), row Treat * Similarity |
| T1 | C |  | Valid watches | titled videos with low similarity |  | reference | ✓ |  |  |  |  |  |  | Table 14, col (1), row Treat |
| T1 | T1 | C | Valid watches | titled videos with low similarity |  | main | ✓ |  |  |  | 0.153∗∗∗ | 0.002 |  | Table 14, col (1), row Treat |
| T1 | C |  | Watch duration | titled videos with low similarity |  | reference | ✓ |  |  |  |  |  |  | Table 14, col (2), row Treat |
| T1 | T1 | C | Watch duration | titled videos with low similarity |  | main | ✓ |  |  |  | 0.121∗∗∗ | 0.002 |  | Table 14, col (2), row Treat |
| T1 | C |  | Lexical density | by textual similarity |  | reference | ✓ |  | 0.509 |  |  |  |  | Table 15, col (1), row Treat * Similarity |
| T1 | T1 | C | Lexical density | by textual similarity |  | main | ✓ |  |  |  | -0.245∗∗∗ | 0.0002 |  | Table 15, col (1), row Treat * Similarity |
| T1 | C |  | Lexical variation | by textual similarity |  | reference | ✓ |  | 0.812 |  |  |  |  | Table 15, col (2), row Treat * Similarity |
| T1 | T1 | C | Lexical variation | by textual similarity |  | main | ✓ |  |  |  | -0.301∗∗∗ | 0.0002 |  | Table 15, col (2), row Treat * Similarity |
| T1 | C |  | Entropy | by textual similarity |  | reference | ✓ |  | 3.889 |  |  |  |  | Table 15, col (3), row Treat * Similarity |
| T1 | T1 | C | Entropy | by textual similarity |  | main | ✓ |  |  |  | -0.442∗∗∗ | 0.0007 |  | Table 15, col (3), row Treat * Similarity |
| T1 | C |  | Herfindahl-Hirschman Index | full sample |  | reference | ✓ |  | 0.0002 |  |  |  |  | Table 19, col (3), row 0.0003 |
| T1 | T1 | C | Herfindahl-Hirschman Index | full sample |  | main | ✓ |  | 0.0003 |  | -0.0001 |  | < 0.05 | Table 19, col (3), row 0.0003 |
| T1 | C |  | Valid watches from search recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 20, col (1), row Treat |
| T1 | T1 | C | Valid watches from search recommendations | full sample |  | main | ✓ |  |  |  | 0.003∗∗∗ | 0.0003 |  | Table 20, col (1), row Treat |
| T1 | C |  | Watch duration from search recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 20, col (2), row Treat |
| T1 | T1 | C | Watch duration from search recommendations | full sample |  | main | ✓ |  |  |  | 0.003∗∗∗ | 0.0002 |  | Table 20, col (2), row Treat |
| T1 | C |  | Valid watches from organic recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 21, col (1), row Treat |
| T1 | T1 | C | Valid watches from organic recommendations | full sample |  | main | ✓ |  |  |  | 0.015∗∗∗ | 0.001 |  | Table 21, col (1), row Treat |
| T1 | C |  | Watch duration from organic recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 21, col (2), row Treat |
| T1 | T1 | C | Watch duration from organic recommendations | full sample |  | main | ✓ |  |  |  | 0.009∗∗∗ | 0.001 |  | Table 21, col (2), row Treat |
| T1 | C |  | Number of videos | full sample |  | reference | ✓ |  | 5.24 |  |  |  |  | Table 22, col Difference, row NumVideo |
| T1 | T1 | C | Number of videos | full sample |  | main | ✓ |  | 5.246 |  | 0.006 |  | 0.66 | Table 22, col Difference, row NumVideo |
| T1 | C |  | Time gaps between videos | full sample |  | reference | ✓ |  | 51.249 |  |  |  |  | Table 22, col Difference, row TimeGap |
| T1 | T1 | C | Time gaps between videos | full sample |  | main | ✓ |  | 51.241 |  | -0.008 |  | 0.928 | Table 22, col Difference, row TimeGap |
| T1 | C |  | Watches | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (1), row Treat |
| T1 | T1 | C | Watches | full sample |  | main | ✓ |  |  |  | 0.015*** | 0.001 | <0.01 | Table 23, col (1), row Treat |
| T1 | T1 | C | Watches | full sample |  | supporting |  |  |  |  | 0.063*** | 0.004 | <0.01 | Table 25, col (1), row Adopt |
| T1 | C |  | Complete watches | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (2), row Treat |
| T1 | T1 | C | Complete watches | full sample |  | main | ✓ |  |  |  | 0.007*** | 0.001 | <0.01 | Table 23, col (2), row Treat |
| T1 | T1 | C | Complete watches | full sample |  | supporting |  |  |  |  | 0.029*** | 0.004 | <0.01 | Table 25, col (2), row Adopt |
| T1 | C |  | Likes | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (3), row Treat |
| T1 | T1 | C | Likes | full sample |  | main | ✓ |  |  |  | 0.021*** | 0.001 | <0.01 | Table 23, col (3), row Treat |
| T1 | T1 | C | Likes | full sample |  | supporting |  |  |  |  | 0.091*** | 0.004 | <0.01 | Table 25, col (3), row Adopt |
| T1 | C |  | Watches | hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (1), row Treat |
| T1 | T1 | C | Watches | hedonic |  | main | ✓ |  |  |  | 0.017*** | 0.001 | <0.01 | Table 24, col (1), row Treat |
| T1 | T1 | C | Watches | hedonic |  | supporting |  |  |  |  | 0.073*** | 0.005 | <0.01 | Table 26, col (1), row Adopt |
| T1 | C |  | Watches | utilitarian vs hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Watches | utilitarian vs hedonic |  | main | ✓ |  |  |  | -0.035*** | 0.004 | <0.01 | Table 24, col (1), row Treat * Utilitarian |
| T1 | T1 | C | Watches | utilitarian vs hedonic |  | supporting |  |  |  |  | -0.162*** | 0.02 | <0.01 | Table 26, col (1), row Adopt * Utilitarian |
| T1 | C |  | Complete watches | hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (3), row Treat |
| T1 | T1 | C | Complete watches | hedonic |  | main | ✓ |  |  |  | 0.008*** | 0.001 | <0.01 | Table 24, col (3), row Treat |
| T1 | T1 | C | Complete watches | hedonic |  | supporting |  |  |  |  | 0.033*** | 0.004 | <0.01 | Table 26, col (3), row Adopt |
| T1 | C |  | Complete watches | utilitarian vs hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (3), row Treat * Utilitarian |
| T1 | T1 | C | Complete watches | utilitarian vs hedonic |  | main | ✓ |  |  |  | -0.013*** | 0.004 | <0.01 | Table 24, col (3), row Treat * Utilitarian |
| T1 | T1 | C | Complete watches | utilitarian vs hedonic |  | supporting |  |  |  |  | -0.250*** | 0.016 | <0.01 | Table 26, col (3), row Adopt * Utilitarian |
| T1 | C |  | Likes | hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (5), row Treat |
| T1 | T1 | C | Likes | hedonic |  | main | ✓ |  |  |  | 0.025*** | 0.001 | <0.01 | Table 24, col (5), row Treat |
| T1 | T1 | C | Likes | hedonic |  | supporting |  |  |  |  | 0.107*** | 0.004 | <0.01 | Table 26, col (5), row Adopt |
| T1 | C |  | Likes | utilitarian vs hedonic |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (5), row Treat * Utilitarian |
| T1 | T1 | C | Likes | utilitarian vs hedonic |  | main | ✓ |  |  |  | -0.056*** | 0.003 | <0.01 | Table 24, col (5), row Treat * Utilitarian |
| T1 | T1 | C | Likes | utilitarian vs hedonic |  | supporting |  |  |  |  | -0.058*** | 0.018 | <0.01 | Table 26, col (5), row Adopt * Utilitarian |
| T1 | C |  | Watches | high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (2), row Treat |
| T1 | T1 | C | Watches | high-skilled |  | main | ✓ |  |  |  | -0.0003 | 0.002 |  | Table 24, col (2), row Treat |
| T1 | T1 | C | Watches | high-skilled |  | supporting |  |  |  |  | -0.0008 | 0.007 |  | Table 26, col (2), row Adopt |
| T1 | C |  | Watches | low-skilled vs high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watches | low-skilled vs high-skilled |  | main | ✓ |  |  |  | 0.022*** | 0.002 | <0.01 | Table 24, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watches | low-skilled vs high-skilled |  | supporting |  |  |  |  | 0.089*** | 0.008 | <0.01 | Table 26, col (2), row Adopt * LowSkill |
| T1 | C |  | Complete watches | high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (4), row Treat |
| T1 | T1 | C | Complete watches | high-skilled |  | main | ✓ |  |  |  | -0.001 | 0.001 |  | Table 24, col (4), row Treat |
| T1 | T1 | C | Complete watches | high-skilled |  | supporting |  |  |  |  | -0.006 | 0.006 |  | Table 26, col (4), row Adopt |
| T1 | C |  | Complete watches | low-skilled vs high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (4), row Treat * LowSkill |
| T1 | T1 | C | Complete watches | low-skilled vs high-skilled |  | main | ✓ |  |  |  | 0.010*** | 0.002 | <0.01 | Table 24, col (4), row Treat * LowSkill |
| T1 | T1 | C | Complete watches | low-skilled vs high-skilled |  | supporting |  |  |  |  | 0.052*** | 0.007 | <0.01 | Table 26, col (4), row Adopt * LowSkill |
| T1 | C |  | Likes | high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (6), row Treat |
| T1 | T1 | C | Likes | high-skilled |  | main | ✓ |  |  |  | 0.011*** | 0.001 | <0.01 | Table 24, col (6), row Treat |
| T1 | T1 | C | Likes | high-skilled |  | supporting |  |  |  |  | 0.051*** | 0.006 | <0.01 | Table 26, col (6), row Adopt |
| T1 | C |  | Likes | low-skilled vs high-skilled |  | reference | ✓ |  |  |  |  |  |  | Table 24, col (6), row Treat * LowSkill |
| T1 | T1 | C | Likes | low-skilled vs high-skilled |  | main | ✓ |  |  |  | 0.014*** | 0.002 | <0.01 | Table 24, col (6), row Treat * LowSkill |
| T1 | T1 | C | Likes | low-skilled vs high-skilled |  | supporting |  |  |  |  | 0.042*** | 0.008 | <0.01 | Table 26, col (6), row Adopt * LowSkill |
| T1 | C |  | Valid watches | high-skilled (by videos) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (1), row Treat |
| T1 | T1 | C | Valid watches | high-skilled (by videos) |  | main | ✓ |  |  |  | 0.006*** | 0.001 | <0.01 | Table 27, col (1), row Treat |
| T1 | T1 | C | Valid watches | high-skilled (by videos) |  | supporting |  |  |  |  | 0.025*** | 0.006 | <0.01 | Table 27, col (3), row Treat |
| T1 | C |  | Valid watches | low-skilled (by videos) vs high-skilled (by videos) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (1), row Treat * LowSkill |
| T1 | T1 | C | Valid watches | low-skilled (by videos) vs high-skilled (by videos) |  | main | ✓ |  |  |  | 0.009*** | 0.002 | <0.01 | Table 27, col (1), row Treat * LowSkill |
| T1 | T1 | C | Valid watches | low-skilled (by videos) vs high-skilled (by videos) |  | supporting |  |  |  |  | 0.050*** | 0.0 | <0.01 | Table 27, col (3), row Treat * LowSkill |
| T1 | C |  | Watch duration | high-skilled (by videos) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (2), row Treat |
| T1 | T1 | C | Watch duration | high-skilled (by videos) |  | main | ✓ |  |  |  | -0.0002 | 0.001 |  | Table 27, col (2), row Treat |
| T1 | T1 | C | Watch duration | high-skilled (by videos) |  | supporting |  |  |  |  | -0.0005 | 0.005 |  | Table 27, col (4), row Treat |
| T1 | C |  | Watch duration | low-skilled (by videos) vs high-skilled (by videos) |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watch duration | low-skilled (by videos) vs high-skilled (by videos) |  | main | ✓ |  |  |  | 0.009*** | 0.002 | <0.01 | Table 27, col (2), row Treat * LowSkill |
| T1 | T1 | C | Watch duration | low-skilled (by videos) vs high-skilled (by videos) |  | supporting |  |  |  |  | 0.043*** | 0.008 | <0.01 | Table 27, col (4), row Treat * LowSkill |
| T1 | C |  | Valid watches | by Levenshtein similarity |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (1), row Treat * Similarity |
| T1 | T1 | C | Valid watches | by Levenshtein similarity |  | main | ✓ |  |  |  | -1.062*** | 0.003 | <0.01 | Table 29, col (1), row Treat * Similarity |
| T1 | T1 | C | Valid watches | titled videos |  | main | ✓ |  |  |  | 0.251*** | 0.002 | <0.01 | Table 29, col (1), row Treat |
| T1 | C |  | Watch duration | by Levenshtein similarity |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (2), row Treat * Similarity |
| T1 | T1 | C | Watch duration | by Levenshtein similarity |  | main | ✓ |  |  |  | -0.880*** | 0.002 | <0.01 | Table 29, col (2), row Treat * Similarity |
| T1 | T1 | C | Watch duration | titled videos |  | main | ✓ |  |  |  | 0.208*** | 0.002 | <0.01 | Table 29, col (2), row Treat |
| T1 | C |  | Lexical density | by Levenshtein similarity |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (1), row Treat * Similarity |
| T1 | T1 | C | Lexical density | by Levenshtein similarity |  | main | ✓ |  |  |  | -0.263*** | 0.0003 | <0.01 | Table 30, col (1), row Treat * Similarity |
| T1 | C |  | Lexical density | titled videos |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (1), row Treat |
| T1 | T1 | C | Lexical density | titled videos |  | main | ✓ |  |  |  | 0.031*** | 0.0002 | <0.01 | Table 30, col (1), row Treat |
| T1 | C |  | Lexical variation | by Levenshtein similarity |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (2), row Treat * Similarity |
| T1 | T1 | C | Lexical variation | by Levenshtein similarity |  | main | ✓ |  |  |  | -0.322*** | 0.0002 | <0.01 | Table 30, col (2), row Treat * Similarity |
| T1 | C |  | Lexical variation | titled videos |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (2), row Treat |
| T1 | T1 | C | Lexical variation | titled videos |  | main | ✓ |  |  |  | 0.034*** | 0.0002 | <0.01 | Table 30, col (2), row Treat |
| T1 | C |  | Entropy | by Levenshtein similarity |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (3), row Treat * Similarity |
| T1 | T1 | C | Entropy | by Levenshtein similarity |  | main | ✓ |  |  |  | -0.464*** | 0.001 | <0.01 | Table 30, col (3), row Treat * Similarity |
| T1 | C |  | Entropy | titled videos |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (3), row Treat |
| T1 | T1 | C | Entropy | titled videos |  | main | ✓ |  |  |  | 0.030*** | 0.001 | <0.01 | Table 30, col (3), row Treat |

### Checks: 11 failing, 337 warnings

- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = 0.069 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.04 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.59 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.341 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 0.509 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.812 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 3.889 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = 5.246 does not appear in its quote
- **fail** `tasks[0].results[141]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[144]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[69]` sign_disagrees: effect_value -0.0001 has the opposite sign of mean difference 0.0001
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0003 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0003 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 10738984 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 3885089 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 3533720 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 20 of 20
- estimands: 75 in both runs, 0 only here, 0 only in r2
- estimates: 97 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data', 'online_platform_data') (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
