# Split extraction, a trial — Generating creativity through ChatGPT: an empirical investigation in open innovation platforms (c0fbc23e20bc)

Four passes run 2026-11-17 23:44 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 121,337 input and 83,336 output tokens, about $1.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Posting works and interactions on Hacker News | Users freely publish and engage in discussions regarding original IT creations on the Hacker News platform. | Users of Hacker News “show” module | p. 2 ✓ “we utilize an API to acquire data related to user-generated works and discussions from the “show” module of the Hacker News.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Control group | No ChatGPT access (historical period) | Users who published works during the control period | 5892 | p. 6 ✓ “The control group consists of 5,892 users who published works during this period,” | p. 6 ✓ “we use data from the same period in the previous year (June 1, 2021– May 30, 2022) as the control group.” |
| T1 | T1 |  |  | Treatment group | Access to ChatGPT after its release on November 30, 2022 | Users who published works during the treatment period | 8143 | p. 6 ✓ “while the treatment group comprises 8,143 users who published works between June 1, 2022, and May 30” | p. 6 ✓ “while the treatment group comprises 8,143 users who published works between June 1, 2022, and May 30” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Number of works published per week | count | up | performance | output_count | productivity_time | worker | Logarithm of 1 + weekly output of published works | p. 7 ✓ “we measure the dimension of quantity, reflecting users’ willingness to innovate, by examining the number of works they publish each week.” |
| O2 | Average SMOG score (readability) | score | up | performance | other | productivity_quality | output | Calculated based on word and syntactic complexity | p. 7 ✓ “We calculate the average SMOG score of all work descriptions for the user per week by taking into account the number of words with multiple syllables.” |
| O3 | Average length of titles and descriptions | words | up | performance | other | productivity_quality | output | Average length of text | p. 7 ✓ “we measure innovation quality by calculating the average length of titles and descriptions.” |
| O4 | Average number of upvotes received | votes | up | performance | rating | productivity_quality | output | Upvotes on the platform | p. 7 ✓ “The former represents the average number of upvotes received by a user each week” |
| O5 | Novelty score based on comments | score | up | performance | rating | productivity_quality | output | Logarithmic difference between creative and uncreative comments | p. 8 ✓ “When a comment contains more “creative” words, it is labeled as 1. Conversely, if it contains more “lack of creativity” words, it is labeled as -1... aggregated at the user-week level.” |
| O6 | Number of types to which weekly created works belong | count | up | performance | other | output_diversity | worker | Count of different types/tiers of works | p. 11 ✓ “The former two variables are used to measure the number of types to which users’ weekly created works belong” |
| O7 | Shift from developing low-tier to high-tier works | indicator | up | behaviour |  | task_shift | worker | Binary indicator | p. 11 ✓ “If a user’s published work in a certain week belongs to a tier higher than the most frequently published tier in the past, increaseit is recorded as 1.” |
| O8 | First time posting on the platform | indicator | up | behaviour |  | other | worker | Binary indicator of new user registration | p. 11 ✓ “Additionally, the latter one is a binary indicator signifying whether the user is new and posting on the platform for the first time.” |
| O9 | Average number of comments received per week | count | up | behaviour |  | other | output | Average number of comments | p. 12 ✓ “the average number of comments received per week on works can to some extent reveal the quantity of feedback collected by the user.” |
| O10 | Average number of comments users make on their own works | count | up | behaviour |  | other | worker | Average count | p. 12 ✓ “These two variables indicate the average number of comments users make on their own works” |
| O11 | Average length of comments users make on their own works | words | up | behaviour |  | other | worker | Average text length | p. 12 ✓ “and the average length of these comments respectively.” |
| O12 | Similarity between works | score | down | performance | other | output_diversity | output | Quantified similarity score based on content | p. 13 ✓ “we introduce a new metric Similarityit based on the content itself [11] and quantified the similarity between works” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O1, for full sample | p. 9 ✓ “The effects of the release of ChatGPT on innovation performance are presented in Table 2.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O2, for full sample | p. 9 ✓ “The effects of the release of ChatGPT on innovation performance are presented in Table 2.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O3, for full sample | p. 9 ✓ “The effects of the release of ChatGPT on innovation performance are presented in Table 2.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O4, for full sample | p. 9 ✓ “The effects of the release of ChatGPT on innovation performance are presented in Table 2.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on O5, for full sample | p. 9 ✓ “The effects of the release of ChatGPT on innovation performance are presented in Table 2.” |
| E6 | T1 | T1 vs C | O1 | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-7) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E7 | T1 | T1 vs C | O2 | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-7) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E8 | T1 | T1 vs C | O3 | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-7) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E9 | T1 | T1 vs C | O4 | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-7) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E10 | T1 | T1 vs C | O5 | full sample | Pre (-7) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-7) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E11 | T1 | T1 vs C | O1 | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-6) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E12 | T1 | T1 vs C | O2 | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-6) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E13 | T1 | T1 vs C | O3 | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-6) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E14 | T1 | T1 vs C | O4 | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-6) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E15 | T1 | T1 vs C | O5 | full sample | Pre (-6) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-6) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E16 | T1 | T1 vs C | O1 | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-5) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E17 | T1 | T1 vs C | O2 | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-5) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E18 | T1 | T1 vs C | O3 | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-5) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E19 | T1 | T1 vs C | O4 | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-5) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E20 | T1 | T1 vs C | O5 | full sample | Pre (-5) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-5) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E21 | T1 | T1 vs C | O1 | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-4) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E22 | T1 | T1 vs C | O2 | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-4) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E23 | T1 | T1 vs C | O3 | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-4) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E24 | T1 | T1 vs C | O4 | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-4) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E25 | T1 | T1 vs C | O5 | full sample | Pre (-4) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-4) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E26 | T1 | T1 vs C | O1 | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-3) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E27 | T1 | T1 vs C | O2 | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-3) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E28 | T1 | T1 vs C | O3 | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-3) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E29 | T1 | T1 vs C | O4 | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-3) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E30 | T1 | T1 vs C | O5 | full sample | Pre (-3) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-3) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E31 | T1 | T1 vs C | O1 | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O1, for full sample, at Pre (-2) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E32 | T1 | T1 vs C | O2 | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O2, for full sample, at Pre (-2) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E33 | T1 | T1 vs C | O3 | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O3, for full sample, at Pre (-2) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E34 | T1 | T1 vs C | O4 | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O4, for full sample, at Pre (-2) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E35 | T1 | T1 vs C | O5 | full sample | Pre (-2) | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C on O5, for full sample, at Pre (-2) | p. 9 ✓ “As shown in Table 3, we find all of the coefficients of the pretreatment dummies, to be statistically insignificant.” |
| E36 | T1 | T1 vs C | O1 | Basic |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O1, for Basic | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E37 | T1 | T1 vs C | O2 | Basic |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O2, for Basic | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E38 | T1 | T1 vs C | O3 | Basic |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O3, for Basic | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E39 | T1 | T1 vs C | O4 | Basic |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O4, for Basic | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E40 | T1 | T1 vs C | O5 | Basic |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O5, for Basic | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E41 | T1 | T1 vs C | O1 | Entertainment |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O1, for Entertainment | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E42 | T1 | T1 vs C | O2 | Entertainment |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O2, for Entertainment | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E43 | T1 | T1 vs C | O3 | Entertainment |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O3, for Entertainment | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E44 | T1 | T1 vs C | O4 | Entertainment |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O4, for Entertainment | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E45 | T1 | T1 vs C | O5 | Entertainment |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O5, for Entertainment | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E46 | T1 | T1 vs C | O1 | Professional |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O1, for Professional | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E47 | T1 | T1 vs C | O2 | Professional |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O2, for Professional | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E48 | T1 | T1 vs C | O3 | Professional |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O3, for Professional | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E49 | T1 | T1 vs C | O4 | Professional |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O4, for Professional | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E50 | T1 | T1 vs C | O5 | Professional |  | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C on O5, for Professional | p. 10 ✓ “The innovation performance for different types of works is presented in Table 4.” |
| E51 | T1 | T1 vs C | O1 | experienced vs inexperienced users |  | interaction |  | Table 5 | In T1, T1 versus C on O1, for experienced vs inexperienced users | p. 12 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| E52 | T1 | T1 vs C | O2 | experienced vs inexperienced users |  | interaction |  | Table 5 | In T1, T1 versus C on O2, for experienced vs inexperienced users | p. 12 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| E53 | T1 | T1 vs C | O3 | experienced vs inexperienced users |  | interaction |  | Table 5 | In T1, T1 versus C on O3, for experienced vs inexperienced users | p. 12 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| E54 | T1 | T1 vs C | O4 | experienced vs inexperienced users |  | interaction |  | Table 5 | In T1, T1 versus C on O4, for experienced vs inexperienced users | p. 12 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| E55 | T1 | T1 vs C | O5 | experienced vs inexperienced users |  | interaction |  | Table 5 | In T1, T1 versus C on O5, for experienced vs inexperienced users | p. 12 ✓ “The innovation performance of experienced users shows a less significant improvement after the release of ChatGPT.” |
| E56 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on O6, for full sample | p. 12 ✓ “We observe an increase in the number of users engaging in cross-tier innovation after the release of ChatGPT from Table 6.” |
| E57 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on O7, for full sample | p. 12 ✓ “We observe an increase in the number of users engaging in cross-tier innovation after the release of ChatGPT from Table 6.” |
| E58 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on O8, for full sample | p. 12 ✓ “We observe an increase in the number of users engaging in cross-tier innovation after the release of ChatGPT from Table 6.” |
| E59 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on O9, for full sample | p. 13 ✓ “From both the authors’ and readers’ perspectives, the release of ChatGPT has a facilitating effect on user interaction performance within OIPs, as shown in Table 7.” |
| E60 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on O10, for full sample | p. 13 ✓ “From both the authors’ and readers’ perspectives, the release of ChatGPT has a facilitating effect on user interaction performance within OIPs, as shown in Table 7.” |
| E61 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on O11, for full sample | p. 13 ✓ “From both the authors’ and readers’ perspectives, the release of ChatGPT has a facilitating effect on user interaction performance within OIPs, as shown in Table 7.” |
| E62 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on O12, for full sample | p. 14 ✓ “The results are consistent with the main analysis: following the release of ChatGPT, the similarity of user-generated content decreases” |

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

