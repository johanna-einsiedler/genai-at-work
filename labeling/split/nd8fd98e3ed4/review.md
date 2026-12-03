# Split extraction, a trial — Generative AI Fuels Solo Entrepreneurship, but Teams Still Lead at the Top (nd8fd98e3ed4)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 97,714 input and 94,141 output tokens, about $1.33. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Entrepreneurial entry and outcomes on Product Hunt | Entrepreneurs launch new digital products to the public on Product Hunt, where they are evaluated and ranked daily. | 160,143 product launches | p. 3 ✓ “We tackle this question by examining a novel dataset of more than 160,000 entrepreneurial entries on Product Hunt, an online platform where entrepreneurs introduce new digital products to the public.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-ChatGPT | before the public release of ChatGPT-3.5 | new digital products |  |  | p. 5 ✓ “We examine monthly data from April 2020 to July 2025 and yearly data from 2019 to 2025 which provide balanced pre- and post-period around the release of ChatGPT-3.5” |
| T1 | T1 |  |  | Post-ChatGPT | public release of ChatGPT-3.5 | new digital products |  |  | p. 7 ✓ “We leverage the public release of ChatGPT-3.5 in November 2022 as a shock that sharply expanded access to generative AI technology.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | the logarithm of the number of entries per month | log count | up | performance | output_count | productivity_time | output | aggregate product launches to the monthly level | p. 8 ✓ “The outcome variable is the logarithm of the number of entries per month, separately for solo” |
| O2 | indicator for one-shot entry | share | neutral | behaviour |  | other | output | exhibits no subsequent updates within 12 months of its initial launch | p. 6 ✓ “Specifically, a venture is classified as one-shot if it exhibits no subsequent updates within 12 months of its initial launch.” |
| O3 | rarity of their tag combinations | distinctiveness | up | performance |  | output_diversity | output | relative to other products launched on the same day | p. 7 ✓ “We measure the distinctiveness of newly launched products based on the rarity of their tag combinations relative to other products launched on the same day.” |
| O4 | solo share | share | neutral | behaviour |  | other | output | average monthly solo share | p. 23 ✓ “P reSharec denotes the average monthly solo share for category c during the pre-ChatGPT period.” |
| O5 | indicator equal to one if a newly launched venture is team-based | share | neutral | behaviour |  | other | output | share of products appearing in different ranking tiers | p. 8 ✓ “The outcome variable is an indicator equal to one if a newly launched venture is team-based, and zero otherwise.” |
| O6 | indicator for team size 1 | share | neutral | behaviour |  | other | output | share of launches by team size | p. 39 ✓ “the dependent variable is an indicator for the given team size” |
| O7 | indicator for team size 2 | share | neutral | behaviour |  | other | output | share of launches by team size | p. 39 ✓ “Changes in distribution of team sizes within Top 10 rankings” |
| O8 | indicator for team size 3 | share | neutral | behaviour |  | other | output | share of launches by team size | p. 10 ✓ “share of team size categories within the Top 10 rankings.” |
| O9 | indicator for team size 4 | share | neutral | behaviour |  | other | output | share of launches by team size | p. 12 ✓ “Quarterly share of team size categories within the Top 10 rankings.” |
| O10 | indicator for team size 5 | share | neutral | behaviour |  | other | output | share of launches by team size | p. 32 ✓ “Quarterly share of ventures by founding team size within Top 10” |
| O11 | indicator for team size 5+ | share | neutral | behaviour |  | other | output | share of launches by team size | p. 27 ✓ “Share of new ventures launched by team size.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | solo vs. team |  | interaction |  | Table A2, Figure 1b | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team. | p. 7 ✓ “The key coefficient captures differential change in entry rates between solo and team-based ventures after November 30, 2022.” |
| E2 | T1 | T1 vs C | O1 | solo vs. team | Event year -3 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -3. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E3 | T1 | T1 vs C | O1 | solo vs. team | Event year -2 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -2. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E4 | T1 | T1 vs C | O1 | solo vs. team | Event year -1 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -1. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E5 | T1 | T1 vs C | O1 | solo vs. team | Event year 1 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 1. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E6 | T1 | T1 vs C | O1 | solo vs. team | Event year 2 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 2. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E7 | T1 | T1 vs C | O1 | solo vs. team | Event year 3 | interaction |  | Table A3, Figure A2 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 3. | p. 8 ✓ “In Equation 2, the coefficients βk trace this differential effect across event years, allowing us to assess pre-treatment trends and the dynamic evolution of the response.” |
| E8 | T1 | T1 vs C | O1 | solo ventures |  | pre_vs_post |  | Figure 1a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo ventures. | p. 9 ✓ “Model-free evidence in Figure 1a shows that while both solo and team entries increase following the shock, the growth in solo entries is substantially larger” |
| E9 | T1 | T1 vs C | O1 | team ventures |  | pre_vs_post |  | Figure 1a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team ventures. | p. 9 ✓ “Model-free evidence in Figure 1a shows that while both solo and team entries increase following the shock, the growth in solo entries is substantially larger” |
| E10 | T1 | T1 vs C | O2 | solo ventures |  | pre_vs_post |  | Figure 4a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for one-shot entry, for solo ventures. | p. 13 ✓ “Figure 4a shows that the share of one-shot entries increased following the release of ChatGPT-3.5.” |
| E11 | T1 | T1 vs C | O2 | team ventures |  | pre_vs_post |  | Figure 4b | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for one-shot entry, for team ventures. | p. 13 ✓ “more than twice the increase observed for team-based ventures in Figure 4b.” |
| E12 | T1 | T1 vs C | O3 | solo vs. team |  | interaction |  | Table A4, Figure 5b | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team. | p. 25 ✓ “The coefficient β captures the differential change in product distinctiveness for solo ventures relative to team ventures in the post-ChatGPT period.” |
| E13 | T1 | T1 vs C | O3 | solo vs. team | Event year -3 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -3. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E14 | T1 | T1 vs C | O3 | solo vs. team | Event year -2 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -2. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E15 | T1 | T1 vs C | O3 | solo vs. team | Event year -1 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -1. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E16 | T1 | T1 vs C | O3 | solo vs. team | Event year 1 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 1. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E17 | T1 | T1 vs C | O3 | solo vs. team | Event year 2 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 2. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E18 | T1 | T1 vs C | O3 | solo vs. team | Event year 3 | interaction |  | Table A5, Figure A4 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 3. | p. 25 ✓ “The coefficients βk trace the evolution of the distinctiveness gap between solo and team ventures over time.” |
| E19 | T1 | T1 vs C | O3 | solo ventures |  | pre_vs_post |  | Figure 5a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo ventures. | p. 14 ✓ “As shown in Figure 5a, product distinctiveness increases following the release of ChatGPT-3.5 for both solo and team ventures” |
| E20 | T1 | T1 vs C | O3 | team ventures |  | pre_vs_post |  | Figure 5a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for team ventures. | p. 14 ✓ “As shown in Figure 5a, product distinctiveness increases following the release of ChatGPT-3.5 for both solo and team ventures” |
| E21 | T1 | T1 vs C | O4 | team-heavy categories |  | pre_vs_post |  | Figure 3a | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share, for team-heavy categories. | p. 12 ✓ “Consistent with the cross-sectional evidence, historically team-heavy categories displayed a pronounced and sustained increase in solo share following Q4 2022 (Figure 3a)” |
| E22 | T1 | T1 vs C | O4 | solo-heavy categories |  | pre_vs_post |  | Figure 3b | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share, for solo-heavy categories. | p. 12 ✓ “whereas historically solo-heavy categories exhibited comparatively modest changes (Figure 3b).” |
| E23 | T1 | T1 vs C | O4 | full sample |  | association |  | Figure 2, Figure A3 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share. | p. 11 ✓ “This pattern is corroborated by a category-level regression, in which higher pre-shock solo-founder shares are associated with smaller post-shock increases in solo entry” |
| E24 | T1 | T1 vs C | O5 | Top 10 tier |  | pre_vs_post |  | Table A6, Figure 6a, Figure A5 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 10 tier. | p. 15 ✓ “teams account for the majority of the Top 10, with their share even increasing from 50% to 53%” |
| E25 | T1 | T1 vs C | O5 | Top 30 tier |  | pre_vs_post |  | Table A6, Figure 6a, Figure A5 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 30 tier. | p. 15 ✓ “A similar pattern holds for the Top 30, where team representation rises from 38% to 40%” |
| E26 | T1 | T1 vs C | O5 | Top 50 tier |  | pre_vs_post |  | Table A6, Figure 6a, Figure A5 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 50 tier. | p. 15 ✗ “As the definition of “top” is broadened to include relatively lower-quality products, however, team representation declines” |
| E27 | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table A6, Figure 6a, Figure A5 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based. | p. 16 ✓ “Across all products, the share of team-based ventures decreased by two percentage points.” |
| E28 | T1 | T1 vs C | O6 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 1, for Top 10 tier. | p. 26 ✓ “The coefficient β in captures the post-ChatGPT change in the share of solo ventures” |
| E29 | T1 | T1 vs C | O7 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 2, for Top 10 tier. | p. 26 ✓ “while β + δs captures the corresponding post-ChatGPT change for team size s.” |
| E30 | T1 | T1 vs C | O8 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 3, for Top 10 tier. | p. 26 ✓ “while β + δs captures the corresponding post-ChatGPT change for team size s.” |
| E31 | T1 | T1 vs C | O9 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 4, for Top 10 tier. | p. 26 ✓ “while β + δs captures the corresponding post-ChatGPT change for team size s.” |
| E32 | T1 | T1 vs C | O10 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 5, for Top 10 tier. | p. 26 ✓ “while β + δs captures the corresponding post-ChatGPT change for team size s.” |
| E33 | T1 | T1 vs C | O11 | Top 10 tier |  | pre_vs_post |  | Table A7, Figure 6b, Figure A6 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 5+, for Top 10 tier. | p. 26 ✓ “while β + δs captures the corresponding post-ChatGPT change for team size s.” |
| E34 | T1 | T1 vs C | O1 | team size 1 |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 1. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E35 | T1 | T1 vs C | O1 | team size 2 |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 2. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E36 | T1 | T1 vs C | O1 | team size 3 |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 3. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E37 | T1 | T1 vs C | O1 | team size 4 |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 4. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E38 | T1 | T1 vs C | O1 | team size 5 |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 5. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E39 | T1 | T1 vs C | O1 | team size 5+ |  | pre_vs_post |  | Figure A1 | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 5+. | p. 27 ✓ “Monthly counts of new ventures launched by team size, normalized to 1 in the pre-ChatGPT period.” |
| E40 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  |  | In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month. | p. 9 ✓ “Entrepreneurial entry increased sharply following the release of ChatGPT-3.5, rising by 40% from 29,326 in 2022 to 41,169 in 2023” |

