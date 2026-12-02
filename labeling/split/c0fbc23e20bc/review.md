# Split extraction, a trial — Generating creativity through ChatGPT: an empirical investigation in open innovation platforms (c0fbc23e20bc)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 138,510 input and 90,559 output tokens, about $1.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Publishing and discussing works | Users publish works (websites, apps, plugins) and engage in discussions about them on the Hacker News open innovation platform. | IT entrepreneurs on Hacker News | p. 2 ✓ “allows IT entrepreneurs to freely publish and engage in discussions regarding original IT creations.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Control group | data from the same period in the previous year (June 1, 2021– May 30, 2022) | users who published works during this period | 5892 | p. 6 ✓ “The control group consists of 5,892 users who published works during this period” | p. 6 ✓ “we use data from the same period in the previous year (June 1, 2021– May 30, 2022) as the control group.” |
| T1 | T1 |  |  | Treatment group | affected by the release of ChatGPT | users who published works between June 1, 2022, and May 30, 2023 | 8143 | p. 6 ✓ “while the treatment group comprises 8,143 users who published works between June 1, 2022, and May 30, 2023.” | p. 6 ✓ “while the treatment group comprises 8,143 users who published works between June 1, 2022, and May 30, 2023.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_works | number of works they publish each week | works per week | up | performance | output_count | productivity_time | worker | counting works published per user per week | p. 7 ✓ “reflecting users’ willingness to innovate, by examining the number of works they publish each week.” |
| out_smog | average SMOG score of all work descriptions | years of education | up | performance | rating | productivity_quality | output | computation of word and syntactic complexity via SMOG formula | p. 7 ✓ “calculate the average SMOG score of all work descriptions for the user per week by taking into account the number of words with multiple syllables.” |
| out_length | average length of titles and descriptions | words or characters | up | performance | other | productivity_quality | output | calculating length of textual descriptions | p. 7 ✓ “we measure innovation quality by calculating the average length of titles and descriptions.” |
| out_points | average number of upvotes received | upvotes | up | performance | other | productivity_quality | output | reader upvotes logged by the platform | p. 7 ✓ “represents the average number of upvotes received by a user each week” |
| out_novelty | novelty of works via comment text | score | up | performance | rating | productivity_quality | output | NLP dictionary search approach classifying comments into creativity and lack of creativity | p. 8 ✓ “When a comment contains more “creative” words, it is labeled as 1. Conversely, if it contains more “lack of creativity” words, it is labeled as -1. If the counts are equal, the comment is labeled as 0” |
| out_diversity | number of types to which users' weekly created works belong | types of works | up | performance |  | output_diversity | worker | count of unique themes per user's weekly output | p. 11 ✓ “measure the number of types to which users’ weekly created works belong” |
| out_increase | shift from low-tier to high-tier works | indicator | up | behaviour |  | task_shift | worker | binary indicator comparing current tier to previously most frequently published tier | p. 11 ✓ “whether users shift from developing low-tier works to high-tier works in a given week.” |
| out_firsttimer | whether user is new and posting for the first time | indicator | up | behaviour |  | adoption_usage | worker | binary indicator based on registration within one year before analysis period | p. 11 ✓ “a binary indicator signifying whether the user is new and posting on the platform for the first time.” |
| out_comments | average number of comments received per week | comments | up | behaviour |  | other | output | count of comments logged by the platform on works | p. 12 ✓ “average number of comments received per week on works can to some extent reveal the quantity of feedback collected by the user.” |
| out_authcomm | average number of comments users make on their own works | comments | up | behaviour |  | other | worker | count of author's replies to their own works | p. 12 ✓ “average number of comments users make on their own works” |
| out_authcommlen | average length of author comments | characters or words | up | behaviour |  | other | worker | calculating length of author's comment text | p. 12 ✓ “and the average length of these comments respectively.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_main_1 | T1 | T1 vs C | out_works | full sample |  | ai_vs_no_ai |  | Table 2, Fig. 2 | In publishing and discussing works, Treatment group versus Control group on number of works. | p. 9 ✓ “we observe a user’s weekly output of published works increases by 0.8% after the release of ChatGPT” |
| est_main_2 | T1 | T1 vs C | out_smog | full sample |  | ai_vs_no_ai |  | Table 2, Fig. 2 | In publishing and discussing works, Treatment group versus Control group on readability score. | p. 9 ✓ “Additionally, the readability of the works decreases by around 35%.” |
| est_main_3 | T1 | T1 vs C | out_length | full sample |  | ai_vs_no_ai |  | Table 2, Fig. 2 | In publishing and discussing works, Treatment group versus Control group on length of works. | p. 9 ✓ “users who receive the ChatGPT intervention have titles and descriptions of their published works that are approximately 44% longer” |
| est_main_4 | T1 | T1 vs C | out_novelty | full sample |  | ai_vs_no_ai |  | Table 2, Fig. 2 | In publishing and discussing works, Treatment group versus Control group on novelty score. | p. 9 ✓ “and the novelty measured through comments is higher.” |
| est_main_5 | T1 | T1 vs C | out_points | full sample |  | ai_vs_no_ai |  | Table 2, Fig. 2 | In publishing and discussing works, Treatment group versus Control group on upvotes. | p. 9 ✓ “users who are affected by ChatGPT receive more points” |
| est_trend_1 | T1 | T1 vs C | out_works | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-7). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_2 | T1 | T1 vs C | out_works | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-6). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_3 | T1 | T1 vs C | out_works | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-5). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_4 | T1 | T1 vs C | out_works | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-4). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_5 | T1 | T1 vs C | out_works | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-3). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_6 | T1 | T1 vs C | out_works | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-2). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_7 | T1 | T1 vs C | out_smog | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-7). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_8 | T1 | T1 vs C | out_smog | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-6). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_9 | T1 | T1 vs C | out_smog | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-5). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_10 | T1 | T1 vs C | out_smog | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-4). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_11 | T1 | T1 vs C | out_smog | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-3). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_12 | T1 | T1 vs C | out_smog | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-2). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_13 | T1 | T1 vs C | out_length | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-7). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_14 | T1 | T1 vs C | out_length | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-6). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_15 | T1 | T1 vs C | out_length | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-5). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_16 | T1 | T1 vs C | out_length | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-4). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_17 | T1 | T1 vs C | out_length | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-3). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_18 | T1 | T1 vs C | out_length | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-2). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_19 | T1 | T1 vs C | out_novelty | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-7). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_20 | T1 | T1 vs C | out_novelty | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-6). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_21 | T1 | T1 vs C | out_novelty | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-5). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_22 | T1 | T1 vs C | out_novelty | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-4). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_23 | T1 | T1 vs C | out_novelty | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-3). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_24 | T1 | T1 vs C | out_novelty | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-2). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_25 | T1 | T1 vs C | out_points | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-7). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_26 | T1 | T1 vs C | out_points | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-6). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_27 | T1 | T1 vs C | out_points | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-5). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_28 | T1 | T1 vs C | out_points | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-4). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_29 | T1 | T1 vs C | out_points | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-3). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_trend_30 | T1 | T1 vs C | out_points | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-2). | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| est_het_type_1 | T1 | T1 vs C | out_works | Basic |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on number of works, for Basic. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_2 | T1 | T1 vs C | out_smog | Basic |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on readability score, for Basic. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_3 | T1 | T1 vs C | out_length | Basic |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on length of works, for Basic. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_4 | T1 | T1 vs C | out_novelty | Basic |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on novelty score, for Basic. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_5 | T1 | T1 vs C | out_points | Basic |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on upvotes, for Basic. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_6 | T1 | T1 vs C | out_works | Entertainment |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on number of works, for Entertainment. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_7 | T1 | T1 vs C | out_smog | Entertainment |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on readability score, for Entertainment. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_8 | T1 | T1 vs C | out_length | Entertainment |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on length of works, for Entertainment. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_9 | T1 | T1 vs C | out_novelty | Entertainment |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on novelty score, for Entertainment. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_10 | T1 | T1 vs C | out_points | Entertainment |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on upvotes, for Entertainment. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_11 | T1 | T1 vs C | out_works | Professional |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on number of works, for Professional. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_12 | T1 | T1 vs C | out_smog | Professional |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on readability score, for Professional. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_13 | T1 | T1 vs C | out_length | Professional |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on length of works, for Professional. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_14 | T1 | T1 vs C | out_novelty | Professional |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on novelty score, for Professional. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_type_15 | T1 | T1 vs C | out_points | Professional |  | ai_vs_no_ai |  | Table 4 | In publishing and discussing works, Treatment group versus Control group on upvotes, for Professional. | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| est_het_exp_1 | T1 | T1 vs C | out_works | experienced users vs inexperienced users |  | interaction |  | Table 5 | In publishing and discussing works, Treatment group versus Control group on number of works, for experienced users vs inexperienced users. | p. 11 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| est_het_exp_2 | T1 | T1 vs C | out_smog | experienced users vs inexperienced users |  | interaction |  | Table 5 | In publishing and discussing works, Treatment group versus Control group on readability score, for experienced users vs inexperienced users. | p. 11 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| est_het_exp_3 | T1 | T1 vs C | out_length | experienced users vs inexperienced users |  | interaction |  | Table 5 | In publishing and discussing works, Treatment group versus Control group on length of works, for experienced users vs inexperienced users. | p. 11 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| est_het_exp_4 | T1 | T1 vs C | out_novelty | experienced users vs inexperienced users |  | interaction |  | Table 5 | In publishing and discussing works, Treatment group versus Control group on novelty score, for experienced users vs inexperienced users. | p. 11 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| est_het_exp_5 | T1 | T1 vs C | out_points | experienced users vs inexperienced users |  | interaction |  | Table 5 | In publishing and discussing works, Treatment group versus Control group on upvotes, for experienced users vs inexperienced users. | p. 11 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| est_mech_1 | T1 | T1 vs C | out_diversity | full sample |  | ai_vs_no_ai |  | Table 6 | In publishing and discussing works, Treatment group versus Control group on diversity of works. | p. 11 ✓ “We observe an increase in the number of users engaging in cross-tier innovation after the release of ChatGPT from Table 6.” |
| est_mech_2 | T1 | T1 vs C | out_increase | full sample |  | ai_vs_no_ai |  | Table 6 | In publishing and discussing works, Treatment group versus Control group on shift to high-tier works. | p. 11 ✓ “Additionally, there is a notable increase in the number of users moving from not developing or primarily developing low-tier works to developing high-tier works.” |
| est_mech_3 | T1 | T1 vs C | out_firsttimer | full sample |  | ai_vs_no_ai |  | Table 6 | In publishing and discussing works, Treatment group versus Control group on new user posting. | p. 12 ✓ “Furthermore, as evidenced in Table 6, the introduction of ChatGPT has led to a substantial surge in the volume of new users” |
| est_inter_1 | T1 | T1 vs C | out_comments | full sample |  | ai_vs_no_ai |  | Table 7 | In publishing and discussing works, Treatment group versus Control group on comments received. | p. 12 ✓ “From the readers’ standpoint, works influenced by ChatGPT receive significantly higher numbers of comments from other users” |
| est_inter_2 | T1 | T1 vs C | out_authcomm | full sample |  | ai_vs_no_ai |  | Table 7 | In publishing and discussing works, Treatment group versus Control group on author comments made. | p. 12 ✗ “Furthermore, there is a significant increase in the number and length of comments posted by users under the works.” |
| est_inter_3 | T1 | T1 vs C | out_authcommlen | full sample |  | ai_vs_no_ai |  | Table 7 | In publishing and discussing works, Treatment group versus Control group on length of author comments. | p. 12 ✓ “This is sufficient to illustrate that as users receive more feedback, they are also more willing to interact with other users” |