### E1 — In T1, T1 versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T2 | main | Table 2, col Ln(1+#Works), row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.008*** | 0.008 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008*** \| 0.353*** \| 0.439*** \| 0.127* \| 0.015***” | p. 9 ✓ “Firstly, we observe a user’s weekly output of published works increases by 0.8% after the release of ChatGPT suggesting a significant increase in the number of works published by users.” |

*Why est_E1_T2 is the main estimate:* Sole estimate for this estimand

### E2 — In T1, T1 versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T2 | main | Table 2, col Ln(1 + Smog), row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.353*** | 0.353 | difference_in_differences |  | 0.03 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008*** \| 0.353*** \| 0.439*** \| 0.127* \| 0.015***” | p. 9 ✓ “Additionally, the readability of the works decreases by around 35%.” |

*Why est_E2_T2 is the main estimate:* Sole estimate for this estimand

### E3 — In T1, T1 versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T2 | main | Table 2, col Ln(1 + Length), row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.439*** | 0.439 | difference_in_differences |  | 0.033 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008*** \| 0.353*** \| 0.439*** \| 0.127* \| 0.015***” | p. 9 ✓ “From the perspective of authors, users who receive the ChatGPT intervention have titles and descriptions of their published works that are approximately 44% longer compared to those who don’t receive the intervention.” |

*Why est_E3_T2 is the main estimate:* Sole estimate for this estimand

### E4 — In T1, T1 versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T2 | main | Table 2, col Ln(1 + Points), row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.015*** | 0.015 | difference_in_differences |  | 0.002 |  |  | *** |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008*** \| 0.353*** \| 0.439*** \| 0.127* \| 0.015***” |  |

*Why est_E4_T2 is the main estimate:* Sole estimate for this estimand

### E5 — In T1, T1 versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T2 | main | Table 2, col Novelty, row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 17716 | 0.127* | 0.127 | difference_in_differences |  | 0.06 |  |  | * |  | Individual | p. 9 ✓ “T reat × P ost \| 0.008*** \| 0.353*** \| 0.439*** \| 0.127* \| 0.015***” |  |

*Why est_E5_T2 is the main estimate:* Sole estimate for this estimand

### E6 — In T1, T1 versus C on O1, for full sample, at Pre (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_T3 | main | Table 3, col Ln(1+#Works), row Pre (-7) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.003 | -0.003 | difference_in_differences |  | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003 \| -0.326 \| -0.455 \| -0.040 \| -0.006” |  |