## b. The exhibits as printed

### Table A1 (p. 34) — Entrepreneurial entry descriptive statistics

Cells found on the page: 24/24 (table_cells).

| Variables | Mean | SD | Min | Max | Mean | SD | Min | Max |
|---|---|---|---|---|---|---|---|---|
| Total ventures | 1,664.53 | 260.26 | 1,298 | 2,254 | 3,339.94 | 1,152.12 | 2,202 | 6,934 |
| Solo ventures | 1,318.78 | 220.65 | 1,011 | 1,837 | 2,798.44 | 1,073.05 | 1,750 | 6,106 |
| Team ventures | 345.75 | 49.60 | 262 | 481 | 541.50 | 87.73 | 409 | 828 |

*Notes:* Notes. Monthly descriptive statistics for new venture creations on Product Hunt from April 1, 2020 to July 31, 2025. Statistics are reported separately for the pre-ChatGPT period (April 2020 to November 2022) and the post-ChatGPT period (December 2022 to July 2025).

### Table A2 (p. 35) — Solo vs. team entry difference-in-differences estimate

Cells found on the page: 3/3 (table_cells).

|  | Entrepreneurial entry: solo vs. team |
|---|---|
| Post x Treat | 0.264*** |
| Post x Treat (SE) | (0.040) |
| Observations | 128 |
| Founding structure FE | YES |
| Time FE | YES |

*Notes:* Notes. Difference-in-differences specifications based on Equation 1, examining changes in monthly venture creation following the public release of ChatGPT in November 2022. The dependent variable is the logarithm of one plus the number of new venture creations per month by founding structure (solo vs. team). Standard errors are clustered at the month level. The unit of observation is founding structure by month. Robust standard errors are in brackets; ***p <0.001, **p <0.01, *p <0.05.

### Table A3 (p. 36) — Solo vs. team entry event-study estimates

Cells found on the page: 24/24 (table_cells).

| Event year | Estimate | SE | p-value |
|---|---|---|---|
| −3 | 0.061 | 0.037 | 0.108 |
| −2 | 0.047 | 0.036 | 0.192 |
| −1 | -0.105 | 0.037 | 0.006 |
| 1 | 0.093 | 0.031 | 0.003 |
| 2 | 0.205 | 0.036 | <0.001 |
| 3 | 0.621 | 0.046 | <0.001 |

*Notes:* Notes. Event-study specifications based on Equation 2, examining changes in monthly entrepreneurial entry following the public release of ChatGPT in November 2022. The dependent variable is the logarithm of one plus the number of new venture creations per month by founding structure (solo vs. team). Event year indexes calendar years relative to the release, with coefficients reported relative to calendar year 2022 (event year 0). Standard errors are clustered at the month level. The unit of observation is founding structure by month. The event-study estimates indicate that earlier pre-treatment periods (event years -3 and -2, 2019 and 2020) exhibit coefficients that are small and statistically indistinguishable from zero which is consistent with parallel trends. In contrast, the estimate for the year immediately preceding the release (event year -1, 2021) is negative and statistically significant (-0.105, p = 0 .006). Further analysis shows that this result is driven by localized fluctuations in a small number of months (specifically February, March, and August 2021) which are temporally distant from the November 2022 treatment. Excluding these three months attenuates the estimate to -0.069 ( p = 0 .053) making it statistically insignificant. This pattern suggests that the apparent pre-treatment difference in one of the three pre-trend years reflects temporary, localized variation rather than a sustained divergence in trends. This pattern is also evident in the monthly trends shown in Figure 1a in the main text.

### Table A4 (p. 37) — Solo vs. team product distinctiveness difference-in-differences estimate

Cells found on the page: 3/3 (table_cells).