## b. The exhibits as printed

### Table 1 (p. 7) — Variable statistics

Cells found on the page: 20/20 (table_cells).

| Variable | Mean | Standard deviation | Min | Max |
|---|---|---|---|---|
| # Works | 0.025 | 0.164 | 0 | 4 |
| Smog | 4.087 | 4.325 | 2.9 | 22.2 |
| Length | 45.059 | 90.732 | 1 | 1873 |
| Points | 0.535 | 12.406 | 0 | 1859 |
| Novelty | 1.596 | 0.803 | -1.872 | 3.178 |

### Table 2 (p. 9) — The change of innovation performance

Cells found on the page: 21/21 (table_cells).

|  | Ln(1+#Works) | Ln(1 + Smog) | Ln(1 + Length) | Novelty | Ln(1 + Points) |
|---|---|---|---|---|---|
| T reat × P ost | 0.008*** | 0.353*** | 0.439*** | 0.127* | 0.015*** |
| T reat × P ost (SE) | (0.001) | (0.030) | (0.033) | (0.060) | (0.002) |
| Individual FE | YES | YES | YES | YES | YES |
| Date FE | YES | YES | YES | YES | YES |
| # Observations | 574,496 | 24,610 | 24,610 | 17,716 | 574,496 |
| R2 | 0.011 | 0.497 | 0.823 | 0.598 | 0.013 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Table 3 (p. 10) — Parallel trend test for innovation performance

Cells found on the page: 60/60 (table_cells).

|  | Ln(1+#Works) | Ln(1 + Smog) | Ln(1 + Length) | Novelty | Ln(1 + Points) |
|---|---|---|---|---|---|
| Pre (-7) | -0.003 | -0.326 | -0.455 | -0.040 | -0.006 |
| Pre (-7) (SE) | (0.002) | (0.179) | (0.237) | (0.137) | (0.005) |
| Pre (-6) | -0.001 | -0.030 | 0.013 | 0.240 | -0.006 |
| Pre (-6) (SE) | (0.002) | (0.189) | (0.202) | (0.188) | (0.008) |
| Pre (-5) | 0.001 | 0.420 | 0.431 | -0.145 | 0.009 |
| Pre (-5) (SE) | (0.003) | (0.283) | (0.233) | (0.189) | (0.008) |
| Pre (-4) | 0.002 | -0.119 | -0.192 | 0.161 | 0.002 |
| Pre (-4) (SE) | (0.002) | (0.193) | (0.211) | (0.195) | (0.008) |
| Pre (-3) | -0.002 | 0.045 | -0.105 | 0.016 | -0.009 |
| Pre (-3) (SE) | (0.003) | (0.175) | (0.192) | (0.191) | (0.009) |
| Pre (-2) | 0.003 | 0.105 | -0.115 | -0.168 | 0.010 |
| Pre (-2) (SE) | (0.003) | (0.182) | (0.203) | (0.180) | (0.008) |
| Pre (-1) | baseline |  |  |  |  |
| Individual FE | YES | YES | YES | YES | YES |
| Date FE | YES | YES | YES | YES | YES |
| #observations | 574,496 | 24,610 | 24,610 | 17,716 | 574,496 |
| R2 | 0.011 | 0.499 | 0.824 | 0.598 | 0.013 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Table 4 (p. 10) — Heterogeneous effects of ChatGPT across innovation types

Cells found on the page: 41/41 (table_cells).

|  | Basic | Entertainment | Professional |
|---|---|---|---|
| Ln(1+# Works) | 0.004*** | 0.008*** | 0.010*** |
| Ln(1+# Works) (SE) | (0.001) | (0.001) | (0.001) |
| Ln(1 + Smog) | 0.284*** | 0.398*** | 0.402*** |
| Ln(1 + Smog) (SE) | (0.044) | (0.050) | (0.066) |
| Ln(1 + Length) | 0.357*** | 0.480*** | 0.492*** |
| Ln(1 + Length) (SE) | (0.048) | (0.057) | (0.073) |
| Novelty | 0.092 | 0.093 | 0.223* |
| Novelty (SE) | (0.096) | (0.107) | (0.101) |
| Ln(1 + Points) | 0.007* | 0.018*** | 0.017*** |
| Ln(1 + Points) (SE) | (0.003) | (0.003) | (0.003) |
| # Observations | 211,796 | 282,256 | 134,888 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Table 5 (p. 11) — Heterogeneous effects of ChatGPT on user experience

Cells found on the page: 21/21 (table_cells).

|  | Ln(1+#Works) | Ln(1 + Smog) | Ln(1 + Length) | Novelty | Ln(1 + Points) |
|---|---|---|---|---|---|
| Treat×post×group | -0.722*** | -0.248*** | -0.353*** | -0.569*** | -1.976*** |
| Treat×post×group (SE) | (0.007) | (0.074) | (0.084) | (0.086) | (0.062) |
| Individual FE | YES | YES | YES | YES | YES |
| Date FE | YES | YES | YES | YES | YES |
| # Observations | 574,496 | 24,610 | 24,610 | 17,716 | 574,496 |
| R2 | 0.318 | 0.499 | 0.824 | 0.600 | 0.191 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Table 6 (p. 11) — Mechanism analysis of innovation threshold

Cells found on the page: 13/13 (table_cells).

|  | Diversity | Increase | FirstTimer |
|---|---|---|---|
| T reat × P ost | 0.011*** | 0.008*** | 0.001*** |
| T reat × P ost (SE) | (0.001) | (0.001) | (0.000) |
| Individual FE | YES | YES | YES |
| Date FE | YES | YES | YES |
| # Observations | 574,496 | 574,496 | 574,496 |
| R2 | 0.011 | 0.002 | 0.015 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Table 7 (p. 12) — The change of interaction performance

Cells found on the page: 13/13 (table_cells).

|  | Ln(1+#Comments) | Ln(1+#AuthComm) | Ln(1 + Auth-CommLen) |
|---|---|---|---|
| Treat×post | 0.005*** | 0.004*** | 0.468** |
| Treat×post (SE) | (0.001) | (0.001) | (0.153) |
| Individual FE | YES | YES | YES |
| Date FE | YES | YES | YES |
| #Observations | 574,496 | 574,496 | 16,899 |
| R2 | 0.022 | 0.019 | 0.595 |

*Notes:* Clustered (Individual) standard−errors in parentheses; FE: fixed effects
Signif. Codes: ***: 0.001, **: 0.01, *: 0.05

### Fig. 1 (p. 7) — Components of a work

A screenshot of an interface component showcasing an innovation on a platform.

### Fig. 2 (p. 8) — Model-free evidences

Multiple distribution line charts depicting before and after ChatGPT release.

### Numbers stated in the text

- p. 7 ✓ “This dataset encompasses a total of 14,625 works, associated with 11,048 distinct users (Only 3861 users registered during the observation period, indicating that the majority of users are existing members of the platform.), and includes 115,035 comments.” — Sample sizes of works, users, and comments in the dataset
- p. 9 ✓ “Firstly, we observe a user’s weekly output of published works increases by 0.8% after the release of ChatGPT suggesting a significant increase in the number of works published by users.” — Effect of ChatGPT release on weekly output of published works
- p. 9 ✓ “From the perspective of authors, users who receive the ChatGPT intervention have titles and descriptions of their published works that are approximately 44% longer compared to those who don’t receive the intervention.” — Effect of ChatGPT intervention on the length of work titles and descriptions
- p. 9 ✓ “Additionally, the readability of the works decreases by around 35%.” — Effect of ChatGPT on the readability of works

## c. The estimates mapped to the estimands

### est_main_1 — In publishing and discussing works, Treatment group versus Control group on number of works.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_main_1_t2 | main | Table 2, col Ln(1+#Works), row T reat × P ost | Difference-in-differences, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | 0.008*** | 0.008 | difference_in_differences | log_points | 0.001 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008***” | p. 9 ✓ “Firstly, we observe a user’s weekly output of published works increases by 0.8% after the release of ChatGPT suggesting a significant increase in the number of works published by users.” |

*Why est_main_1_t2 is the main estimate:* Primary result presented in the main text and table.

### est_main_2 — In publishing and discussing works, Treatment group versus Control group on readability score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_main_2_t2 | main | Table 2, col Ln(1 + Smog), row T reat × P ost | Difference-in-differences, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | 0.353*** | 0.353 | difference_in_differences | log_points | 0.03 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.353***” | p. 9 ✓ “Additionally, the readability of the works decreases by around 35%.” |

*Why est_main_2_t2 is the main estimate:* Primary result presented in the main text and table.

### est_main_3 — In publishing and discussing works, Treatment group versus Control group on length of works.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_main_3_t2 | main | Table 2, col Ln(1 + Length), row T reat × P ost | Difference-in-differences, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | 0.439*** | 0.439 | difference_in_differences | log_points | 0.033 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.439***” | p. 9 ✓ “From the perspective of authors, users who receive the ChatGPT intervention have titles and descriptions of their published works that are approximately 44% longer compared to those who don’t receive the intervention.” |

*Why est_main_3_t2 is the main estimate:* Primary result presented in the main text and table.

### est_main_4 — In publishing and discussing works, Treatment group versus Control group on novelty score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_main_4_t2 | main | Table 2, col Novelty, row T reat × P ost | Difference-in-differences, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | 0.127* | 0.127 | difference_in_differences | score | 0.06 |  |  | * |  | Individual | p. 9 ✓ “T reat × P ost \| 0.127*” |  |

*Why est_main_4_t2 is the main estimate:* Primary result presented in the main text and table.

### est_main_5 — In publishing and discussing works, Treatment group versus Control group on upvotes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_main_5_t2 | main | Table 2, col Ln(1 + Points), row T reat × P ost | Difference-in-differences, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | 0.015*** | 0.015 | difference_in_differences | log_points | 0.002 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.015***” |  |

*Why est_main_5_t2 is the main estimate:* Primary result presented in the main text and table.

### est_trend_1 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-7).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_1_t3 | main | Table 3, col Ln(1+#Works), row Pre (-7) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | -0.003 | -0.003 | difference_in_differences | log_points | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003” |  |

*Why est_trend_1_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_2 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_2_t3 | main | Table 3, col Ln(1+#Works), row Pre (-6) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | -0.001 | -0.001 | difference_in_differences | log_points | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001” |  |

*Why est_trend_2_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_3 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-5).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_3_t3 | main | Table 3, col Ln(1+#Works), row Pre (-5) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | 0.001 | 0.001 | difference_in_differences | log_points | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001” |  |

*Why est_trend_3_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_4 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-4).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_4_t3 | main | Table 3, col Ln(1+#Works), row Pre (-4) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | 0.002 | 0.002 | difference_in_differences | log_points | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002” |  |

*Why est_trend_4_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_5 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_5_t3 | main | Table 3, col Ln(1+#Works), row Pre (-3) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | -0.002 | -0.002 | difference_in_differences | log_points | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002” |  |

*Why est_trend_5_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_6 — In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_6_t3 | main | Table 3, col Ln(1+#Works), row Pre (-2) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.025 | 0.164 |  |  |  | 574496 | 0.003 | 0.003 | difference_in_differences | log_points | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003” |  |

*Why est_trend_6_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_7 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-7).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_7_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-7) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | -0.326 | -0.326 | difference_in_differences | log_points | 0.179 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.326” |  |

*Why est_trend_7_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_8 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_8_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-6) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | -0.030 | -0.03 | difference_in_differences | log_points | 0.189 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.030” |  |

*Why est_trend_8_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_9 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-5).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_9_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-5) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | 0.420 | 0.42 | difference_in_differences | log_points | 0.283 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.420” |  |

*Why est_trend_9_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_10 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-4).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_10_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-4) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | -0.119 | -0.119 | difference_in_differences | log_points | 0.193 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| -0.119” |  |

*Why est_trend_10_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_11 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_11_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-3) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | 0.045 | 0.045 | difference_in_differences | log_points | 0.175 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| 0.045” |  |

*Why est_trend_11_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_12 — In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_12_t3 | main | Table 3, col Ln(1 + Smog), row Pre (-2) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 4.087 | 4.325 |  |  |  | 24610 | 0.105 | 0.105 | difference_in_differences | log_points | 0.182 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.105” |  |

*Why est_trend_12_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_13 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-7).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_13_t3 | main | Table 3, col Ln(1 + Length), row Pre (-7) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | -0.455 | -0.455 | difference_in_differences | log_points | 0.237 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.455” |  |