*Why est_E6_T3 is the main estimate:* Sole estimate for this estimand

### E7 — In T1, T1 versus C on O2, for full sample, at Pre (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-7) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.326 | -0.326 | difference_in_differences |  | 0.179 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003 \| -0.326 \| -0.455 \| -0.040 \| -0.006” |  |

*Why est_E7_T3 is the main estimate:* Sole estimate for this estimand

### E8 — In T1, T1 versus C on O3, for full sample, at Pre (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_T3 | main | Table 3, col Ln(1 + Length), row Pre (-7) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.455 | -0.455 | difference_in_differences |  | 0.237 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003 \| -0.326 \| -0.455 \| -0.040 \| -0.006” |  |

*Why est_E8_T3 is the main estimate:* Sole estimate for this estimand

### E9 — In T1, T1 versus C on O4, for full sample, at Pre (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T3 | main | Table 3, col Ln(1 + Points), row Pre (-7) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.006 | -0.006 | difference_in_differences |  | 0.005 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003 \| -0.326 \| -0.455 \| -0.040 \| -0.006” |  |

*Why est_E9_T3 is the main estimate:* Sole estimate for this estimand

### E10 — In T1, T1 versus C on O5, for full sample, at Pre (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_T3 | main | Table 3, col Novelty, row Pre (-7) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | -0.040 | -0.04 | difference_in_differences |  | 0.137 |  |  |  |  | Individual | p. 10 ✓ “Pre (-7) \| -0.003 \| -0.326 \| -0.455 \| -0.040 \| -0.006” |  |

*Why est_E10_T3 is the main estimate:* Sole estimate for this estimand

### E11 — In T1, T1 versus C on O1, for full sample, at Pre (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T3 | main | Table 3, col Ln(1+#Works), row Pre (-6) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.001 | -0.001 | difference_in_differences |  | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001 \| -0.030 \| 0.013 \| 0.240 \| -0.006” |  |

*Why est_E11_T3 is the main estimate:* Sole estimate for this estimand

### E12 — In T1, T1 versus C on O2, for full sample, at Pre (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-6) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.030 | -0.03 | difference_in_differences |  | 0.189 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001 \| -0.030 \| 0.013 \| 0.240 \| -0.006” |  |

*Why est_E12_T3 is the main estimate:* Sole estimate for this estimand

### E13 — In T1, T1 versus C on O3, for full sample, at Pre (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_T3 | main | Table 3, col Ln(1 + Length), row Pre (-6) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.013 | 0.013 | difference_in_differences |  | 0.202 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001 \| -0.030 \| 0.013 \| 0.240 \| -0.006” |  |

*Why est_E13_T3 is the main estimate:* Sole estimate for this estimand

### E14 — In T1, T1 versus C on O4, for full sample, at Pre (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_T3 | main | Table 3, col Ln(1 + Points), row Pre (-6) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.006 | -0.006 | difference_in_differences |  | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001 \| -0.030 \| 0.013 \| 0.240 \| -0.006” |  |

*Why est_E14_T3 is the main estimate:* Sole estimate for this estimand

### E15 — In T1, T1 versus C on O5, for full sample, at Pre (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_T3 | main | Table 3, col Novelty, row Pre (-6) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | 0.240 | 0.24 | difference_in_differences |  | 0.188 |  |  |  |  | Individual | p. 10 ✓ “Pre (-6) \| -0.001 \| -0.030 \| 0.013 \| 0.240 \| -0.006” |  |

*Why est_E15_T3 is the main estimate:* Sole estimate for this estimand

### E16 — In T1, T1 versus C on O1, for full sample, at Pre (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_T3 | main | Table 3, col Ln(1+#Works), row Pre (-5) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.001 | 0.001 | difference_in_differences |  | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001 \| 0.420 \| 0.431 \| -0.145 \| 0.009” |  |

*Why est_E16_T3 is the main estimate:* Sole estimate for this estimand

### E17 — In T1, T1 versus C on O2, for full sample, at Pre (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-5) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.420 | 0.42 | difference_in_differences |  | 0.283 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001 \| 0.420 \| 0.431 \| -0.145 \| 0.009” |  |

*Why est_E17_T3 is the main estimate:* Sole estimate for this estimand

### E18 — In T1, T1 versus C on O3, for full sample, at Pre (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_T3 | main | Table 3, col Ln(1 + Length), row Pre (-5) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.431 | 0.431 | difference_in_differences |  | 0.233 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001 \| 0.420 \| 0.431 \| -0.145 \| 0.009” |  |

*Why est_E18_T3 is the main estimate:* Sole estimate for this estimand

### E19 — In T1, T1 versus C on O4, for full sample, at Pre (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_T3 | main | Table 3, col Ln(1 + Points), row Pre (-5) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.009 | 0.009 | difference_in_differences |  | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001 \| 0.420 \| 0.431 \| -0.145 \| 0.009” |  |

*Why est_E19_T3 is the main estimate:* Sole estimate for this estimand

### E20 — In T1, T1 versus C on O5, for full sample, at Pre (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_T3 | main | Table 3, col Novelty, row Pre (-5) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | -0.145 | -0.145 | difference_in_differences |  | 0.189 |  |  |  |  | Individual | p. 10 ✓ “Pre (-5) \| 0.001 \| 0.420 \| 0.431 \| -0.145 \| 0.009” |  |

*Why est_E20_T3 is the main estimate:* Sole estimate for this estimand

### E21 — In T1, T1 versus C on O1, for full sample, at Pre (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_T3 | main | Table 3, col Ln(1+#Works), row Pre (-4) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.002 | 0.002 | difference_in_differences |  | 0.002 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002 \| -0.119 \| -0.192 \| 0.161 \| 0.002” |  |

*Why est_E21_T3 is the main estimate:* Sole estimate for this estimand

### E22 — In T1, T1 versus C on O2, for full sample, at Pre (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-4) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.119 | -0.119 | difference_in_differences |  | 0.193 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002 \| -0.119 \| -0.192 \| 0.161 \| 0.002” |  |

*Why est_E22_T3 is the main estimate:* Sole estimate for this estimand

### E23 — In T1, T1 versus C on O3, for full sample, at Pre (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_T3 | main | Table 3, col Ln(1 + Length), row Pre (-4) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.192 | -0.192 | difference_in_differences |  | 0.211 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002 \| -0.119 \| -0.192 \| 0.161 \| 0.002” |  |