|  | Product distinctiveness: Solo vs. Team |
|---|---|
| Post x Treat | 0.036*** |
| Post x Treat (SE) | (0.004) |
| Observations | 128 |
| Founding structure FE | YES |
| Time FE | YES |

*Notes:* Notes. Difference-in-differences specification examining changes in monthly product distinctiveness following the public release of ChatGPT in November 2022. The dependent variable is the monthly mean product distinctiveness by founding structure (solo vs. team). Product distinctiveness is measured as the negative log of the number of products sharing the same tag combination on a given day, such that higher values indicate more distinctive product attributes. Standard errors are clustered at the month level. The unit of observation is founding structure by month. Robust standard errors are in brackets; ***p <0.001, **p <0.01, *p <0.05.

### Table A5 (p. 38) — Solo vs. team product distinctiveness event-study estimates

Cells found on the page: 24/24 (table_cells).

| Event year | Estimate | SE | p-value |
|---|---|---|---|
| −3 | -0.004 | 0.008 | 0.613 |
| −2 | -0.006 | 0.007 | 0.411 |
| −1 | -0.005 | 0.009 | 0.552 |
| 1 | 0.028 | 0.006 | <0.001 |
| 2 | 0.037 | 0.005 | <0.001 |
| 3 | 0.037 | 0.006 | <0.001 |

*Notes:* Notes. Event-study specification examining changes in monthly product distinctiveness following the public release of ChatGPT in November 2022. The dependent variable is the monthly mean product distinctiveness by founding structure (solo vs. team). Product distinctiveness is measured as the negative log of the number of products sharing the same tag combination on a given day, such that higher values indicate more distinctive product positioning. Event year indexes calendar years relative to the release, with coefficients reported relative to calendar year 2022 (event year 0). Standard errors are clustered at the month level and reported in parentheses. The unit of observation is founding structure by month. The event-study estimates indicate that pre-treatment coefficients are small and statistically indistinguishable from zero, providing no evidence of differential pre-trends between solo and team entries prior to the release of ChatGPT. The absence of systematic differences in the pre-period supports the validity of the identification strategy and suggests that the post-treatment divergence reflects a structural shift rather than a continuation of prior trends.

### Table A6 (p. 39) — Changes in team share across ranking tiers

Cells found on the page: 31/31 (table_cells).

| Tier | Pre share | Post share | Change | 95% CI | p-value | N pre | N post |
|---|---|---|---|---|---|---|---|
| Top 10 | 0.497 | 0.530 | 0.033 | [0.009, 0.056] | 0.006 | 6,616 | 6,919 |
| Top 30 | 0.381 | 0.395 | 0.014 | [0.000, 0.029] | 0.057 | 18,043 | 18,867 |
| Top 50 | 0.344 | 0.339 | -0.005 | [-0.018, 0.007] | 0.389 | 22,196 | 26,831 |
| All | 0.342 | 0.191 | -0.151 | [-0.164, -0.139] | <0.001 | 22,405 | 58,353 |

*Notes:* Notes. The table reports estimated pre- and post-ChatGPT changes in the share of team-based ventures within each ranking tier. The pre-period spans April 2020 to November 2022, and the post-period spans December 2022 to July 2025. Change is defined as the post minus pre difference. Estimates are obtained from the linear probability model in Equation 3, which interacts the post indicator with tier indicators. Confidence intervals are 95% and are based on standard errors clustered by launch date.

### Table A7 (p. 40) — Changes in distribution of team sizes within Top 10 rankings

Cells found on the page: 48/48 (table_cells).

| Team size | Pre share | Post share | Change | 95% CI | p-value | N pre | N post |
|---|---|---|---|---|---|---|---|
| 1 | 0.491 | 0.453 | -0.038 | [-0.061, -0.014] | 0.002 | 3,171 | 3,036 |
| 2 | 0.202 | 0.200 | -0.003 | [-0.017, 0.011] | 0.723 | 1,308 | 1,340 |
| 3 | 0.113 | 0.115 | 0.002 | [-0.009, 0.014] | 0.676 | 729 | 773 |
| 4 | 0.060 | 0.071 | 0.011 | [0.003, 0.020] | 0.010 | 388 | 479 |
| 5 | 0.038 | 0.044 | 0.006 | [-0.001, 0.013] | 0.087 | 247 | 297 |
| 5+ | 0.096 | 0.116 | 0.020 | [0.008, 0.033] | 0.001 | 618 | 778 |

*Notes:* Notes. The table reports estimated pre- and post-ChatGPT changes in the share of launches by team size among products ranked in the Top 10. The pre-period spans April 2020 to November 2022, and the post-period spans December 2022 to July 2025. Change is defined as the post minus pre difference. Estimates are obtained from linear probability models, estimated separately for each team size, in which the dependent variable is an indicator for the given team size and the post indicator captures the effect of ChatGPT’s release. Confidence intervals are 95% and are based on standard errors clustered by launch date.

### Figure 1 (p. 11) — Entrepreneurial entry

Model-free and flexible difference-in-differences estimates for entry rates.

### Figure 2 (p. 12) — Changes in solo share across categories

Scatter plot showing correlation between pre-ChatGPT solo share and post-ChatGPT changes.

| label | value |
|---|---|
| b | -0.324 |
| p | <0.001 |

Numbers found on the page: 2/2.

### Figure 3 (p. 13) — Changes in solo share across representative categories

Time trends of solo entry share for specific team-heavy and solo-heavy categories.

### Figure 4 (p. 14) — One-shot entry

Quarterly shares of one-shot entries for solo and team ventures with difference estimates.

| label | value |
|---|---|
| (a) Solo b | 0.009 |
| (a) Solo p | <0.001 |
| (b) Team b | 0.004 |
| (b) Team p | <0.05 |

Numbers found on the page: 4/4.

### Figure 5 (p. 15) — Product distinctiveness

Shows product distinctiveness trends for solo vs. team ventures before and after ChatGPT release.

### Figure 6 (p. 17) — Team representation in top ranks

Changes in the share of team-founded ventures across rank tiers and by team size within the Top 10.

| label | value |
|---|---|
| Top 10 Post-ChatGPT gain | +3.3pp |
| Top 30 Post-ChatGPT gain | +1.4pp |
| Top 50 Post-ChatGPT loss | -0.5pp |
| All Post-ChatGPT loss | -2.0pp |
| Team size 1 Post-ChatGPT loss | -3.8pp |
| Team size 2 Post-ChatGPT loss | -0.3pp |
| Team size 3 Post-ChatGPT gain | +0.2pp |
| Team size 4 Post-ChatGPT gain | +1.1pp |
| Team size 5 Post-ChatGPT gain | +0.6pp |
| Team size 5+ Post-ChatGPT gain | +2.0pp |

Numbers found on the page: 10/10.

### Figure A1 (p. 28) — Entrepreneurial entry by team size

Trends in entry counts and shares by team size.

### Figure A2 (p. 29) — Placebo permutation tests for entrepreneurial entry

Event study estimates compared with placebo permutation estimates.

### Figure A3 (p. 30) — Changes in solo share across top-n categories

Robustness check with different top-n category thresholds for solo share changes.

| label | value |
|---|---|
| (a) b | -0.315 |
| (a) p | <0.001 |
| (b) b | -0.324 |
| (b) p | <0.001 |
| (c) b | -0.401 |
| (c) p | <0.001 |
| (d) b | -0.439 |
| (d) p | <0.001 |