*Why est_trend_13_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_14 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_14_t3 | main | Table 3, col Ln(1 + Length), row Pre (-6) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | 0.013 | 0.013 | difference_in_differences | log_points | 0.202 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| 0.013” |  |

*Why est_trend_14_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_15 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-5).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_15_t3 | main | Table 3, col Ln(1 + Length), row Pre (-5) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | 0.431 | 0.431 | difference_in_differences | log_points | 0.233 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.431” |  |

*Why est_trend_15_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_16 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-4).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_16_t3 | main | Table 3, col Ln(1 + Length), row Pre (-4) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | -0.192 | -0.192 | difference_in_differences | log_points | 0.211 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| -0.192” |  |

*Why est_trend_16_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_17 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_17_t3 | main | Table 3, col Ln(1 + Length), row Pre (-3) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | -0.105 | -0.105 | difference_in_differences | log_points | 0.192 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.105” |  |

*Why est_trend_17_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_18 — In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_18_t3 | main | Table 3, col Ln(1 + Length), row Pre (-2) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 45.059 | 90.732 |  |  |  | 24610 | -0.115 | -0.115 | difference_in_differences | log_points | 0.203 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| -0.115” |  |

*Why est_trend_18_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_19 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-7).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_19_t3 | main | Table 3, col Novelty, row Pre (-7) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | -0.040 | -0.04 | difference_in_differences | score | 0.137 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.040” |  |