*Why est_E23_T3 is the main estimate:* Sole estimate for this estimand

### E24 — In T1, T1 versus C on O4, for full sample, at Pre (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_T3 | main | Table 3, col Ln(1 + Points), row Pre (-4) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.002 | 0.002 | difference_in_differences |  | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002 \| -0.119 \| -0.192 \| 0.161 \| 0.002” |  |

*Why est_E24_T3 is the main estimate:* Sole estimate for this estimand

### E25 — In T1, T1 versus C on O5, for full sample, at Pre (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_T3 | main | Table 3, col Novelty, row Pre (-4) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | 0.161 | 0.161 | difference_in_differences |  | 0.195 |  |  |  |  | Individual | p. 10 ✓ “Pre (-4) \| 0.002 \| -0.119 \| -0.192 \| 0.161 \| 0.002” |  |

*Why est_E25_T3 is the main estimate:* Sole estimate for this estimand

### E26 — In T1, T1 versus C on O1, for full sample, at Pre (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_T3 | main | Table 3, col Ln(1+#Works), row Pre (-3) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.002 | -0.002 | difference_in_differences |  | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002 \| 0.045 \| -0.105 \| 0.016 \| -0.009” |  |

*Why est_E26_T3 is the main estimate:* Sole estimate for this estimand

### E27 — In T1, T1 versus C on O2, for full sample, at Pre (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-3) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.045 | 0.045 | difference_in_differences |  | 0.175 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002 \| 0.045 \| -0.105 \| 0.016 \| -0.009” |  |

*Why est_E27_T3 is the main estimate:* Sole estimate for this estimand

### E28 — In T1, T1 versus C on O3, for full sample, at Pre (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_T3 | main | Table 3, col Ln(1 + Length), row Pre (-3) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.105 | -0.105 | difference_in_differences |  | 0.192 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002 \| 0.045 \| -0.105 \| 0.016 \| -0.009” |  |

*Why est_E28_T3 is the main estimate:* Sole estimate for this estimand

### E29 — In T1, T1 versus C on O4, for full sample, at Pre (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_T3 | main | Table 3, col Ln(1 + Points), row Pre (-3) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.009 | -0.009 | difference_in_differences |  | 0.009 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002 \| 0.045 \| -0.105 \| 0.016 \| -0.009” |  |

*Why est_E29_T3 is the main estimate:* Sole estimate for this estimand

### E30 — In T1, T1 versus C on O5, for full sample, at Pre (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_T3 | main | Table 3, col Novelty, row Pre (-3) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | 0.016 | 0.016 | difference_in_differences |  | 0.191 |  |  |  |  | Individual | p. 10 ✓ “Pre (-3) \| -0.002 \| 0.045 \| -0.105 \| 0.016 \| -0.009” |  |

*Why est_E30_T3 is the main estimate:* Sole estimate for this estimand

### E31 — In T1, T1 versus C on O1, for full sample, at Pre (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_T3 | main | Table 3, col Ln(1+#Works), row Pre (-2) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.003 | 0.003 | difference_in_differences |  | 0.003 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003 \| 0.105 \| -0.115 \| -0.168 \| 0.010” |  |

*Why est_E31_T3 is the main estimate:* Sole estimate for this estimand

### E32 — In T1, T1 versus C on O2, for full sample, at Pre (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_T3 | main | Table 3, col Ln(1 + Smog), row Pre (-2) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | 0.105 | 0.105 | difference_in_differences |  | 0.182 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003 \| 0.105 \| -0.115 \| -0.168 \| 0.010” |  |

*Why est_E32_T3 is the main estimate:* Sole estimate for this estimand

### E33 — In T1, T1 versus C on O3, for full sample, at Pre (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_T3 | main | Table 3, col Ln(1 + Length), row Pre (-2) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.115 | -0.115 | difference_in_differences |  | 0.203 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003 \| 0.105 \| -0.115 \| -0.168 \| 0.010” |  |

*Why est_E33_T3 is the main estimate:* Sole estimate for this estimand

### E34 — In T1, T1 versus C on O4, for full sample, at Pre (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_T3 | main | Table 3, col Ln(1 + Points), row Pre (-2) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.010 | 0.01 | difference_in_differences |  | 0.008 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003 \| 0.105 \| -0.115 \| -0.168 \| 0.010” |  |

*Why est_E34_T3 is the main estimate:* Sole estimate for this estimand

### E35 — In T1, T1 versus C on O5, for full sample, at Pre (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_T3 | main | Table 3, col Novelty, row Pre (-2) | Event study model (relative time model) with individual and date fixed effects |  |  |  |  |  |  | 17716 | -0.168 | -0.168 | difference_in_differences |  | 0.18 |  |  |  |  | Individual | p. 10 ✓ “Pre (-2) \| 0.003 \| 0.105 \| -0.115 \| -0.168 \| 0.010” |  |

*Why est_E35_T3 is the main estimate:* Sole estimate for this estimand