Numbers found on the page: 8/8.

### Figure A4 (p. 31) — Placebo permutation tests for product distinctiveness

Event study estimates of distinctiveness compared to placebo permutations.

### Figure A5 (p. 32) — Changes in team share across rank tiers

Quarterly share of team ventures across rank tiers over time.

### Figure A6 (p. 33) — Changes in share across team size within Top 10

Quarterly share of team size categories within the Top 10 rankings.

### Numbers stated in the text

- p. 3 ✓ “We tackle this question by examining a novel dataset of more than 160,000 entrepreneurial entries on Product Hunt, an online platform where entrepreneurs introduce new digital products to the public.” — Sample size of entrepreneurial entries on Product Hunt
- p. 6 ✓ “For the main analyses, we examine monthly data from April 2020 to July 2025 and yearly data from 2019 to 2025 which provide balanced pre- and post-period around the release of ChatGPT-3.5 in November 2022. The sample includes 160,143 product launches.” — Sample size and time frame of product launches
- p. 10 ✓ “Entrepreneurial entry increased sharply following the release of ChatGPT-3.5, rising by 40% from 29,326 in 2022 to 41,169 in 2023, and continued to grow toward twice its pre-release level by 2025 (summary statistics are reported in Table A1).” — Overall increase in entrepreneurial entry post-ChatGPT
- p. 10 ✓ “By 2025, solo entry grew nearly 90% more than team entry ( β = 0.621, p < 0.001).” — Relative growth of solo entry vs team entry by 2025
- p. 12 ✓ “This pattern is corroborated by a category-level regression, in which higher pre-shock solo-founder shares are associated with smaller post-shock increases in solo entry (β=−0.324,p <0.001) 1.” — Category-level regression on solo entry changes
- p. 14 ✓ “The one-shot rate among solo ventures rises from 95.1% to 97% , more than twice the increase observed for team-based ventures in Figure 4b.” — Increase in one-shot entry rate for solo ventures
- p. 14 ✓ “The magnitude of the effect translates into approximately 215 additional such entries per year.” — Number of additional one-shot entries per year
- p. 14 ✓ “Given a mean time to first update of 9.6 months, most ventures that update do so within the first year.” — Mean time to first update for ventures
- p. 14 ✓ “Note that, because this is a tech product based online platform where anyone can post applications, the baseline one-shot rate is already relatively high at around 95%.” — Baseline one-shot rate on the platform
- p. 14 ✓ “The fact that ChatGPT-3.5 further increased this figure to nearly 97% represents a substantial effect.” — Post-ChatGPT one-shot rate increase
- p. 15 ✓ “Consistently, the difference-in-differences estimates indicate that solo ventures experienced approximately 4% larger increase in product distinctiveness relative to team ventures in the post-ChatGPT period (β = 0.036, p < 0.001; Figure 5b, Table A4).” — Increase in product distinctiveness for solo ventures
- p. 16 ✓ “Figure 6a shows that teams account for the majority of the Top 10, with their share even increasing from 50% to 53% ( p = 0.006) following the release of ChatGPT-3.5.” — Share of teams in the Top 10 ranking tier
- p. 16 ✓ “A similar pattern holds for the Top 30, where team representation rises from 38% to 40% ( p = 0.057).” — Share of teams in the Top 30 ranking tier
- p. 17 ✓ “Across all products, the share of team-based ventures decreased by two percentage points.” — Change in overall share of team-based ventures
- p. 22 ✓ “As of July 30, 2025, more than 315,000 products had been launched on the platform.” — Total products launched on Product Hunt
- p. 36 ✓ “In contrast, the estimate for the year immediately preceding the release (event year -1, 2021) is negative and statistically significant (-0.105, p = 0 .006).” — Pre-treatment estimate in event study
- p. 36 ✓ “Excluding these three months attenuates the estimate to -0.069 ( p = 0 .053) making it statistically insignificant.” — Adjusted pre-treatment estimate excluding outlier months

## c. The estimates mapped to the estimands

### E1 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_TableA2 | main | Table A2, col Entrepreneurial entry: solo vs. team, row Post x Treat | Difference-in-differences with fixed effects |  |  |  |  |  |  | 128 | 0.264*** | 0.264 | difference_in_differences | log points | 0.04 |  |  | <0.001 |  | month | p. 35 ✓ “Post x Treat \| 0.264*** \|” |  |

*Why E1_TableA2 is the main estimate:* The main difference-in-differences specification for entrepreneurial entry.

### E2 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_TableA3 | main | Table A3, col Estimate, row −3 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.061 | 0.061 | interaction | log points | 0.037 |  | 0.108 |  |  | month | p. 36 ✓ “−3” |  |

*Why E2_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E3 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_TableA3 | main | Table A3, col Estimate, row −2 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.047 | 0.047 | interaction | log points | 0.036 |  | 0.192 |  |  | month | p. 36 ✓ “−2” |  |

*Why E3_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E4 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year -1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_TableA3 | main | Table A3, col Estimate, row −1 | Event-study relative to year 2022 |  |  |  |  |  |  |  | -0.105 | -0.105 | interaction | log points | 0.037 |  | 0.006 |  |  | month | p. 36 ✓ “−1” | p. 36 ✓ “In contrast, the estimate for the year immediately preceding the release (event year -1, 2021) is negative and statistically significant (-0.105, p = 0 .006).” |

*Why E4_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E5 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_TableA3 | main | Table A3, col Estimate, row 1 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.093 | 0.093 | interaction | log points | 0.031 |  | 0.003 |  |  | month | p. 36 ✓ “1” |  |

*Why E5_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E6 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_TableA3 | main | Table A3, col Estimate, row 2 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.205 | 0.205 | interaction | log points | 0.036 |  |  | <0.001 |  | month | p. 36 ✓ “2” |  |

*Why E6_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E7 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo vs. team, at Event year 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_TableA3 | main | Table A3, col Estimate, row 3 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.621 | 0.621 | interaction | log points | 0.046 |  |  | <0.001 |  | month | p. 36 ✓ “3” | p. 10 ✓ “By 2025, solo entry grew nearly 90% more than team entry ( β = 0.621, p < 0.001).” |

*Why E7_TableA3 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E8 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for solo ventures.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_TableA1 | main | Table A1, row Solo ventures | Difference in means in levels, no covariates |  | 1318.78 | 220.65 |  | 2798.44 | 1073.05 |  |  |  |  |  |  |  |  |  |  |  | p. 34 ✓ “Solo ventures” |  |

*Why E8_TableA1 is the main estimate:* Printed in descriptives, serves as an estimate in levels without covariates.

### E9 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team ventures.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_TableA1 | main | Table A1, row Team ventures | Difference in means in levels, no covariates |  | 345.75 | 49.6 |  | 541.5 | 87.73 |  |  |  |  |  |  |  |  |  |  |  | p. 34 ✓ “Team ventures” |  |

*Why E9_TableA1 is the main estimate:* Printed in descriptives, serves as an estimate in levels without covariates.

### E10 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for one-shot entry, for solo ventures.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_Fig4a | main | Figure 4, panel a, row Solo b | Linear regression clustered by cohort |  | 0.951 |  |  |  |  |  | 0.009 | 0.009 | mean_difference | percentage points |  |  |  | <0.001 |  | cohort | p. 14 ✓ “(a) Solo b: 0.009” |  |

