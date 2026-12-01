# Split extraction, a trial — Cross-role transfer of artificial intelligence capabilities: The impact of generative artificial intelligence on Airbnb listing demand (6373bb8fdd1e)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 126,208 input and 42,296 output tokens, about $0.76. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Operation of Airbnb listings | Hosts operating their Airbnb listings, including managing listing descriptions, updating host profiles, and responding to guest inquiries, measured over a panel of quarters. | Airbnb listings in New York City | p. 2 ✓ “Using data on all Airbnb listings in New York City from the fourth quarter of 2021 through the fourth quarter of 2023, we construct a panel dataset of 32,773 listing–quarter observations.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-ChatGPT | The period before the unexpected launch of ChatGPT, serving as the baseline. | Airbnb listings in New York City |  |  | p. 2 ✓ “leveraging the unexpected launch of ChatGPT in November 2022 as a quasi-natural experiment, we employ a generalized difference-in-differences design to compare changes in listing demand before and after the technological shock” |
| T1 | T1 |  |  | Post-ChatGPT | The period after the launch of ChatGPT, where hosts have different levels of GAI penetration (HGAIP) derived from their off-platform occupations. | Airbnb listings in New York City | 32773 | p. 6 ✓ “the final estimation sample consists of 5840 unique listings and 32,773 listing-quarter observations.” | p. 10 ✓ “Postt is a time dummy variable defined based on the launch timeline of ChatGPT: Postt = 1 for observation periods in the fourth quarter of 2022 and later” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Listing Demand | cumulative number of reviews (log transformed) | up | performance | output_count | productivity_time (from the kind; the model said other) | output | Cumulative number of reviews received by the listing as a proxy for bookings and listing demand. | p. 10 ✓ “we use the cumulative number of reviews received by listing i by time t as a proxy variable for listing demand.” |
| O2 | Text Length of Listing Description | words or characters (log transformed) | up | performance | output_count | productivity_time (from the kind; the model said other) | output | The logarithm of the text length of the listing description to proxy information volume. | p. 10 ✓ “We proxy information volume by the logarithm of text length” |
| O3 | Shannon Entropy of Listing Description | Shannon entropy score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Information diversity measured using Shannon entropy based on the text of the listing description. | p. 10 ✓ “and measure information diversity using Shannon entropy” |
| O4 | Text Length of Host's Description | words or characters (log transformed) | up | performance | output_count | productivity_time (from the kind; the model said other) | output | The logarithm of the text length of the host's self-description. | p. 12 ✓ “Column (3) further investigates the joint effect of HGAIP × Post and the Text Length of Host's Description on Fig. 6. Parallel-trends” |
| O5 | Shannon Entropy of Host's Description | Shannon entropy score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Information diversity measured using Shannon entropy based on the text of the host's description. | p. 13 ✓ “Column (2) of Panel B in Table 6 reports the regression of HGAIP × Post on the Shannon Entropy of Hosts' Descriptions” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5, Table 6, Fig. 6 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for full sample. | p. 11 ✓ “Table 2 reports the estimated effect of host GAI penetration on listing demand.” |
| E2 | T1 | T1 vs C | O1 | response time within 1 h vs otherwise |  | interaction |  | Table 3 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for response time within 1 h vs otherwise. | p. 11 ✓ “Table 3 reports how host's response efficiency moderates the relationship between host GAI penetration and listing demand.” |
| E3 | T1 | T1 vs C | O1 | higher vs lower response rate |  | interaction |  | Table 4 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for higher vs lower response rate. | p. 11 ✓ “Table 4 reports the moderating effect of Host's Response Rate on the relationship between host GAI penetration and listing demand.” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Text Length of Listing Description, for full sample. | p. 12 ✓ “Column (2) of Panel A shows that the coefficient on HGAIP × Post in the regression for Text Length of Listing Description is 0.0201” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Shannon Entropy of Listing Description, for full sample. | p. 12 ✓ “Column (2) of Panel B in Table 5 shows that the coefficient on HGAIP × Post in the regression for the Shannon Entropy of Listing Description is 0.0237” |
| E6 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Text Length of Host's Description, for full sample. | p. 12 ✓ “Column (2) of Panel A shows that the coefficient of HGAIP × Post is 0.0156 ( p < 0.01), indicating that hosts' use of GAI significantly increases the information volume of their self-descriptions.” |
| E7 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 6 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Shannon Entropy of Host's Description, for full sample. | p. 13 ✓ “Column (2) of Panel B in Table 6 reports the regression of HGAIP × Post on the Shannon Entropy of Hosts' Descriptions” |
| E8 | T1 | T1 vs C | O1 | Information Processing and Technical Occupations |  | ai_vs_no_ai |  | Table 7 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for Information Processing and Technical Occupations. | p. 13 ✓ “Table 7 reports the subgroup regression results by occupational category.” |
| E9 | T1 | T1 vs C | O1 | Social Interaction and Service Occupations |  | ai_vs_no_ai |  | Table 7 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for Social Interaction and Service Occupations. | p. 13 ✓ “The strongest effect is observed among hosts in social interaction and service occupations” |
| E10 | T1 | T1 vs C | O1 | On-Site Execution and Physical Occupations |  | ai_vs_no_ai |  | Table 7 | In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for On-Site Execution and Physical Occupations. | p. 14 ✓ “Further, the coefficient for on-site execution and physical occupations is not statistically significant” |