*Why est_trend_19_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_20 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_20_t3 | main | Table 3, col Novelty, row Pre (-6) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | 0.240 | 0.24 | difference_in_differences | score | 0.188 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| 0.240” |  |

*Why est_trend_20_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_21 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-5).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_21_t3 | main | Table 3, col Novelty, row Pre (-5) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | -0.145 | -0.145 | difference_in_differences | score | 0.189 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| -0.145” |  |

*Why est_trend_21_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_22 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-4).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_22_t3 | main | Table 3, col Novelty, row Pre (-4) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | 0.161 | 0.161 | difference_in_differences | score | 0.195 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.161” |  |

*Why est_trend_22_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_23 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_23_t3 | main | Table 3, col Novelty, row Pre (-3) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | 0.016 | 0.016 | difference_in_differences | score | 0.191 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| 0.016” |  |

*Why est_trend_23_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_24 — In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_24_t3 | main | Table 3, col Novelty, row Pre (-2) | Relative time model, leads and lags of DID, individual and date FE |  | 1.596 | 0.803 |  |  |  | 17716 | -0.168 | -0.168 | difference_in_differences | score | 0.18 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| -0.168” |  |

*Why est_trend_24_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_25 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-7).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_25_t3 | main | Table 3, col Ln(1 + Points), row Pre (-7) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | -0.006 | -0.006 | difference_in_differences | log_points | 0.005 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.006” |  |

*Why est_trend_25_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_26 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_26_t3 | main | Table 3, col Ln(1 + Points), row Pre (-6) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | -0.006 | -0.006 | difference_in_differences | log_points | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.006” |  |

*Why est_trend_26_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_27 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-5).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_27_t3 | main | Table 3, col Ln(1 + Points), row Pre (-5) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | 0.009 | 0.009 | difference_in_differences | log_points | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.009” |  |

*Why est_trend_27_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_28 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-4).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_28_t3 | main | Table 3, col Ln(1 + Points), row Pre (-4) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | 0.002 | 0.002 | difference_in_differences | log_points | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002” |  |

*Why est_trend_28_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_29 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_29_t3 | main | Table 3, col Ln(1 + Points), row Pre (-3) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | -0.009 | -0.009 | difference_in_differences | log_points | 0.009 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.009” |  |

*Why est_trend_29_t3 is the main estimate:* Parallel trends assumption test.

### est_trend_30 — In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-2).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trend_30_t3 | main | Table 3, col Ln(1 + Points), row Pre (-2) | Relative time model, leads and lags of DID, individual and date FE, dependent variable is Ln(1+y) |  | 0.535 | 12.406 |  |  |  | 574496 | 0.010 | 0.01 | difference_in_differences | log_points | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.010” |  |

*Why est_trend_30_t3 is the main estimate:* Parallel trends assumption test.