*Why E10_Fig4a is the main estimate:* The main estimate for one-shot entry among solo ventures.

### E11 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for one-shot entry, for team ventures.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_Fig4b | main | Figure 4, panel b, row Team b | Linear regression clustered by cohort |  |  |  |  |  |  |  | 0.004 | 0.004 | mean_difference | percentage points |  |  |  | <0.05 |  | cohort | p. 14 ✓ “(b) Team b: 0.004” |  |

*Why E11_Fig4b is the main estimate:* The main estimate for one-shot entry among team ventures.

### E12 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_TableA4 | main | Table A4, col Product distinctiveness: Solo vs. Team, row Post x Treat | Difference-in-differences with fixed effects |  |  |  |  |  |  | 128 | 0.036*** | 0.036 | difference_in_differences | log points | 0.004 |  |  | <0.001 |  | month | p. 37 ✓ “Post x Treat \| 0.036*** \|” | p. 15 ✓ “Consistently, the difference-in-differences estimates indicate that solo ventures experienced approximately 4% larger increase in product distinctiveness relative to team ventures in the post-ChatGPT period (β = 0.036, p < 0.001; Figure 5b, Table A4).” |

*Why E12_TableA4 is the main estimate:* The main difference-in-differences specification for product distinctiveness.

### E13 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_TableA5 | main | Table A5, col Estimate, row −3 | Event-study relative to year 2022 |  |  |  |  |  |  |  | -0.004 | -0.004 | interaction | log points | 0.008 |  | 0.613 |  |  | month | p. 38 ✓ “−3” |  |

*Why E13_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E14 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_TableA5 | main | Table A5, col Estimate, row −2 | Event-study relative to year 2022 |  |  |  |  |  |  |  | -0.006 | -0.006 | interaction | log points | 0.007 |  | 0.411 |  |  | month | p. 38 ✓ “−2” |  |

*Why E14_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E15 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year -1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_TableA5 | main | Table A5, col Estimate, row −1 | Event-study relative to year 2022 |  |  |  |  |  |  |  | -0.005 | -0.005 | interaction | log points | 0.009 |  | 0.552 |  |  | month | p. 38 ✓ “−1” |  |

*Why E15_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E16 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_TableA5 | main | Table A5, col Estimate, row 1 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.028 | 0.028 | interaction | log points | 0.006 |  |  | <0.001 |  | month | p. 38 ✓ “1” |  |

*Why E16_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E17 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_TableA5 | main | Table A5, col Estimate, row 2 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.037 | 0.037 | interaction | log points | 0.005 |  |  | <0.001 |  | month | p. 38 ✓ “2” |  |

*Why E17_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E18 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo vs. team, at Event year 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_TableA5 | main | Table A5, col Estimate, row 3 | Event-study relative to year 2022 |  |  |  |  |  |  |  | 0.037 | 0.037 | interaction | log points | 0.006 |  |  | <0.001 |  | month | p. 38 ✓ “3” |  |

*Why E18_TableA5 is the main estimate:* Event-study estimation used as a robustness check for pre-trends.

### E19 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for solo ventures.

*No estimate mapped.*

### E20 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on rarity of their tag combinations, for team ventures.

*No estimate mapped.*

### E21 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share, for team-heavy categories.

*No estimate mapped.*

### E22 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share, for solo-heavy categories.

*No estimate mapped.*

### E23 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on solo share.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_Fig2 | main | Figure 2 | Fitted linear regression of the change in solo share on pre-ChatGPT solo share |  |  |  |  |  |  |  | -0.324 | -0.324 | regression_coefficient | unitless |  |  |  | <0.001 |  |  | p. 12 ✓ “b: -0.324” | p. 12 ✓ “This pattern is corroborated by a category-level regression, in which higher pre-shock solo-founder shares are associated with smaller post-shock increases in solo entry (β=−0.324,p <0.001) 1.” |
| E23_FigA3a | robustness | Figure A3, panel a | Top 50 categories threshold |  |  |  |  |  |  |  | -0.315 | -0.315 | regression_coefficient | unitless |  |  |  | <0.001 |  |  | p. 30 ✓ “(a) b: -0.315” |  |
| E23_FigA3b | robustness | Figure A3, panel b | Top 100 categories threshold |  |  |  |  |  |  |  | -0.324 | -0.324 | regression_coefficient | unitless |  |  |  | <0.001 |  |  | p. 30 ✓ “(b) b: -0.324” |  |
| E23_FigA3c | robustness | Figure A3, panel c | Top 150 categories threshold |  |  |  |  |  |  |  | -0.401 | -0.401 | regression_coefficient | unitless |  |  |  | <0.001 |  |  | p. 30 ✓ “(c) b: -0.401” |  |
| E23_FigA3d | robustness | Figure A3, panel d | Top 200 categories threshold |  |  |  |  |  |  |  | -0.439 | -0.439 | regression_coefficient | unitless |  |  |  | <0.001 |  |  | p. 30 ✓ “(d) b: -0.439” |  |

*Why E23_Fig2 is the main estimate:* The main text highlights this cross-sectional category-level association.

### E24 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_TableA6 | main | Table A6, col Change, row Top 10 | Linear probability model, printed as proportion, effect scale is percentage points | 6616 | 0.497 |  | 6919 | 0.53 |  |  | 0.033 | 0.033 | mean_difference | percentage points |  | [0.009, 0.056] | 0.006 |  |  | launch date | p. 39 ✓ “Top 10” | p. 16 ✓ “Figure 6a shows that teams account for the majority of the Top 10, with their share even increasing from 50% to 53% ( p = 0.006) following the release of ChatGPT-3.5.” |
| E24_Fig6a | supporting | Figure 6, panel a, row Top 10 | Difference in percentage points |  |  |  |  |  |  |  | +3.3pp | 3.3 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Top 10 Post-ChatGPT gain: +3.3pp” |  |

*Why E24_TableA6 is the main estimate:* Presented in the main tabular analysis of rank tier compositions.

### E25 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 30 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_TableA6 | main | Table A6, col Change, row Top 30 | Linear probability model, printed as proportion, effect scale is percentage points | 18043 | 0.381 |  | 18867 | 0.395 |  |  | 0.014 | 0.014 | mean_difference | percentage points |  | [0.0, 0.029] | 0.057 |  |  | launch date | p. 39 ✓ “Top 30” | p. 16 ✓ “A similar pattern holds for the Top 30, where team representation rises from 38% to 40% ( p = 0.057).” |
| E25_Fig6a | supporting | Figure 6, panel a, row Top 30 | Difference in percentage points |  |  |  |  |  |  |  | +1.4pp | 1.4 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Top 30 Post-ChatGPT gain: +1.4pp” |  |

*Why E25_TableA6 is the main estimate:* Presented in the main tabular analysis of rank tier compositions.

### E26 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based, for Top 50 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_TableA6 | main | Table A6, col Change, row Top 50 | Linear probability model, printed as proportion, effect scale is percentage points | 22196 | 0.344 |  | 26831 | 0.339 |  |  | -0.005 | -0.005 | mean_difference | percentage points |  | [-0.018, 0.007] | 0.389 |  |  | launch date | p. 39 ✓ “Top 50” |  |
| E26_Fig6a | supporting | Figure 6, panel a, row Top 50 | Difference in percentage points |  |  |  |  |  |  |  | -0.5pp | -0.5 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Top 50 Post-ChatGPT loss: -0.5pp” |  |