## b. The exhibits as printed

### Table 1 (p. 11) — Summary statistics.

Cells found on the page: 60/60 (table_cells).

**Panel Continuous Variable**

**Continuous Variable**
| Continuous Variable | N | Mean | SD | Min | Max |
|---|---|---|---|---|---|
| Listing Demand | 32773 | 51.56 | 72.49 | 1 | 632 |
| HGAIP | 32773 | 0.625 | 0.748 | - 1.793 | 1.857 |
| post | 32773 | 0.588 | 0.492 | 0 | 1 |
| Host's Operating Tenure | 32773 | 7.408 | 3.016 | 0 | 15.25 |
| The Number of Listings | 32773 | 24.45 | 143.9 | 1 | 3387 |
| Host's Acceptance Rate | 32773 | 0.811 | 0.255 | 0 | 1 |
| Amenities | 32773 | 33.09 | 14.19 | 1 | 103 |
| Accommodates | 32773 | 2.934 | 1.842 | 1 | 16 |
| Baths | 32773 | 1.000 | 0.498 | 0 | 6.500 |
| Beds | 32773 | 1.694 | 1.111 | 1 | 13 |
| Price | 32773 | 184.1 | 355.6 | 10 | 30000 |
| Listing Overall Rating | 32773 | 4.761 | 0.329 | 1 | 5 |
| Listing Accuracy Rating | 32773 | 4.802 | 0.324 | 1 | 5 |
| Listing Cleanliness Rating | 32773 | 4.712 | 0.378 | 1 | 5 |
| Listing Check-In Rating | 32773 | 4.864 | 0.257 | 1 | 5 |
| Listing Communication Rating | 32773 | 4.845 | 0.315 | 1 | 5 |
| Listing Location Rating | 32773 | 4.764 | 0.297 | 1 | 5 |
| Listing Value-for-Money Rating | 32773 | 4.686 | 0.361 | 1 | 5 |
| Host's Response Rate | 30020 | 0.929 | 0.167 | 0 | 1 |
| Text Length of Listing Description | 28492 | 128.000 | 42.938 | 3 | 190 |
| Shannon Entropy of Listing Description | 28492 | 6.080 | 0.614 | 1.585 | 6.878 |
| Text Length of Host's Description | 26938 | 60.818 | 62.400 | 1 | 1119 |
| Shannon Entropy of Host's Description | 26938 | 4.846 | 1.240 | 0 | 7.965 |

**Panel Categorical variable**

**Categorical variable**
| Categorical variable | Coding | Percent (%) |
|---|---|---|
| Host's Response Efficiency | 1 = response time is within 1 h, 0 = otherwise | 57.19% |
| Superhost Status | 1 = Superhost, 0 = non-Superhost | 40.88% |
| Identity Verification Status | 1 = identity verified, 0 = not verified | 90.50% |
| Room Type | 1 = private or shared room, 0 = other room types | 38.09% |
| Property Type | 1 = entire rental unit, 0 = other property types | 43.22% |
| Instant Booking | 1 = instant booking enabled, 0 = not enabled | 20.41% |

### Table 2 (p. 11) — Effect of Host GAI penetration on listing demand.

Cells found on the page: 5/5 (table_cells).

| Variable | Listing Demand |
|---|---|
| HGAIP × Post | 0.0230*** |
| HGAIP × Post (SE) | (0.0050) |
| Controls | Yes |
| Listing FE | Yes |
| Time FE | Yes |
| N | 32,773 |
| R2 | 0.9630 |

*Notes:* Note. Robust standard errors in parentheses. *** p < 0.01.

### Table 3 (p. 12) — Moderating role of Host's response efficiency.

Cells found on the page: 7/7 (table_cells).

| Variable | Listing Demand |
|---|---|
| HGAIP × Post | - 0.0131** |
| HGAIP × Post (SE) | (0.0058) |
| HGAIP × Post × Host's Response Efficiency | 0.0638*** |
| HGAIP × Post × Host's Response Efficiency (SE) | (0.0061) |
| Controls | Yes |
| Listing FE | Yes |
| Time FE | Yes |
| N | 29794 |
| R2 | 0.9671 |

*Notes:* Note. Robust standard errors in parentheses. *** p < 0.01; ** p < 0.05.

### Table 4 (p. 12) — Moderating role of Host's response rate.

Cells found on the page: 7/7 (table_cells).

| Variable | Listing Demand |
|---|---|
| HGAIP × Post | - 0.0781*** |
| HGAIP × Post (SE) | (0.0168) |
| HGAIP × Post × Host's Response Rate | 0.1096*** |
| HGAIP × Post × Host's Response Rate (SE) | (0.0176) |
| Controls | Yes |
| Listing FE | Yes |
| Time FE | Yes |
| N | 29794 |
| R2 | 0.9670 |

*Notes:* Note. Robust standard errors in parentheses. *** p < 0.01.

### Table 5 (p. 12) — The mediating role of listing descriptions.

Cells found on the page: 34/34 (table_cells).

**Panel Panel A Mediating role of information volume**