### est_het_type_1 — In publishing and discussing works, Treatment group versus Control group on number of works, for Basic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_1_t4 | main | Table 4, col Basic, row Ln(1+# Works) | Difference-in-differences on Basic subgroup, individual and date FE, dependent variable is Ln(1+y) |  |  |  |  |  |  | 211796 | 0.004*** | 0.004 | difference_in_differences | log_points | 0.001 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004***” |  |

*Why est_het_type_1_t4 is the main estimate:* Heterogeneity analysis by innovation type.

### est_het_type_2 — In publishing and discussing works, Treatment group versus Control group on readability score, for Basic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_2_t4 | main | Table 4, col Basic, row Ln(1 + Smog) | Difference-in-differences on Basic subgroup, individual and date FE, dependent variable is Ln(1+y) |  |  |  |  |  |  | 211796 | 0.284*** | 0.284 | difference_in_differences | log_points | 0.044 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284***” |  |

*Why est_het_type_2_t4 is the main estimate:* Heterogeneity analysis by innovation type.

### est_het_type_3 — In publishing and discussing works, Treatment group versus Control group on length of works, for Basic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_3_t4 | main | Table 4, col Basic, row Ln(1 + Length) | Difference-in-differences on Basic subgroup, individual and date FE, dependent variable is Ln(1+y) |  |  |  |  |  |  | 211796 | 0.357*** | 0.357 | difference_in_differences | log_points | 0.048 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357***” |  |

*Why est_het_type_3_t4 is the main estimate:* Heterogeneity analysis by innovation type.

### est_het_type_4 — In publishing and discussing works, Treatment group versus Control group on novelty score, for Basic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_4_t4 | main | Table 4, col Basic, row Novelty | Difference-in-differences on Basic subgroup, individual and date FE |  |  |  |  |  |  | 211796 | 0.092 | 0.092 | difference_in_differences | score | 0.096 |  |  |  |  | Individual | p. 10 ✓ “Novelty \| 0.092” |  |

*Why est_het_type_4_t4 is the main estimate:* Heterogeneity analysis by innovation type.

### est_het_type_5 — In publishing and discussing works, Treatment group versus Control group on upvotes, for Basic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_5_t4 | main | Table 4, col Basic, row Ln(1 + Points) | Difference-in-differences on Basic subgroup, individual and date FE, dependent variable is Ln(1+y) |  |  |  |  |  |  | 211796 | 0.007* | 0.007 | difference_in_differences | log_points | 0.003 |  |  | * |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007*” |  |

*Why est_het_type_5_t4 is the main estimate:* Heterogeneity analysis by innovation type.

### est_het_type_6 — In publishing and discussing works, Treatment group versus Control group on number of works, for Entertainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_6_1 | main | Table 4, col Entertainment, row Ln(1+# Works) | Difference-in-differences with individual and date fixed effects, Entertainment sample. |  | 0.025 |  |  |  |  | 282256 | 0.008*** | 0.008 | difference_in_differences | log_points | 0.001 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004*** \| 0.008*** \| 0.010***” |  |

*Why est_het_type_6_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_7 — In publishing and discussing works, Treatment group versus Control group on readability score, for Entertainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_7_1 | main | Table 4, col Entertainment, row Ln(1 + Smog) | Difference-in-differences with individual and date fixed effects, Entertainment sample. |  | 4.087 |  |  |  |  | 282256 | 0.398*** | 0.398 | difference_in_differences | log_points | 0.05 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284*** \| 0.398*** \| 0.402***” |  |

*Why est_het_type_7_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_8 — In publishing and discussing works, Treatment group versus Control group on length of works, for Entertainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_8_1 | main | Table 4, col Entertainment, row Ln(1 + Length) | Difference-in-differences with individual and date fixed effects, Entertainment sample. |  | 45.059 |  |  |  |  | 282256 | 0.480*** | 0.48 | difference_in_differences | log_points | 0.057 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357*** \| 0.480*** \| 0.492***” |  |

*Why est_het_type_8_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_9 — In publishing and discussing works, Treatment group versus Control group on novelty score, for Entertainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_9_1 | main | Table 4, col Entertainment, row Novelty | Difference-in-differences with individual and date fixed effects, Entertainment sample. |  | 1.596 |  |  |  |  | 282256 | 0.093 | 0.093 | difference_in_differences | outcome_units | 0.107 |  |  |  |  | Individual | p. 10 ✓ “Novelty \| 0.092 \| 0.093 \| 0.223*” |  |

*Why est_het_type_9_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_10 — In publishing and discussing works, Treatment group versus Control group on upvotes, for Entertainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_10_1 | main | Table 4, col Entertainment, row Ln(1 + Points) | Difference-in-differences with individual and date fixed effects, Entertainment sample. |  | 0.535 |  |  |  |  | 282256 | 0.018*** | 0.018 | difference_in_differences | log_points | 0.003 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007* \| 0.018*** \| 0.017***” |  |