*Why E26_TableA6 is the main estimate:* Presented in the main tabular analysis of rank tier compositions.

### E27 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator equal to one if a newly launched venture is team-based.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_TableA6 | main | Table A6, col Change, row All | Linear probability model, printed as proportion, effect scale is percentage points | 22405 | 0.342 |  | 58353 | 0.191 |  |  | -0.151 | -0.151 | mean_difference | percentage points |  | [-0.164, -0.139] |  | <0.001 |  | launch date | p. 39 ✓ “All \| 0.342 \| 0.191 \| -0.151 \| [-0.164, -0.139] \| <0.001 \| 22,405 \| 58,353 \|” |  |
| E27_Fig6a | supporting | Figure 6, panel a, row All | Difference in percentage points |  |  |  |  |  |  |  | -2.0pp | -2.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “All Post-ChatGPT loss: -2.0pp” | p. 17 ✓ “Across all products, the share of team-based ventures decreased by two percentage points.” |

*Why E27_TableA6 is the main estimate:* Presented in the main tabular analysis of rank tier compositions.

### E28 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 1, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_TableA7 | main | Table A7, col Change, row 1 | Linear probability model, printed as proportion, effect scale is percentage points | 3171 | 0.491 |  | 3036 | 0.453 |  |  | -0.038 | -0.038 | mean_difference | percentage points |  | [-0.061, -0.014] | 0.002 |  |  | launch date | p. 40 ✓ “1” |  |
| E28_Fig6b | supporting | Figure 6, panel b, row Team size 1 | Difference in percentage points |  |  |  |  |  |  |  | -3.8pp | -3.8 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 1 Post-ChatGPT loss: -3.8pp” |  |

*Why E28_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E29 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 2, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_TableA7 | main | Table A7, col Change, row 2 | Linear probability model, printed as proportion, effect scale is percentage points | 1308 | 0.202 |  | 1340 | 0.2 |  |  | -0.003 | -0.003 | mean_difference | percentage points |  | [-0.017, 0.011] | 0.723 |  |  | launch date | p. 40 ✓ “2” |  |
| E29_Fig6b | supporting | Figure 6, panel b, row Team size 2 | Difference in percentage points |  |  |  |  |  |  |  | -0.3pp | -0.3 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 2 Post-ChatGPT loss: -0.3pp” |  |

*Why E29_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E30 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 3, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_TableA7 | main | Table A7, col Change, row 3 | Linear probability model, printed as proportion, effect scale is percentage points | 729 | 0.113 |  | 773 | 0.115 |  |  | 0.002 | 0.002 | mean_difference | percentage points |  | [-0.009, 0.014] | 0.676 |  |  | launch date | p. 40 ✓ “3” |  |
| E30_Fig6b | supporting | Figure 6, panel b, row Team size 3 | Difference in percentage points |  |  |  |  |  |  |  | +0.2pp | 0.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 3 Post-ChatGPT gain: +0.2pp” |  |

*Why E30_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E31 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 4, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_TableA7 | main | Table A7, col Change, row 4 | Linear probability model, printed as proportion, effect scale is percentage points | 388 | 0.06 |  | 479 | 0.071 |  |  | 0.011 | 0.011 | mean_difference | percentage points |  | [0.003, 0.02] | 0.01 |  |  | launch date | p. 40 ✓ “4” |  |
| E31_Fig6b | supporting | Figure 6, panel b, row Team size 4 | Difference in percentage points |  |  |  |  |  |  |  | +1.1pp | 1.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 4 Post-ChatGPT gain: +1.1pp” |  |

*Why E31_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E32 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 5, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_TableA7 | main | Table A7, col Change, row 5 | Linear probability model, printed as proportion, effect scale is percentage points | 247 | 0.038 |  | 297 | 0.044 |  |  | 0.006 | 0.006 | mean_difference | percentage points |  | [-0.001, 0.013] | 0.087 |  |  | launch date | p. 40 ✓ “5” |  |
| E32_Fig6b | supporting | Figure 6, panel b, row Team size 5 | Difference in percentage points |  |  |  |  |  |  |  | +0.6pp | 0.6 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 5 Post-ChatGPT gain: +0.6pp” |  |

*Why E32_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E33 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on indicator for team size 5+, for Top 10 tier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_TableA7 | main | Table A7, col Change, row 5+ | Linear probability model, printed as proportion, effect scale is percentage points | 618 | 0.096 |  | 778 | 0.116 |  |  | 0.020 | 0.02 | mean_difference | percentage points |  | [0.008, 0.033] | 0.001 |  |  | launch date | p. 40 ✓ “5+” |  |
| E33_Fig6b | supporting | Figure 6, panel b, row Team size 5+ | Difference in percentage points |  |  |  |  |  |  |  | +2.0pp | 2.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “Team size 5+ Post-ChatGPT gain: +2.0pp” |  |

*Why E33_TableA7 is the main estimate:* Presented in the main tabular analysis of team size compositions.

### E34 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 1.

*No estimate mapped.*

### E35 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 2.

*No estimate mapped.*

### E36 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 3.

*No estimate mapped.*

### E37 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 4.

*No estimate mapped.*

### E38 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 5.

*No estimate mapped.*

### E39 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month, for team size 5+.

*No estimate mapped.*

### E40 — In Entrepreneurial entry and outcomes on Product Hunt, Post-ChatGPT versus Pre-ChatGPT on the logarithm of the number of entries per month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_TableA1 | main | Table A1, row Total ventures | Difference in means in levels, no covariates |  | 1664.53 | 260.26 |  | 3339.94 | 1152.12 |  |  |  |  |  |  |  |  |  |  |  | p. 34 ✓ “Total ventures” |  |
| E40_text | supporting | text | Percent change in yearly counts |  | 29326.0 |  |  | 41169.0 |  |  | 40% | 40.0 | percent_change | percent |  |  |  |  |  |  | p. 10 ✓ “Entrepreneurial entry increased sharply following the release of ChatGPT-3.5, rising by 40% from 29,326 in 2022 to 41,169 in 2023...” |  |

*Why E40_TableA1 is the main estimate:* Printed in descriptives, serves as an estimate in levels without covariates.

### Estimands without a number