### E36 — In T1, T1 versus C on O1, for Basic

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_T4 | main | Table 4, col Basic, row Ln(1+# Works) | Difference-in-differences for Basic subgroup |  |  |  |  |  |  | 211796 | 0.004*** | 0.004 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004*** \| 0.008*** \| 0.010***” |  |

*Why est_E36_T4 is the main estimate:* Sole estimate for this estimand

### E37 — In T1, T1 versus C on O2, for Basic

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_T4 | main | Table 4, col Basic, row Ln(1 + Smog) | Difference-in-differences for Basic subgroup |  |  |  |  |  |  | 211796 | 0.284*** | 0.284 | difference_in_differences |  | 0.044 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284*** \| 0.398*** \| 0.402***” |  |

*Why est_E37_T4 is the main estimate:* Sole estimate for this estimand

### E38 — In T1, T1 versus C on O3, for Basic

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_T4 | main | Table 4, col Basic, row Ln(1 + Length) | Difference-in-differences for Basic subgroup |  |  |  |  |  |  | 211796 | 0.357*** | 0.357 | difference_in_differences |  | 0.048 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357*** \| 0.480*** \| 0.492***” |  |

*Why est_E38_T4 is the main estimate:* Sole estimate for this estimand

### E39 — In T1, T1 versus C on O4, for Basic

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_T4 | main | Table 4, col Basic, row Ln(1 + Points) | Difference-in-differences for Basic subgroup |  |  |  |  |  |  | 211796 | 0.007* | 0.007 | difference_in_differences |  | 0.003 |  |  | * |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007* \| 0.018*** \| 0.017***” |  |

*Why est_E39_T4 is the main estimate:* Sole estimate for this estimand

### E40 — In T1, T1 versus C on O5, for Basic

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_T4 | main | Table 4, col Basic, row Novelty | Difference-in-differences for Basic subgroup |  |  |  |  |  |  | 211796 | 0.092 | 0.092 | difference_in_differences |  | 0.096 |  |  |  |  | Individual | p. 10 ✓ “Novelty \| 0.092 \| 0.093 \| 0.223*” |  |

*Why est_E40_T4 is the main estimate:* Sole estimate for this estimand

### E41 — In T1, T1 versus C on O1, for Entertainment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_T4 | main | Table 4, col Entertainment, row Ln(1+# Works) | Difference-in-differences for Entertainment subgroup |  |  |  |  |  |  | 282256 | 0.008*** | 0.008 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004*** \| 0.008*** \| 0.010***” |  |

*Why est_E41_T4 is the main estimate:* Sole estimate for this estimand

### E42 — In T1, T1 versus C on O2, for Entertainment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_T4 | main | Table 4, col Entertainment, row Ln(1 + Smog) | Difference-in-differences for Entertainment subgroup |  |  |  |  |  |  | 282256 | 0.398*** | 0.398 | difference_in_differences |  | 0.05 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284*** \| 0.398*** \| 0.402***” |  |

*Why est_E42_T4 is the main estimate:* Sole estimate for this estimand

### E43 — In T1, T1 versus C on O3, for Entertainment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_T4 | main | Table 4, col Entertainment, row Ln(1 + Length) | Difference-in-differences for Entertainment subgroup |  |  |  |  |  |  | 282256 | 0.480*** | 0.48 | difference_in_differences |  | 0.057 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357*** \| 0.480*** \| 0.492***” |  |

*Why est_E43_T4 is the main estimate:* Sole estimate for this estimand

### E44 — In T1, T1 versus C on O4, for Entertainment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_T4 | main | Table 4, col Entertainment, row Ln(1 + Points) | Difference-in-differences for Entertainment subgroup |  |  |  |  |  |  | 282256 | 0.018*** | 0.018 | difference_in_differences |  | 0.003 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007* \| 0.018*** \| 0.017***” |  |

*Why est_E44_T4 is the main estimate:* Sole estimate for this estimand

### E45 — In T1, T1 versus C on O5, for Entertainment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_T4 | main | Table 4, col Entertainment, row Novelty | Difference-in-differences for Entertainment subgroup |  |  |  |  |  |  | 282256 | 0.093 | 0.093 | difference_in_differences |  | 0.107 |  |  |  |  | Individual | p. 10 ✓ “Novelty \| 0.092 \| 0.093 \| 0.223*” |  |

*Why est_E45_T4 is the main estimate:* Sole estimate for this estimand

### E46 — In T1, T1 versus C on O1, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_T4 | main | Table 4, col Professional, row Ln(1+# Works) | Difference-in-differences for Professional subgroup |  |  |  |  |  |  | 134888 | 0.010*** | 0.01 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1+# Works) \| 0.004*** \| 0.008*** \| 0.010***” |  |

*Why est_E46_T4 is the main estimate:* Sole estimate for this estimand

### E47 — In T1, T1 versus C on O2, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_T4 | main | Table 4, col Professional, row Ln(1 + Smog) | Difference-in-differences for Professional subgroup |  |  |  |  |  |  | 134888 | 0.402*** | 0.402 | difference_in_differences |  | 0.066 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Smog) \| 0.284*** \| 0.398*** \| 0.402***” |  |

*Why est_E47_T4 is the main estimate:* Sole estimate for this estimand

### E48 — In T1, T1 versus C on O3, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_T4 | main | Table 4, col Professional, row Ln(1 + Length) | Difference-in-differences for Professional subgroup |  |  |  |  |  |  | 134888 | 0.492*** | 0.492 | difference_in_differences |  | 0.073 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Length) \| 0.357*** \| 0.480*** \| 0.492***” |  |

*Why est_E48_T4 is the main estimate:* Sole estimate for this estimand

### E49 — In T1, T1 versus C on O4, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_T4 | main | Table 4, col Professional, row Ln(1 + Points) | Difference-in-differences for Professional subgroup |  |  |  |  |  |  | 134888 | 0.017*** | 0.017 | difference_in_differences |  | 0.003 |  |  | *** |  | Individual | p. 10 ✓ “Ln(1 + Points) \| 0.007* \| 0.018*** \| 0.017***” |  |

*Why est_E49_T4 is the main estimate:* Sole estimate for this estimand

### E50 — In T1, T1 versus C on O5, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_T4 | main | Table 4, col Professional, row Novelty | Difference-in-differences for Professional subgroup |  |  |  |  |  |  | 134888 | 0.223* | 0.223 | difference_in_differences |  | 0.101 |  |  | * |  | Individual | p. 10 ✓ “Novelty \| 0.092 \| 0.093 \| 0.223*” |  |

*Why est_E50_T4 is the main estimate:* Sole estimate for this estimand

### E51 — In T1, T1 versus C on O1, for experienced vs inexperienced users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_T5 | main | Table 5, col Ln(1+#Works), row Treat×post×group | Difference-in-differences-in-differences (DDD) model with individual and date fixed effects |  |  |  |  |  |  | 574496 | -0.722*** | -0.722 | interaction |  | 0.007 |  |  | *** |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_E51_T5 is the main estimate:* Sole estimate for this estimand

### E52 — In T1, T1 versus C on O2, for experienced vs inexperienced users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_T5 | main | Table 5, col Ln(1 + Smog), row Treat×post×group | Difference-in-differences-in-differences (DDD) model with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.248*** | -0.248 | interaction |  | 0.074 |  |  | *** |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_E52_T5 is the main estimate:* Sole estimate for this estimand

### E53 — In T1, T1 versus C on O3, for experienced vs inexperienced users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_T5 | main | Table 5, col Ln(1 + Length), row Treat×post×group | Difference-in-differences-in-differences (DDD) model with individual and date fixed effects |  |  |  |  |  |  | 24610 | -0.353*** | -0.353 | interaction |  | 0.084 |  |  | *** |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_E53_T5 is the main estimate:* Sole estimate for this estimand

### E54 — In T1, T1 versus C on O4, for experienced vs inexperienced users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_T5 | main | Table 5, col Ln(1 + Points), row Treat×post×group | Difference-in-differences-in-differences (DDD) model with individual and date fixed effects |  |  |  |  |  |  | 574496 | -1.976*** | -1.976 | interaction |  | 0.062 |  |  | *** |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_E54_T5 is the main estimate:* Sole estimate for this estimand

### E55 — In T1, T1 versus C on O5, for experienced vs inexperienced users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_T5 | main | Table 5, col Novelty, row Treat×post×group | Difference-in-differences-in-differences (DDD) model with individual and date fixed effects |  |  |  |  |  |  | 17716 | -0.569*** | -0.569 | interaction |  | 0.086 |  |  | *** |  | Individual | p. 11 ✓ “Treat×post×group \| -0.722*** \| -0.248*** \| -0.353*** \| -0.569*** \| -1.976***” |  |

*Why est_E55_T5 is the main estimate:* Sole estimate for this estimand

### E56 — In T1, T1 versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_T6 | main | Table 6, col Diversity, row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.011*** | 0.011 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_E56_T6 is the main estimate:* Sole estimate for this estimand

### E57 — In T1, T1 versus C on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_T6 | main | Table 6, col Increase, row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.008*** | 0.008 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_E57_T6 is the main estimate:* Sole estimate for this estimand

### E58 — In T1, T1 versus C on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_T6 | main | Table 6, col FirstTimer, row T reat × P ost | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.001*** | 0.001 | difference_in_differences |  | 0.0 |  |  | *** |  | Individual | p. 11 ✓ “T reat × P ost \| 0.011*** \| 0.008*** \| 0.001***” |  |

*Why est_E58_T6 is the main estimate:* Sole estimate for this estimand

### E59 — In T1, T1 versus C on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_T7 | main | Table 7, col Ln(1+#Comments), row Treat×post | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.005*** | 0.005 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_E59_T7 is the main estimate:* Sole estimate for this estimand

### E60 — In T1, T1 versus C on O10, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_T7 | main | Table 7, col Ln(1+#AuthComm), row Treat×post | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 574496 | 0.004*** | 0.004 | difference_in_differences |  | 0.001 |  |  | *** |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_E60_T7 is the main estimate:* Sole estimate for this estimand

### E61 — In T1, T1 versus C on O11, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_T7 | main | Table 7, col Ln(1 + Auth-CommLen), row Treat×post | Difference-in-differences with individual and date fixed effects |  |  |  |  |  |  | 16899 | 0.468** | 0.468 | difference_in_differences |  | 0.153 |  |  | ** |  | Individual | p. 12 ✓ “Treat×post \| 0.005*** \| 0.004*** \| 0.468**” |  |

*Why est_E61_T7 is the main estimate:* Sole estimate for this estimand

### E62 — In T1, T1 versus C on O12, for full sample

*No estimate mapped.*

### Estimands without a number

- E62: The outcome Similarity is reported in the online appendix D, which is not printed in the main text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 9 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["online_platform_data"] (p. 8 ✓) |
| period_start_year | 2021 (p. 8 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 5 |
| sample_size | 11048 (p. 8 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 12 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Posting works and interactions on Hacker News" |
| task_label | "other" [proposed: developing and sharing IT creations] (p. 7 ✓) |
| soc_major_group | "15" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "users who published works during this period" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "population_wide" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 5892 (p. 6 ✓) |
| arm_description | "No ChatGPT access (historical period)" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "users who published works between June 1, 2022, and May 30, 2023" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "population_wide" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 8143 (p. 6 ✓) |
| arm_description | "Access to ChatGPT after its release on November 30, 2022" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "other" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 122 result row(s) (61 reference-arm rows, 122 marked main). Quotes found: 223/223.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of works published per week | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ln(1+#Works), row T reat × P ost |
| T1 | T1 | C | Number of works published per week | full sample |  | main | ✓ |  |  |  | 0.008*** | 0.001 | *** | Table 2, col Ln(1+#Works), row T reat × P ost |
| T1 | C |  | Average SMOG score (readability) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ln(1 + Smog), row T reat × P ost |
| T1 | T1 | C | Average SMOG score (readability) | full sample |  | main | ✓ |  |  |  | 0.353*** | 0.03 | *** | Table 2, col Ln(1 + Smog), row T reat × P ost |
| T1 | C |  | Average length of titles and descriptions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ln(1 + Length), row T reat × P ost |
| T1 | T1 | C | Average length of titles and descriptions | full sample |  | main | ✓ |  |  |  | 0.439*** | 0.033 | *** | Table 2, col Ln(1 + Length), row T reat × P ost |
| T1 | C |  | Average number of upvotes received | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ln(1 + Points), row T reat × P ost |
| T1 | T1 | C | Average number of upvotes received | full sample |  | main | ✓ |  |  |  | 0.015*** | 0.002 | *** | Table 2, col Ln(1 + Points), row T reat × P ost |
| T1 | C |  | Novelty score based on comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Novelty, row T reat × P ost |
| T1 | T1 | C | Novelty score based on comments | full sample |  | main | ✓ |  |  |  | 0.127* | 0.06 | * | Table 2, col Novelty, row T reat × P ost |
| T1 | C |  | Number of works published per week | full sample | Pre (-7) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-7) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-7) | main | ✓ |  |  |  | -0.003 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-7) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-7) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-7) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-7) | main | ✓ |  |  |  | -0.326 | 0.179 |  | Table 3, col Ln(1 + Smog), row Pre (-7) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-7) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-7) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-7) | main | ✓ |  |  |  | -0.455 | 0.237 |  | Table 3, col Ln(1 + Length), row Pre (-7) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-7) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-7) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-7) | main | ✓ |  |  |  | -0.006 | 0.005 |  | Table 3, col Ln(1 + Points), row Pre (-7) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-7) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-7) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-7) | main | ✓ |  |  |  | -0.040 | 0.137 |  | Table 3, col Novelty, row Pre (-7) |
| T1 | C |  | Number of works published per week | full sample | Pre (-6) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-6) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-6) | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-6) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-6) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-6) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-6) | main | ✓ |  |  |  | -0.030 | 0.189 |  | Table 3, col Ln(1 + Smog), row Pre (-6) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-6) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-6) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-6) | main | ✓ |  |  |  | 0.013 | 0.202 |  | Table 3, col Ln(1 + Length), row Pre (-6) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-6) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-6) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-6) | main | ✓ |  |  |  | -0.006 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-6) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-6) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-6) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-6) | main | ✓ |  |  |  | 0.240 | 0.188 |  | Table 3, col Novelty, row Pre (-6) |
| T1 | C |  | Number of works published per week | full sample | Pre (-5) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-5) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-5) | main | ✓ |  |  |  | 0.001 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-5) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-5) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-5) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-5) | main | ✓ |  |  |  | 0.420 | 0.283 |  | Table 3, col Ln(1 + Smog), row Pre (-5) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-5) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-5) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-5) | main | ✓ |  |  |  | 0.431 | 0.233 |  | Table 3, col Ln(1 + Length), row Pre (-5) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-5) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-5) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-5) | main | ✓ |  |  |  | 0.009 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-5) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-5) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-5) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-5) | main | ✓ |  |  |  | -0.145 | 0.189 |  | Table 3, col Novelty, row Pre (-5) |
| T1 | C |  | Number of works published per week | full sample | Pre (-4) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-4) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-4) | main | ✓ |  |  |  | 0.002 | 0.002 |  | Table 3, col Ln(1+#Works), row Pre (-4) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-4) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-4) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-4) | main | ✓ |  |  |  | -0.119 | 0.193 |  | Table 3, col Ln(1 + Smog), row Pre (-4) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-4) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-4) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-4) | main | ✓ |  |  |  | -0.192 | 0.211 |  | Table 3, col Ln(1 + Length), row Pre (-4) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-4) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-4) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-4) | main | ✓ |  |  |  | 0.002 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-4) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-4) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-4) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-4) | main | ✓ |  |  |  | 0.161 | 0.195 |  | Table 3, col Novelty, row Pre (-4) |
| T1 | C |  | Number of works published per week | full sample | Pre (-3) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-3) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-3) | main | ✓ |  |  |  | -0.002 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-3) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-3) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-3) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-3) | main | ✓ |  |  |  | 0.045 | 0.175 |  | Table 3, col Ln(1 + Smog), row Pre (-3) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-3) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-3) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-3) | main | ✓ |  |  |  | -0.105 | 0.192 |  | Table 3, col Ln(1 + Length), row Pre (-3) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-3) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-3) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-3) | main | ✓ |  |  |  | -0.009 | 0.009 |  | Table 3, col Ln(1 + Points), row Pre (-3) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-3) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-3) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-3) | main | ✓ |  |  |  | 0.016 | 0.191 |  | Table 3, col Novelty, row Pre (-3) |
| T1 | C |  | Number of works published per week | full sample | Pre (-2) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1+#Works), row Pre (-2) |
| T1 | T1 | C | Number of works published per week | full sample | Pre (-2) | main | ✓ |  |  |  | 0.003 | 0.003 |  | Table 3, col Ln(1+#Works), row Pre (-2) |
| T1 | C |  | Average SMOG score (readability) | full sample | Pre (-2) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Smog), row Pre (-2) |
| T1 | T1 | C | Average SMOG score (readability) | full sample | Pre (-2) | main | ✓ |  |  |  | 0.105 | 0.182 |  | Table 3, col Ln(1 + Smog), row Pre (-2) |
| T1 | C |  | Average length of titles and descriptions | full sample | Pre (-2) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Length), row Pre (-2) |
| T1 | T1 | C | Average length of titles and descriptions | full sample | Pre (-2) | main | ✓ |  |  |  | -0.115 | 0.203 |  | Table 3, col Ln(1 + Length), row Pre (-2) |
| T1 | C |  | Average number of upvotes received | full sample | Pre (-2) | reference | ✓ |  |  |  |  |  |  | Table 3, col Ln(1 + Points), row Pre (-2) |
| T1 | T1 | C | Average number of upvotes received | full sample | Pre (-2) | main | ✓ |  |  |  | 0.010 | 0.008 |  | Table 3, col Ln(1 + Points), row Pre (-2) |
| T1 | C |  | Novelty score based on comments | full sample | Pre (-2) | reference | ✓ |  |  |  |  |  |  | Table 3, col Novelty, row Pre (-2) |
| T1 | T1 | C | Novelty score based on comments | full sample | Pre (-2) | main | ✓ |  |  |  | -0.168 | 0.18 |  | Table 3, col Novelty, row Pre (-2) |
| T1 | C |  | Number of works published per week | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1+# Works) |
| T1 | T1 | C | Number of works published per week | Basic |  | main | ✓ |  |  |  | 0.004*** | 0.001 | *** | Table 4, col Basic, row Ln(1+# Works) |
| T1 | C |  | Average SMOG score (readability) | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Smog) |
| T1 | T1 | C | Average SMOG score (readability) | Basic |  | main | ✓ |  |  |  | 0.284*** | 0.044 | *** | Table 4, col Basic, row Ln(1 + Smog) |
| T1 | C |  | Average length of titles and descriptions | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Length) |
| T1 | T1 | C | Average length of titles and descriptions | Basic |  | main | ✓ |  |  |  | 0.357*** | 0.048 | *** | Table 4, col Basic, row Ln(1 + Length) |
| T1 | C |  | Average number of upvotes received | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Ln(1 + Points) |
| T1 | T1 | C | Average number of upvotes received | Basic |  | main | ✓ |  |  |  | 0.007* | 0.003 | * | Table 4, col Basic, row Ln(1 + Points) |
| T1 | C |  | Novelty score based on comments | Basic |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Basic, row Novelty |
| T1 | T1 | C | Novelty score based on comments | Basic |  | main | ✓ |  |  |  | 0.092 | 0.096 |  | Table 4, col Basic, row Novelty |
| T1 | C |  | Number of works published per week | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1+# Works) |
| T1 | T1 | C | Number of works published per week | Entertainment |  | main | ✓ |  |  |  | 0.008*** | 0.001 | *** | Table 4, col Entertainment, row Ln(1+# Works) |
| T1 | C |  | Average SMOG score (readability) | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Smog) |
| T1 | T1 | C | Average SMOG score (readability) | Entertainment |  | main | ✓ |  |  |  | 0.398*** | 0.05 | *** | Table 4, col Entertainment, row Ln(1 + Smog) |
| T1 | C |  | Average length of titles and descriptions | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Length) |
| T1 | T1 | C | Average length of titles and descriptions | Entertainment |  | main | ✓ |  |  |  | 0.480*** | 0.057 | *** | Table 4, col Entertainment, row Ln(1 + Length) |
| T1 | C |  | Average number of upvotes received | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Ln(1 + Points) |
| T1 | T1 | C | Average number of upvotes received | Entertainment |  | main | ✓ |  |  |  | 0.018*** | 0.003 | *** | Table 4, col Entertainment, row Ln(1 + Points) |
| T1 | C |  | Novelty score based on comments | Entertainment |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Entertainment, row Novelty |
| T1 | T1 | C | Novelty score based on comments | Entertainment |  | main | ✓ |  |  |  | 0.093 | 0.107 |  | Table 4, col Entertainment, row Novelty |
| T1 | C |  | Number of works published per week | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1+# Works) |
| T1 | T1 | C | Number of works published per week | Professional |  | main | ✓ |  |  |  | 0.010*** | 0.001 | *** | Table 4, col Professional, row Ln(1+# Works) |
| T1 | C |  | Average SMOG score (readability) | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Smog) |
| T1 | T1 | C | Average SMOG score (readability) | Professional |  | main | ✓ |  |  |  | 0.402*** | 0.066 | *** | Table 4, col Professional, row Ln(1 + Smog) |
| T1 | C |  | Average length of titles and descriptions | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Length) |
| T1 | T1 | C | Average length of titles and descriptions | Professional |  | main | ✓ |  |  |  | 0.492*** | 0.073 | *** | Table 4, col Professional, row Ln(1 + Length) |
| T1 | C |  | Average number of upvotes received | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Ln(1 + Points) |
| T1 | T1 | C | Average number of upvotes received | Professional |  | main | ✓ |  |  |  | 0.017*** | 0.003 | *** | Table 4, col Professional, row Ln(1 + Points) |
| T1 | C |  | Novelty score based on comments | Professional |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Professional, row Novelty |
| T1 | T1 | C | Novelty score based on comments | Professional |  | main | ✓ |  |  |  | 0.223* | 0.101 | * | Table 4, col Professional, row Novelty |
| T1 | C |  | Number of works published per week | experienced vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1+#Works), row Treat×post×group |
| T1 | T1 | C | Number of works published per week | experienced vs inexperienced users |  | main | ✓ |  |  |  | -0.722*** | 0.007 | *** | Table 5, col Ln(1+#Works), row Treat×post×group |
| T1 | C |  | Average SMOG score (readability) | experienced vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Smog), row Treat×post×group |
| T1 | T1 | C | Average SMOG score (readability) | experienced vs inexperienced users |  | main | ✓ |  |  |  | -0.248*** | 0.074 | *** | Table 5, col Ln(1 + Smog), row Treat×post×group |
| T1 | C |  | Average length of titles and descriptions | experienced vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Length), row Treat×post×group |
| T1 | T1 | C | Average length of titles and descriptions | experienced vs inexperienced users |  | main | ✓ |  |  |  | -0.353*** | 0.084 | *** | Table 5, col Ln(1 + Length), row Treat×post×group |
| T1 | C |  | Average number of upvotes received | experienced vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Ln(1 + Points), row Treat×post×group |
| T1 | T1 | C | Average number of upvotes received | experienced vs inexperienced users |  | main | ✓ |  |  |  | -1.976*** | 0.062 | *** | Table 5, col Ln(1 + Points), row Treat×post×group |
| T1 | C |  | Novelty score based on comments | experienced vs inexperienced users |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Novelty, row Treat×post×group |
| T1 | T1 | C | Novelty score based on comments | experienced vs inexperienced users |  | main | ✓ |  |  |  | -0.569*** | 0.086 | *** | Table 5, col Novelty, row Treat×post×group |
| T1 | C |  | Number of types to which weekly created works belong | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Diversity, row T reat × P ost |
| T1 | T1 | C | Number of types to which weekly created works belong | full sample |  | main | ✓ |  |  |  | 0.011*** | 0.001 | *** | Table 6, col Diversity, row T reat × P ost |
| T1 | C |  | Shift from developing low-tier to high-tier works | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Increase, row T reat × P ost |
| T1 | T1 | C | Shift from developing low-tier to high-tier works | full sample |  | main | ✓ |  |  |  | 0.008*** | 0.001 | *** | Table 6, col Increase, row T reat × P ost |
| T1 | C |  | First time posting on the platform | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col FirstTimer, row T reat × P ost |
| T1 | T1 | C | First time posting on the platform | full sample |  | main | ✓ |  |  |  | 0.001*** | 0.0 | *** | Table 6, col FirstTimer, row T reat × P ost |
| T1 | C |  | Average number of comments received per week | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1+#Comments), row Treat×post |
| T1 | T1 | C | Average number of comments received per week | full sample |  | main | ✓ |  |  |  | 0.005*** | 0.001 | *** | Table 7, col Ln(1+#Comments), row Treat×post |
| T1 | C |  | Average number of comments users make on their own works | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1+#AuthComm), row Treat×post |
| T1 | T1 | C | Average number of comments users make on their own works | full sample |  | main | ✓ |  |  |  | 0.004*** | 0.001 | *** | Table 7, col Ln(1+#AuthComm), row Treat×post |
| T1 | C |  | Average length of comments users make on their own works | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Ln(1 + Auth-CommLen), row Treat×post |
| T1 | T1 | C | Average length of comments users make on their own works | full sample |  | main | ✓ |  |  |  | 0.468** | 0.153 | ** | Table 7, col Ln(1 + Auth-CommLen), row Treat×post |

### Checks: 2 failing, 120 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 14035 exceeds sample_size 11048
- **fail** `tasks[0].arms[1].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.237 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.137 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.202 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.188 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.283 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.233 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.193 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.211 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.195 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.175 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.192 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 17716 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.191 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 574496 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 24610 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 12 of 12
- estimands: 62 in both runs, 0 only here, 0 only in r2
- estimates: 61 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 3/4, arms 13/16
- design cells over 0 runs and the primary: 27 agree, 5 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality',) (1), ('productivity',) (1), () (1)
- `tasks[0].task_label`: 'other' by 2 of 3 readings; also programming (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].ai_measure`: 3 readings, no majority: other (1), adoption (1), exposure (1)