**Panel A Mediating role of information volume**
| Variable | (1) Listing Demand | (2) Text Length of Listing Description | (3) Listing Demand |
|---|---|---|---|
| HGAIP × Post | 0.0178*** | 0.0201*** | 0.0153*** |
| HGAIP × Post (SE) | (0.0048) | (0.0035) | (0.0048) |
| Text Length of Listing Description |  |  | 0.1285*** |
| Text Length of Listing Description (SE) |  |  | (0.0089) |
| Sobel |  | 0.0026*** |  |
| Sobel (SE) |  | (0.0005) |  |
| Controls | Yes | Yes | Yes |
| Listing FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| N | 28081 | 28081 | 28081 |
| R2 | 0.9709 | 0.8954 | 0.9711 |

**Panel Panel B Mediating role of informational diversity**

**Panel B Mediating role of informational diversity**
| Variable | (1) Listing Demand | (2) Shannon Entropy of Listing Description | (3) Listing Demand |
|---|---|---|---|
| HGAIP × Post | 0.0178*** | 0.0237*** | 0.0154*** |
| HGAIP × Post (SE) | (0.0048) | (0.0041) | (0.0048) |
| Shannon Entropy of Listing Description |  |  | 0.1032*** |
| Shannon Entropy of Listing Description (SE) |  |  | (0.0076) |
| Sobel |  | 0.0024*** |  |
| Sobel (SE) |  | (0.0005) |  |
| Controls | Yes | Yes | Yes |
| Listing FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| N | 28081 | 28081 | 28081 |
| R2 | 0.9709 | 0.8848 | 0.9711 |

*Notes:* Note. Robust standard errors in parentheses. *** p < 0.01.

### Table 6 (p. 13) — Mediating role of Host descriptions.

Cells found on the page: 34/34 (table_cells).

**Panel Panel A Mediating role of information volume**

**Panel A Mediating role of information volume**
| Variable | (1) Listing Demand | (2) Text Length of Host's Description | (3) Listing Demand |
|---|---|---|---|
| HGAIP × Post | 0.0137*** | 0.0156*** | 0.0122** |
| HGAIP × Post (SE) | (0.0048) | (0.0031) | (0.0048) |
| Text Length of Hosts' Description |  |  | 0.0995*** |
| Text Length of Hosts' Description (SE) |  |  | (0.0105) |
| Sobel |  | 0.0016*** |  |
| Sobel (SE) |  | (0.0004) |  |
| Controls | Yes | Yes | Yes |
| Listing FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| N | 26890 | 26890 | 26890 |
| R2 | 0.9726 | 0.9788 | 0.9727 |

**Panel Panel B Mediating role of informational diversity**

**Panel B Mediating role of informational diversity**
| Variable | (1) Listing Demand | (2) Shannon Entropy of Host's Description | (3) Listing Demand |
|---|---|---|---|
| HGAIP × Post | 0.0137*** | 0.0176*** | 0.0124** |
| HGAIP × Post (SE) | (0.0048) | (0.0038) | (0.0048) |
| Shannon Entropy of Host's Description |  |  | 0.0738*** |
| Shannon Entropy of Host's Description (SE) |  |  | (0.0087) |
| Sobel |  | 0.0013*** |  |
| Sobel (SE) |  | (0.0003) |  |
| Controls | Yes | Yes | Yes |
| Listing FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| N | 26890 | 26890 | 26890 |
| R2 | 0.9726 | 0.9782 | 0.9727 |

*Notes:* Note. Robust standard errors in parentheses. *** p < 0.01; ** p < 0.05.

### Table 7 (p. 13) — Heterogeneity analysis by occupational characteristics.

Cells found on the page: 13/13 (table_cells).

| Variable | (1) Information Processing and Technical Occupations Listing Demand | (2) Social Interaction and Service Occupations Listing Demand | (3) On-Site Execution and Physical Occupations Listing Demand |
|---|---|---|---|
| HGAIP × Post | 0.0526*** | 0.0952*** | 0.0292 |
| HGAIP × Post (SE) | (0.0184) | (0.0154) | (0.0283) |
| Controls | Yes | Yes | Yes |
| Listing FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| N | 14173 | 7968 | 4623 |
| R2 | 0.9676 | 0.9680 | 0.9643 |

*Notes:* Note . Robust standard errors in parentheses. *** p < 0.01 .

### Table 8 (p. 14) — Summary of robustness checks.

Cells found on the page: 12/12 (table_cells).