*Why est_het_type_10_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_11 — In publishing and discussing works, Treatment group versus Control group on number of works, for Professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_11_1 | main | Table 4, col Professional, row Ln(1+# Works) | Difference-in-differences with individual and date fixed effects, Professional sample. |  | 0.025 |  |  |  |  | 134888 | 0.010*** | 0.01 | difference_in_differences | log_points | 0.001 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004*** \| 0.008*** \| 0.010***” |  |

*Why est_het_type_11_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_12 — In publishing and discussing works, Treatment group versus Control group on readability score, for Professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_12_1 | main | Table 4, col Professional, row Ln(1 + Smog) | Difference-in-differences with individual and date fixed effects, Professional sample. |  | 4.087 |  |  |  |  | 134888 | 0.402*** | 0.402 | difference_in_differences | log_points | 0.066 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284*** \| 0.398*** \| 0.402***” |  |

*Why est_het_type_12_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_13 — In publishing and discussing works, Treatment group versus Control group on length of works, for Professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_13_1 | main | Table 4, col Professional, row Ln(1 + Length) | Difference-in-differences with individual and date fixed effects, Professional sample. |  | 45.059 |  |  |  |  | 134888 | 0.492*** | 0.492 | difference_in_differences | log_points | 0.073 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357*** \| 0.480*** \| 0.492***” |  |

*Why est_het_type_13_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_14 — In publishing and discussing works, Treatment group versus Control group on novelty score, for Professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_14_1 | main | Table 4, col Professional, row Novelty | Difference-in-differences with individual and date fixed effects, Professional sample. |  | 1.596 |  |  |  |  | 134888 | 0.223* | 0.223 | difference_in_differences | outcome_units | 0.101 |  |  | <0.05 |  | Individual | p. 10 ✓ “Novelty \| 0.092 \| 0.093 \| 0.223*” |  |

*Why est_het_type_14_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_type_15 — In publishing and discussing works, Treatment group versus Control group on upvotes, for Professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_type_15_1 | main | Table 4, col Professional, row Ln(1 + Points) | Difference-in-differences with individual and date fixed effects, Professional sample. |  | 0.535 |  |  |  |  | 134888 | 0.017*** | 0.017 | difference_in_differences | log_points | 0.003 |  |  | <0.001 |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007* \| 0.018*** \| 0.017***” |  |

*Why est_het_type_15_1 is the main estimate:* Main subgroup analysis estimate for this innovation type.

### est_het_exp_1 — In publishing and discussing works, Treatment group versus Control group on number of works, for experienced users vs inexperienced users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_exp_1_1 | main | Table 5, col Ln(1+#Works), row Treat×post×group | Difference-in-differences-in-differences (DDD) with individual and date fixed effects. |  | 0.025 |  |  |  |  | 574496 | -0.722*** | -0.722 | difference_in_differences | log_points | 0.007 |  |  | <0.001 |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_het_exp_1_1 is the main estimate:* Main estimate of interaction effect with user experience.

### est_het_exp_2 — In publishing and discussing works, Treatment group versus Control group on readability score, for experienced users vs inexperienced users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_exp_2_1 | main | Table 5, col Ln(1 + Smog), row Treat×post×group | Difference-in-differences-in-differences (DDD) with individual and date fixed effects. |  | 4.087 |  |  |  |  | 24610 | -0.248*** | -0.248 | difference_in_differences | log_points | 0.074 |  |  | <0.001 |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_het_exp_2_1 is the main estimate:* Main estimate of interaction effect with user experience.

### est_het_exp_3 — In publishing and discussing works, Treatment group versus Control group on length of works, for experienced users vs inexperienced users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_exp_3_1 | main | Table 5, col Ln(1 + Length), row Treat×post×group | Difference-in-differences-in-differences (DDD) with individual and date fixed effects. |  | 45.059 |  |  |  |  | 24610 | -0.353*** | -0.353 | difference_in_differences | log_points | 0.084 |  |  | <0.001 |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_het_exp_3_1 is the main estimate:* Main estimate of interaction effect with user experience.

### est_het_exp_4 — In publishing and discussing works, Treatment group versus Control group on novelty score, for experienced users vs inexperienced users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_exp_4_1 | main | Table 5, col Novelty, row Treat×post×group | Difference-in-differences-in-differences (DDD) with individual and date fixed effects. |  | 1.596 |  |  |  |  | 17716 | -0.569*** | -0.569 | difference_in_differences | outcome_units | 0.086 |  |  | <0.001 |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_het_exp_4_1 is the main estimate:* Main estimate of interaction effect with user experience.

### est_het_exp_5 — In publishing and discussing works, Treatment group versus Control group on upvotes, for experienced users vs inexperienced users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_het_exp_5_1 | main | Table 5, col Ln(1 + Points), row Treat×post×group | Difference-in-differences-in-differences (DDD) with individual and date fixed effects. |  | 0.535 |  |  |  |  | 574496 | -1.976*** | -1.976 | difference_in_differences | log_points | 0.062 |  |  | <0.001 |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_het_exp_5_1 is the main estimate:* Main estimate of interaction effect with user experience.

### est_mech_1 — In publishing and discussing works, Treatment group versus Control group on diversity of works.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mech_1_1 | main | Table 6, col Diversity, row T reat × P ost | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 574496 | 0.011*** | 0.011 | difference_in_differences | outcome_units | 0.001 |  |  | <0.001 |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_mech_1_1 is the main estimate:* Main mechanism analysis estimate.

### est_mech_2 — In publishing and discussing works, Treatment group versus Control group on shift to high-tier works.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mech_2_1 | main | Table 6, col Increase, row T reat × P ost | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 574496 | 0.008*** | 0.008 | difference_in_differences | outcome_units | 0.001 |  |  | <0.001 |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_mech_2_1 is the main estimate:* Main mechanism analysis estimate.

### est_mech_3 — In publishing and discussing works, Treatment group versus Control group on new user posting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mech_3_1 | main | Table 6, col FirstTimer, row T reat × P ost | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 574496 | 0.001*** | 0.001 | difference_in_differences | outcome_units | 0.0 |  |  | <0.001 |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_mech_3_1 is the main estimate:* Main mechanism analysis estimate.

### est_inter_1 — In publishing and discussing works, Treatment group versus Control group on comments received.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inter_1_1 | main | Table 7, col Ln(1+#Comments), row Treat×post | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 574496 | 0.005*** | 0.005 | difference_in_differences | log_points | 0.001 |  |  | <0.001 |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_inter_1_1 is the main estimate:* Main interaction performance estimate.

### est_inter_2 — In publishing and discussing works, Treatment group versus Control group on author comments made.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inter_2_1 | main | Table 7, col Ln(1+#AuthComm), row Treat×post | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 574496 | 0.004*** | 0.004 | difference_in_differences | log_points | 0.001 |  |  | <0.001 |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_inter_2_1 is the main estimate:* Main interaction performance estimate.

### est_inter_3 — In publishing and discussing works, Treatment group versus Control group on length of author comments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inter_3_1 | main | Table 7, col Ln(1 + Auth-CommLen), row Treat×post | Difference-in-differences with individual and date fixed effects. |  |  |  |  |  |  | 16899 | 0.468** | 0.468 | difference_in_differences | log_points | 0.153 |  |  | <0.01 |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_inter_3_1 is the main estimate:* Main interaction performance estimate.

*Pass c was asked in 2 request(s) of 40, 21 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 7 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["online_platform_data"] (p. 7 ✓) |
| period_start_year | 2021 (p. 7 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 7 ✓) |
| period_end_month | 5 |
| sample_size | 11048 (p. 7 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 11 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes natural activity on Hacker News before and after the release of ChatGPT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Publishing and discussing works" |
| task_label | null (p. 2 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "The study observes natural activity on Hacker News, which constitutes general work across a period of time, rather than a single assigned task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "users who published works during this period" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 5892 (p. 6 ✓) |
| arm_description | "data from the same period in the previous year (June 1, 2021– May 30, 2022)" (p. 6 ✓) |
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
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "users who published works between June 1, 2022, and May 30, 2023." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 8143 (p. 6 ✓) |
| arm_description | "affected by the release of ChatGPT" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 122 result row(s) (61 reference-arm rows, 122 marked main). Quotes found: 229/229.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | number of works they publish each week | full sample |  | reference | ✓ |  |  | 0.164 |  |  |  | Table 2, col Ln(1+#Works), row T reat × P ost |
| T1 | T1 | C | number of works they publish each week | full sample |  | main | ✓ |  |  |  | 0.008*** | 0.001 | *** | Table 2, col Ln(1+#Works), row T reat × P ost |
| T1 | C |  | average SMOG score of all work descriptions | full sample |  | reference | ✓ |  |  | 4.325 |  |  |  | Table 2, col Ln(1 + Smog), row T reat × P ost |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample |  | main | ✓ |  |  |  | 0.353*** | 0.03 | *** | Table 2, col Ln(1 + Smog), row T reat × P ost |
| T1 | C |  | average length of titles and descriptions | full sample |  | reference | ✓ |  |  | 90.732 |  |  |  | Table 2, col Ln(1 + Length), row T reat × P ost |
| T1 | T1 | C | average length of titles and descriptions | full sample |  | main | ✓ |  |  |  | 0.439*** | 0.033 | *** | Table 2, col Ln(1 + Length), row T reat × P ost |
| T1 | C |  | novelty of works via comment text | full sample |  | reference | ✓ |  |  | 0.803 |  |  |  | Table 2, col Novelty, row T reat × P ost |
| T1 | T1 | C | novelty of works via comment text | full sample |  | main | ✓ |  |  |  | 0.127* | 0.06 | * | Table 2, col Novelty, row T reat × P ost |
| T1 | C |  | average number of upvotes received | full sample |  | reference | ✓ |  |  | 12.406 |  |  |  | Table 2, col Ln(1 + Points), row T reat × P ost |
| T1 | T1 | C | average number of upvotes received | full sample |  | main | ✓ |  |  |  | 0.015*** | 0.002 | *** | Table 2, col Ln(1 + Points), row T reat × P ost |
| T1 | C |  | number of works they publish each week | full sample | Pre (-7) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-7) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-7) | main | ✓ |  |  |  | -0.003 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-7) |
| T1 | C |  | number of works they publish each week | full sample | Pre (-6) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-6) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-6) | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-6) |
| T1 | C |  | number of works they publish each week | full sample | Pre (-5) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-5) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-5) | main | ✓ |  |  |  | 0.001 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-5) |
| T1 | C |  | number of works they publish each week | full sample | Pre (-4) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-4) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-4) | main | ✓ |  |  |  | 0.002 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-4) |
| T1 | C |  | number of works they publish each week | full sample | Pre (-3) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-3) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-3) | main | ✓ |  |  |  | -0.002 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-3) |
| T1 | C |  | number of works they publish each week | full sample | Pre (-2) | reference | ✓ |  |  | 0.164 |  |  |  | Table 3, col Ln(1+#Works), row Pre (-2) |
| T1 | T1 | C | number of works they publish each week | full sample | Pre (-2) | main | ✓ |  |  |  | 0.003 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-2) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-7) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-7) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-7) | main | ✓ |  |  |  | -0.326 | 0.179 |  | Table 3, col Ln(1 + Smog), row Pre (-7) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-6) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-6) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-6) | main | ✓ |  |  |  | -0.030 | 0.189 |  | Table 3, col Ln(1 + Smog), row Pre (-6) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-5) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-5) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-5) | main | ✓ |  |  |  | 0.420 | 0.283 |  | Table 3, col Ln(1 + Smog), row Pre (-5) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-4) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-4) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-4) | main | ✓ |  |  |  | -0.119 | 0.193 |  | Table 3, col Ln(1 + Smog), row Pre (-4) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-3) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-3) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-3) | main | ✓ |  |  |  | 0.045 | 0.175 |  | Table 3, col Ln(1 + Smog), row Pre (-3) |
| T1 | C |  | average SMOG score of all work descriptions | full sample | Pre (-2) | reference | ✓ |  |  | 4.325 |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-2) |
| T1 | T1 | C | average SMOG score of all work descriptions | full sample | Pre (-2) | main | ✓ |  |  |  | 0.105 | 0.182 |  | Table 3, col Ln(1 + Smog), row Pre (-2) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-7) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-7) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-7) | main | ✓ |  |  |  | -0.455 | 0.237 |  | Table 3, col Ln(1 + Length), row Pre (-7) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-6) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-6) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-6) | main | ✓ |  |  |  | 0.013 | 0.202 |  | Table 3, col Ln(1 + Length), row Pre (-6) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-5) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-5) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-5) | main | ✓ |  |  |  | 0.431 | 0.233 |  | Table 3, col Ln(1 + Length), row Pre (-5) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-4) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-4) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-4) | main | ✓ |  |  |  | -0.192 | 0.211 |  | Table 3, col Ln(1 + Length), row Pre (-4) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-3) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-3) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-3) | main | ✓ |  |  |  | -0.105 | 0.192 |  | Table 3, col Ln(1 + Length), row Pre (-3) |
| T1 | C |  | average length of titles and descriptions | full sample | Pre (-2) | reference | ✓ |  |  | 90.732 |  |  |  | Table 3, col Ln(1 + Length), row Pre (-2) |
| T1 | T1 | C | average length of titles and descriptions | full sample | Pre (-2) | main | ✓ |  |  |  | -0.115 | 0.203 |  | Table 3, col Ln(1 + Length), row Pre (-2) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-7) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-7) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-7) | main | ✓ |  |  |  | -0.040 | 0.137 |  | Table 3, col Novelty, row Pre (-7) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-6) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-6) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-6) | main | ✓ |  |  |  | 0.240 | 0.188 |  | Table 3, col Novelty, row Pre (-6) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-5) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-5) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-5) | main | ✓ |  |  |  | -0.145 | 0.189 |  | Table 3, col Novelty, row Pre (-5) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-4) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-4) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-4) | main | ✓ |  |  |  | 0.161 | 0.195 |  | Table 3, col Novelty, row Pre (-4) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-3) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-3) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-3) | main | ✓ |  |  |  | 0.016 | 0.191 |  | Table 3, col Novelty, row Pre (-3) |
| T1 | C |  | novelty of works via comment text | full sample | Pre (-2) | reference | ✓ |  |  | 0.803 |  |  |  | Table 3, col Novelty, row Pre (-2) |
| T1 | T1 | C | novelty of works via comment text | full sample | Pre (-2) | main | ✓ |  |  |  | -0.168 | 0.18 |  | Table 3, col Novelty, row Pre (-2) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-7) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-7) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-7) | main | ✓ |  |  |  | -0.006 | 0.005 |  | Table 3, col Ln(1 + Points), row Pre (-7) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-6) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-6) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-6) | main | ✓ |  |  |  | -0.006 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-6) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-5) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-5) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-5) | main | ✓ |  |  |  | 0.009 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-5) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-4) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-4) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-4) | main | ✓ |  |  |  | 0.002 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-4) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-3) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-3) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-3) | main | ✓ |  |  |  | -0.009 | 0.009 |  | Table 3, col Ln(1 + Points), row Pre (-3) |
| T1 | C |  | average number of upvotes received | full sample | Pre (-2) | reference | ✓ |  |  | 12.406 |  |  |  | Table 3, col Ln(1 + Points), row Pre (-2) |
| T1 | T1 | C | average number of upvotes received | full sample | Pre (-2) | main | ✓ |  |  |  | 0.010 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-2) |
| T1 | C |  | number of works they publish each week | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1+# Works) |
| T1 | T1 | C | number of works they publish each week | Basic |  | main | ✓ |  |  |  | 0.004*** | 0.001 | *** | Table 4, col Basic, row Ln(1+# Works) |
| T1 | C |  | average SMOG score of all work descriptions | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Smog) |
| T1 | T1 | C | average SMOG score of all work descriptions | Basic |  | main | ✓ |  |  |  | 0.284*** | 0.044 | *** | Table 4, col Basic, row Ln(1 + Smog) |
| T1 | C |  | average length of titles and descriptions | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Length) |
| T1 | T1 | C | average length of titles and descriptions | Basic |  | main | ✓ |  |  |  | 0.357*** | 0.048 | *** | Table 4, col Basic, row Ln(1 + Length) |
| T1 | C |  | novelty of works via comment text | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Novelty |
| T1 | T1 | C | novelty of works via comment text | Basic |  | main | ✓ |  |  |  | 0.092 | 0.096 |  | Table 4, col Basic, row Novelty |
| T1 | C |  | average number of upvotes received | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Points) |
| T1 | T1 | C | average number of upvotes received | Basic |  | main | ✓ |  |  |  | 0.007* | 0.003 | * | Table 4, col Basic, row Ln(1 + Points) |
| T1 | C |  | number of works they publish each week | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1+# Works) |
| T1 | T1 | C | number of works they publish each week | Entertainment |  | main | ✓ |  |  |  | 0.008*** | 0.001 | <0.001 | Table 4, col Entertainment, row Ln(1+# Works) |
| T1 | C |  | average SMOG score of all work descriptions | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Smog) |
| T1 | T1 | C | average SMOG score of all work descriptions | Entertainment |  | main | ✓ |  |  |  | 0.398*** | 0.05 | <0.001 | Table 4, col Entertainment, row Ln(1 + Smog) |
| T1 | C |  | average length of titles and descriptions | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Length) |
| T1 | T1 | C | average length of titles and descriptions | Entertainment |  | main | ✓ |  |  |  | 0.480*** | 0.057 | <0.001 | Table 4, col Entertainment, row Ln(1 + Length) |
| T1 | C |  | novelty of works via comment text | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Novelty |
| T1 | T1 | C | novelty of works via comment text | Entertainment |  | main | ✓ |  |  |  | 0.093 | 0.107 |  | Table 4, col Entertainment, row Novelty |
| T1 | C |  | average number of upvotes received | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Points) |
| T1 | T1 | C | average number of upvotes received | Entertainment |  | main | ✓ |  |  |  | 0.018*** | 0.003 | <0.001 | Table 4, col Entertainment, row Ln(1 + Points) |
| T1 | C |  | number of works they publish each week | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1+# Works) |
| T1 | T1 | C | number of works they publish each week | Professional |  | main | ✓ |  |  |  | 0.010*** | 0.001 | <0.001 | Table 4, col Professional, row Ln(1+# Works) |
| T1 | C |  | average SMOG score of all work descriptions | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Smog) |
| T1 | T1 | C | average SMOG score of all work descriptions | Professional |  | main | ✓ |  |  |  | 0.402*** | 0.066 | <0.001 | Table 4, col Professional, row Ln(1 + Smog) |
| T1 | C |  | average length of titles and descriptions | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Length) |
| T1 | T1 | C | average length of titles and descriptions | Professional |  | main | ✓ |  |  |  | 0.492*** | 0.073 | <0.001 | Table 4, col Professional, row Ln(1 + Length) |
| T1 | C |  | novelty of works via comment text | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Novelty |
| T1 | T1 | C | novelty of works via comment text | Professional |  | main | ✓ |  |  |  | 0.223* | 0.101 | <0.05 | Table 4, col Professional, row Novelty |
| T1 | C |  | average number of upvotes received | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Points) |
| T1 | T1 | C | average number of upvotes received | Professional |  | main | ✓ |  |  |  | 0.017*** | 0.003 | <0.001 | Table 4, col Professional, row Ln(1 + Points) |
| T1 | C |  | number of works they publish each week | experienced users vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1+#Works), row Treat×post×group |
| T1 | T1 | C | number of works they publish each week | experienced users vs inexperienced users |  | main | ✓ |  |  |  | -0.722*** | 0.007 | <0.001 | Table 5, col Ln(1+#Works), row Treat×post×group |
| T1 | C |  | average SMOG score of all work descriptions | experienced users vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Smog), row Treat×post×group |
| T1 | T1 | C | average SMOG score of all work descriptions | experienced users vs inexperienced users |  | main | ✓ |  |  |  | -0.248*** | 0.074 | <0.001 | Table 5, col Ln(1 + Smog), row Treat×post×group |
| T1 | C |  | average length of titles and descriptions | experienced users vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Length), row Treat×post×group |
| T1 | T1 | C | average length of titles and descriptions | experienced users vs inexperienced users |  | main | ✓ |  |  |  | -0.353*** | 0.084 | <0.001 | Table 5, col Ln(1 + Length), row Treat×post×group |
| T1 | C |  | novelty of works via comment text | experienced users vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Novelty, row Treat×post×group |
| T1 | T1 | C | novelty of works via comment text | experienced users vs inexperienced users |  | main | ✓ |  |  |  | -0.569*** | 0.086 | <0.001 | Table 5, col Novelty, row Treat×post×group |
| T1 | C |  | average number of upvotes received | experienced users vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Points), row Treat×post×group |
| T1 | T1 | C | average number of upvotes received | experienced users vs inexperienced users |  | main | ✓ |  |  |  | -1.976*** | 0.062 | <0.001 | Table 5, col Ln(1 + Points), row Treat×post×group |
| T1 | C |  | number of types to which users' weekly created works belong | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Diversity, row T reat × P ost |
| T1 | T1 | C | number of types to which users' weekly created works belong | full sample |  | main | ✓ |  |  |  | 0.011*** | 0.001 | <0.001 | Table 6, col Diversity, row T reat × P ost |
| T1 | C |  | shift from low-tier to high-tier works | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Increase, row T reat × P ost |
| T1 | T1 | C | shift from low-tier to high-tier works | full sample |  | main | ✓ |  |  |  | 0.008*** | 0.001 | <0.001 | Table 6, col Increase, row T reat × P ost |
| T1 | C |  | whether user is new and posting for the first time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col FirstTimer, row T reat × P ost |
| T1 | T1 | C | whether user is new and posting for the first time | full sample |  | main | ✓ |  |  |  | 0.001*** | 0.0 | <0.001 | Table 6, col FirstTimer, row T reat × P ost |
| T1 | C |  | average number of comments received per week | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1+#Comments), row Treat×post |
| T1 | T1 | C | average number of comments received per week | full sample |  | main | ✓ |  |  |  | 0.005*** | 0.001 | <0.001 | Table 7, col Ln(1+#Comments), row Treat×post |
| T1 | C |  | average number of comments users make on their own works | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1+#AuthComm), row Treat×post |
| T1 | T1 | C | average number of comments users make on their own works | full sample |  | main | ✓ |  |  |  | 0.004*** | 0.001 | <0.001 | Table 7, col Ln(1+#AuthComm), row Treat×post |
| T1 | C |  | average length of author comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1 + Auth-CommLen), row Treat×post |
| T1 | T1 | C | average length of author comments | full sample |  | main | ✓ |  |  |  | 0.468** | 0.153 | <0.01 | Table 7, col Ln(1 + Auth-CommLen), row Treat×post |

### Checks: 35 failing, 275 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.164 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 4.325 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[38].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 90.732 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[56].stats:sd` number_not_in_quote: sd = 0.803 does not appear in its quote
- **fail** `tasks[0].results[58].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[60].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[62].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[66].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **fail** `tasks[0].results[68].stats:sd` number_not_in_quote: sd = 12.406 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.283 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.193 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.175 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.182 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.237 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.202 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.233 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.211 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.192 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.203 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.137 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.188 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.195 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.191 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 61 in both runs, 0 only here, 0 only in r2
- estimates: 61 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also exposure (1)