- E19: Figure 5a provides a plot without labeled numeric effect sizes.
- E20: Figure 5a provides a plot without labeled numeric effect sizes.
- E21: Figure 3a provides a time series plot without numeric differences or estimates.
- E22: Figure 3b provides a time series plot without numeric differences or estimates.
- E34: Figure A1 provides a plot without labeled numeric effect sizes.
- E35: Figure A1 provides a plot without labeled numeric effect sizes.
- E36: Figure A1 provides a plot without labeled numeric effect sizes.
- E37: Figure A1 provides a plot without labeled numeric effect sizes.
- E38: Figure A1 provides a plot without labeled numeric effect sizes.
- E39: Figure A1 provides a plot without labeled numeric effect sizes.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "other" [proposed: product launch] (p. 7 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2020 (p. 6 ✓) |
| period_start_month | 4 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 7 |
| sample_size | -1 (p. 6 ✓) |
| preregistered | "not_stated" (p. 6 ✓) |
| preregistration_id | null (p. 6 ✓) |
| also_reported_in | null (p. 6 ✓) |
| incentivized | "not_stated" (p. 6 ✓) |
| focus_topic | "other" [proposed: entrepreneurship] (p. 2 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 13 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes a large dataset of product launches on Product Hunt to understand changes in entrepreneurship and venture quality before and after the release of ChatGPT-3.5." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "launching new digital products" |
| task_label | null (p. 2 ✓) |
| soc_major_group | "11" (p. 3 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "The task represents real-world entrepreneurial venture creation, encompassing various unseparated activities to launch a digital product, making it general work." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "entrepreneurs" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "before the public release of ChatGPT-3.5" (p. 5 ✓) |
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
| arm_label | "Post-ChatGPT" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "entrepreneurs" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "public release of ChatGPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-3.5" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 75 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 170/170.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team |  | reference | ✓ |  |  |  |  |  |  | Table A2, col Entrepreneurial entry: solo vs. team, row Post x Treat |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team |  | main | ✓ |  |  |  | 0.264*** | 0.04 | <0.001 | Table A2, col Entrepreneurial entry: solo vs. team, row Post x Treat |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year -3 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row −3 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year -3 | main | ✓ |  |  |  | 0.061 | 0.037 | 0.108 | Table A3, col Estimate, row −3 |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year -2 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row −2 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year -2 | main | ✓ |  |  |  | 0.047 | 0.036 | 0.192 | Table A3, col Estimate, row −2 |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year -1 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row −1 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year -1 | main | ✓ |  |  |  | -0.105 | 0.037 | 0.006 | Table A3, col Estimate, row −1 |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year 1 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row 1 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year 1 | main | ✓ |  |  |  | 0.093 | 0.031 | 0.003 | Table A3, col Estimate, row 1 |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year 2 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row 2 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year 2 | main | ✓ |  |  |  | 0.205 | 0.036 | <0.001 | Table A3, col Estimate, row 2 |
| T1 | C |  | the logarithm of the number of entries per month | solo vs. team | Event year 3 | reference | ✓ |  |  |  |  |  |  | Table A3, col Estimate, row 3 |
| T1 | T1 | C | the logarithm of the number of entries per month | solo vs. team | Event year 3 | main | ✓ |  |  |  | 0.621 | 0.046 | <0.001 | Table A3, col Estimate, row 3 |
| T1 | C |  | the logarithm of the number of entries per month | solo ventures |  | reference | ✓ |  | 1318.78 | 220.65 |  |  |  | Table A1, row Solo ventures |
| T1 | T1 | C | the logarithm of the number of entries per month | solo ventures |  | main | ✓ |  | 2798.44 | 1073.05 |  |  |  | Table A1, row Solo ventures |
| T1 | C |  | the logarithm of the number of entries per month | team ventures |  | reference | ✓ |  | 345.75 | 49.6 |  |  |  | Table A1, row Team ventures |
| T1 | T1 | C | the logarithm of the number of entries per month | team ventures |  | main | ✓ |  | 541.5 | 87.73 |  |  |  | Table A1, row Team ventures |
| T1 | C |  | indicator for one-shot entry | solo ventures |  | reference | ✓ |  | 0.951 |  |  |  |  | Figure 4, panel a, row Solo b |
| T1 | T1 | C | indicator for one-shot entry | solo ventures |  | main | ✓ |  |  |  | 0.009 |  | <0.001 | Figure 4, panel a, row Solo b |
| T1 | C |  | indicator for one-shot entry | team ventures |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel b, row Team b |
| T1 | T1 | C | indicator for one-shot entry | team ventures |  | main | ✓ |  |  |  | 0.004 |  | <0.05 | Figure 4, panel b, row Team b |
| T1 | C |  | rarity of their tag combinations | solo vs. team |  | reference | ✓ |  |  |  |  |  |  | Table A4, col Product distinctiveness: Solo vs. Team, row Post x Treat |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team |  | main | ✓ |  |  |  | 0.036*** | 0.004 | <0.001 | Table A4, col Product distinctiveness: Solo vs. Team, row Post x Treat |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year -3 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row −3 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year -3 | main | ✓ |  |  |  | -0.004 | 0.008 | 0.613 | Table A5, col Estimate, row −3 |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year -2 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row −2 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year -2 | main | ✓ |  |  |  | -0.006 | 0.007 | 0.411 | Table A5, col Estimate, row −2 |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year -1 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row −1 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year -1 | main | ✓ |  |  |  | -0.005 | 0.009 | 0.552 | Table A5, col Estimate, row −1 |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year 1 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row 1 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year 1 | main | ✓ |  |  |  | 0.028 | 0.006 | <0.001 | Table A5, col Estimate, row 1 |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year 2 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row 2 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year 2 | main | ✓ |  |  |  | 0.037 | 0.005 | <0.001 | Table A5, col Estimate, row 2 |
| T1 | C |  | rarity of their tag combinations | solo vs. team | Event year 3 | reference | ✓ |  |  |  |  |  |  | Table A5, col Estimate, row 3 |
| T1 | T1 | C | rarity of their tag combinations | solo vs. team | Event year 3 | main | ✓ |  |  |  | 0.037 | 0.006 | <0.001 | Table A5, col Estimate, row 3 |
| T1 | C |  | solo share | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2 |
| T1 | T1 | C | solo share | full sample |  | main | ✓ |  |  |  | -0.324 |  | <0.001 | Figure 2 |
| T1 | T1 | C | solo share | full sample |  | robustness |  |  |  |  | -0.315 |  | <0.001 | Figure A3, panel a |
| T1 | T1 | C | solo share | full sample |  | robustness |  |  |  |  | -0.324 |  | <0.001 | Figure A3, panel b |
| T1 | T1 | C | solo share | full sample |  | robustness |  |  |  |  | -0.401 |  | <0.001 | Figure A3, panel c |
| T1 | T1 | C | solo share | full sample |  | robustness |  |  |  |  | -0.439 |  | <0.001 | Figure A3, panel d |
| T1 | C |  | indicator equal to one if a newly launched venture is team-based | Top 10 tier |  | reference | ✓ | 6616 | 0.497 |  |  |  |  | Table A6, col Change, row Top 10 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 10 tier |  | main | ✓ | 6919 | 0.53 |  | 0.033 |  | 0.006 | Table A6, col Change, row Top 10 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 10 tier |  | supporting |  |  |  |  | +3.3pp |  |  | Figure 6, panel a, row Top 10 |
| T1 | C |  | indicator equal to one if a newly launched venture is team-based | Top 30 tier |  | reference | ✓ | 18043 | 0.381 |  |  |  |  | Table A6, col Change, row Top 30 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 30 tier |  | main | ✓ | 18867 | 0.395 |  | 0.014 |  | 0.057 | Table A6, col Change, row Top 30 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 30 tier |  | supporting |  |  |  |  | +1.4pp |  |  | Figure 6, panel a, row Top 30 |
| T1 | C |  | indicator equal to one if a newly launched venture is team-based | Top 50 tier |  | reference | ✓ | 22196 | 0.344 |  |  |  |  | Table A6, col Change, row Top 50 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 50 tier |  | main | ✓ | 26831 | 0.339 |  | -0.005 |  | 0.389 | Table A6, col Change, row Top 50 |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | Top 50 tier |  | supporting |  |  |  |  | -0.5pp |  |  | Figure 6, panel a, row Top 50 |
| T1 | C |  | indicator equal to one if a newly launched venture is team-based | full sample |  | reference | ✓ | 22405 | 0.342 |  |  |  |  | Table A6, col Change, row All |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | full sample |  | main | ✓ | 58353 | 0.191 |  | -0.151 |  | <0.001 | Table A6, col Change, row All |
| T1 | T1 | C | indicator equal to one if a newly launched venture is team-based | full sample |  | supporting |  |  |  |  | -2.0pp |  |  | Figure 6, panel a, row All |
| T1 | C |  | indicator for team size 1 | Top 10 tier |  | reference | ✓ | 3171 | 0.491 |  |  |  |  | Table A7, col Change, row 1 |
| T1 | T1 | C | indicator for team size 1 | Top 10 tier |  | main | ✓ | 3036 | 0.453 |  | -0.038 |  | 0.002 | Table A7, col Change, row 1 |
| T1 | T1 | C | indicator for team size 1 | Top 10 tier |  | supporting |  |  |  |  | -3.8pp |  |  | Figure 6, panel b, row Team size 1 |
| T1 | C |  | indicator for team size 2 | Top 10 tier |  | reference | ✓ | 1308 | 0.202 |  |  |  |  | Table A7, col Change, row 2 |
| T1 | T1 | C | indicator for team size 2 | Top 10 tier |  | main | ✓ | 1340 | 0.2 |  | -0.003 |  | 0.723 | Table A7, col Change, row 2 |
| T1 | T1 | C | indicator for team size 2 | Top 10 tier |  | supporting |  |  |  |  | -0.3pp |  |  | Figure 6, panel b, row Team size 2 |
| T1 | C |  | indicator for team size 3 | Top 10 tier |  | reference | ✓ | 729 | 0.113 |  |  |  |  | Table A7, col Change, row 3 |
| T1 | T1 | C | indicator for team size 3 | Top 10 tier |  | main | ✓ | 773 | 0.115 |  | 0.002 |  | 0.676 | Table A7, col Change, row 3 |
| T1 | T1 | C | indicator for team size 3 | Top 10 tier |  | supporting |  |  |  |  | +0.2pp |  |  | Figure 6, panel b, row Team size 3 |
| T1 | C |  | indicator for team size 4 | Top 10 tier |  | reference | ✓ | 388 | 0.06 |  |  |  |  | Table A7, col Change, row 4 |
| T1 | T1 | C | indicator for team size 4 | Top 10 tier |  | main | ✓ | 479 | 0.071 |  | 0.011 |  | 0.01 | Table A7, col Change, row 4 |
| T1 | T1 | C | indicator for team size 4 | Top 10 tier |  | supporting |  |  |  |  | +1.1pp |  |  | Figure 6, panel b, row Team size 4 |
| T1 | C |  | indicator for team size 5 | Top 10 tier |  | reference | ✓ | 247 | 0.038 |  |  |  |  | Table A7, col Change, row 5 |
| T1 | T1 | C | indicator for team size 5 | Top 10 tier |  | main | ✓ | 297 | 0.044 |  | 0.006 |  | 0.087 | Table A7, col Change, row 5 |
| T1 | T1 | C | indicator for team size 5 | Top 10 tier |  | supporting |  |  |  |  | +0.6pp |  |  | Figure 6, panel b, row Team size 5 |
| T1 | C |  | indicator for team size 5+ | Top 10 tier |  | reference | ✓ | 618 | 0.096 |  |  |  |  | Table A7, col Change, row 5+ |
| T1 | T1 | C | indicator for team size 5+ | Top 10 tier |  | main | ✓ | 778 | 0.116 |  | 0.020 |  | 0.001 | Table A7, col Change, row 5+ |
| T1 | T1 | C | indicator for team size 5+ | Top 10 tier |  | supporting |  |  |  |  | +2.0pp |  |  | Figure 6, panel b, row Team size 5+ |
| T1 | C |  | the logarithm of the number of entries per month | full sample |  | reference | ✓ |  | 1664.53 | 260.26 |  |  |  | Table A1, row Total ventures |
| T1 | T1 | C | the logarithm of the number of entries per month | full sample |  | main | ✓ |  | 3339.94 | 1152.12 |  |  |  | Table A1, row Total ventures |
| T1 | T1 | C | the logarithm of the number of entries per month | full sample |  | supporting |  |  | 41169.0 |  | 40% |  |  | text |

### Checks: 49 failing, 111 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.061 does not appear in its quote
- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = 0.047 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.093 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = 0.205 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 1318.78 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 220.65 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 2798.44 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1073.05 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 345.75 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 49.6 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 541.5 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 87.73 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = -0.004 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = -0.006 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = -0.005 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.028 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = 0.037 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = 0.037 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 0.497 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.033 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.381 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 0.395 does not appear in its quote
- **fail** `tasks[0].results[46].effect:effect_value` number_not_in_quote: effect_value = 0.014 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.344 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 0.339 does not appear in its quote
- **fail** `tasks[0].results[49].effect:effect_value` number_not_in_quote: effect_value = -0.005 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.491 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 0.453 does not appear in its quote
- **fail** `tasks[0].results[55].effect:effect_value` number_not_in_quote: effect_value = -0.038 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 0.202 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 0.2 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.003 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.113 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 0.115 does not appear in its quote
- **fail** `tasks[0].results[61].effect:effect_value` number_not_in_quote: effect_value = 0.002 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 0.06 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.071 does not appear in its quote
- **fail** `tasks[0].results[64].effect:effect_value` number_not_in_quote: effect_value = 0.011 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 0.038 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 0.044 does not appear in its quote
- **fail** `tasks[0].results[67].effect:effect_value` number_not_in_quote: effect_value = 0.006 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 0.096 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.116 does not appear in its quote
- **fail** `tasks[0].results[70].effect:effect_value` number_not_in_quote: effect_value = 0.02 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 1664.53 does not appear in its quote
- **fail** `tasks[0].results[72].stats:sd` number_not_in_quote: sd = 260.26 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 3339.94 does not appear in its quote
- **fail** `tasks[0].results[73].stats:sd` number_not_in_quote: sd = 1152.12 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 128 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.108 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.192 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 128 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:p_value` number_on_page_not_in_quote: p_value = 0.613 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.411 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.552 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 6616 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 6919 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.056 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 18043 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 18867 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 22196 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 26831 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.389 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 3171 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 3036 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 1308 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 1340 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:p_value` number_on_page_not_in_quote: p_value = 0.723 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 729 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 773 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:p_value` number_on_page_not_in_quote: p_value = 0.676 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 388 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].stats:n` number_on_page_not_in_quote: n = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].stats:n` number_on_page_not_in_quote: n = 247 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].stats:n` number_on_page_not_in_quote: n = 297 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:p_value` number_on_page_not_in_quote: p_value = 0.087 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 40 in both runs, 0 only here, 0 only in r2
- estimates: 45 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 3/4, arms 11/16
- design cells over 0 runs and the primary: 24 agree, 9 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: -1 by 2 of 3 readings; also 160143 (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[0].soc_major_group`: '11' by 2 of 3 readings; also 15 (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].ai_measure`: 3 readings, no majority: adoption (1), other (1), exposure (1)