| Robustness Check | Research Purpose | Appendix Location |
|---|---|---|
| Sample matching | Examine whether the main-effect results remain consistent with the baseline findings after improving comparability between the high-HGAIP and low-HGAIP samples through propensity score matching. | Section E1.1 |
| Extended parallel trends test | Examine whether the parallel-trends results remain consistent with the baseline specification after extending the pre- event window. | Section E1.2 |
| Anticipation-effects test | Examine whether the main-effect results remain consistent with the baseline findings after accounting for potential pre-event anticipation effects. | Section E1.3 |
| Sample selection correction | Examine whether the main-effect results remain consistent with the baseline findings after addressing potential sample selection bias. | Section E1.4 |
| Occupational embedding model sensitivity | Examine whether the main-effect results remain consistent with the baseline findings after re-screening the sample using alternative occupational semantic matching thresholds. | Section E1.5 |
| Alternative measure of listing demand | Examine whether the main-effect results remain consistent with the baseline findings after an alternative measure of listing demand. | Section E1.6 |
| Direct effects on moderators | Examine whether HGAIP directly affects response efficiency and response rate, which could confound the interpretation of the moderating effects. | Section E2.1 |
| Pre-determined moderators and host fixed effects | Examine whether the moderation results remain consistent with the baseline findings after using pre-ChatGPT response efficiency and response rate as pre-determined moderators. Examine whether the moderation results remain consistent with the baseline findings after using host fixed effects to control for stable unobserved heterogeneity at the host level. | Section E2.2 |
| Mediator validation using post-ChatGPT updated samples | Examine whether the mediation results remain consistent with the baseline findings after restricting the sample to listings with actual text updates after the release of ChatGPT. | Section E3.1 |
| Alternative measure of information volume | Examine whether the mediation results remain consistent with the baseline findings after using the Euclidean distance constructed from semantic analysis as an alternative measure of information volume. | Section E3.2 |
| Alternative measure of information diversity | Examine whether the mediation results remain consistent with the baseline findings after using LDA-based Topic Diversity as an alternative measure of information diversity. | Section E3.3 |
| Listing-level clustered standard errors | Examine whether the core results remain consistent with the baseline findings after re-estimating the main analyses using listing-level clustered standard errors. | Section E4 |

### Fig. 1 (p. 4) — Theoretical framework.

Theoretical framework of the study.

### Fig. 2 (p. 7) — Conceptual framework.

Conceptual framework illustrating hypotheses.

### Fig. 3 (p. 7) — AIOE framework.

Diagram illustrating the Artificial Intelligence Occupation Exposure framework.

### Fig. 4 (p. 9) — Framework for constructing the Host GAI penetration measure.

Diagram outlining the process of matching occupations and calculating GAI penetration.

### Fig. 5 (p. 10) — Distribution of host GAI penetration.

Histogram or density plot showing the distribution of the Host GAI Penetration index.

### Fig. 6 (p. 12) — Parallel-trends test.

Event study plot testing the parallel-trends assumption for the generalized difference-in-differences model.

### Numbers stated in the text

- p. 2 ✓ “For example, Dewan et al. (2023) exploit the introduction of the “Airbnb Plus” certification and find that certified listings experience an average increase of about 6.8% in weekly booking rates, suggesting that strong standardization and quality signals can meaningfully raise conversion.” — Effect of Airbnb Plus certification on weekly booking rates
- p. 2 ✓ “Similarly, Boto-García et al. (2023) use the platform's mandatory disclosure of legal license numbers as a policy shock and show that listing demand increases by roughly 10%, indicating that verifiable compliance credentials, as signals of quality and credibility, reduce perceived risk and thereby enhance booking conversion.” — Effect of mandatory disclosure of legal license numbers on listing demand
- p. 6 ✓ “Our data are obtained from InsideAirbnb ( https://insideairbnb.com ) and cover listing-level information for the New York City market from 2021Q2 to 2024Q3, comprising 87,577 listings.” — Initial sample size and timeframe of Airbnb listings in New York City
- p. 6 ✓ “We therefore retain only listings for which occupational information can be reliably identified and exclude those with missing, ambiguous, or insufficiently matched occupation descriptions. This yields 13,094 listings (106,872 listing-quarter observations).” — Sample size after filtering for valid occupational information
- p. 6 ✓ “Second, to ensure data completeness for panel estimation, we exclude observations with missing values or outliers in key variables, resulting in 6817 listings (49,162 listing-quarter observations).” — Sample size after excluding missing values or outliers
- p. 6 ✓ “After applying these procedures, the final estimation sample consists of 5840 unique listings and 32,773 listing-quarter observations.” — Final estimation sample size
- p. 8 ✓ “For example, for chief executives, O*NET data indicate that oral comprehension (importance = 4.50; prevalence = 4.88) and oral expression (importance = 4.38; prevalence = 5.00) are core abilities, whereas abilities such as speed of limb movement and static strength are noncore (both with importance scores of 1 and prevalence scores of 0).” — O*NET importance and prevalence scores for abilities of chief executives
- p. 9 ✓ “Second, to further improve the precision of occupation matching, we retrieve and integrate the “ Alternative Titles ” from the O*NET database, expanding the original set of 775 standard occupation titles to 47573 distinct matchable entries, which we use as the final occupation-matching dictionary.” — Number of standard and alternative occupation titles used for matching
- p. 10 ✓ “To identify the most appropriate embedding model, we set a cosine similarity threshold of 0.8 to screen for high-confidence matches and randomly sampled 10% of the observations for manual review.” — Cosine similarity threshold and random sample percentage for manual review
- p. 10 ✓ “As shown in Fig. 5 , the index is smoothly and continuously distributed, ranging from   1.793 to 1.857.” — Range of the Host GAI Penetration index
- p. 11 ✓ “The coefficient on HGAIP × Post is 0.0230 and statistically significant at the 1% level.” — Estimated coefficient of host GAI penetration on listing demand
- p. 11 ✓ “In terms of economic magnitude, after controlling for other factors, a one – standard-deviation increase in host GAI penetration is associated with a 0.324 (0.0230 × 1.408) log-point increase in listing demand, corresponding to roughly a 3.24% gain.” — Economic magnitude of the effect of host GAI penetration on listing demand
- p. 12 ✓ “Column (2) of Panel A shows that the coefficient on HGAIP × Post in the regression for Text Length of Listing Description is 0.0201 ( p < 0.01), indicating that hosts ’ use of GAI significantly expands the information content of their listing descriptions.” — Estimated effect of GAI penetration on the text length of listing descriptions
- p. 12 ✓ “The coefficient is 0.0153 ( p < 0.01), suggesting that GAI penetration has a significantly positive effect on demand, while the coefficient on Text Length of Listing Description is 0.1285 ( p < 0.01), indicating that greater information volume in the listing description further strengthens demand.” — Joint effect of GAI penetration and listing description length on listing demand
- p. 12 ✓ “The Sobel test statistic is 0.0026 ( p < 0.01), confirming that the information volume plays a significant mediating role in the effect of GAI penetration on listing demand.” — Sobel test statistic for the mediating role of information volume
- p. 12 ✓ “Similarly, column (2) of Panel B in Table 5 shows that the coefficient on HGAIP × Post in the regression for the Shannon Entropy of Listing Description is 0.0237 ( p < 0.01), indicating that hosts ’ use of GAI significantly increases the informational diversity of listing descriptions.” — Estimated effect of GAI penetration on the Shannon entropy of listing descriptions
- p. 12 ✓ “Column (3) further examines the joint effect of HGAIP × Post and the Shannon Entropy of Listing Description that host GAI penetration continues to have a significantly positive impact on demand, while the coefficient on the Shannon Entropy of Listing Description is 0.1032 ( p < 0.01), reinforcing the notion that greater informational diversity helps boost demand.” — Joint effect of GAI penetration and Shannon entropy of listing description on demand
- p. 12 ✓ “In addition, the Sobel test statistic is 0.0024 ( p < 0.01), confirming that the diversified information embedded in listing descriptions plays a significant mediating role in the effect of GAI penetration on listing demand.” — Sobel test statistic for the mediating role of informational diversity in listing descriptions
- p. 12 ✓ “Column (2) of Panel A shows that the coefficient of HGAIP × Post is 0.0156 ( p < 0.01), indicating that hosts' use of GAI significantly increases the information volume of their self-descriptions.” — Estimated effect of GAI penetration on the text length of host self-descriptions
- p. 13 ✓ “Similarly, column (2) of Panel B in Table 6 reports the regression of HGAIP × Post on the Shannon Entropy of Hosts' Descriptions , with a coefficient of 0.0176 ( p < 0.01).” — Estimated effect of GAI penetration on the Shannon entropy of host descriptions
- p. 13 ✓ “The strongest effect is observed among hosts in social interaction and service occupations ( β = 0.0952, p < 0.01 ).” — Effect of GAI transfer capability for hosts in social interaction and service occupations
- p. 13 ✓ “By contrast, information processing and technical occupations also exhibit a significantly positive effect ( β = 0.0526, p < 0.01 ), but the magnitude is smaller than that for social interaction and service occupations.” — Effect of GAI transfer capability for hosts in information processing and technical occupations
- p. 15 ✓ “Holding other factors constant, a one – standard deviation increase in penetration raises listing demand by about 3.24 percentage points on average.” — Average effect of a one standard deviation increase in GAI penetration on listing demand

## c. The estimates mapped to the estimands

### E1 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, col Listing Demand, row HGAIP × Post | Baseline fixed effects regression |  | 51.56 |  |  |  |  | 32773 | 0.0230*** | 0.023 | regression_coefficient | log_points | 0.005 |  |  | *** |  |  | p. 11 ✓ “0.0230***” | p. 11 ✓ “The coefficient on HGAIP × Post is 0.0230 and statistically significant at the 1% level.” |
| est_2 | robustness | Table 5, panel Panel A Mediating role of information volume, col (1) Listing Demand, row HGAIP × Post | Fixed effects regression on restricted sample (valid listing descriptions) without mediator |  | 51.56 |  |  |  |  | 28081 | 0.0178*** | 0.0178 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 12 ✓ “0.0178***” |  |
| est_3 | robustness | Table 5, panel Panel A Mediating role of information volume, col (3) Listing Demand, row HGAIP × Post | Fixed effects regression controlling for text length of listing description |  | 51.56 |  |  |  |  | 28081 | 0.0153*** | 0.0153 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 12 ✓ “0.0153***” | p. 12 ✓ “The coefficient is 0.0153 ( p < 0.01), suggesting that GAI penetration has a significantly positive effect on demand” |
| est_4 | robustness | Table 5, panel Panel B Mediating role of informational diversity, col (1) Listing Demand, row HGAIP × Post | Fixed effects regression on restricted sample (valid listing descriptions) without mediator |  | 51.56 |  |  |  |  | 28081 | 0.0178*** | 0.0178 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 12 ✓ “0.0178***” |  |
| est_5 | robustness | Table 5, panel Panel B Mediating role of informational diversity, col (3) Listing Demand, row HGAIP × Post | Fixed effects regression controlling for Shannon entropy of listing description |  | 51.56 |  |  |  |  | 28081 | 0.0154*** | 0.0154 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 12 ✓ “0.0154***” | p. 12 ✓ “Column (3) further examines the joint effect of HGAIP × Post and the Shannon Entropy of Listing Description that host GAI penetration continues to have a significantly positive impact on demand” |
| est_6 | robustness | Table 6, panel Panel A Mediating role of information volume, col (1) Listing Demand, row HGAIP × Post | Fixed effects regression on restricted sample (valid host descriptions) without mediator |  | 51.56 |  |  |  |  | 26890 | 0.0137*** | 0.0137 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 13 ✓ “0.0137***” |  |
| est_7 | robustness | Table 6, panel Panel A Mediating role of information volume, col (3) Listing Demand, row HGAIP × Post | Fixed effects regression controlling for text length of host description |  | 51.56 |  |  |  |  | 26890 | 0.0122** | 0.0122 | regression_coefficient | log_points | 0.0048 |  |  | ** |  |  | p. 13 ✓ “0.0122**” |  |
| est_8 | robustness | Table 6, panel Panel B Mediating role of informational diversity, col (1) Listing Demand, row HGAIP × Post | Fixed effects regression on restricted sample (valid host descriptions) without mediator |  | 51.56 |  |  |  |  | 26890 | 0.0137*** | 0.0137 | regression_coefficient | log_points | 0.0048 |  |  | *** |  |  | p. 13 ✓ “0.0137***” | p. 13 ✓ “Both coefficients are positive and statistically significant at the 1% level” |
| est_9 | robustness | Table 6, panel Panel B Mediating role of informational diversity, col (3) Listing Demand, row HGAIP × Post | Fixed effects regression controlling for Shannon entropy of host description |  | 51.56 |  |  |  |  | 26890 | 0.0124** | 0.0124 | regression_coefficient | log_points | 0.0048 |  |  | ** |  |  | p. 13 ✓ “0.0124**” | p. 13 ✓ “The estimated coefficients on both HGAIP × Post and the Shannon Entropy of Host’s Descriptions measure are positive and statistically significant at the 1% level” |

*Why est_1 is the main estimate:* Main baseline regression for the effect of host GAI penetration on listing demand.

### E2 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for response time within 1 h vs otherwise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, col Listing Demand, row HGAIP × Post × Host's Response Efficiency | Moderation model with triple interaction for host's response efficiency |  | 51.56 |  |  |  |  | 29794 | 0.0638*** | 0.0638 | interaction | log_points | 0.0061 |  |  | *** |  |  | p. 12 ✓ “0.0638***” |  |

*Why est_10 is the main estimate:* Main regression for the moderating role of host response efficiency.

### E3 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for higher vs lower response rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 4, col Listing Demand, row HGAIP × Post × Host's Response Rate | Moderation model with triple interaction for host's response rate |  | 51.56 |  |  |  |  | 29794 | 0.1096*** | 0.1096 | interaction | log_points | 0.0176 |  |  | *** |  |  | p. 12 ✓ “0.1096***” |  |

*Why est_11 is the main estimate:* Main regression for the moderating role of host response rate.

### E4 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Text Length of Listing Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 5, panel Panel A Mediating role of information volume, col (2) Text Length of Listing Description, row HGAIP × Post | Fixed effects regression on mediator outcome |  | 128.0 |  |  |  |  | 28081 | 0.0201*** | 0.0201 | regression_coefficient | log_points | 0.0035 |  |  | *** |  |  | p. 12 ✓ “0.0201***” | p. 12 ✓ “Column (2) of Panel A shows that the coefficient on HGAIP × Post in the regression for Text Length of Listing Description is 0.0201 ( p < 0.01)” |

*Why est_12 is the main estimate:* Main regression for the effect of host GAI penetration on listing description text length.

### E5 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Shannon Entropy of Listing Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 5, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Listing Description, row HGAIP × Post | Fixed effects regression on mediator outcome |  | 6.08 |  |  |  |  | 28081 | 0.0237*** | 0.0237 | regression_coefficient | Shannon entropy score | 0.0041 |  |  | *** |  |  | p. 12 ✓ “0.0237***” | p. 12 ✓ “Column (2) of Panel B in Table 5 shows that the coefficient on HGAIP × Post in the regression for the Shannon Entropy of Listing Description is 0.0237 ( p < 0.01)” |

*Why est_13 is the main estimate:* Main regression for the effect of host GAI penetration on the Shannon entropy of listing descriptions.

### E6 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Text Length of Host's Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 6, panel Panel A Mediating role of information volume, col (2) Text Length of Host's Description, row HGAIP × Post | Fixed effects regression on mediator outcome |  | 60.818 |  |  |  |  | 26890 | 0.0156*** | 0.0156 | regression_coefficient | log_points | 0.0031 |  |  | *** |  |  | p. 13 ✓ “0.0156***” | p. 12 ✓ “Column (2) of Panel A shows that the coefficient of HGAIP × Post is 0.0156 ( p < 0.01)” |

*Why est_14 is the main estimate:* Main regression for the effect of host GAI penetration on host self-description text length.

### E7 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Shannon Entropy of Host's Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 6, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Host's Description, row HGAIP × Post | Fixed effects regression on mediator outcome |  | 4.846 |  |  |  |  | 26890 | 0.0176*** | 0.0176 | regression_coefficient | Shannon entropy score | 0.0038 |  |  | *** |  |  | p. 13 ✓ “0.0176***” | p. 13 ✓ “column (2) of Panel B in Table 6 reports the regression of HGAIP × Post on the Shannon Entropy of Hosts' Descriptions , with a coefficient of 0.0176 ( p < 0.01)” |

*Why est_15 is the main estimate:* Main regression for the effect of host GAI penetration on the Shannon entropy of host self-descriptions.

### E8 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for Information Processing and Technical Occupations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 7, col (1) Information Processing and Technical Occupations Listing Demand, row HGAIP × Post | Fixed effects regression for subgroup Information Processing and Technical Occupations |  | 51.56 |  |  |  |  | 14173 | 0.0526*** | 0.0526 | regression_coefficient | log_points | 0.0184 |  |  | *** |  |  | p. 13 ✓ “0.0526***” | p. 13 ✓ “By contrast, information processing and technical occupations also exhibit a significantly positive effect ( β = 0.0526, p < 0.01 )” |

*Why est_16 is the main estimate:* Main heterogeneity analysis regression for information processing and technical occupations.

### E9 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for Social Interaction and Service Occupations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 7, col (2) Social Interaction and Service Occupations Listing Demand, row HGAIP × Post | Fixed effects regression for subgroup Social Interaction and Service Occupations |  | 51.56 |  |  |  |  | 7968 | 0.0952*** | 0.0952 | regression_coefficient | log_points | 0.0154 |  |  | *** |  |  | p. 13 ✓ “0.0952***” | p. 13 ✓ “The strongest effect is observed among hosts in social interaction and service occupations ( β = 0.0952, p < 0.01 ).” |

*Why est_17 is the main estimate:* Main heterogeneity analysis regression for social interaction and service occupations.

### E10 — In Operation of Airbnb listings, Post-ChatGPT versus Pre-ChatGPT on Listing Demand, for On-Site Execution and Physical Occupations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 7, col (3) On-Site Execution and Physical Occupations Listing Demand, row HGAIP × Post | Fixed effects regression for subgroup On-Site Execution and Physical Occupations |  | 51.56 |  |  |  |  | 4623 | 0.0292 | 0.0292 | regression_coefficient | log_points | 0.0283 |  |  |  |  |  | p. 13 ✓ “0.0292” |  |

*Why est_18 is the main estimate:* Main heterogeneity analysis regression for on-site execution and physical occupations.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row HGAIP × Post, column Listing Demand: The marginal effect of GAI penetration when the response efficiency moderator is zero.
- Table 4, row HGAIP × Post, column Listing Demand: The marginal effect of GAI penetration when the response rate moderator is zero.
- Table 5, Panel A, column (3) Listing Demand, row Text Length of Listing Description: The direct effect of the length of the listing description on listing demand.
- Table 5, Panel B, column (3) Listing Demand, row Shannon Entropy of Listing Description: The direct effect of the Shannon entropy of the listing description on listing demand.
- Table 5, Panel A, column (2) Text Length of Listing Description, row Sobel: The indirect (mediating) effect of information volume on listing demand.
- Table 5, Panel B, column (2) Shannon Entropy of Listing Description, row Sobel: The indirect (mediating) effect of informational diversity on listing demand.
- Table 6, Panel A, column (3) Listing Demand, row Text Length of Hosts' Description: The direct effect of the length of the host description on listing demand.
- Table 6, Panel B, column (3) Listing Demand, row Shannon Entropy of Host's Description: The direct effect of the Shannon entropy of the host description on listing demand.
- Table 6, Panel A, column (2) Text Length of Host's Description, row Sobel: The indirect (mediating) effect of host description information volume on listing demand.
- Table 6, Panel B, column (2) Shannon Entropy of Host's Description, row Sobel: The indirect (mediating) effect of host description informational diversity on listing demand.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["online_platform_data"] (p. 6 ✓) |
| period_start_year | 2021 (p. 6 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | null |
| sample_size | 5840 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Natural experiment using the launch of ChatGPT to examine the impact of host's off-platform occupational exposure to AI on their Airbnb listing demand." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Operation of Airbnb listings" |
| task_label | null (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The study evaluates the host's overall platform performance using 'listing demand' (measured by cumulative reviews) over time; this constitutes a bundle of general work." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "Airbnb listings in New York City" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "mixed" (p. 6 ✓) |
| sample_representativeness | "population_wide" (p. 2 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "The period before the unexpected launch of ChatGPT, serving as the baseline." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-ChatGPT" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Airbnb listings in New York City" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "mixed" (p. 6 ✓) |
| sample_representativeness | "population_wide" (p. 2 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 32773 (p. 6 ✓) |
| arm_description | "The period after the launch of ChatGPT, where hosts have different levels of GAI penetration (HGAIP) derived from their off-platform occupations." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "exposure" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (10 reference-arm rows, 20 marked main). Quotes found: 87/87.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Listing Demand | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | main | ✓ |  |  |  | 0.0230*** | 0.005 | *** | Table 2, col Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0178*** | 0.0048 | *** | Table 5, panel Panel A Mediating role of information volume, col (1) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0153*** | 0.0048 | *** | Table 5, panel Panel A Mediating role of information volume, col (3) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0178*** | 0.0048 | *** | Table 5, panel Panel B Mediating role of informational diversity, col (1) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0154*** | 0.0048 | *** | Table 5, panel Panel B Mediating role of informational diversity, col (3) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0137*** | 0.0048 | *** | Table 6, panel Panel A Mediating role of information volume, col (1) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0122** | 0.0048 | ** | Table 6, panel Panel A Mediating role of information volume, col (3) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0137*** | 0.0048 | *** | Table 6, panel Panel B Mediating role of informational diversity, col (1) Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | full sample |  | robustness |  |  |  |  | 0.0124** | 0.0048 | ** | Table 6, panel Panel B Mediating role of informational diversity, col (3) Listing Demand, row HGAIP × Post |
| T1 | C |  | Listing Demand | response time within 1 h vs otherwise |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Listing Demand, row HGAIP × Post × Host's Response Efficiency |
| T1 | T1 | C | Listing Demand | response time within 1 h vs otherwise |  | main | ✓ |  |  |  | 0.0638*** | 0.0061 | *** | Table 3, col Listing Demand, row HGAIP × Post × Host's Response Efficiency |
| T1 | C |  | Listing Demand | higher vs lower response rate |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Listing Demand, row HGAIP × Post × Host's Response Rate |
| T1 | T1 | C | Listing Demand | higher vs lower response rate |  | main | ✓ |  |  |  | 0.1096*** | 0.0176 | *** | Table 4, col Listing Demand, row HGAIP × Post × Host's Response Rate |
| T1 | C |  | Text Length of Listing Description | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A Mediating role of information volume, col (2) Text Length of Listing Description, row HGAIP × Post |
| T1 | T1 | C | Text Length of Listing Description | full sample |  | main | ✓ |  |  |  | 0.0201*** | 0.0035 | *** | Table 5, panel Panel A Mediating role of information volume, col (2) Text Length of Listing Description, row HGAIP × Post |
| T1 | C |  | Shannon Entropy of Listing Description | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Listing Description, row HGAIP × Post |
| T1 | T1 | C | Shannon Entropy of Listing Description | full sample |  | main | ✓ |  |  |  | 0.0237*** | 0.0041 | *** | Table 5, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Listing Description, row HGAIP × Post |
| T1 | C |  | Text Length of Host's Description | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A Mediating role of information volume, col (2) Text Length of Host's Description, row HGAIP × Post |
| T1 | T1 | C | Text Length of Host's Description | full sample |  | main | ✓ |  |  |  | 0.0156*** | 0.0031 | *** | Table 6, panel Panel A Mediating role of information volume, col (2) Text Length of Host's Description, row HGAIP × Post |
| T1 | C |  | Shannon Entropy of Host's Description | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Host's Description, row HGAIP × Post |
| T1 | T1 | C | Shannon Entropy of Host's Description | full sample |  | main | ✓ |  |  |  | 0.0176*** | 0.0038 | *** | Table 6, panel Panel B Mediating role of informational diversity, col (2) Shannon Entropy of Host's Description, row HGAIP × Post |
| T1 | C |  | Listing Demand | Information Processing and Technical Occupations |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Information Processing and Technical Occupations Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | Information Processing and Technical Occupations |  | main | ✓ |  |  |  | 0.0526*** | 0.0184 | *** | Table 7, col (1) Information Processing and Technical Occupations Listing Demand, row HGAIP × Post |
| T1 | C |  | Listing Demand | Social Interaction and Service Occupations |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Social Interaction and Service Occupations Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | Social Interaction and Service Occupations |  | main | ✓ |  |  |  | 0.0952*** | 0.0154 | *** | Table 7, col (2) Social Interaction and Service Occupations Listing Demand, row HGAIP × Post |
| T1 | C |  | Listing Demand | On-Site Execution and Physical Occupations |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) On-Site Execution and Physical Occupations Listing Demand, row HGAIP × Post |
| T1 | T1 | C | Listing Demand | On-Site Execution and Physical Occupations |  | main | ✓ |  |  |  | 0.0292 | 0.0283 |  | Table 7, col (3) On-Site Execution and Physical Occupations Listing Demand, row HGAIP × Post |

### Checks: 0 failing, 84 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 32773 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0048 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 29794 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 29794 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0176 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.0035 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 28081 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0041 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0031 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 26890 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0038 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 14173 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0184 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 7968 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0154 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 4623 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0283 is on the cited page but not in the quote
- **warn** `estimates[est_1]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_4]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_7]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post × Host's Response Efficiency” nor its SE row
- **warn** `estimates[est_11]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post × Host's Response Rate” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: mean_ref = 128.0 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: mean_ref = 6.08 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: mean_ref = 60.818 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: mean_ref = 4.846 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: mean_ref = 51.56 is not in the cited row “HGAIP × Post” nor its SE row
- **info** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “HGAIP × Post” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “HGAIP × Post” of Table 4 carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Text Length of Listing Description” of Table 5 Panel A Mediating role of information volume carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “Sobel” of Table 5 Panel A Mediating role of information volume carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[1].rows[2]` exhibit_row_unreferenced: row “Shannon Entropy of Listing Description” of Table 5 Panel B Mediating role of informational diversity carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[1].rows[4]` exhibit_row_unreferenced: row “Sobel” of Table 5 Panel B Mediating role of informational diversity carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 5 of 5
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 18 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 12/16
- design cells over 0 runs and the primary: 29 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].soc_major_group`: '11' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
