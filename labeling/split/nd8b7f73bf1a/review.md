# Split extraction, a trial — GenAI-Assisted Writing and Academic Performance: Evidence from the Social and Behavioral Sciences (nd8b7f73bf1a)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 592,332 input and 242,278 output tokens, about $4.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Scientific publication | Researchers authoring and publishing peer-reviewed journal articles over the period 2019-2025. | Authors with at least one publication before and after ChatGPT release in Economics, Psychology, and Other Social Sciences. | p. 2 ✓ “We construct an author-level panel of peer-reviewed publications from 2019 to 2025 in Economics, Psychology, and the Other Social Sciences” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-writers | Did not show post-ChatGPT increase in GenAI-associated linguistic markers | Matched comparison authors | 53709 | p. 17 ✓ “The final sample comprises 107,418 researchers, consisting of 53,709 researchers classified as GenAI-assisted writers and an equal number of matched comparison authors.” | p. 16 ✓ “We implement one-to-one nearest-neighbor propensity-score matching to construct a comparison group of researchers with similar pre-treatment characteristics.” |
| T1 | T1 |  |  | GenAI-assisted writers | GenAI-assisted writing, identified by increased post-ChatGPT use of selected lexical markers | Researchers whose published writing shows evidence consistent with GenAI assistance | 53709 | p. 17 ✓ “The final sample comprises 107,418 researchers, consisting of 53,709 researchers classified as GenAI-assisted writers and an equal number of matched comparison authors.” | p. 2 ✓ “we classify authors as GenAI-assisted writers when these markers become more prevalent in their publication titles and abstracts relative to their own pre-ChatGPT baseline.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_prod | Scientific productivity | annual number of publications | up | performance | output_count | productivity_time | worker | annual number of peer-reviewed articles, including author-years with zero output | p. 10 ✓ “Scientific productivity is measured by the annual number of peer-reviewed articles, including author-years with zero output.” |
| O_jp_mean | Average journal placement | mean SCImago Journal Rank (SJR) | up | performance | rating | productivity_quality | worker | calculated as the mean SJR across the articles the author published that year | p. 11 ✓ “For every author-year, we calculate the mean SJR across the articles the author published that year” |
| O_top5 | Publications in top-5% journals | count | up | performance | output_count | productivity_time | worker | annual number of papers published in journals ranked in the top 5% of their field | p. 25 ✓ “For publication counts, we distinguish between papers in top-5% journals, as defined in Section 3.1, and papers outside this tier.” |
| O_other_pubs | Publications outside top-5% journals | count | up | performance | output_count | productivity_time | worker | annual number of papers published in journals outside the top 5% | p. 61 ✓ “Column (1) counts publications outside the top 5% of journals within the field” |
| O_jp_max | Maximum journal placement | maximum SJR | up | performance | rating | productivity_quality | worker | the maximum SJR across the journals in which an author publishes each year | p. 25 ✓ “For journal placement, we track the maximum, mean, and minimum SJR across the journals in which an author publishes each year” |
| O_jp_min | Minimum journal placement | minimum SJR | up | performance | rating | productivity_quality | worker | the minimum SJR across the journals in which an author publishes each year | p. 25 ✓ “Minimum placement falls by approximately 1.8%, 2.3%, and 3.3%, respectively.” |
| O_coauthors | Scientific collaboration | number of distinct coauthors | neutral | behaviour |  | other | worker | calculated directly from each author's publication record | p. 28 ✓ “The first, the annual number of distinct coauthors, reflects the extent of researchers’ collaboration networks in a given year.” |
| O_single | Single-authored output | annual number of single-authored papers | up | performance | output_count | productivity_time | worker | calculated directly from each author's publication record | p. 28 ✓ “The second, the annual number of single-authored papers, captures whether increased output also appears in work produced without coauthors.” |
| O_mtld | Textual Lexical Diversity | MTLD score | neutral | performance | other | other | worker | how long a text can sustain a given type-token ratio before repeated words push it below that level | p. 14 ✓ “we compute the Measure of Textual Lexical Diversity (MTLD), which is constructed without reference to the selected terms.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_prod_full_2023 | T1 | T1 vs C | O_prod | full sample | 2023 | association |  | Table A3, Table A10, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2 | In Task_1, T1 versus C1 on O_prod, for full sample, at 2023 | p. 3 ✓ “Our results show that GenAI-assisted writing is associated with substantial and growing” |
| E_prod_full_2024 | T1 | T1 vs C | O_prod | full sample | 2024 | association |  | Table A3, Table A10, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2 | In Task_1, T1 versus C1 on O_prod, for full sample, at 2024 | p. 3 ✓ “Relative to comparison authors, publication output rises by approximately 19% in 2023, 42% in 2024, and 72% in 2025.” |
| E_prod_full_2025 | T1 | T1 vs C | O_prod | full sample | 2025 | association |  | Table A3, Table A10, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2 | In Task_1, T1 versus C1 on O_prod, for full sample, at 2025 | p. 60 ✓ “Table A3: Effect of GenAI-Assisted Writing on Scientific Productivity and Journal placement” |
| E_jp_mean_full_2023 | T1 | T1 vs C | O_jp_mean | full sample | 2023 | association |  | Table A3, Table A5, Table A10, Table A11, Table A12, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2, Figure 3 | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2023 | p. 3 ✓ “At the same time, mean journal placement does not change significantly in 2023 but increases modestly, by approximately 1%, in both 2024 and 2025.” |
| E_jp_mean_full_2024 | T1 | T1 vs C | O_jp_mean | full sample | 2024 | association |  | Table A3, Table A5, Table A10, Table A11, Table A12, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2, Figure 3 | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2024 | p. 24 ✓ “The transformed estimate is approximately 0.25% in 2023 and is statistically insignificant. It rises to approximately 1% in both 2024 and 2025” |
| E_jp_mean_full_2025 | T1 | T1 vs C | O_jp_mean | full sample | 2025 | association |  | Table A3, Table A5, Table A10, Table A11, Table A12, Table A14, Table A15, Table A17, Table A18, Table A19, Table A20, Table A21, Table A22, Table A23, Table A24, Figure 2, Figure 3 | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2025 | p. 60 ✓ “The dependent variable is either the annual number of papers (Productivity) or the annual mean journal impact measure (Journal placement).” |
| E_other_pubs_full_2023 | T1 | T1 vs C | O_other_pubs | full sample | 2023 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2023 | p. 25 ✓ “Publications outside the top-5% tier increase by approximately 19% in 2023, 42% in 2024, and 71% in 2025” |
| E_other_pubs_full_2024 | T1 | T1 vs C | O_other_pubs | full sample | 2024 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2024 | p. 61 ✓ “Table A4: Effect on Publication Counts by Journal Impact” |
| E_other_pubs_full_2025 | T1 | T1 vs C | O_other_pubs | full sample | 2025 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2025 | p. 61 ✓ “The dependent variable is the annual number of papers.” |
| E_top5_full_2023 | T1 | T1 vs C | O_top5 | full sample | 2023 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_top5, for full sample, at 2023 | p. 25 ✓ “and publications in top-5% journals increase by approximately 19%, 42%, and 81%, respectively.” |
| E_top5_full_2024 | T1 | T1 vs C | O_top5 | full sample | 2024 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_top5, for full sample, at 2024 | p. 61 ✓ “Column (2) counts publications in top 5% journals within the field.” |
| E_top5_full_2025 | T1 | T1 vs C | O_top5 | full sample | 2025 | association |  | Table A4, Table A13, Figure 3 | In Task_1, T1 versus C1 on O_top5, for full sample, at 2025 | p. 71 ✓ “The dependent variable in column (2) is the number of publications in the top 5% of the journal-impact distribution.” |
| E_jp_max_full_2023 | T1 | T1 vs C | O_jp_max | full sample | 2023 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2023 | p. 25 ✓ “Maximum placement rises by approximately 2.2% in 2023, 4.0% in 2024, and 5.0% in 2025, roughly five times the effect on the average.” |
| E_jp_max_full_2024 | T1 | T1 vs C | O_jp_max | full sample | 2024 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2024 | p. 62 ✓ “Table A5: Effect on Publication Portfolios’ Journal Impact Metrics” |
| E_jp_max_full_2025 | T1 | T1 vs C | O_jp_max | full sample | 2025 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2025 | p. 62 ✓ “The dependent variables are the mean, maximum, and minimum journal impact measure of the journals in which a researcher publishes in a given year.” |
| E_jp_min_full_2023 | T1 | T1 vs C | O_jp_min | full sample | 2023 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2023 | p. 25 ✓ “The upper- and lower-tail estimates are statistically significant in every post-treatment year.” |
| E_jp_min_full_2024 | T1 | T1 vs C | O_jp_min | full sample | 2024 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2024 | p. 69 ✓ “The dependent variables are the mean, maximum, and minimum journal placement in the author’s annual publication portfolio” |
| E_jp_min_full_2025 | T1 | T1 vs C | O_jp_min | full sample | 2025 | association |  | Table A5, Table A11, Table A12, Figure 3 | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2025 | p. 69 ✓ “Table A11: Effect of GenAI-Assisted Writing on Journal Placement Distribution: Without Collaboration-Mode Controls” |
| E_coauthors_full_2023 | T1 | T1 vs C | O_coauthors | full sample | 2023 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2023 | p. 29 ✓ “The transformed estimates imply increases of approximately 7% in 2023, 12% in 2024, and 17% in 2025 relative to matched comparison authors.” |
| E_coauthors_full_2024 | T1 | T1 vs C | O_coauthors | full sample | 2024 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2024 | p. 63 ✓ “Table A6: Effect of GenAI-Assisted Writing on Collaboration” |
| E_coauthors_full_2025 | T1 | T1 vs C | O_coauthors | full sample | 2025 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2025 | p. 63 ✓ “The dependent variables are the annual number of distinct coauthors and the annual number of single-authored papers.” |
| E_single_full_2023 | T1 | T1 vs C | O_single | full sample | 2023 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_single, for full sample, at 2023 | p. 31 ✓ “papers are insignificant in 2023 but become positive and statistically significant in 2024 and 2025” |
| E_single_full_2024 | T1 | T1 vs C | O_single | full sample | 2024 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_single, for full sample, at 2024 | p. 30 ✓ “In proportional terms, the number of single-authored papers increases by roughly 13% in 2024 and 36% in 2025.” |
| E_single_full_2025 | T1 | T1 vs C | O_single | full sample | 2025 | association |  | Table A6, Figure 4 | In Task_1, T1 versus C1 on O_single, for full sample, at 2025 | p. 29 ✓ “The specification for single-authored output analogously controls for the annual number of distinct coauthors.” |
| E_mtld_full_2023 | T1 | T1 vs C | O_mtld | full sample | 2023 | association |  | Table A16, Figure A3 | In Task_1, T1 versus C1 on O_mtld, for full sample, at 2023 | p. 39 ✓ “MTLD increases by nearly 1.5% in 2023, 4% in 2024, and 10% in 2025.” |
| E_mtld_full_2024 | T1 | T1 vs C | O_mtld | full sample | 2024 | association |  | Table A16, Figure A3 | In Task_1, T1 versus C1 on O_mtld, for full sample, at 2024 | p. 74 ✓ “Table A16: Effect of GenAI-Assisted Writing on Lexical Shift” |
| E_mtld_full_2025 | T1 | T1 vs C | O_mtld | full sample | 2025 | association |  | Table A16, Figure A3 | In Task_1, T1 versus C1 on O_mtld, for full sample, at 2025 | p. 74 ✓ “The treatment indicator identifies researchers classified as GenAI-assisted writers based on an increase in the prevalence of GenAI-related terms following the introduction of ChatGPT.” |
| E_prod_native_2023 | T1 | T1 vs C | O_prod | Native | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Native, at 2023 | p. 65 ✓ “Table A8: Heterogeneous Effects of GenAI-Assisted Writing” |
| E_prod_native_2024 | T1 | T1 vs C | O_prod | Native | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Native, at 2024 | p. 33 ✓ “The figure reports estimates of the baseline PPML specification separately for the indicated subsamples.” |
| E_prod_native_2025 | T1 | T1 vs C | O_prod | Native | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Native, at 2025 | p. 33 ✓ “Panel (a) compares researchers in native English-speaking countries with those in countries classified as linguistically distant from English.” |
| E_jp_mean_native_2023 | T1 | T1 vs C | O_jp_mean | Native | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2023 | p. 66 ✓ “Panel A distinguishes native English-speaking and linguistically distant countries based on the CLE index” |
| E_jp_mean_native_2024 | T1 | T1 vs C | O_jp_mean | Native | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2024 | p. 66 ✓ “Each column reports estimates for the subsample specified in the corresponding column heading.” |
| E_jp_mean_native_2025 | T1 | T1 vs C | O_jp_mean | Native | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2025 | p. 35 ✓ “The corresponding estimates for researchers in native English-speaking countries are small, negative, and statistically insignificant.” |
| E_prod_distant_2023 | T1 | T1 vs C | O_prod | Distant | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant, at 2023 | p. 35 ✓ “2025 estimates correspond to productivity increases of approximately 57% for researchers in native English-speaking countries and 97% for researchers in linguistically distant countries” |
| E_prod_distant_2024 | T1 | T1 vs C | O_prod | Distant | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant, at 2024 | p. 33 ✓ “The corresponding 95% confidence intervals are transformed analogously.” |
| E_prod_distant_2025 | T1 | T1 vs C | O_prod | Distant | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant, at 2025 | p. 33 ✓ “Coefficients are transformed into percentage effects” |
| E_jp_mean_distant_2023 | T1 | T1 vs C | O_jp_mean | Distant | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2023 | p. 35 ✓ “For researchers in linguistically distant countries, average placement increases by around 1.6% in 2023, 2.2% in 2024, and 2.3% in 2025, with all three estimates statistically significant.” |
| E_jp_mean_distant_2024 | T1 | T1 vs C | O_jp_mean | Distant | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2024 | p. 33 ✓ “The outcomes are annual publication counts (Productivity) and the mean journal placement across an author’s publications.” |
| E_jp_mean_distant_2025 | T1 | T1 vs C | O_jp_mean | Distant | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2025 | p. 33 ✓ “All specifications include researcher and year fixed effects and control for the annual number of coauthors and single-author publication status.” |
| E_prod_dist_vs_nat_2023 | T1 | T1 vs C | O_prod | Distant vs Native | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2023 | p. 34 ✓ “The difference of roughly 40 percentage points is statistically significant at the 1% level.” |
| E_prod_dist_vs_nat_2024 | T1 | T1 vs C | O_prod | Distant vs Native | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2024 | p. 33 ✓ “D reports the difference between subgroup effects in 2025, expressed in percentage points based on the transformed PPML estimates.” |
| E_prod_dist_vs_nat_2025 | T1 | T1 vs C | O_prod | Distant vs Native | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2025 | p. 33 ✓ “Statistical significance of these differences is tested on the underlying untransformed PPML coefficients using a two-sided z-test.” |
| E_jp_mean_dist_vs_nat_2023 | T1 | T1 vs C | O_jp_mean | Distant vs Native | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2023 | p. 33 ✓ “Significance levels for coefficient differences: *p < 0.10, **p < 0.05, and ***p < 0.01.” |
| E_jp_mean_dist_vs_nat_2024 | T1 | T1 vs C | O_jp_mean | Distant vs Native | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2024 | p. 35 ✓ “Thus, the linguistic-distance results indicate not only larger publication-output gains but also a modest relative improvement in average journal placement among researchers facing greater linguistic distance from English.” |
| E_jp_mean_dist_vs_nat_2025 | T1 | T1 vs C | O_jp_mean | Distant vs Native | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2025 | p. 34 ✓ “This pattern is consistent with the view that GenAI-assisted writing may be especially useful in settings where publishing in English creates additional barriers.” |
| E_prod_early_2023 | T1 | T1 vs C | O_prod | Early | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early, at 2023 | p. 33 ✓ “Panel (b) compares early-career and senior researchers.” |
| E_prod_early_2024 | T1 | T1 vs C | O_prod | Early | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early, at 2024 | p. 66 ✓ “Panel B distinguishes early-career and senior researchers” |
| E_prod_early_2025 | T1 | T1 vs C | O_prod | Early | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early, at 2025 | p. 35 ✓ “By career stage, average placement increases modestly for senior researchers in 2024 and 2025, by approximately 1.6% and 1.5%, respectively, and the estimates for early-career researchers remain statistically insignificant.” |
| E_jp_mean_early_2023 | T1 | T1 vs C | O_jp_mean | Early | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2023 | p. 31 ✓ “This distinction captures key differences in professional experience, publication networks, and exposure to digital tools” |
| E_jp_mean_early_2024 | T1 | T1 vs C | O_jp_mean | Early | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2024 | p. 31 ✓ “which may moderate both the likelihood of GenAI adoption and its impact on productivity.” |
| E_jp_mean_early_2025 | T1 | T1 vs C | O_jp_mean | Early | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2025 | p. 35 ✓ “The 2025 difference between the career groups is itself not statistically significant.” |
| E_prod_senior_2023 | T1 | T1 vs C | O_prod | Senior | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Senior, at 2023 | p. 47 ✓ “Established researchers likely face fewer writing-related constraints to begin with” |
| E_prod_senior_2024 | T1 | T1 vs C | O_prod | Senior | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Senior, at 2024 | p. 47 ✓ “and their placement gains are more consistent with a larger stock of ongoing projects that additional writing capacity helps bring to completion.” |
| E_prod_senior_2025 | T1 | T1 vs C | O_prod | Senior | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Senior, at 2025 | p. 31 ✓ “Career stage is measured by the number of years since a researcher’s first recorded publication.” |
| E_jp_mean_senior_2023 | T1 | T1 vs C | O_jp_mean | Senior | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2023 | p. 47 ✓ “The seniority pattern, however, points to a different mechanism.” |
| E_jp_mean_senior_2024 | T1 | T1 vs C | O_jp_mean | Senior | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2024 | p. 34 ✓ “This may reflect the value of writing assistance for scholars with less accumulated publishing experience, but it may also capture differences in the propensity to adopt new digital tools.” |
| E_jp_mean_senior_2025 | T1 | T1 vs C | O_jp_mean | Senior | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2025 | p. 9 ✓ “And established researchers hold a larger stock of ongoing projects that additional writing capacity can bring to completion, which pulls in the opposite direction.” |
| E_prod_early_vs_sen_2023 | T1 | T1 vs C | O_prod | Early vs Senior | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2023 | p. 9 ✓ “The prediction concerns the net effect of these forces.” |
| E_prod_early_vs_sen_2024 | T1 | T1 vs C | O_prod | Early vs Senior | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2024 | p. 9 ✓ “This yields our fourth hypothesis.” |
| E_prod_early_vs_sen_2025 | T1 | T1 vs C | O_prod | Early vs Senior | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2025 | p. 9 ✓ “Productivity gains from GenAI-assisted writing are larger for earlier-career researchers and for authors in linguistically distant countries, the groups facing the highest writing costs.” |
| E_jp_mean_early_vs_sen_2023 | T1 | T1 vs C | O_jp_mean | Early vs Senior | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2023 | p. 36 ✓ “This supports Hypothesis 4, although a larger effect among earlier-career researchers may also reflect greater familiarity with new digital tools rather than greater writing need.” |
| E_jp_mean_early_vs_sen_2024 | T1 | T1 vs C | O_jp_mean | Early vs Senior | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2024 | p. 48 ✓ “The larger gains among early-career researchers and authors from linguistically distant countries suggest that GenAI may reduce some writing-related barriers rather than reinforce a Matthew effect” |
| E_jp_mean_early_vs_sen_2025 | T1 | T1 vs C | O_jp_mean | Early vs Senior | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2025 | p. 47 ✓ “Early-career researchers may therefore benefit particularly strongly because initial productivity gains can compound into greater opportunities later in their careers.” |
| E_prod_female_2023 | T1 | T1 vs C | O_prod | Female | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female, at 2023 | p. 33 ✓ “Panel (c) compares female and male researchers.” |
| E_prod_female_2024 | T1 | T1 vs C | O_prod | Female | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female, at 2024 | p. 66 ✓ “Panel C distinguishes female and male researchers” |
| E_prod_female_2025 | T1 | T1 vs C | O_prod | Female | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female, at 2025 | p. 31 ✓ “Gender is included in our analysis to explore potential gender differences in the uptake and effects of GenAI” |
| E_jp_mean_female_2023 | T1 | T1 vs C | O_jp_mean | Female | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2023 | p. 31 ✓ “Understanding whether GenAI narrows or amplifies these gaps is relevant from both an equity and policy perspective.” |
| E_jp_mean_female_2024 | T1 | T1 vs C | O_jp_mean | Female | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2024 | p. 48 ✓ “We also find similar effects for female and male authors classified as GenAI-assisted writers.” |
| E_jp_mean_female_2025 | T1 | T1 vs C | O_jp_mean | Female | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2025 | p. 48 ✓ “This does not necessarily contradict Tang et al. (2025), who examine aggregate post-ChatGPT productivity growth.” |
| E_prod_male_2023 | T1 | T1 vs C | O_prod | Male | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Male, at 2023 | p. 48 ✓ “Our empirical strategy estimates post-launch returns among GenAI-assisted writers, not adoption.” |
| E_prod_male_2024 | T1 | T1 vs C | O_prod | Male | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Male, at 2024 | p. 48 ✓ “Aggregate gender gaps may therefore reflect differences in uptake, access, or group composition.” |
| E_prod_male_2025 | T1 | T1 vs C | O_prod | Male | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Male, at 2025 | p. 34 ✓ “Prior evidence suggests that GenAI may affect academic productivity of males and females unevenly.” |
| E_jp_mean_male_2023 | T1 | T1 vs C | O_jp_mean | Male | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2023 | p. 34 ✓ “Our analysis, however, estimates a different margin—we examine the effect of GenAI-assisted writing separately within female and male researcher subsamples” |
| E_jp_mean_male_2024 | T1 | T1 vs C | O_jp_mean | Male | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2024 | p. 34 ✓ “using annual peer-reviewed publication outcomes and a treatment definition based on linguistic evidence of GenAI-assisted writing.” |
| E_jp_mean_male_2025 | T1 | T1 vs C | O_jp_mean | Male | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2025 | p. 34 ✓ “The similar estimates for female and male researchers therefore do not imply that gender differences in GenAI adoption are absent.” |
| E_prod_fem_vs_male_2023 | T1 | T1 vs C | O_prod | Female vs Male | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2023 | p. 34 ✓ “Rather, they suggest that GenAI-assisted writing is associated with comparable publication gains for both female and male researchers.” |
| E_prod_fem_vs_male_2024 | T1 | T1 vs C | O_prod | Female vs Male | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2024 | p. 36 ✓ “Effects do not differ meaningfully by gender or broad scientific field, and are significantly larger in coding-intensive than in writing-intensive subfields.” |
| E_prod_fem_vs_male_2025 | T1 | T1 vs C | O_prod | Female vs Male | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2025 | p. 35 ✓ “The field-specific results are more mixed.” |
| E_jp_mean_fem_vs_male_2023 | T1 | T1 vs C | O_jp_mean | Female vs Male | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2023 | p. 67 ✓ “Table A9: Field-Specific Effects of GenAI-Assisted Writing” |
| E_jp_mean_fem_vs_male_2024 | T1 | T1 vs C | O_jp_mean | Female vs Male | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2024 | p. 67 ✓ “The dependent variable is the annual number of publications by researcher in the productivity models and the average journal impact measure of the researcher’s publications in a given year in the journal placement models.” |
| E_jp_mean_fem_vs_male_2025 | T1 | T1 vs C | O_jp_mean | Female vs Male | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2025 | p. 67 ✓ “Estimates are obtained from the PPML event-study specification in Equation (1), estimated separately by researchers’ main field.” |
| E_prod_econ_2023 | T1 | T1 vs C | O_prod | Economics | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Economics, at 2023 | p. 67 ✓ “All outcomes enter the PPML models in levels.” |
| E_prod_econ_2024 | T1 | T1 vs C | O_prod | Economics | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Economics, at 2024 | p. 67 ✓ “The omitted reference year is 2022.” |
| E_prod_econ_2025 | T1 | T1 vs C | O_prod | Economics | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Economics, at 2025 | p. 33 ✓ “Panel (d) estimates the effects separately for Economics, Psychology, and the Other Social Sciences.” |
| E_jp_mean_econ_2023 | T1 | T1 vs C | O_jp_mean | Economics | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2023 | p. 30 ✓ “We examine field heterogeneity by estimating the event-study specification separately for Economics, Psychology, and the Other Social Sciences.” |
| E_jp_mean_econ_2024 | T1 | T1 vs C | O_jp_mean | Economics | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2024 | p. 30 ✓ “Economics and Psychology tend to rely more heavily on formal modeling, statistical inference, experimental or quasi-experimental designs, and computational tools” |
| E_jp_mean_econ_2025 | T1 | T1 vs C | O_jp_mean | Economics | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2025 | p. 30 ✓ “whereas the Other Social Sciences include a broader mix of quantitative, qualitative, theoretical, and interpretive approaches.” |
| E_prod_psych_2023 | T1 | T1 vs C | O_prod | Psychology | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology, at 2023 | p. 32 ✓ “GenAI-assisted writing are concentrated in more technical research environments or also emerge in fields where argument and narrative exposition play a larger role” |
| E_prod_psych_2024 | T1 | T1 vs C | O_prod | Psychology | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology, at 2024 | p. 34 ✓ “The field-specific estimates also indicate broad-based productivity increases.” |
| E_prod_psych_2025 | T1 | T1 vs C | O_prod | Psychology | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology, at 2025 | p. 34 ✓ “so the differences across fields are negligible.” |
| E_jp_mean_psych_2023 | T1 | T1 vs C | O_jp_mean | Psychology | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2023 | p. 35 ✓ “In 2025, average placement increases by nearly 2.4% in Economics and 1.1% in the Other Social Sciences” |
| E_jp_mean_psych_2024 | T1 | T1 vs C | O_jp_mean | Psychology | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2024 | p. 36 ✓ “although both estimates are statistically significant only at the 10% level.” |
| E_jp_mean_psych_2025 | T1 | T1 vs C | O_jp_mean | Psychology | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2025 | p. 35 ✓ “The estimate for Psychology is slightly negative, at roughly −0.4%.” |
| E_prod_other_2023 | T1 | T1 vs C | O_prod | Other Social Sciences | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2023 | p. 33 ✓ “"D (see notes)" in Panel (d) refers to pairwise differences in treatment effects relative to Economics” |
| E_prod_other_2024 | T1 | T1 vs C | O_prod | Other Social Sciences | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2024 | p. 33 ✓ “calculated as the comparison field minus Economics in 2025.” |
| E_prod_other_2025 | T1 | T1 vs C | O_prod | Other Social Sciences | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2025 | p. 33 ✓ “For Psychology, (D=0.2) for productivity and (D=-2.8) for journal placement.” |
| E_jp_mean_other_2023 | T1 | T1 vs C | O_jp_mean | Other Social Sciences | 2023 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2023 | p. 33 ✓ “For the Other Social Sciences, (D=3.0) for productivity and (D=-1.3) for journal placement.” |
| E_jp_mean_other_2024 | T1 | T1 vs C | O_jp_mean | Other Social Sciences | 2024 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2024 | p. 36 ✓ “Placement effects are concentrated in writing-intensive subfields, among researchers in linguistically distant countries, in Economics and the Other Social Sciences, and among senior researchers.” |
| E_jp_mean_other_2025 | T1 | T1 vs C | O_jp_mean | Other Social Sciences | 2025 | association |  | Table A9, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2025 | p. 36 ✓ “They remain much smaller than the productivity effects, so the support for Hypothesis 2a rests on specific groups rather than on a broad-based improvement across researchers.” |
| E_prod_psych_vs_econ_2023 | T1 | T1 vs C | O_prod | Psychology vs Economics | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2023 | p. 33 ✓ “Panel (e) compares researchers affiliated with writing-intensive and coding-intensive subfields.” |
| E_prod_psych_vs_econ_2024 | T1 | T1 vs C | O_prod | Psychology vs Economics | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2024 | p. 32 ✓ “The exploratory task orientation analysis shows positive productivity effects in both writing- and coding-intensive subfields.” |
| E_prod_psych_vs_econ_2025 | T1 | T1 vs C | O_prod | Psychology vs Economics | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2025 | p. 34 ✓ “By 2025, the transformed estimate is nearly 62% for writing-intensive researchers and 97% for coding-intensive researchers.” |
| E_jp_mean_psych_vs_econ_2023 | T1 | T1 vs C | O_jp_mean | Psychology vs Economics | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2023 | p. 34 ✓ “The difference of around 35 percentage points is statistically significant at the 5% level.” |
| E_jp_mean_psych_vs_econ_2024 | T1 | T1 vs C | O_jp_mean | Psychology vs Economics | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2024 | p. 35 ✓ “This pattern could reflect several explanations, including an increase over time in the usefulness of GenAI for coding and data analysis or slower initial adoption in coding-intensive subfields.” |
| E_jp_mean_psych_vs_econ_2025 | T1 | T1 vs C | O_jp_mean | Psychology vs Economics | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2025 | p. 35 ✓ “The larger gains observed by 2025 in coding-intensive environments are therefore consistent with productivity effects extending beyond writing-intensive research” |
| E_prod_other_vs_econ_2023 | T1 | T1 vs C | O_prod | Other Social Sciences vs Economics | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2023 | p. 35 ✓ “although they do not identify the underlying task-specific mechanism.” |
| E_prod_other_vs_econ_2024 | T1 | T1 vs C | O_prod | Other Social Sciences vs Economics | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2024 | p. 35 ✓ “Notably, this divergence does not appear across the broad field categories, where the effects are similar in magnitude.” |
| E_prod_other_vs_econ_2025 | T1 | T1 vs C | O_prod | Other Social Sciences vs Economics | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2025 | p. 35 ✓ “The task-orientation split may therefore reveal heterogeneity in research environments that broad disciplinary categories do not capture.” |
| E_jp_mean_other_vs_econ_2023 | T1 | T1 vs C | O_jp_mean | Other Social Sciences vs Economics | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2023 | p. 36 ✓ “Task orientation produces the sharpest contrast in average placement.” |
| E_jp_mean_other_vs_econ_2024 | T1 | T1 vs C | O_jp_mean | Other Social Sciences vs Economics | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2024 | p. 36 ✓ “Among researchers in writing-intensive subfields, average placement increases by approximately 1.6% in 2023, 3.1% in 2024, and 3.4% in 2025.” |
| E_jp_mean_other_vs_econ_2025 | T1 | T1 vs C | O_jp_mean | Other Social Sciences vs Economics | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2025 | p. 36 ✓ “The latter two estimates are statistically significant at the 1% level.” |
| E_prod_writing_2023 | T1 | T1 vs C | O_prod | Writing-intensive | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2023 | p. 36 ✓ “The estimates for researchers in coding-intensive subfields are statistically insignificant and become negative by 2025.” |
| E_prod_writing_2024 | T1 | T1 vs C | O_prod | Writing-intensive | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2024 | p. 36 ✓ “Given the relatively small coding-intensive subsample and the exploratory nature of the classification, this difference should be interpreted cautiously.” |
| E_prod_writing_2025 | T1 | T1 vs C | O_prod | Writing-intensive | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2025 | p. 36 ✓ “Taken together, the heterogeneity results show that the productivity gains extend across a wide range of researchers and research environments” |
| E_jp_mean_writing_2023 | T1 | T1 vs C | O_jp_mean | Writing-intensive | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2023 | p. 66 ✓ “Panel D distinguishes writing- and coding-intensive subfield affiliations.” |
| E_jp_mean_writing_2024 | T1 | T1 vs C | O_jp_mean | Writing-intensive | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2024 | p. 64 ✓ “Table A7: Classification of Subfields by Task Orientation” |
| E_jp_mean_writing_2025 | T1 | T1 vs C | O_jp_mean | Writing-intensive | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2025 | p. 64 ✓ “The table lists the Scopus subfields used to classify researchers by task orientation.” |
| E_prod_coding_2023 | T1 | T1 vs C | O_prod | Coding-intensive | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2023 | p. 64 ✓ “Coding-intensive subfields capture areas more closely associated with programming, data processing, computational methods, or formal analytical tools.” |
| E_prod_coding_2024 | T1 | T1 vs C | O_prod | Coding-intensive | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2024 | p. 64 ✓ “Writing-intensive subfields capture areas more closely associated with conceptual development, argumentation, and narrative exposition.” |
| E_prod_coding_2025 | T1 | T1 vs C | O_prod | Coding-intensive | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2025 | p. 32 ✓ “A final heterogeneity analysis examines whether the estimated effects differ across researchers’ broader task environments.” |
| E_jp_mean_coding_2023 | T1 | T1 vs C | O_jp_mean | Coding-intensive | 2023 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2023 | p. 32 ✓ “This analysis is motivated by an important limitation of our treatment measure.” |
| E_jp_mean_coding_2024 | T1 | T1 vs C | O_jp_mean | Coding-intensive | 2024 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2024 | p. 32 ✓ “Linguistic markers in titles and abstracts capture GenAI-assisted writing, but they do not proxy the use of GenAI for other research tasks such as coding” |
| E_jp_mean_coding_2025 | T1 | T1 vs C | O_jp_mean | Coding-intensive | 2025 | association |  | Table A8, Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2025 | p. 32 ✓ “We therefore use Scopus journal-level subject classifications to distinguish researchers affiliated with coding-intensive from those in writing-intensive subfields.” |
| E_prod_coding_vs_writing_2023 | T1 | T1 vs C | O_prod | Coding-intensive vs Writing-intensive | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2023 | p. 32 ✓ “The classification identifies 2,122 of 107,418 researchers, or approximately 2.0%, as coding-intensive” |
| E_prod_coding_vs_writing_2024 | T1 | T1 vs C | O_prod | Coding-intensive vs Writing-intensive | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2024 | p. 32 ✓ “and 17,820 researchers, or approximately 16.6%, as writing-intensive.” |
| E_prod_coding_vs_writing_2025 | T1 | T1 vs C | O_prod | Coding-intensive vs Writing-intensive | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2025 | p. 32 ✓ “We therefore interpret this split as a targeted comparison between researchers affiliated with clearly coding- or writing-intensive subfields” |
| E_jp_mean_coding_vs_writing_2023 | T1 | T1 vs C | O_jp_mean | Coding-intensive vs Writing-intensive | 2023 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2023 | p. 32 ✓ “The heterogeneity results in Figure 5 show that the post-2022 productivity coefficients are positive across all examined subsamples.” |
| E_jp_mean_coding_vs_writing_2024 | T1 | T1 vs C | O_jp_mean | Coding-intensive vs Writing-intensive | 2024 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2024 | p. 46 ✓ “They provide modest support for Hypothesis 2a” |
| E_jp_mean_coding_vs_writing_2025 | T1 | T1 vs C | O_jp_mean | Coding-intensive vs Writing-intensive | 2025 | interaction |  | Figure 5 | In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2025 | p. 46 ✓ “and they support Hypothesis 2c (portfolio widening)” |

## b. The exhibits as printed

### Table 1 (p. 14) — Table 1: Candidate Lexical Markers for Detecting GenAI-Assisted Text

Cells found on the page: 0/0 (empty).

| Keywords and Stems |
|---|
| delv*, groundbreak*, intric*, meticul*, realm*, revolution*, showcas*, underscore*, unveil*, while, ele-vat*, valuabl*, crucial*, empower, unleash, unlock, lever*, embarked, relentless, endeavour, enlighten-ing, insight*, esteemed, resonate*, enhanc*, expertise*, offering*, tapestry, foster*, systemic*, inherent, synerg*, explor*, pivotal*, adhere, amplif*, embark*, invaluabl*, enlighten*, conceptual*, emphasiz*, complexit*, recogniz*, adapt*, promot*, critique, comprehensive, implication*, complementar*, perspec-tive*, holistic, discern, multifacet*, nuanc*, underpinning*, cultivat*, integral, profound*, facilitat*, encompass*, elucidat*, unravel*, paramount, characteriz*, significant* |

*Notes:* Notes: Asterisks (*) indicate that the corresponding keywords are stemmed words, meaning that all variants sharing the same root are grouped together. For example, the stem "delv*" captures "delve", "delving", and "delved".

### Table A1 (p. 59) — Table A1: Mean Statistics: Unmatched vs Matched Sample

Cells found on the page: 60/60 (table_cells).

| Variable | Writer | Non-Writer | Difference | Writer | Non-Writer | Difference |
|---|---|---|---|---|---|---|
| Papers 2019 | 1.272 | 1.009 | 0.263*** | 0.849 | 0.849 | 0 |
| Papers 2020 | 1.296 | 0.933 | 0.363*** | 0.717 | 0.717 | 0 |
| Papers 2021 | 1.241 | 0.859 | 0.382*** | 0.665 | 0.665 | 0 |
| Papers 2022 | 1.209 | 0.796 | 0.413*** | 0.640 | 0.640 | 0 |
| Impact 2019 | 4.273 | 4.060 | 0.213*** | 3.840 | 3.815 | 0.025 |
| Impact 2020 | 4.274 | 4.071 | 0.203*** | 3.844 | 3.821 | 0.022 |
| Impact 2021 | 4.345 | 4.134 | 0.211*** | 3.896 | 3.879 | 0.017 |
| Impact 2022 | 4.323 | 4.123 | 0.201*** | 3.900 | 3.881 | 0.019 |
| Career age | 10.954 | 11.542 | -0.587*** | 10.102 | 10.079 | 0.024 |
| Economics | 0.139 | 0.153 | -0.015*** | 0.136 | 0.138 | -0.003 |
| Other Social Sciences | 0.609 | 0.599 | 0.011*** | 0.648 | 0.647 | 0.001 |
| Psychology | 0.252 | 0.248 | 0.004** | 0.216 | 0.214 | 0.002 |
| English: Close | 0.662 | 0.746 | -0.084*** | 0.677 | 0.682 | -0.006* |
| English: Medium | 0.120 | 0.117 | 0.003** | 0.128 | 0.122 | 0.006*** |
| English: Distant | 0.218 | 0.136 | 0.081*** | 0.195 | 0.196 | -0.001 |
| Female | 0.481 | 0.470 | 0.011*** | 0.498 | 0.492 | 0.006** |
| Coauthors | 6.881 | 5.868 | 1.013*** | 4.988 | 4.901 | 0.087** |
| Single-author | 0.134 | 0.175 | -0.041*** | 0.126 | 0.124 | 0.001 |

*Notes:* Notes: The table reports covariate means by GenAI user status before and after matching. Papers and impact are measured annually; career age, field, language group, and gender are measured at baseline (2022). Coauthors denotes the mean number of unique coauthors in the pre-treatment period, and single-author indicates whether the author had at least one single-authored paper in the pre-treatment period. Differences are (GenAI-assisted) Writer minus Non-Writer means. Stars denote significance of mean differences: * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table A2 (p. 60) — Table A2: Summary Statistics by Field

Cells found on the page: 60/60 (table_cells).

| Field | Variable | N | Mean | SD | Min | Max |
|---|---|---|---|---|---|---|
| Economics | Papers 2019 | 14729 | 0.824 | 0.846 | 0.0 | 7.0 |
|  | Papers 2020 | 14729 | 0.708 | 0.891 | 0.0 | 6.0 |
|  | Papers 2021 | 14729 | 0.690 | 0.877 | 0.0 | 7.0 |
|  | Papers 2022 | 14729 | 0.682 | 0.856 | 0.0 | 7.0 |
|  | Impact 2019 | 14729 | 3.654 | 2.544 | 0.1 | 22.7 |
|  | Impact 2020 | 14729 | 3.666 | 2.527 | 0.1 | 22.7 |
|  | Impact 2021 | 14729 | 3.757 | 2.551 | 0.1 | 22.7 |
|  | Impact 2022 | 14729 | 3.754 | 2.526 | 0.1 | 25.7 |
|  | Career age | 14729 | 10.840 | 8.021 | 3.0 | 56.0 |
|  | Economics | 14729 | 1.000 | 0.000 | 1.0 | 1.0 |
|  | Other Social Sciences | 14729 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | Psychology | 14729 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | English: Close | 14729 | 0.585 | 0.493 | 0.0 | 1.0 |
|  | English: Medium | 14729 | 0.156 | 0.362 | 0.0 | 1.0 |
|  | English: Distant | 14729 | 0.260 | 0.438 | 0.0 | 1.0 |
|  | Female | 14729 | 0.383 | 0.486 | 0.0 | 1.0 |
|  | Coauthors | 14729 | 2.944 | 2.279 | 0.0 | 47.0 |
|  | Single-author | 14729 | 0.126 | 0.332 | 0.0 | 1.0 |
| Psychology | Papers 2019 | 23124 | 0.916 | 0.963 | 0.0 | 7.0 |
|  | Papers 2020 | 23124 | 0.842 | 1.025 | 0.0 | 10.0 |
|  | Papers 2021 | 23124 | 0.825 | 1.007 | 0.0 | 9.0 |
|  | Papers 2022 | 23124 | 0.795 | 0.973 | 0.0 | 12.0 |
|  | Impact 2019 | 23124 | 4.342 | 2.236 | 0.1 | 34.4 |
|  | Impact 2020 | 23124 | 4.337 | 2.220 | 0.1 | 34.4 |
|  | Impact 2021 | 23124 | 4.392 | 2.197 | 0.1 | 34.4 |
|  | Impact 2022 | 23124 | 4.416 | 2.249 | 0.1 | 34.4 |
|  | Career age | 23124 | 10.869 | 8.158 | 3.0 | 60.0 |
|  | Economics | 23124 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | Other Social Sciences | 23124 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | Psychology | 23124 | 1.000 | 0.000 | 1.0 | 1.0 |
|  | English: Close | 23124 | 0.758 | 0.428 | 0.0 | 1.0 |
|  | English: Medium | 23124 | 0.098 | 0.297 | 0.0 | 1.0 |
|  | English: Distant | 23124 | 0.144 | 0.351 | 0.0 | 1.0 |
|  | Female | 23124 | 0.560 | 0.496 | 0.0 | 1.0 |
|  | Coauthors | 23124 | 7.282 | 7.421 | 0.0 | 99.5 |
|  | Single-author | 23124 | 0.036 | 0.187 | 0.0 | 1.0 |
| Other | Papers 2019 | 69565 | 0.831 | 0.844 | 0.0 | 7.0 |
|  | Papers 2020 | 69565 | 0.678 | 0.895 | 0.0 | 8.0 |
|  | Papers 2021 | 69565 | 0.607 | 0.841 | 0.0 | 10.0 |
|  | Papers 2022 | 69565 | 0.580 | 0.815 | 0.0 | 10.0 |
|  | Impact 2019 | 69565 | 3.693 | 2.634 | 0.1 | 68.4 |
|  | Impact 2020 | 69565 | 3.700 | 2.634 | 0.1 | 68.4 |
|  | Impact 2021 | 69565 | 3.747 | 2.651 | 0.1 | 68.4 |
|  | Impact 2022 | 69565 | 3.745 | 2.665 | 0.1 | 68.4 |
|  | Career age | 69565 | 9.673 | 7.471 | 3.0 | 60.0 |
|  | Economics | 69565 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | Other Social Sciences | 69565 | 1.000 | 0.000 | 1.0 | 1.0 |
|  | Psychology | 69565 | 0.000 | 0.000 | 0.0 | 0.0 |
|  | English: Close | 69565 | 0.674 | 0.469 | 0.0 | 1.0 |
|  | English: Medium | 69565 | 0.128 | 0.334 | 0.0 | 1.0 |
|  | English: Distant | 69565 | 0.199 | 0.399 | 0.0 | 1.0 |
|  | Female | 69565 | 0.497 | 0.500 | 0.0 | 1.0 |
|  | Coauthors | 69565 | 4.591 | 5.019 | 0.0 | 129.0 |
|  | Single-author | 69565 | 0.154 | 0.361 | 0.0 | 1.0 |

*Notes:* Notes: The table reports author-level summary statistics by main field for the baseline sample. Papers and impact are measured annually for 2019–2022, where impact denotes the average journal impact measure of an author’s publications in a given year. Career age is measured since the author’s first publication. English-distance groups are based on country of affiliation. Gender is inferred from first names. Coauthors denotes the mean number of unique coauthors, and single-author indicates whether the author had at least one single-authored paper in the pre-treatment period.

### Table A3 (p. 61) — Table A3: Effect of GenAI-Assisted Writing on Scientific Productivity and Journal placement

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0023 | 0.0018 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0099) | (0.0037) |
| GenAI_Writeri ×Year 2020 | 0.0033 | 0.0011 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0104) | (0.0032) |
| GenAI_Writeri ×Year 2021 | 0.0013 | -0.0004 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0105) | (0.0025) |
| GenAI_Writeri ×Year 2023 | 0.1742*** | 0.0025 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0096) | (0.0032) |
| GenAI_Writeri ×Year 2024 | 0.3513*** | 0.0094** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0098) | (0.0040) |
| GenAI_Writeri ×Year 2025 | 0.5413*** | 0.0094** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0103) | (0.0045) |
| Coauthors | 0.0255*** | 0.0048*** |
| Coauthors (SE) | (0.0005) | (0.0002) |
| Single-author | 1.065*** | -0.0555*** |
| Single-author (SE) | (0.0064) | (0.0037) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.14152 | 0.22554 |
| Observations | 751,926 | 751,926 |

*Notes:* Notes: The dependent variable is either the annual number of papers (Productivity) or the annual mean journal impact measure (Journal placement). Estimates are obtained from Poisson pseudo-maximum likelihood (PPML) event-study specifications estimated in outcome levels. All models include researcher and year fixed effects, as well as controls for the annual number of coauthors and single-authorship status. The reported coefficients are untransformed PPML estimates; proportional treatment effects are obtained as 100 × [exp(β ˆ ) − 1]. Standard errors, shown in parentheses, are clustered at the researcher level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A4 (p. 62) — Table A4: Effect on Publication Counts by Journal Impact

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0068 | -0.0421 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0104) | (0.0328) |
| GenAI_Writeri ×Year 2020 | 0.0055 | -0.0178 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0110) | (0.0341) |
| GenAI_Writeri ×Year 2021 | 0.0007 | 0.0065 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0110) | (0.0349) |
| GenAI_Writeri ×Year 2023 | 0.1735*** | 0.1774*** |
| GenAI_Writeri ×Year 2023 (SE) | (0.0102) | (0.0315) |
| GenAI_Writeri ×Year 2024 | 0.3509*** | 0.3520*** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0104) | (0.0320) |
| GenAI_Writeri ×Year 2025 | 0.5346*** | 0.5910*** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0109) | (0.0327) |
| Coauthors | 0.0248*** | 0.0298*** |
| Coauthors (SE) | (0.0005) | (0.0009) |
| Single-author | 1.077*** | 0.9453*** |
| Single-author (SE) | (0.0068) | (0.0217) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.15222 | 0.38441 |
| Observations | 751,926 | 751,926 |

*Notes:* Notes: The dependent variable is the annual number of papers. Column (1) counts publications outside the top 5% of journals within the field, and Column (2) counts publications in top 5% journals within the field. Estimates are obtained from Poisson pseudo-maximum likelihood (PPML) event-study specifications estimated in outcome levels. All models include researcher and year fixed effects, as well as controls for the annual number of coauthors and single-authorship status. The reported coefficients are untransformed PPML estimates; proportional treatment effects are obtained as 100 × [exp(β ˆ ) − 1]. Standard errors, shown in parentheses, are clustered at the researcher level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A5 (p. 63) — Table A5: Effect on Publication Portfolios’ Journal Impact Metrics

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0018 | 0.0002 | 0.0035 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0037) | (0.0038) | (0.0041) |
| GenAI_Writeri ×Year 2020 | 0.0011 | 0.0008 | 0.0011 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0032) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2021 | -0.0004 | -0.0014 | 0.0002 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0025) | (0.0026) | (0.0028) |
| GenAI_Writeri ×Year 2023 | 0.0025 | 0.0214*** | -0.0184*** |
| GenAI_Writeri ×Year 2023 (SE) | (0.0032) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2024 | 0.0094** | 0.0391*** | -0.0230*** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0040) | (0.0042) | (0.0045) |
| GenAI_Writeri ×Year 2025 | 0.0094** | 0.0490*** | -0.0333*** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0045) | (0.0047) | (0.0050) |
| Coauthors | 0.0048*** | 0.0088*** | 0.0002 |
| Coauthors (SE) | (0.0002) | (0.0002) | (0.0002) |
| Single-author | -0.0555*** | -0.0044 | -0.1149*** |
| Single-author (SE) | (0.0037) | (0.0038) | (0.0043) |
| Researcher FE | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ |
| Pseudo R2 | 0.22554 | 0.23178 | 0.23139 |
| Observations | 751,926 | 751,926 | 751,926 |

*Notes:* Notes: The dependent variables are the mean, maximum, and minimum journal impact measure of the journals in which a researcher publishes in a given year. Estimates are obtained from Poisson pseudo-maximum likelihood (PPML) event-study specifications estimated in outcome levels. All models include researcher and year fixed effects, as well as controls for the annual number of coauthors and single-authorship status. The reported coefficients are untransformed PPML estimates; proportional treatment effects are obtained as 100 × [exp(β ˆ ) − 1]. Standard errors, shown in parentheses, are clustered at the researcher level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A6 (p. 64) — Table A6: Effect of GenAI-Assisted Writing on Collaboration

Cells found on the page: 45/45 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0016 | -0.0302 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0094) | (0.0409) |
| GenAI_Writeri ×Year 2020 | -0.0045 | -0.0379 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0088) | (0.0430) |
| GenAI_Writeri ×Year 2021 | -0.0048 | -0.0354 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0073) | (0.0454) |
| GenAI_Writeri ×Year 2023 | 0.0695*** | -0.0274 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0079) | (0.0426) |
| GenAI_Writeri ×Year 2024 | 0.1116*** | 0.1195*** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0093) | (0.0445) |
| GenAI_Writeri ×Year 2025 | 0.1571*** | 0.3051*** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0109) | (0.0447) |
| Single-author | -0.6311*** |  |
| Single-author (SE) | (0.0181) |  |
| Coauthors |  | -0.2287*** |
| Coauthors (SE) |  | (0.0120) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.43480 | 0.49654 |
| Observations | 751,926 | 751,926 |

*Notes:* Notes: The dependent variables are the annual number of distinct coauthors and the annual number of single-authored papers. Estimates are obtained from Poisson pseudo-maximum likelihood (PPML) event-study specifications estimated in outcome levels. Both models include researcher and year fixed effects. The specification for the number of coauthors controls for whether the researcher published at least one single-authored paper in that year, while the specification for the number of single-authored papers controls for the annual number of distinct coauthors. The reported coefficients are untransformed PPML estimates; proportional treatment effects are obtained as 100 × [exp(β ˆ ) − 1]. Standard errors, shown in parentheses, are clustered at the researcher level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A7 (p. 65) — Table A7: Classification of Subfields by Task Orientation

Cells found on the page: 0/0 (empty).

| Subfield | Coding-intensive | Writing-intensive |
|---|---|---|
| Artificial Intelligence | ✓ |  |
| Computer Science Applications | ✓ |  |
| General Computer Science | ✓ |  |
| Computer Science (miscellaneous) | ✓ |  |
| Computer Graphics and Computer-Aided Design | ✓ |  |
| Computer Networks and Communications | ✓ |  |
| Computer Vision and Pattern Recognition | ✓ |  |
| Information Systems | ✓ |  |
| Information Systems and Management | ✓ |  |
| Health Informatics | ✓ |  |
| Health Information Management | ✓ |  |
| Computational Mathematics | ✓ |  |
| Computational Theory and Mathematics | ✓ |  |
| Modeling and Simulation | ✓ |  |
| Statistics and Probability | ✓ |  |
| Statistics, Probability and Uncertainty | ✓ |  |
| Management Science and Operations Research | ✓ |  |
| Decision Sciences (miscellaneous) | ✓ |  |
| Human-Computer Interaction | ✓ |  |
| History |  | ✓ |
| Philosophy |  | ✓ |
| Religious studies |  | ✓ |
| Literature and Literary Theory |  | ✓ |
| Language and Linguistics |  | ✓ |
| Linguistics and Language |  | ✓ |
| Arts and Humanities (miscellaneous) |  | ✓ |
| General Arts and Humanities |  | ✓ |
| History and Philosophy of Science |  | ✓ |
| Cultural Studies |  | ✓ |
| Gender Studies |  | ✓ |
| Anthropology |  | ✓ |
| Archeology |  | ✓ |
| Museology |  | ✓ |
| Communication |  | ✓ |
| Law |  | ✓ |
| Public Administration |  | ✓ |
| Urban Studies |  | ✓ |
| Management, Monitoring, Policy and Law |  | ✓ |

*Notes:* Notes: The table lists the Scopus subfields used to classify researchers by task orientation. Researchers are linked to subfields through the journals in which they publish. Coding-intensive subfields capture areas more closely associated with programming, data processing, computational methods, or formal analytical tools. Writing-intensive subfields capture areas more closely associated with conceptual development, argumentation, and narrative exposition.

### Table A8 (p. 66) — Table A8: Heterogeneous Effects of GenAI-Assisted Writing

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Distance to English**

**Panel A: Distance to English**
|  | Native | Distant | Native | Distant |
|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0053 | 0.0002 | 0.0014 | -0.0048 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0144) | (0.0240) | (0.0055) | (0.0078) |
| GenAI_Writeri ×Year 2020 | 0.0101 | -0.0082 | 0.0025 | -0.0057 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0150) | (0.0270) | (0.0049) | (0.0069) |
| GenAI_Writeri ×Year 2021 | 0.0001 | -0.0002 | -0.0013 | -0.0036 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0152) | (0.0270) | (0.0037) | (0.0054) |
| GenAI_Writeri ×Year 2023 | 0.1862*** | 0.1493*** | -0.0041 | 0.0158** |
| GenAI_Writeri ×Year 2023 (SE) | (0.0139) | (0.0228) | (0.0049) | (0.0069) |
| GenAI_Writeri ×Year 2024 | 0.3085*** | 0.4449*** | -0.0079 | 0.0218** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0146) | (0.0232) | (0.0062) | (0.0087) |
| GenAI_Writeri ×Year 2025 | 0.4511*** | 0.6795*** | -0.0101 | 0.0227** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0153) | (0.0247) | (0.0068) | (0.0100) |
| Coauthors | 0.0278*** | 0.0407*** | 0.0044*** | 0.0063*** |
| Coauthors (SE) | (0.0008) | (0.0024) | (0.0002) | (0.0005) |
| Single-author | 1.063*** | 1.135*** | -0.0461*** | -0.0379*** |
| Single-author (SE) | (0.0089) | (0.0185) | (0.0051) | (0.0097) |
| PseudoR 2 | 0.14603 | 0.13800 | 0.21421 | 0.22513 |
| Observations | 328,853 | 146,846 | 328,853 | 146,846 |

**Panel Panel B: Career Age**

**Panel B: Career Age**
|  | Early | Senior | Early | Senior |
|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0069 | 0.0112 | -0.0051 | 0.0082 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0147) | (0.0133) | (0.0053) | (0.0051) |
| GenAI_Writeri ×Year 2020 | 0.0078 | -0.0020 | -0.0040 | 0.0062 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0163) | (0.0136) | (0.0046) | (0.0046) |
| GenAI_Writeri ×Year 2021 | -0.0034 | 0.0035 | -0.0060* | 0.0050 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0162) | (0.0138) | (0.0035) | (0.0035) |
| GenAI_Writeri ×Year 2023 | 0.1452*** | 0.2006*** | -2.7×10 -5 | 0.0050 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0143) | (0.0129) | (0.0045) | (0.0046) |
| GenAI_Writeri ×Year 2024 | 0.3785*** | 0.3288*** | 0.0028 | 0.0157*** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0147) | (0.0132) | (0.0057) | (0.0057) |
| GenAI_Writeri ×Year 2025 | 0.5972*** | 0.4946*** | 0.0040 | 0.0149** |
| GenAI_Writeri ×Year 2025 (SE) | (0.0156) | (0.0138) | (0.0065) | (0.0063) |
| Coauthors | 0.0282*** | 0.0238*** | 0.0055*** | 0.0042*** |
| Coauthors (SE) | (0.0009) | (0.0006) | (0.0003) | (0.0002) |
| Single-author | 1.090*** | 1.044*** | -0.0447*** | -0.0648*** |
| Single-author (SE) | (0.0095) | (0.0086) | (0.0054) | (0.0050) |
| PseudoR 2 | 0.13554 | 0.14290 | 0.24185 | 0.20905 |
| Observations | 371,903 | 380,023 | 371,903 | 380,023 |

**Panel Panel C: Gender**

**Panel C: Gender**
|  | Female | Male | Female | Male |
|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0008 | 0.0039 | 0.0060 | -0.0022 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0141) | (0.0138) | (0.0051) | (0.0052) |
| GenAI_Writeri ×Year 2020 | 0.0175 | -0.0105 | -0.0002 | 0.0022 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0149) | (0.0146) | (0.0046) | (0.0046) |
| GenAI_Writeri ×Year 2021 | 0.0125 | -0.00937.78×10 -5 | -0.0010 |  |
| GenAI_Writeri ×Year 2021 (SE) | (0.0150) | (0.0147) | (0.0035) | (0.0035) |
| GenAI_Writeri ×Year 2023 | 0.1723*** | 0.1761*** | 0.0019 | 0.0031 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0137) | (0.0134) | (0.0046) | (0.0045) |
| GenAI_Writeri ×Year 2024 | 0.3418*** | 0.3604*** | 0.0086 | 0.0100* |
| GenAI_Writeri ×Year 2024 (SE) | (0.0140) | (0.0138) | (0.0058) | (0.0056) |
| GenAI_Writeri ×Year 2025 | 0.5422*** | 0.5402*** | 0.0112* | 0.0076 |
| GenAI_Writeri ×Year 2025 (SE) | (0.0147) | (0.0145) | (0.0064) | (0.0063) |
| Coauthors | 0.0247*** | 0.0264*** | 0.0045*** | 0.0052*** |
| Coauthors (SE) | (0.0007) | (0.0007) | (0.0002) | (0.0002) |
| Single-author | 1.065*** | 1.065*** | -0.0464*** | -0.0629*** |
| Single-author (SE) | (0.0093) | (0.0088) | (0.0055) | (0.0049) |
| PseudoR 2 | 0.13953 | 0.14350 | 0.21471 | 0.23539 |
| Observations | 372,197 | 379,729 | 372,197 | 379,729 |

**Panel Panel D: Subfield Orientation**

**Panel D: Subfield Orientation**
|  | Writing | Coding | Writing | Coding |
|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0181 | 0.1297 | 0.0152 | -0.0050 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0245) | (0.0795) | (0.0093) | (0.0233) |
| GenAI_Writeri ×Year 2020 | -0.0024 | -0.0720 | 0.0050 | 0.0148 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0261) | (0.0897) | (0.0084) | (0.0192) |
| GenAI_Writeri ×Year 2021 | -0.0283 | 0.0711 | 0.0041 | 0.0121 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0266) | (0.0896) | (0.0064) | (0.0151) |
| GenAI_Writeri ×Year 2023 | 0.1465*** | 0.1103 | 0.0155* | -0.0021 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0242) | (0.0758) | (0.0084) | (0.0192) |
| GenAI_Writeri ×Year 2024 | 0.3306*** | 0.3963*** | 0.0304*** | -0.0049 |
| GenAI_Writeri ×Year 2024 (SE) | (0.0247) | (0.0764) | (0.0102) | (0.0282) |
| GenAI_Writeri ×Year 2025 | 0.4828*** | 0.6774*** | 0.0330*** | -0.0258 |
| GenAI_Writeri ×Year 2025 (SE) | (0.0254) | (0.0791) | (0.0117) | (0.0313) |
| Coauthors | 0.0362*** | 0.0178*** | 0.0075*** | 0.0016** |
| Coauthors (SE) | (0.0017) | (0.0028) | (0.0006) | (0.0007) |
| Single-author | 1.217*** | 1.187*** | -0.0605*** | -0.1099** |
| Single-author (SE) | (0.0129) | (0.0639) | (0.0064) | (0.0485) |
| PseudoR 2 | 0.15097 | 0.11646 | 0.24887 | 0.33408 |
| Observations | 124,740 | 14,854 | 124,740 | 14,854 |
| Researcher FE | ✓ | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ | ✓ |

*Notes:* Notes: The dependent variable is the annual number of publications by researcher in the productivity models (Columns 1 and 2) and the average journal impact measure of the researcher’s publications in a given year in the journal placement models (Columns 3 and 4). Estimates are obtained from the PPML event-study specification in Equation (1). Each column reports estimates for the subsample specified in the corresponding column heading. All models include researcher and year fixed effects. Standard errors in parentheses are clustered at the researcher level. Panel A distinguishes native English-speaking and linguistically distant countries based on the CLE index; Panel B distinguishes early-career and senior researchers; Panel C distinguishes female and male researchers; and Panel D distinguishes writing- and coding-intensive subfield affiliations. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A9 (p. 68) — Table A9: Field-Specific Effects of GenAI-Assisted Writing

Cells found on the page: 60/60 (table_cells).

|  | Econ. | Psych. | Other | Econ. | Psych. | Other |
|---|---|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0419* | -0.0016 | -0.0045 | 0.0073 | -0.0042 | 0.0029 |
| GenAI_Writeri ×Year 2019 (SE) | (0.0254) | (0.0198) | (0.0127) | (0.0106) | (0.0070) | (0.0047) |
| GenAI_Writeri ×Year 2020 | 0.0101 | 0.0033 | 0.0025 | 0.0046 | -0.0021 | 0.0015 |
| GenAI_Writeri ×Year 2020 (SE) | (0.0272) | (0.0203) | (0.0135) | (0.0095) | (0.0063) | (0.0041) |
| GenAI_Writeri ×Year 2021 | -0.0017 | 0.0068 | 0.0013 | 0.0052 | -0.0028 | -0.0006 |
| GenAI_Writeri ×Year 2021 (SE) | (0.0273) | (0.0201) | (0.0137) | (0.0071) | (0.0049) | (0.0031) |
| GenAI_Writeri ×Year 2023 | 0.2715*** | 0.1987*** | 0.1362*** | -0.0006 | -0.0005 | 0.0044 |
| GenAI_Writeri ×Year 2023 (SE) | (0.0257) | (0.0186) | (0.0123) | (0.0089) | (0.0065) | (0.0041) |
| GenAI_Writeri ×Year 2024 | 0.3335*** | 0.3580*** | 0.3462*** | 0.0255** | -0.0022 | 0.0103** |
| GenAI_Writeri ×Year 2024 (SE) | (0.0252) | (0.0196) | (0.0127) | (0.0111) | (0.0079) | (0.0052) |
| GenAI_Writeri ×Year 2025 | 0.5272*** | 0.5286*** | 0.5446*** | 0.0242* | -0.0031 | 0.0110* |
| GenAI_Writeri ×Year 2025 (SE) | (0.0259) | (0.0209) | (0.0132) | (0.0124) | (0.0087) | (0.0058) |
| Coauthors | 0.0466*** | 0.0181*** | 0.0335*** | 0.0069*** | 0.0036*** | 0.0058*** |
| Coauthors (SE) | (0.0046) | (0.0005) | (0.0009) | (0.0006) | (0.0002) | (0.0003) |
| Single-author | 0.9525*** | 0.8620*** | 1.127*** | -0.0756*** | -0.0818*** | -0.0476*** |
| Single-author (SE) | (0.0153) | (0.0216) | (0.0074) | (0.0099) | (0.0146) | (0.0041) |
| Researcher FE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| PseudoR 2 | 0.13274 | 0.14816 | 0.14016 | 0.22183 | 0.15316 | 0.24407 |
| Observations | 103,103 | 161,868 | 486,955 | 103,103 | 161,868 | 486,955 |

*Notes:* Notes: The dependent variable is the annual number of publications by researcher in the productivity models and the average journal impact measure of the researcher’s publications in a given year in the journal placement models. Estimates are obtained from the PPML event-study specification in Equation (1), estimated separately by researchers’ main field. All outcomes enter the PPML models in levels. The omitted reference year is 2022. All specifications include researcher and year fixed effects and control for the annual number of coauthors and single-author publication status. Standard errors in parentheses are clustered at the researcher level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table A10 (p. 69) — Table A10: Effect of GenAI-Assisted Writing on Scientific Productivity and Journal Placement: Without Collaboration-Mode Controls

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0000 [-0.00%] | 0.0017 [0.17%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0101) | (0.0037) |
| GenAI_Writeri ×Year 2020 | -0.0000 [-0.00%] | 0.0010 [0.10%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0107) | (0.0033) |
| GenAI_Writeri ×Year 2021 | -0.0000 [-0.00%] | -0.0006 [-0.06%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0107) | (0.0025) |
| GenAI_Writeri ×Year 2023 | 0.1863*** [20.48%] | 0.0047 [0.47%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0097) | (0.0032) |
| GenAI_Writeri ×Year 2024 | 0.3767*** [45.75%] | 0.0124*** [1.25%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0100) | (0.0041) |
| GenAI_Writeri ×Year 2025 | 0.5794*** [78.50%] | 0.0139*** [1.40%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0104) | (0.0045) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.11821 | 0.22463 |
| Observations | 751,926 | 751,926 |

*Notes:* Notes: The table reports PPML event-study estimates. The specification is identical to the main specification except that it does not control for the annual size of the author’s unique coauthor network or for whether the author published at least one single-authored paper in that year. The dependent variable in column (1) is the number of publications. The dependent variable in column (2) is average journal placement, measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A11 (p. 70) — Table A11: Effect of GenAI-Assisted Writing on Journal Placement Distribution: Without Collaboration-Mode Controls

Cells found on the page: 55/55 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0017 [0.17%] | -0.0001 [-0.01%] | 0.0035 [0.35%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0037) | (0.0038) | (0.0041) |
| GenAI_Writeri ×Year 2020 | 0.0010 [0.10%] | 0.0004 [0.04%] | 0.0013 [0.13%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0033) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2021 | -0.0006 [-0.06%] | -0.0018 [-0.18%] | 0.0002 [0.02%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0025) | (0.0026) | (0.0028) |
| GenAI_Writeri ×Year 2023 | 0.0047 [0.47%] | 0.0253*** [2.56%] | -0.0179*** [-1.77%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0032) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2024 | 0.0124*** [1.25%] | 0.0452*** [4.62%] | -0.0229*** [-2.26%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0041) | (0.0042) | (0.0045) |
| GenAI_Writeri ×Year 2025 | 0.0139*** [1.40%] | 0.0585*** [6.02%] | -0.0335*** [-3.29%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0045) | (0.0047) | (0.0050) |
| Researcher FE | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ |
| Pseudo R2 | 0.22463 | 0.22865 | 0.23119 |
| Observations | 751,926 | 751,926 | 751,926 |

*Notes:* Notes: The table reports PPML event-study estimates. The specification is identical to the main specification except that it does not control for the annual size of the author’s unique coauthor network or for whether the author published at least one single-authored paper in that year. The dependent variables are the mean, maximum, and minimum journal placement in the author’s annual publication portfolio, measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. All specifications include researcher and year fixed effects. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A12 (p. 71) — Table A12: Effect of GenAI-Assisted Writing on Journal Placement Distribution: Controlling for Number of Papers

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0018 [0.18%] | 0.0002 [0.02%] | 0.0036 [0.36%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0037) | (0.0038) | (0.0041) |
| GenAI_Writeri ×Year 2020 | 0.0011 [0.11%] | 0.0006 [0.06%] | 0.0013 [0.13%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0032) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2021 | -0.0004 [-0.04%] | -0.0015 [-0.15%] | 0.0004 [0.04%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0025) | (0.0026) | (0.0028) |
| GenAI_Writeri ×Year 2023 | 0.0029 [0.29%] | 0.0138*** [1.39%] | -0.0103*** [-1.03%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0032) | (0.0034) | (0.0036) |
| GenAI_Writeri ×Year 2024 | 0.0101** [1.02%] | 0.0248*** [2.51%] | -0.0063 [-0.63%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0040) | (0.0042) | (0.0045) |
| GenAI_Writeri ×Year 2025 | 0.0105** [1.06%] | 0.0279*** [2.83%] | -0.0074 [-0.74%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0045) | (0.0047) | (0.0050) |
| Number of coauthors | 0.0049*** | 0.0075*** | 0.0017*** |
| Number of coauthors (SE) | (0.0002) | (0.0002) | (0.0002) |
| Single-author | -0.0529*** | -0.0533*** | -0.0520*** |
| Single-author (SE) | (0.0038) | (0.0039) | (0.0043) |
| Number of papers | -0.0024*** | 0.0456*** | -0.0613*** |
| Number of papers (SE) | (0.0006) | (0.0007) | (0.0007) |
| Researcher FE | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ |
| Pseudo R2 | 0.22555 | 0.23298 | 0.23304 |
| Observations | 751,926 | 751,926 | 751,926 |

*Notes:* Notes: The table reports PPML event-study estimates. The specification is identical to the main specification except that it additionally controls for the annual number of papers. The dependent variables are the mean, maximum, and minimum journal placement in the author’s annual publication portfolio, measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A13 (p. 72) — Table A13: Effect of GenAI-Assisted Writing on Publication Count by Journal Impact: Without Collaboration-Mode Controls

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0042 [0.42%] | -0.0404 [-3.96%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0106) | (0.0329) |
| GenAI_Writeri ×Year 2020 | 0.0018 [0.18%] | -0.0183 [-1.82%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0112) | (0.0343) |
| GenAI_Writeri ×Year 2021 | -0.0008 [-0.08%] | 0.0072 [0.72%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0112) | (0.0350) |
| GenAI_Writeri ×Year 2023 | 0.1850*** [20.32%] | 0.1929*** [21.28%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0103) | (0.0316) |
| GenAI_Writeri ×Year 2024 | 0.3750*** [45.50%] | 0.3852*** [46.99%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0106) | (0.0321) |
| GenAI_Writeri ×Year 2025 | 0.5727*** [77.30%] | 0.6251*** [86.84%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0110) | (0.0326) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.13063 | 0.37271 |
| Observations | 751,926 | 751,926 |

*Notes:* Notes: The table reports PPML event-study estimates. The specification is identical to the main specification except that it does not control for the annual size of the author’s unique coauthor network or for whether the author published at least one single-authored paper in that year. The dependent variable in column (1) is the number of publications outside the top 5% of the journal-impact distribution. The dependent variable in column (2) is the number of publications in the top 5% of the journal-impact distribution. Journal impact is measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. All specifications include researcher and year fixed effects. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A14 (p. 73) — Table A14: Effect of GenAI-Assisted Writing: Single-Author Treatment

Cells found on the page: 45/45 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0227 [-2.24%] | -0.0073 [-0.73%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0630) | (0.0244) |
| GenAI_Writeri ×Year 2020 | -0.0236 [-2.33%] | -0.0127 [-1.27%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0685) | (0.0215) |
| GenAI_Writeri ×Year 2021 | -0.0179 [-1.77%] | -0.0111 [-1.10%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0729) | (0.0169) |
| GenAI_Writeri ×Year 2023 | 0.2219*** [24.84%] | 0.0094 [0.94%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0624) | (0.0227) |
| GenAI_Writeri ×Year 2024 | 0.2915*** [33.84%] | -0.0389 [-3.82%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0639) | (0.0292) |
| GenAI_Writeri ×Year 2025 | 0.4199*** [52.18%] | -0.0467 [-4.56%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0636) | (0.0319) |
| Coauthors | 0.0603*** | 0.0160*** |
| Coauthors (SE) | (0.0115) | (0.0045) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.10161 | 0.23469 |
| Observations | 21,112 | 21,112 |

*Notes:* Notes: The table reports PPML event-study estimates using the alternative treatment definition based on changes in GenAI-related term usage in single-authored papers only. The dependent variable in column (1) is the number of publications, while the dependent variable in column (2) is average journal placement, measured using journal impact measures fixed at their 2019 values. The treatment indicator equals one for researchers whose average share of GenAI-related terms in the titles and abstracts of single-authored papers increases from the pre-ChatGPT to the post-ChatGPT period. The reference year is 2022. Raw PPML coefficients are reported first, and the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. Standard errors clustered at the researcher level are reported in parentheses. All models include researcher and year fixed effects. The coefficient on the single-author indicator is omitted because of perfect collinearity. Significance levels are * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A15 (p. 74) — Table A15: Effect of GenAI-Assisted Writing: Stricter Treatment Definition

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0006 [0.06%] | 0.0015 [0.15%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0120) | (0.0045) |
| GenAI_Writeri ×Year 2020 | 0.0018 [0.18%] | 0.0018 [0.18%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0127) | (0.0040) |
| GenAI_Writeri ×Year 2021 | -0.0009 [-0.09%] | -0.0002 [-0.02%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0126) | (0.0031) |
| GenAI_Writeri ×Year 2023 | 0.1156*** [12.25%] | 0.0104*** [1.05%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0116) | (0.0039) |
| GenAI_Writeri ×Year 2024 | 0.2962*** [34.48%] | 0.0185*** [1.86%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0119) | (0.0049) |
| GenAI_Writeri ×Year 2025 | 0.5181*** [67.88%] | 0.0220*** [2.22%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0123) | (0.0056) |
| Coauthors | 0.0262*** | 0.0047*** |
| Coauthors (SE) | (0.0006) | (0.0002) |
| Single-author | 1.017*** | -0.0503*** |
| Single-author (SE) | (0.0078) | (0.0044) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.14626 | 0.22327 |
| Observations | 496,342 | 496,342 |

*Notes:* Notes: The table reports PPML event-study estimates using a stricter treatment definition that combines two indicators of GenAI-assisted writing. Researchers are classified as GenAI-assisted writers only if they exhibit both an increase in the use of GenAI-related terms and an increase in the measure of textual lexical diversity (MTLD) after the introduction of ChatGPT. The dependent variable in column (1) is the number of publications. The dependent variable in column (2) is average journal placement, measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A16 (p. 75) — Table A16: Effect of GenAI-Assisted Writing on Lexical Shift

Cells found on the page: 31/31 (table_cells).

|  | (1) |
|---|---|
| GenAI_Writeri ×Year 2019 | 0.0012 [0.12%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0021) |
| GenAI_Writeri ×Year 2020 | -0.0001 [-0.01%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0019) |
| GenAI_Writeri ×Year 2021 | -0.0011 [-0.11%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0015) |
| GenAI_Writeri ×Year 2023 | 0.0146*** [1.47%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0016) |
| GenAI_Writeri ×Year 2024 | 0.0378*** [3.86%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0020) |
| GenAI_Writeri ×Year 2025 | 0.0941*** [9.87%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0023) |
| Coauthors | 0.0008*** |
| Coauthors (SE) | (7.06×10 -5) |
| Single-author | 0.0067*** |
| Single-author (SE) | (0.0017) |
| Researcher FE | ✓ |
| Year FE | ✓ |
| Pseudo R2 | 0.26096 |
| Observations | 751,926 |

*Notes:* Notes: The table reports PPML event-study estimates associated with GenAI-assisted writing on lexical shift, measured using the measure of textual lexical diversity (MTLD). The treatment indicator identifies researchers classified as GenAI-assisted writers based on an increase in the prevalence of GenAI-related terms following the introduction of ChatGPT. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. Standard errors, clustered at the researcher level, are reported in parentheses. The specification includes researcher and year fixed effects. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A17 (p. 76) — Table A17: Effect of GenAI-Assisted Writing: Spillover-Robust Control Samples

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0040 [0.40%] | 0.0008 [0.08%] | 0.0005 [0.05%] | -0.0013 [-0.13%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0122) | (0.0131) | (0.0042) | (0.0042) |
| GenAI_Writeri ×Year 2020 | 0.0079 [0.80%] | 0.0056 [0.56%] | 0.0013 [0.13%] | -0.0003 [-0.03%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0133) | (0.0142) | (0.0035) | (0.0036) |
| GenAI_Writeri ×Year 2021 | 0.0084 [0.85%] | 0.0076 [0.76%] | 0.0006 [0.06%] | -0.0012 [-0.12%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0134) | (0.0143) | (0.0026) | (0.0026) |
| GenAI_Writeri ×Year 2023 | 0.1850*** [20.32%] | 0.2268*** [25.46%] | 0.0111*** [1.11%] | 0.0205*** [2.07%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0118) | (0.0127) | (0.0036) | (0.0037) |
| GenAI_Writeri ×Year 2024 | 0.3832*** [46.70%] | 0.4154*** [51.49%] | 0.0175*** [1.76%] | 0.0369*** [3.76%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0121) | (0.0130) | (0.0047) | (0.0048) |
| GenAI_Writeri ×Year 2025 | 0.5931*** [80.96%] | 0.6304*** [87.84%] | 0.0192*** [1.94%] | 0.0444*** [4.54%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0126) | (0.0135) | (0.0053) | (0.0055) |
| Coauthors | 0.0404*** | 0.0488*** | 0.0065*** | 0.0065*** |
| Coauthors (SE) | (0.0012) | (0.0015) | (0.0003) | (0.0003) |
| Single-author | 1.180*** | 1.236*** | -0.0520*** | -0.0507*** |
| Single-author (SE) | (0.0070) | (0.0073) | (0.0040) | (0.0041) |
| Researcher FE | ✓ | ✓ | ✓ | ✓ |
| Year FE | ✓ | ✓ | ✓ | ✓ |
| Pseudo R2 | 0.12954 | 0.12969 | 0.23479 | 0.23574 |
| Observations | 592,452 | 543,536 | 592,452 | 543,536 |

*Notes:* Notes: The table reports PPML event-study estimates obtained after excluding potentially contaminated researchers from the matched comparison group. In columns (1) and (3), we exclude control researchers who were connected during the pre-ChatGPT period to at least one researcher subsequently classified as a GenAI-assisted writer. In columns (2) and (4), we exclude control researchers connected to a GenAI-assisted writer at any point during 2019–2025. The dependent variable is the annual number of publications in columns (1) and (2) and average journal placement in columns (3) and (4), measured using journal impact measures fixed at their 2019 values. The reference year is 2022. Raw PPML coefficients are reported first, and the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets for the event-study coefficients. Standard errors for the raw coefficients, clustered at the researcher level, are reported in parentheses. All specifications include researcher and year fixed effects and control for the annual number of coauthors and whether the researcher published at least one single-authored paper in that year. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A18 (p. 77) — Table A18: Effect of GenAI-Assisted Writing under Publication-Year-Weighted Treatment Definitions

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0032 [0.32%] | 0.0027 [0.27%] | 0.0026 [0.26%] | 0.0002 [0.02%] | 0.0017 [0.17%] | 0.0010 [0.10%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0098) | (0.0098) | (0.0099) | (0.0037) | (0.0037) | (0.0037) |
| GenAI_Writeri ×Year 2020 | 0.0027 [0.27%] | 0.0029 [0.29%] | 0.0042 [0.42%] | -0.0004 [-0.04%] | 0.0019 [0.19%] | 0.0007 [0.07%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0104) | (0.0104) | (0.0105) | (0.0032) | (0.0032) | (0.0032) |
| GenAI_Writeri ×Year 2021 | 0.0015 [0.15%] | 0.0036 [0.36%] | 0.0034 [0.34%] | -0.0002 [-0.02%] | 0.0004 [0.04%] | 0.0000 [0.00%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0105) | (0.0105) | (0.0105) | (0.0025) | (0.0025) | (0.0025) |
| GenAI_Writeri ×Year 2023 | 0.1786*** [19.56%] | 0.1785*** [19.55%] | 0.1821*** [19.98%] | 0.0009 [0.09%] | 0.0016 [0.16%] | 0.0042 [0.42%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0095) | (0.0095) | (0.0096) | (0.0032) | (0.0032) | (0.0032) |
| GenAI_Writeri ×Year 2024 | 0.3578*** [43.02%] | 0.3572*** [42.93%] | 0.3601*** [43.35%] | 0.0031 [0.31%] | 0.0053 [0.53%] | 0.0058 [0.59%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0098) | (0.0098) | (0.0098) | (0.0040) | (0.0040) | (0.0040) |
| GenAI_Writeri ×Year 2025 | 0.5487*** [73.10%] | 0.5520*** [73.66%] | 0.5582*** [74.76%] | 0.0053 [0.53%] | 0.0068 [0.69%] | 0.0076* [0.76%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0103) | (0.0103) | (0.0103) | (0.0045) | (0.0045) | (0.0045) |
| Coauthors | 0.0254*** [2.57%] | 0.0255*** [2.58%] | 0.0250*** [2.53%] | 0.0048*** [0.49%] | 0.0050*** [0.50%] | 0.0048*** [0.48%] |
| Coauthors (SE) | (0.0005) | (0.0005) | (0.0005) | (0.0002) | (0.0002) | (0.0002) |
| Single-author | 1.0620*** [189.23%] | 1.0648*** [190.04%] | 1.0658*** [190.32%] | -0.0546*** [-5.32%] | -0.0549*** [-5.34%] | -0.0536*** [-5.22%] |
| Single-author (SE) | (0.0064) | (0.0064) | (0.0065) | (0.0036) | (0.0036) | (0.0037) |
| Researcher FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Year FE | Yes | Yes | Yes | Yes | Yes | Yes |
| PseudoR 2 | 0.142 | 0.142 | 0.142 | 0.226 | 0.226 | 0.226 |
| Observations | 754,096 | 753,382 | 751,170 | 754,096 | 753,382 | 751,170 |

*Notes:* Notes: The table reports PPML event-study estimates for annual publication output and journal placement. Treatment status is reconstructed separately under three alternative weighting schemes. For each author, the weighted average GenAI-related word share in 2023–2025 is compared with the unweighted average share in 2019–2022. Authors are classified as GenAI-assisted writers when the resulting post-period average exceeds their pre-period average. The mild specification assigns weights of 2:3:4 (approx. 22.2%, 33.3%, 44.4%) the moderate specification assigns weights of 1:2:3 (approx. 16.7%, 33.3%, 50%), and the strong specification assigns weights of 1:3:9 (approx. 7.7%, 23.1%, 69.2%) to 2023, 2024, and 2025, respectively. These schemes place progressively greater weight on later publication years, for which post-ChatGPT exposure is more plausible. Propensity-score matching is conducted separately for each treatment definition. The models additionally include the annual number of coauthors and an indicator equal to one when the author has at least one single-authored publication in the corresponding year. Standard errors clustered at the author level are reported in parentheses. Square brackets present the corresponding exact proportional effects, calculated as 100[exp(β) − 1]. Significance levels: * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table A19 (p. 78) — Table A19: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: 100% Keyword-Growth Threshold

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | -0.0058 [-0.58%] | -0.0003 [-0.03%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0089) | (0.0032) |
| GenAI_Writeri ×Year 2020 | -0.0033 [-0.33%] | -0.0009 [-0.09%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0095) | (0.0028) |
| GenAI_Writeri ×Year 2021 | -0.0025 [-0.25%] | 0.0005 [0.05%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0095) | (0.0021) |
| GenAI_Writeri ×Year 2023 | 0.1201*** [12.76%] | 0.0131*** [1.32%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0087) | (0.0028) |
| GenAI_Writeri ×Year 2024 | 0.2871*** [33.25%] | 0.0230*** [2.32%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0089) | (0.0035) |
| GenAI_Writeri ×Year 2025 | 0.4637*** [59.00%] | 0.0254*** [2.57%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0094) | (0.0040) |
| Coauthors | 0.0254*** | 0.0051*** |
| Coauthors (SE) | (0.0005) | (0.0001) |
| Single-author | 1.134*** | -0.0532*** |
| Single-author (SE) | (0.0055) | (0.0031) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.13601 | 0.22897 |
| Observations | 986,160 | 986,160 |

*Notes:* Notes: The table reports PPML event-study estimates using an alternative treatment definition based on a 100% keyword-growth threshold. GenAI-associated terms are retained when their frequency increased by at least 100% between 2021 and 2025. Researchers are classified as GenAI-assisted writers when their average share of these terms is higher in the post-ChatGPT period than in the pre-ChatGPT period. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A20 (p. 79) — Table A20: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: 300% Keyword-Growth Threshold

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0026 [0.26%] | -0.0023 [-0.23%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0169) | (0.0068) |
| GenAI_Writeri ×Year 2020 | 0.0029 [0.29%] | -0.0013 [-0.13%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0175) | (0.0060) |
| GenAI_Writeri ×Year 2021 | 0.0005 [0.05%] | -0.0011 [-0.11%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0176) | (0.0047) |
| GenAI_Writeri ×Year 2023 | 0.1849*** [20.31%] | 0.0131** [1.32%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0163) | (0.0059) |
| GenAI_Writeri ×Year 2024 | 0.4530*** [57.30%] | 0.0118 [1.19%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0165) | (0.0074) |
| GenAI_Writeri ×Year 2025 | 0.6146*** [84.89%] | 0.0223*** [2.26%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0171) | (0.0082) |
| Coauthors | 0.0244*** | 0.0041*** |
| Coauthors (SE) | (0.0009) | (0.0002) |
| Single-author | 0.9113*** | -0.0447*** |
| Single-author (SE) | (0.0112) | (0.0063) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.16646 | 0.22337 |
| Observations | 217,364 | 217,364 |

*Notes:* Notes: The table reports PPML event-study estimates using an alternative treatment definition based on a 300% keyword-growth threshold. GenAI-associated terms are retained when their frequency increased by at least 300% between 2021 and 2025. Researchers are classified as GenAI-assisted writers when their average share of these terms is higher in the post-ChatGPT period than in the pre-ChatGPT period. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A21 (p. 80) — Table A21: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: 5th-Percentile Treatment Threshold

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0008 [0.08%] | 0.0017 [0.17%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0102) | (0.0037) |
| GenAI_Writeri ×Year 2020 | 0.0042 [0.42%] | 0.0014 [0.14%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0109) | (0.0033) |
| GenAI_Writeri ×Year 2021 | -0.0006 [-0.06%] | 0.0008 [0.08%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0109) | (0.0025) |
| GenAI_Writeri ×Year 2023 | 0.1432*** [15.40%] | 0.0021 [0.21%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0099) | (0.0033) |
| GenAI_Writeri ×Year 2024 | 0.3140*** [36.89%] | 0.0102** [1.03%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0102) | (0.0041) |
| GenAI_Writeri ×Year 2025 | 0.5074*** [66.10%] | 0.0109** [1.10%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0106) | (0.0046) |
| Coauthors | 0.0263*** | 0.0048*** |
| Coauthors (SE) | (0.0006) | (0.0002) |
| Single-author | 1.086*** | -0.0541*** |
| Single-author (SE) | (0.0066) | (0.0037) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.13883 | 0.22648 |
| Observations | 716,898 | 716,898 |

*Notes:* Notes: The table reports PPML event-study estimates based on an alternative definition of GenAI-assisted writing. We repeat the full baseline estimation procedure using a stricter treatment threshold (researchers whose GenAI-associated terms share increase exceeds the 5th percentile of the positive-change distribution). This includes propensity-score estimation, matching, and outcome estimation. Researchers classified as treated under this definition are matched to researchers in the corresponding comparison group using the same matching specification and covariates as in the baseline analysis. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A22 (p. 81) — Table A22: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: 10th-Percentile Treatment Threshold

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | −6.58×10 -5 [-0.01%] | 0.0005 [0.05%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0105) | (0.0038) |
| GenAI_Writeri ×Year 2020 | 0.0036 [0.36%] | -0.0008 [-0.08%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0112) | (0.0034) |
| GenAI_Writeri ×Year 2021 | 0.0003 [0.03%] | -0.0003 [-0.03%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0113) | (0.0026) |
| GenAI_Writeri ×Year 2023 | 0.0929*** [9.74%] | -0.0009 [-0.09%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0103) | (0.0034) |
| GenAI_Writeri ×Year 2024 | 0.2733*** [31.43%] | 0.0063 [0.63%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0105) | (0.0042) |
| GenAI_Writeri ×Year 2025 | 0.4650*** [59.20%] | 0.0106** [1.07%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0109) | (0.0048) |
| Coauthors | 0.0276*** | 0.0049*** |
| Coauthors (SE) | (0.0006) | (0.0002) |
| Single-author | 1.100*** | -0.0539*** |
| Single-author (SE) | (0.0067) | (0.0038) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.13682 | 0.22687 |
| Observations | 682,150 | 682,150 |

*Notes:* Notes: The table reports PPML event-study estimates based on an alternative definition of GenAI-assisted writing. We repeat the full baseline estimation procedure using a stricter treatment threshold (researchers whose GenAI-associated terms share increase exceeds the 10th percentile of the positive-change distribution). This includes propensity-score estimation, matching, and outcome estimation. Researchers classified as treated under this definition are matched to researchers in the corresponding comparison group using the same matching specification and covariates as in the baseline analysis. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A23 (p. 82) — Table A23: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: Matching with a 0.05 Propensity-Score Caliper

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0013 [0.13%] | 0.0015 [0.15%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0113) | (0.0037) |
| GenAI_Writeri ×Year 2020 | 0.0046 [0.46%] | 0.0009 [0.09%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0123) | (0.0033) |
| GenAI_Writeri ×Year 2021 | -0.0020 [-0.20%] | -0.0005 [-0.05%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0124) | (0.0025) |
| GenAI_Writeri ×Year 2023 | 0.1646*** [17.89%] | 0.0017 [0.17%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0110) | (0.0034) |
| GenAI_Writeri ×Year 2024 | 0.3443*** [41.10%] | 0.0106** [1.07%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0112) | (0.0043) |
| GenAI_Writeri ×Year 2025 | 0.5461*** [72.65%] | 0.0108** [1.09%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0117) | (0.0049) |
| Coauthors | 0.0278*** | 0.0054*** |
| Coauthors (SE) | (0.0007) | (0.0002) |
| Single-author | 1.155*** | -0.0536*** |
| Single-author (SE) | (0.0072) | (0.0040) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.13077 | 0.22232 |
| Observations | 639,170 | 639,170 |

*Notes:* Notes: The table reports PPML event-study estimates using an alternative matched sample. Relative to the baseline matching procedure, the global caliper on the estimated propensity score is tightened from 0.2 to 0.05. The additional calipers of 0.5 on each annual pre-treatment productivity and journal-placement measure for 2019–2022 are retained, and all other matching settings remain unchanged. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Table A24 (p. 82) — Table A24: Effect of GenAI-Assisted Writing on Productivity and Journal Placement: Matching with a 0.2 Propensity-Score Caliper Only

Cells found on the page: 49/49 (table_cells).

|  | (1) | (2) |
|---|---|---|
| GenAI_Writeri ×Year 2019 | 0.0032 [0.32%] | -0.0018 [-0.18%] |
| GenAI_Writeri ×Year 2019 (SE) | (0.0075) | (0.0037) |
| GenAI_Writeri ×Year 2020 | 0.0042 [0.42%] | −8.36×10 -5 [-0.01%] |
| GenAI_Writeri ×Year 2020 (SE) | (0.0076) | (0.0034) |
| GenAI_Writeri ×Year 2021 | 0.0018 [0.18%] | -0.0006 [-0.06%] |
| GenAI_Writeri ×Year 2021 (SE) | (0.0076) | (0.0027) |
| GenAI_Writeri ×Year 2023 | 0.1726*** [18.84%] | 0.0050* [0.50%] |
| GenAI_Writeri ×Year 2023 (SE) | (0.0072) | (0.0029) |
| GenAI_Writeri ×Year 2024 | 0.3239*** [38.25%] | 0.0109*** [1.10%] |
| GenAI_Writeri ×Year 2024 (SE) | (0.0074) | (0.0036) |
| GenAI_Writeri ×Year 2025 | 0.4819*** [61.92%] | 0.0081** [0.81%] |
| GenAI_Writeri ×Year 2025 (SE) | (0.0080) | (0.0040) |
| Coauthors | 0.0166*** | 0.0030*** |
| Coauthors (SE) | (0.0003) | (9.4×10 -5) |
| Single-author | 0.7791*** | -0.0569*** |
| Single-author (SE) | (0.0059) | (0.0032) |
| Researcher FE | ✓ | ✓ |
| Year FE | ✓ | ✓ |
| Pseudo R2 | 0.23789 | 0.25066 |
| Observations | 1,037,582 | 1,037,582 |

*Notes:* Notes: The table reports PPML event-study estimates using an alternative matched sample. The matching procedure applies a global caliper of 0.2 to the estimated propensity score but, unlike the baseline matching procedure, does not impose additional covariate-specific calipers on the annual pre-treatment productivity and journal-placement measures. All other matching settings remain unchanged. The dependent variable in column (1) is the annual number of publications. The dependent variable in column (2) is average journal placement, measured using journal SJR values fixed at their 2019 levels. The reference year is 2022. Raw PPML coefficients are reported first, while the corresponding proportional effects, calculated as 100 × [exp(β) − 1], are reported in square brackets. The transformations in square brackets are shown only for the event-study coefficients. All specifications include researcher and year fixed effects and control for the annual number of distinct coauthors and whether the researcher published at least one single-authored paper in that year. Standard errors clustered at the researcher level are reported in parentheses. Significance levels: * p < 0.10, ** p < 0.05, and *** p < 0.01.

### Figure 1 (p. 16) — Figure 1: GenAI Linguistic Markers

Word frequencies do not estimate an effect or describe an arm.

### Figure 2 (p. 24) — Figure 2: Effect of GenAI-assisted Writing on Productivity and Journal Placement

The figure reports dynamic treatment effects on scientific productivity and journal placement.

| label | value |
|---|---|
| y-axis Productivity | 0 |
| y-axis Productivity | 20 |
| y-axis Productivity | 40 |
| y-axis Productivity | 60 |
| y-axis Productivity | 80 |
| y-axis Journal Placement | 0 |
| y-axis Journal Placement | 1 |
| y-axis Journal Placement | 2 |
| x-axis | 2020 |
| x-axis | 2022 |
| x-axis | 2024 |

Numbers found on the page: 11/11.

### Figure 3 (p. 27) — Figure 3: Effect of GenAI-Assisted Writing on Researchers’ Publication Portfolios

The figure reports dynamic treatment effects on publication counts by tier and on the distribution of annual journal placement.

| label | value |
|---|---|
| y-axis Publications | 0 |
| y-axis Publications | 25 |
| y-axis Publications | 50 |
| y-axis Publications | 75 |
| y-axis Journal Placement | -2.5 |
| y-axis Journal Placement | 0.0 |
| y-axis Journal Placement | 2.5 |
| y-axis Journal Placement | 5.0 |
| x-axis | 2019 |
| x-axis | 2020 |
| x-axis | 2021 |
| x-axis | 2022 |
| x-axis | 2023 |
| x-axis | 2024 |
| x-axis | 2025 |

Numbers found on the page: 15/15.

### Figure 4 (p. 30) — Figure 4: Effect of GenAI-assisted Writing on Collaboration

The figure reports dynamic treatment effects on scientific collaboration and solo-authored output.

| label | value |
|---|---|
| y-axis | 0 |
| y-axis | 20 |
| y-axis | 40 |
| x-axis | 2020 |
| x-axis | 2022 |
| x-axis | 2024 |

Numbers found on the page: 6/6.

### Figure 5 (p. 34) — Figure 5: Heterogeneous Effects of GenAI-Assisted Writing

The figure reports estimates of the baseline PPML specification separately for the indicated subsamples.

| label | value |
|---|---|
| Panel (a) Annotation | D=40.3 pp*** |
| Panel (a) Annotation | D=3.3 pp*** |
| Panel (b) Annotation | D=-17.7 pp*** |
| Panel (b) Annotation | D=1.1 pp |
| Panel (c) Annotation | D=-0.3 pp |
| Panel (c) Annotation | D=-0.4 pp |
| Panel (e) Annotation | D=34.8 pp** |
| Panel (e) Annotation | D=-5.9 pp* |

Numbers found on the page: 8/8.

### Figure A1 (p. 57) — Figure A1: Quarterly Occurrence of GenAI Linguistic Markers by Field

Word counts by quarter do not estimate an effect or describe an arm.

### Figure A2 (p. 58) — Figure A2: Standardized Mean Differences Before and After Matching

Standardized mean differences describing matched sample balance.

| label | value |
|---|---|
| x-axis | 0.0 |
| x-axis | 0.1 |
| x-axis | 0.2 |
| x-axis | 0.3 |
| x-axis | 0.4 |

Numbers found on the page: 5/5.

### Figure A3 (p. 58) — Figure A3: Trends in Lexical Diversity by GenAI-Assisted Writing Status

The figure reports annual mean values of the measure of textual lexical diversity.

| label | value |
|---|---|
| y-axis | 80 |
| y-axis | 84 |
| y-axis | 88 |
| y-axis | 92 |
| x-axis | 2020 |
| x-axis | 2022 |
| x-axis | 2024 |

Numbers found on the page: 7/7.

### Numbers stated in the text

- p. 2 ✓ “ChatGPT was launched in late November 2022 and reached over 100 million users within two months, making it the first Generative Artificial Intelligence (GenAI) tool to achieve mass adoption.” — ChatGPT user adoption
- p. 2 ✓ “Using such markers, recent studies estimate that GenAI-assisted writing appears in at least 13.5% of biomedical abstracts (Kobak et al. 2025), accounts for up to 17% of text in AI conference peer reviews (Liang et al. 2024), and is detectable in up to 35% of computer science abstracts (Geng & Trotta 2024).” — GenAI writing prevalence in literature
- p. 3 ✓ “The resulting matched panel covers 107,418 researchers and 751,926 author-year observations.” — Matched panel sample size
- p. 4 ✓ “Relative to comparison authors, publication output rises by approximately 19% in 2023, 42% in 2024, and 72% in 2025.” — Publication output increase estimates
- p. 4 ✓ “Across a range of alternative treatment definitions, the magnitude varies, but the estimated increase remains large and exceeds 50% in 2025 even under the most conservative specification.” — Increase under conservative specification
- p. 4 ✓ “At the same time, mean journal placement does not change significantly in 2023 but increases modestly, by approximately 1%, in both 2024 and 2025.” — Mean journal placement increase
- p. 14 ✓ “We therefore retain only keywords whose full-sample frequency increased by at least 200% between 2021 and 2025.” — Keyword inclusion threshold
- p. 14 ✓ “Twelve of the 65 candidate terms meet this threshold.” — Keywords meeting the threshold
- p. 14 ✓ “We assess the sensitivity of this marker-selection step using alternative minimum growth thresholds of 100% and 300% in Section 6.” — Alternative growth thresholds
- p. 18 ✓ “After applying the matching restrictions and implementing one-to-one nearest-neighbor matching, the final sample comprises 107,418 researchers, consisting of 53,709 researchers classified as GenAI-assisted writers and an equal number of matched comparison authors.” — Final matched sample size
- p. 18 ✓ “This yields a balanced panel of 751,926 author-year observations.” — Author-year observations in balanced panel
- p. 24 ✓ “The transformed estimates indicate that productivity among GenAI-assisted writers increased by approximately 19% in 2023, 42% in 2024, and 72% in 2025 relative to matched comparison authors, supporting Hypothesis 1.” — Productivity increase estimates
- p. 25 ✓ “The transformed estimate is approximately 0.25% in 2023 and is statistically insignificant.” — Journal placement estimate in 2023
- p. 25 ✓ “It rises to approximately 1% in both 2024 and 2025 and is statistically significant at the 5% level in both years.” — Journal placement estimates in 2024 and 2025
- p. 25 ✗ “To provide a sense of scale, matched authors published an average of 0.64 papers and had a mean journal placement of approximately 3.9 in 2022 (Table A1).” — Baseline publication and placement means
- p. 26 ✓ “Applied to benchmarks of this magnitude, the 2025 productivity effect corresponds to roughly 0.46 additional papers per researcher-year, whereas the 1% placement effect corresponds to only about 0.04 SJR points.” — Absolute scale of 2025 effects
- p. 26 ✓ “Publications outside the top-5% tier increase by approximately 19% in 2023, 42% in 2024, and 71% in 2025, and publications in top-5% journals increase by approximately 19%, 42%, and 81%, respectively.” — Effect on publications by journal tier
- p. 26 ✓ “Maximum placement rises by approximately 2.2% in 2023, 4.0% in 2024, and 5.0% in 2025, roughly five times the effect on the average.” — Maximum placement increase
- p. 26 ✓ “Minimum placement falls by approximately 1.8%, 2.3%, and 3.3%, respectively.” — Minimum placement decrease
- p. 28 ✓ “After conditioning on annual portfolio size, the maximum-placement effect declines in magnitude but remains positive and statistically significant, corresponding to approximately 1.4% in 2023, 2.5% in 2024, and 2.8% in 2025.” — Conditional maximum placement effect
- p. 28 ✓ “The minimum-placement effect remains negative and statistically significant in 2023 at about -1.0%, but falls to around -0.6% in 2024 and -0.7% in 2025 and is no longer statistically significant in those years.” — Conditional minimum placement effect
- p. 28 ✓ “Mean placement is nearly 1% higher and statistically significant in 2024 and 2025.” — Conditional mean placement effect
- p. 29 ✓ “Removing these controls produces somewhat larger productivity estimates of approximately 20% in 2023, 46% in 2024, and 79% in 2025.” — Unconditional productivity estimates
- p. 29 ✓ “The average-placement effects remain small, at roughly 0.5%, 1.3%, and 1.4%, and are statistically significant only in 2024 and 2025.” — Unconditional average placement estimates
- p. 30 ✓ “The transformed estimates imply increases of approximately 7% in 2023, 12% in 2024, and 17% in 2025 relative to matched comparison authors.” — Coauthor count increase
- p. 31 ✓ “In proportional terms, the number of single-authored papers increases by roughly 13% in 2024 and 36% in 2025.” — Single-authored paper increase
- p. 33 ✓ “The classification identifies 2,122 of 107,418 researchers, or approximately 2.0%, as coding-intensive and 17,820 researchers, or approximately 16.6%, as writing-intensive.” — Subfield task orientation sample sizes
- p. 35 ✓ “2025 estimates correspond to productivity increases of approximately 57% for researchers in native English-speaking countries and 97% for researchers in linguistically distant countries” — Productivity effects by linguistic distance
- p. 35 ✓ “A similar pattern appears by career stage where the 2025 estimates imply productivity increases of about 82% for early-career researchers and 64% for senior researchers.” — Productivity effects by career stage
- p. 35 ✓ “By gender, the estimates are very similar, with 2025 effects of about 72% for both female and male researchers.” — Productivity effects by gender
- p. 35 ✓ “By 2025, the transformed coefficients are approximately 69% in Economics, 70% in Psychology, and 72% in the Other Social Sciences, so the differences across fields are negligible.” — Productivity effects by field
- p. 35 ✓ “By 2025, the transformed estimate is nearly 62% for writing-intensive researchers and 97% for coding-intensive researchers.” — Productivity effects by task orientation
- p. 36 ✓ “For researchers in linguistically distant countries, average placement increases by around 1.6% in 2023, 2.2% in 2024, and 2.3% in 2025, with all three estimates statistically significant.” — Placement effects in linguistically distant countries
- p. 36 ✓ “In 2025, the placement-effect difference between the two groups is about 3.3 percentage points and statistically significant at the 1% level.” — Placement effect difference by linguistic distance
- p. 36 ✓ “By career stage, average placement increases modestly for senior researchers in 2024 and 2025, by approximately 1.6% and 1.5%, respectively, and the estimates for early-career researchers remain statistically insignificant.” — Placement effects by career stage
- p. 36 ✓ “In 2025, average placement increases by nearly 2.4% in Economics and 1.1% in the Other Social Sciences, although both estimates are statistically significant only at the 10% level.” — Placement effects in Economics and Other Social Sciences
- p. 36 ✓ “The estimate for Psychology is slightly negative, at roughly -0.4%.” — Placement effect in Psychology
- p. 37 ✓ “Among researchers in writing-intensive subfields, average placement increases by approximately 1.6% in 2023, 3.1% in 2024, and 3.4% in 2025.” — Placement effects in writing-intensive subfields
- p. 37 ✓ “The 2025 coding-minus-writing difference is nearly -5.9 percentage points and statistically significant at the 10% level.” — Placement difference by task orientation
- p. 38 ✓ “Publication output increases by approximately 24.8% in 2023, 33.8% in 2024, and 52.2% in 2025.” — Productivity effects based on single-authored papers
- p. 40 ✓ “The pre-treatment coefficients are close to zero and statistically insignificant, whereas MTLD increases by nearly 1.5% in 2023, 4% in 2024, and 10% in 2025.” — Lexical diversity changes
- p. 40 ✓ “Productivity rises by approximately 12% in 2023, 35% in 2024, and 68.0% in 2025.” — Productivity effects using strict joint definition
- p. 41 ✓ “Average journal placement increases by roughly 1.1%, 1.9%, and 2.2%, respectively, with all three estimates statistically significant.” — Placement effects using strict joint definition
- p. 41 ✓ “The mild, moderate, and strong schemes instead assign weights of 2 : 3 : 4 (22.2%, 33.3%, and 44.4%), 1 : 2 : 3 (16.7%, 33.3%, and 50.0%), and 1 : 3 : 9 (7.7%, 23.1%, and 69.2%) to 2023, 2024, and 2025.” — Weights assigned to publication years
- p. 42 ✓ “The effects range from approximately 19.6% to 20.0% in 2023, from 42.9% to 43.4% in 2024, and from 73.1% to 74.8% in 2025.” — Productivity effects under weighting schemes
- p. 42 ✓ “Average journal-placement effects remain much smaller, ranging from 0.1% to 0.4% in 2023, 0.3% to 0.6% in 2024, and 0.5% to 0.8% in 2025.” — Placement effects under weighting schemes
- p. 43 ✓ “Excluding comparison authors connected to future GenAI-assisted writers during the pre-treatment period yields statistically significant productivity effects of approximately 20% in 2023, 47% in 2024, and 81% in 2025.” — Productivity effects removing pre-treatment connections
- p. 44 ✓ “Under the stricter restriction, which removes comparison authors connected to a GenAI-assisted writer at any point in the observation window, the corresponding effects are 25%, 51%, and 88%.” — Productivity effects removing all connections
- p. 44 ✓ “Under the 100% threshold, the estimated proportional effects rise from around 13% in 2023 to 59% in 2025.” — Productivity effects with 100% keyword threshold
- p. 44 ✓ “Under the more restrictive 300% threshold, they rise from nearly 20% in 2023 to 85% in 2025.” — Productivity effects with 300% keyword threshold
- p. 45 ✓ “Under the 5th-percentile threshold, productivity increases by roughly 15.4% in 2023, 36.9% in 2024, and 66.1% in 2025.” — Productivity effects with 5th-percentile threshold
- p. 45 ✓ “The corresponding estimates are 9.7%, 31.4%, and 59.2% under the 10th-percentile threshold.” — Productivity effects with 10th-percentile threshold
- p. 45 ✓ “In 2025, average placement increases by around 1.1% under both thresholds, with each coefficient statistically significant at the 5% level.” — Placement effects under percentile thresholds
- p. 46 ✓ “Tightening the propensity-score caliper to 0.05 yields productivity effects of about 17.9% in 2023, 41.1% in 2024, and 72.7% in 2025.” — Productivity effects with 0.05 caliper
- p. 46 ✓ “Using only the 0.2 propensity-score caliper produces corresponding effects of approximately 18.8%, 38.3%, and 61.9%.” — Productivity effects with 0.2 caliper only

## c. The estimates mapped to the estimands

### E_prod_full_2023 — In Task_1, T1 versus C1 on O_prod, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_full_2023_main | main | Table A3, col (1), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  | 0.64 |  |  |  |  | 751926 | 0.1742*** | 0.1742 | regression_coefficient | log_points | 0.0096 |  |  | *** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2023 \| 0.1742***” | p. 24 ✓ “productivity among GenAI-assisted writers increased by approximately 19% in 2023” |
| est_prod_full_2023_rob_a10 | robustness | Table A10, col (1), row GenAI_Writeri ×Year 2023 | PPML without collaboration controls |  | 0.64 |  |  |  |  | 751926 | 0.1863*** | 0.1863 | regression_coefficient | log_points | 0.0097 |  |  | *** |  | researcher | p. 69 ✓ “GenAI_Writeri ×Year 2023 \| 0.1863*** [20.48%]” | p. 29 ✓ “Removing these controls produces somewhat larger productivity estimates of approximately 20% in 2023” |
| est_prod_full_2023_rob_a14 | robustness | Table A14, col (1), row GenAI_Writeri ×Year 2023 | Single-author treatment definition |  |  |  |  |  |  | 21112 | 0.2219*** | 0.2219 | regression_coefficient | log_points | 0.0624 |  |  | *** |  | researcher | p. 73 ✓ “GenAI_Writeri ×Year 2023 \| 0.2219*** [24.84%]” | p. 38 ✓ “Publication output increases by approximately 24.8% in 2023” |
| est_prod_full_2023_rob_a15 | robustness | Table A15, col (1), row GenAI_Writeri ×Year 2023 | Stricter treatment joint with MTLD |  |  |  |  |  |  | 496342 | 0.1156*** | 0.1156 | regression_coefficient | log_points | 0.0116 |  |  | *** |  | researcher | p. 74 ✓ “GenAI_Writeri ×Year 2023 \| 0.1156*** [12.25%]” | p. 40 ✓ “Productivity rises by approximately 12% in 2023” |
| est_prod_full_2023_rob_a17_1 | robustness | Table A17, col (1), row GenAI_Writeri ×Year 2023 | Excluding pre-connected comparison authors |  |  |  |  |  |  | 592452 | 0.1850*** | 0.185 | regression_coefficient | log_points | 0.0118 |  |  | *** |  | researcher | p. 76 ✓ “GenAI_Writeri ×Year 2023 \| 0.1850*** [20.32%]” | p. 43 ✓ “productivity effects of approximately 20% in 2023” |
| est_prod_full_2023_rob_a17_2 | robustness | Table A17, col (2), row GenAI_Writeri ×Year 2023 | Excluding ever-connected comparison authors |  |  |  |  |  |  | 543536 | 0.2268*** | 0.2268 | regression_coefficient | log_points | 0.0127 |  |  | *** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2023 0.1742∗∗∗ 0.0025” | p. 44 ✓ “the corresponding effects are 25%” |

*Why est_prod_full_2023_main is the main estimate:* Main specification reported in the results section

### E_prod_full_2024 — In Task_1, T1 versus C1 on O_prod, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_full_2024_main | main | Table A3, col (1), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  | 0.64 |  |  |  |  | 751926 | 0.3513*** | 0.3513 | regression_coefficient | log_points | 0.0098 |  |  | *** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2024 \| 0.3513***” | p. 24 ✓ “increased by approximately ... 42% in 2024” |

*Why est_prod_full_2024_main is the main estimate:* Main specification reported in the results section

### E_prod_full_2025 — In Task_1, T1 versus C1 on O_prod, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_full_2025_main | main | Table A3, col (1), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  | 0.64 |  |  |  |  | 751926 | 0.5413*** | 0.5413 | regression_coefficient | log_points | 0.0103 |  |  | *** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2025 \| 0.5413***” | p. 24 ✓ “increased by approximately ... 72% in 2025” |

*Why est_prod_full_2025_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_full_2023 — In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_full_2023_main | main | Table A3, col (2), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  | 3.881 |  |  |  |  | 751926 | 0.0025 | 0.0025 | regression_coefficient | log_points | 0.0032 |  |  |  |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2023 \| 0.1742*** \| 0.0025” | p. 25 ✓ “The transformed estimate is approximately 0.25% in 2023 and is statistically insignificant.” |

*Why est_jp_mean_full_2023_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_full_2024 — In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_full_2024_main | main | Table A3, col (2), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  | 3.881 |  |  |  |  | 751926 | 0.0094** | 0.0094 | regression_coefficient | log_points | 0.004 |  |  | ** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2024 \| 0.3513*** \| 0.0094**” | p. 25 ✓ “It rises to approximately 1% in both 2024” |

*Why est_jp_mean_full_2024_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_full_2025 — In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_full_2025_main | main | Table A3, col (2), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  | 3.881 |  |  |  |  | 751926 | 0.0094** | 0.0094 | regression_coefficient | log_points | 0.0045 |  |  | ** |  | researcher | p. 61 ✓ “GenAI_Writeri ×Year 2025 \| 0.5413*** \| 0.0094**” | p. 25 ✓ “and 2025 and is statistically significant” |

*Why est_jp_mean_full_2025_main is the main estimate:* Main specification reported in the results section

### E_other_pubs_full_2023 — In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_other_pubs_full_2023_main | main | Table A4, col (1), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.1735*** | 0.1735 | regression_coefficient | log_points | 0.0102 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2023 \| 0.1735***” | p. 26 ✓ “Publications outside the top-5% tier increase by approximately 19% in 2023” |

*Why est_other_pubs_full_2023_main is the main estimate:* Main table for tier count breakdown

### E_other_pubs_full_2024 — In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_other_pubs_full_2024_main | main | Table A4, col (1), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.3509*** | 0.3509 | regression_coefficient | log_points | 0.0104 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2024 \| 0.3509***” | p. 26 ✓ “42% in 2024” |

*Why est_other_pubs_full_2024_main is the main estimate:* Main table for tier count breakdown

### E_other_pubs_full_2025 — In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_other_pubs_full_2025_main | main | Table A4, col (1), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.5346*** | 0.5346 | regression_coefficient | log_points | 0.0109 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2025 \| 0.5346***” | p. 26 ✓ “and 71% in 2025” |

*Why est_other_pubs_full_2025_main is the main estimate:* Main table for tier count breakdown

### E_top5_full_2023 — In Task_1, T1 versus C1 on O_top5, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_top5_full_2023_main | main | Table A4, col (2), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.1774*** | 0.1774 | regression_coefficient | log_points | 0.0315 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2023 \| 0.1735*** \| 0.1774***” | p. 26 ✓ “publications in top-5% journals increase by approximately 19%” |

*Why est_top5_full_2023_main is the main estimate:* Main table for tier count breakdown

### E_top5_full_2024 — In Task_1, T1 versus C1 on O_top5, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_top5_full_2024_main | main | Table A4, col (2), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.3520*** | 0.352 | regression_coefficient | log_points | 0.032 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2024 \| 0.3509*** \| 0.3520***” | p. 26 ✓ “42%” |

*Why est_top5_full_2024_main is the main estimate:* Main table for tier count breakdown

### E_top5_full_2025 — In Task_1, T1 versus C1 on O_top5, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_top5_full_2025_main | main | Table A4, col (2), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.5910*** | 0.591 | regression_coefficient | log_points | 0.0327 |  |  | *** |  | researcher | p. 62 ✓ “GenAI_Writeri ×Year 2025 \| 0.5346*** \| 0.5910***” | p. 26 ✓ “and 81%, respectively” |

*Why est_top5_full_2025_main is the main estimate:* Main table for tier count breakdown

### E_jp_max_full_2023 — In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_max_full_2023_main | main | Table A5, col (2), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0214*** | 0.0214 | regression_coefficient | log_points | 0.0034 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2023 \| 0.0025 \| 0.0214***” | p. 26 ✓ “Maximum placement rises by approximately 2.2% in 2023” |

*Why est_jp_max_full_2023_main is the main estimate:* Main table for portfolio extremes

### E_jp_max_full_2024 — In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_max_full_2024_main | main | Table A5, col (2), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0391*** | 0.0391 | regression_coefficient | log_points | 0.0042 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2024 \| 0.0094** \| 0.0391***” | p. 26 ✓ “4.0% in 2024” |

*Why est_jp_max_full_2024_main is the main estimate:* Main table for portfolio extremes

### E_jp_max_full_2025 — In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_max_full_2025_main | main | Table A5, col (2), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0490*** | 0.049 | regression_coefficient | log_points | 0.0047 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2025 \| 0.0094** \| 0.0490***” | p. 26 ✓ “and 5.0% in 2025” |

*Why est_jp_max_full_2025_main is the main estimate:* Main table for portfolio extremes

### E_jp_min_full_2023 — In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_min_full_2023_main | main | Table A5, col (3), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | -0.0184*** | -0.0184 | regression_coefficient | log_points | 0.0036 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2023 \| 0.0025 \| 0.0214*** \| -0.0184***” | p. 26 ✓ “Minimum placement falls by approximately 1.8%, 2.3%, and 3.3%, respectively.” |

*Why est_jp_min_full_2023_main is the main estimate:* Main table for portfolio extremes

### E_jp_min_full_2024 — In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_min_full_2024_main | main | Table A5, col (3), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | -0.0230*** | -0.023 | regression_coefficient | log_points | 0.0045 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2024 \| 0.0094** \| 0.0391*** \| -0.0230***” | p. 26 ✓ “2.3%” |

*Why est_jp_min_full_2024_main is the main estimate:* Main table for portfolio extremes

### E_jp_min_full_2025 — In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_min_full_2025_main | main | Table A5, col (3), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | -0.0333*** | -0.0333 | regression_coefficient | log_points | 0.005 |  |  | *** |  | researcher | p. 63 ✓ “GenAI_Writeri ×Year 2025 \| 0.0094** \| 0.0490*** \| -0.0333***” | p. 26 ✓ “3.3%, respectively” |

*Why est_jp_min_full_2025_main is the main estimate:* Main table for portfolio extremes

### E_coauthors_full_2023 — In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coauthors_full_2023_main | main | Table A6, col (1), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  | 4.901 |  |  |  |  | 751926 | 0.0695*** | 0.0695 | regression_coefficient | log_points | 0.0079 |  |  | *** |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2023 \| 0.0695***” | p. 30 ✓ “increases of approximately 7% in 2023” |

*Why est_coauthors_full_2023_main is the main estimate:* Main specification reported in the results section

### E_coauthors_full_2024 — In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coauthors_full_2024_main | main | Table A6, col (1), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  | 4.901 |  |  |  |  | 751926 | 0.1116*** | 0.1116 | regression_coefficient | log_points | 0.0093 |  |  | *** |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2024 \| 0.1116***” | p. 30 ✓ “12% in 2024” |

*Why est_coauthors_full_2024_main is the main estimate:* Main specification reported in the results section

### E_coauthors_full_2025 — In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coauthors_full_2025_main | main | Table A6, col (1), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  | 4.901 |  |  |  |  | 751926 | 0.1571*** | 0.1571 | regression_coefficient | log_points | 0.0109 |  |  | *** |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2025 \| 0.1571***” | p. 30 ✓ “and 17% in 2025” |

*Why est_coauthors_full_2025_main is the main estimate:* Main specification reported in the results section

### E_single_full_2023 — In Task_1, T1 versus C1 on O_single, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_single_full_2023_main | main | Table A6, col (2), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  | 0.124 |  |  |  |  | 751926 | -0.0274 | -0.0274 | regression_coefficient | log_points | 0.0426 |  |  |  |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2023 \| 0.0695*** \| -0.0274” |  |

*Why est_single_full_2023_main is the main estimate:* Main specification reported in the results section

### E_single_full_2024 — In Task_1, T1 versus C1 on O_single, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_single_full_2024_main | main | Table A6, col (2), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  | 0.124 |  |  |  |  | 751926 | 0.1195*** | 0.1195 | regression_coefficient | log_points | 0.0445 |  |  | *** |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2024 \| 0.1116*** \| 0.1195***” | p. 31 ✓ “increases by roughly 13% in 2024” |

*Why est_single_full_2024_main is the main estimate:* Main specification reported in the results section

### E_single_full_2025 — In Task_1, T1 versus C1 on O_single, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_single_full_2025_main | main | Table A6, col (2), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  | 0.124 |  |  |  |  | 751926 | 0.3051*** | 0.3051 | regression_coefficient | log_points | 0.0447 |  |  | *** |  | researcher | p. 64 ✓ “GenAI_Writeri ×Year 2025 \| 0.1571*** \| 0.3051***” | p. 31 ✓ “and 36% in 2025” |

*Why est_single_full_2025_main is the main estimate:* Main specification reported in the results section

### E_mtld_full_2023 — In Task_1, T1 versus C1 on O_mtld, for full sample, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mtld_full_2023_main | main | Table A16, col (1), row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0146*** | 0.0146 | regression_coefficient | log_points | 0.0016 |  |  | *** |  | researcher | p. 75 ✓ “GenAI_Writeri ×Year 2023 \| 0.0146*** [1.47%]” | p. 40 ✓ “MTLD increases by nearly 1.5% in 2023” |

*Why est_mtld_full_2023_main is the main estimate:* Main specification reported in the results section

### E_mtld_full_2024 — In Task_1, T1 versus C1 on O_mtld, for full sample, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mtld_full_2024_main | main | Table A16, col (1), row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0378*** | 0.0378 | regression_coefficient | log_points | 0.002 |  |  | *** |  | researcher | p. 75 ✓ “GenAI_Writeri ×Year 2024 \| 0.0378*** [3.86%]” | p. 40 ✓ “4% in 2024” |

*Why est_mtld_full_2024_main is the main estimate:* Main specification reported in the results section

### E_mtld_full_2025 — In Task_1, T1 versus C1 on O_mtld, for full sample, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_mtld_full_2025_main | main | Table A16, col (1), row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, full sample |  |  |  |  |  |  | 751926 | 0.0941*** | 0.0941 | regression_coefficient | log_points | 0.0023 |  |  | *** |  | researcher | p. 75 ✓ “GenAI_Writeri ×Year 2025 \| 0.0941*** [9.87%]” | p. 40 ✓ “and 10% in 2025” |

*Why est_mtld_full_2025_main is the main estimate:* Main specification reported in the results section

### E_prod_native_2023 — In Task_1, T1 versus C1 on O_prod, for Native, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_native_2023_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | 0.1862*** | 0.1862 | regression_coefficient | log_points | 0.0139 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2023 \| 0.1862***” |  |

*Why est_prod_native_2023_main is the main estimate:* Main specification reported in the results section

### E_prod_native_2024 — In Task_1, T1 versus C1 on O_prod, for Native, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_native_2024_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | 0.3085*** | 0.3085 | regression_coefficient | log_points | 0.0146 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2024 \| 0.3085***” |  |

*Why est_prod_native_2024_main is the main estimate:* Main specification reported in the results section

### E_prod_native_2025 — In Task_1, T1 versus C1 on O_prod, for Native, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_native_2025_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | 0.4511*** | 0.4511 | regression_coefficient | log_points | 0.0153 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2025 \| 0.4511***” | p. 35 ✓ “productivity increases of approximately 57% for researchers in native English-speaking countries” |

*Why est_prod_native_2025_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_native_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_native_2023_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | -0.0041 | -0.0041 | regression_coefficient | log_points | 0.0049 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2023 \| 0.1862*** \| 0.1493*** \| -0.0041” |  |

*Why est_jp_mean_native_2023_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_native_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_native_2024_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | -0.0079 | -0.0079 | regression_coefficient | log_points | 0.0062 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2024 \| 0.3085*** \| 0.4449*** \| -0.0079” |  |

*Why est_jp_mean_native_2024_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_native_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_native_2025_main | main | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, Native subgroup |  |  |  |  |  |  | 328853 | -0.0101 | -0.0101 | regression_coefficient | log_points | 0.0068 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2025 \| 0.4511*** \| 0.6795*** \| -0.0101” |  |

*Why est_jp_mean_native_2025_main is the main estimate:* Main specification reported in the results section

### E_prod_distant_2023 — In Task_1, T1 versus C1 on O_prod, for Distant, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_distant_2023_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.1493*** | 0.1493 | regression_coefficient | log_points | 0.0228 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2023 \| 0.1862*** \| 0.1493***” |  |

*Why est_prod_distant_2023_main is the main estimate:* Main specification reported in the results section

### E_prod_distant_2024 — In Task_1, T1 versus C1 on O_prod, for Distant, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_distant_2024_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.4449*** | 0.4449 | regression_coefficient | log_points | 0.0232 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2024 \| 0.3085*** \| 0.4449***” |  |

*Why est_prod_distant_2024_main is the main estimate:* Main specification reported in the results section

### E_prod_distant_2025 — In Task_1, T1 versus C1 on O_prod, for Distant, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_distant_2025_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.6795*** | 0.6795 | regression_coefficient | log_points | 0.0247 |  |  | *** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2025 \| 0.4511*** \| 0.6795***” | p. 35 ✓ “and 97% for researchers in linguistically distant countries” |

*Why est_prod_distant_2025_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_distant_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_distant_2023_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.0158** | 0.0158 | regression_coefficient | log_points | 0.0069 |  |  | ** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2023 \| 0.1862*** \| 0.1493*** \| -0.0041 \| 0.0158**” | p. 36 ✓ “For researchers in linguistically distant countries, average placement increases by around 1.6% in 2023” |

*Why est_jp_mean_distant_2023_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_distant_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_distant_2024_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.0218** | 0.0218 | regression_coefficient | log_points | 0.0087 |  |  | ** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2024 \| 0.3085*** \| 0.4449*** \| -0.0079 \| 0.0218**” | p. 36 ✓ “2.2% in 2024” |

*Why est_jp_mean_distant_2024_main is the main estimate:* Main specification reported in the results section

### E_jp_mean_distant_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_distant_2025_main | main | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 | PPML difference-in-differences, Distant subgroup |  |  |  |  |  |  | 146846 | 0.0227** | 0.0227 | regression_coefficient | log_points | 0.01 |  |  | ** |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2025 \| 0.4511*** \| 0.6795*** \| -0.0101 \| 0.0227**” | p. 36 ✓ “and 2.3% in 2025” |

*Why est_jp_mean_distant_2025_main is the main estimate:* Main specification reported in the results section

### E_prod_dist_vs_nat_2023 — In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2023

*No estimate mapped.*

### E_prod_dist_vs_nat_2024 — In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2024

*No estimate mapped.*

### E_prod_dist_vs_nat_2025 — In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_dist_vs_nat_2025 | main | Figure 5, panel Panel (a), row Productivity | Difference in percentage points based on transformed PPML estimates between subgroups |  |  |  |  |  |  |  | 40.3 | 40.3 | interaction | percentage points |  |  |  | *** |  | researcher | p. 34 ✓ “D=40.3 pp***” | p. 35 ✓ “The difference of roughly 40 percentage points is statistically significant at the 1% level.” |

*Why est_prod_dist_vs_nat_2025 is the main estimate:* The only estimate printed for this interaction

### E_jp_mean_dist_vs_nat_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2023

*No estimate mapped.*

### E_jp_mean_dist_vs_nat_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2024

*No estimate mapped.*

### E_jp_mean_dist_vs_nat_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_dist_vs_nat_2025 | main | Figure 5, panel Panel (a), row Journal Placement | Difference in percentage points based on transformed PPML estimates between subgroups |  |  |  |  |  |  |  | 3.3 | 3.3 | interaction | percentage points |  |  |  | *** |  | researcher | p. 34 ✓ “D=3.3 pp***” | p. 36 ✓ “In 2025, the placement-effect difference between the two groups is about 3.3 percentage points and statistically significant at the 1% level.” |

*Why est_jp_mean_dist_vs_nat_2025 is the main estimate:* The only estimate printed for this interaction

### E_prod_early_2023 — In Task_1, T1 versus C1 on O_prod, for Early, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_early_2023 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | 0.1452*** | 0.1452 | regression_coefficient | log points | 0.0143 |  |  | *** |  | researcher | p. 66 ✓ “0.1452***” |  |

*Why est_prod_early_2023 is the main estimate:* Reported in the main heterogeneity table

### E_prod_early_2024 — In Task_1, T1 versus C1 on O_prod, for Early, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_early_2024 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | 0.3785*** | 0.3785 | regression_coefficient | log points | 0.0147 |  |  | *** |  | researcher | p. 66 ✓ “0.3785***” |  |

*Why est_prod_early_2024 is the main estimate:* Reported in the main heterogeneity table

### E_prod_early_2025 — In Task_1, T1 versus C1 on O_prod, for Early, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_early_2025 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | 0.5972*** | 0.5972 | regression_coefficient | log points | 0.0156 |  |  | *** |  | researcher | p. 66 ✓ “0.5972***” |  |
| est_prod_early_2025_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 82 | 82 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “productivity increases of about 82% for early-career researchers” |  |

*Why est_prod_early_2025 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_early_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_early_2023 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | -2.7×10 -5 | -2.7e-05 | regression_coefficient | log points | 0.0045 |  |  |  |  | researcher | p. 66 ✓ “-2.7×10 -5” |  |

*Why est_jp_mean_early_2023 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_early_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_early_2024 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | 0.0028 | 0.0028 | regression_coefficient | log points | 0.0057 |  |  |  |  | researcher | p. 66 ✓ “0.0028” |  |

*Why est_jp_mean_early_2024 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_early_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_early_2025 | main | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 371903 | 0.0040 | 0.004 | regression_coefficient | log points | 0.0065 |  |  |  |  | researcher | p. 66 ✓ “0.0040” |  |

*Why est_jp_mean_early_2025 is the main estimate:* Reported in the main heterogeneity table

### E_prod_senior_2023 — In Task_1, T1 versus C1 on O_prod, for Senior, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_senior_2023 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.2006*** | 0.2006 | regression_coefficient | log points | 0.0129 |  |  | *** |  | researcher | p. 66 ✓ “0.2006***” |  |

*Why est_prod_senior_2023 is the main estimate:* Reported in the main heterogeneity table

### E_prod_senior_2024 — In Task_1, T1 versus C1 on O_prod, for Senior, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_senior_2024 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.3288*** | 0.3288 | regression_coefficient | log points | 0.0132 |  |  | *** |  | researcher | p. 66 ✓ “0.3288***” |  |

*Why est_prod_senior_2024 is the main estimate:* Reported in the main heterogeneity table

### E_prod_senior_2025 — In Task_1, T1 versus C1 on O_prod, for Senior, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_senior_2025 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.4946*** | 0.4946 | regression_coefficient | log points | 0.0138 |  |  | *** |  | researcher | p. 66 ✓ “0.4946***” |  |
| est_prod_senior_2025_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 64 | 64 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “and 64% for senior researchers.” |  |

*Why est_prod_senior_2025 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_senior_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_senior_2023 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.0050 | 0.005 | regression_coefficient | log points | 0.0046 |  |  |  |  | researcher | p. 66 ✓ “0.0050” |  |

*Why est_jp_mean_senior_2023 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_senior_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_senior_2024 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.0157*** | 0.0157 | regression_coefficient | log points | 0.0057 |  |  | *** |  | researcher | p. 66 ✓ “0.0157***” |  |
| est_jp_mean_senior_2024_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 1.6 | 1.6 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “average placement increases modestly for senior researchers in 2024 and 2025, by approximately 1.6%” |  |

*Why est_jp_mean_senior_2024 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_senior_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_senior_2025 | main | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 380023 | 0.0149** | 0.0149 | regression_coefficient | log points | 0.0063 |  |  | ** |  | researcher | p. 66 ✓ “0.0149**” |  |
| est_jp_mean_senior_2025_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 1.5 | 1.5 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “and 1.5%, respectively” |  |

*Why est_jp_mean_senior_2025 is the main estimate:* Reported in the main heterogeneity table

### E_prod_early_vs_sen_2023 — In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2023

*No estimate mapped.*

### E_prod_early_vs_sen_2024 — In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2024

*No estimate mapped.*

### E_prod_early_vs_sen_2025 — In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_early_vs_sen_2025 | main | Figure 5, panel Panel (b), row Productivity | Difference in percentage points based on transformed PPML estimates between subgroups |  |  |  |  |  |  |  | -17.7 | -17.7 | interaction | percentage points |  |  |  | *** |  | researcher | p. 34 ✓ “D=-17.7 pp***” | p. 35 ✓ “The approximately 18-percentage-point difference is statistically significant at the 1% level.” |

*Why est_prod_early_vs_sen_2025 is the main estimate:* Reported as the primary interaction estimate in Figure 5

### E_jp_mean_early_vs_sen_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2023

*No estimate mapped.*

### E_jp_mean_early_vs_sen_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2024

*No estimate mapped.*

### E_jp_mean_early_vs_sen_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_early_vs_sen_2025 | main | Figure 5, panel Panel (b), row Journal Placement | Difference in percentage points based on transformed PPML estimates between subgroups |  |  |  |  |  |  |  | 1.1 | 1.1 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✓ “D=1.1 pp” |  |

*Why est_jp_mean_early_vs_sen_2025 is the main estimate:* The only estimate printed for this interaction

### E_prod_female_2023 — In Task_1, T1 versus C1 on O_prod, for Female, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_female_2023 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.1723*** | 0.1723 | regression_coefficient | log points | 0.0137 |  |  | *** |  | researcher | p. 67 ✓ “0.1723***” |  |

*Why est_prod_female_2023 is the main estimate:* Reported in the main heterogeneity table

### E_prod_female_2024 — In Task_1, T1 versus C1 on O_prod, for Female, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_female_2024 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.3418*** | 0.3418 | regression_coefficient | log points | 0.014 |  |  | *** |  | researcher | p. 67 ✓ “0.3418***” |  |

*Why est_prod_female_2024 is the main estimate:* Reported in the main heterogeneity table

### E_prod_female_2025 — In Task_1, T1 versus C1 on O_prod, for Female, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_female_2025 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.5422*** | 0.5422 | regression_coefficient | log points | 0.0147 |  |  | *** |  | researcher | p. 67 ✓ “0.5422***” |  |
| est_prod_female_2025_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 72 | 72 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “with 2025 effects of about 72% for both female and male researchers.” |  |

*Why est_prod_female_2025 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_female_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_female_2023 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.0019 | 0.0019 | regression_coefficient | log points | 0.0046 |  |  |  |  | researcher | p. 67 ✓ “0.0019” |  |

*Why est_jp_mean_female_2023 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_female_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_female_2024 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.0086 | 0.0086 | regression_coefficient | log points | 0.0058 |  |  |  |  | researcher | p. 66 ✓ “0.0086” |  |

*Why est_jp_mean_female_2024 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_female_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_female_2025 | main | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 372197 | 0.0112* | 0.0112 | regression_coefficient | log points | 0.0064 |  |  | * |  | researcher | p. 66 ✓ “0.0112*” |  |

*Why est_jp_mean_female_2025 is the main estimate:* Reported in the main heterogeneity table

### E_prod_male_2023 — In Task_1, T1 versus C1 on O_prod, for Male, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_male_2023 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.1761*** | 0.1761 | regression_coefficient | log points | 0.0134 |  |  | *** |  | researcher | p. 67 ✓ “0.1761***” |  |

*Why est_prod_male_2023 is the main estimate:* Reported in the main heterogeneity table

### E_prod_male_2024 — In Task_1, T1 versus C1 on O_prod, for Male, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_male_2024 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.3604*** | 0.3604 | regression_coefficient | log points | 0.0138 |  |  | *** |  | researcher | p. 67 ✓ “0.3604***” |  |

*Why est_prod_male_2024 is the main estimate:* Reported in the main heterogeneity table

### E_prod_male_2025 — In Task_1, T1 versus C1 on O_prod, for Male, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_male_2025 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.5402*** | 0.5402 | regression_coefficient | log points | 0.0145 |  |  | *** |  | researcher | p. 67 ✓ “0.5402***” |  |
| est_prod_male_2025_text | supporting | text | Proportional treatment effect obtained as 100 x [exp(beta) - 1] |  |  |  |  |  |  |  | 72 | 72 | percent_change | percent |  |  |  |  |  |  | p. 35 ✓ “with 2025 effects of about 72% for both female and male researchers.” |  |

*Why est_prod_male_2025 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_male_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_male_2023 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.0031 | 0.0031 | regression_coefficient | log points | 0.0045 |  |  |  |  | researcher | p. 67 ✓ “0.0031” |  |

*Why est_jp_mean_male_2023 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_male_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_male_2024 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.0100* | 0.01 | regression_coefficient | log points | 0.0056 |  |  | * |  | researcher | p. 66 ✓ “0.0100*” |  |

*Why est_jp_mean_male_2024 is the main estimate:* Reported in the main heterogeneity table

### E_jp_mean_male_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_male_2025 | main | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects and collaboration controls |  |  |  |  |  |  | 379729 | 0.0076 | 0.0076 | regression_coefficient | log points | 0.0063 |  |  |  |  | researcher | p. 67 ✓ “0.0076” |  |

*Why est_jp_mean_male_2025 is the main estimate:* Reported in the main heterogeneity table

### E_prod_fem_vs_male_2023 — In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2023

*No estimate mapped.*

### E_prod_fem_vs_male_2024 — In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2024

*No estimate mapped.*

### E_prod_fem_vs_male_2025 — In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_fem_vs_male_2025 | main | Figure 5, panel Panel (c), row Productivity | Difference in percentage points based on transformed PPML estimates between subgroups |  |  |  |  |  |  |  | -0.3 | -0.3 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✓ “D=-0.3 pp” |  |

*Why est_prod_fem_vs_male_2025 is the main estimate:* The only estimate printed for this interaction

### E_jp_mean_fem_vs_male_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2023

*No estimate mapped.*

### E_jp_mean_fem_vs_male_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2024

*No estimate mapped.*

### E_jp_mean_fem_vs_male_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Figure 5, panel Panel (c) | PPML event-study difference-in-differences, Female vs Male |  |  |  |  |  |  |  | -0.4 | -0.4 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✗ “Panel (c) Annotation: D=-0.4 pp” |  |

*Why est_1 is the main estimate:* main figure for subgroup heterogeneity

### E_prod_econ_2023 — In Task_1, T1 versus C1 on O_prod, for Economics, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 0.682 |  |  |  |  | 103103 | 0.2715*** | 0.2715 | regression_coefficient | log points | 0.0257 |  |  | *** |  | researcher | p. 68 ✓ “0.2715***” |  |

*Why est_2 is the main estimate:* main table for field heterogeneity

### E_prod_econ_2024 — In Task_1, T1 versus C1 on O_prod, for Economics, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 0.682 |  |  |  |  | 103103 | 0.3335*** | 0.3335 | regression_coefficient | log points | 0.0252 |  |  | *** |  | researcher | p. 68 ✓ “0.3335***” |  |

*Why est_3 is the main estimate:* main table for field heterogeneity

### E_prod_econ_2025 — In Task_1, T1 versus C1 on O_prod, for Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 0.682 |  |  |  |  | 103103 | 0.5272*** | 0.5272 | regression_coefficient | log points | 0.0259 |  |  | *** |  | researcher | p. 68 ✓ “0.5272***” | p. 35 ✓ “By 2025, the transformed coefficients are approximately 69% in Economics, 70% in Psychology, and 72% in the Other Social Sciences, so the differences across fields are negligible.” |

*Why est_4 is the main estimate:* main table for field heterogeneity

### E_jp_mean_econ_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 3.754 |  |  |  |  | 103103 | -0.0006 | -0.0006 | regression_coefficient | log points | 0.0089 |  |  |  |  | researcher | p. 68 ✓ “-0.0006” |  |

*Why est_5 is the main estimate:* main table for field heterogeneity

### E_jp_mean_econ_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 3.754 |  |  |  |  | 103103 | 0.0255** | 0.0255 | regression_coefficient | log points | 0.0111 |  |  | ** |  | researcher | p. 68 ✓ “0.0255**” |  |

*Why est_6 is the main estimate:* main table for field heterogeneity

### E_jp_mean_econ_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table A9, col Econ., row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 3.754 |  |  |  |  | 103103 | 0.0242* | 0.0242 | regression_coefficient | log points | 0.0124 |  |  | * |  | researcher | p. 68 ✓ “0.0242*” | p. 36 ✓ “In 2025, average placement increases by nearly 2.4% in Economics and 1.1% in the Other Social Sciences, although both estimates are statistically significant only at the 10% level.” |

*Why est_7 is the main estimate:* main table for field heterogeneity

### E_prod_psych_2023 — In Task_1, T1 versus C1 on O_prod, for Psychology, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 0.795 |  |  |  |  | 161868 | 0.1987*** | 0.1987 | regression_coefficient | log points | 0.0186 |  |  | *** |  | researcher | p. 68 ✓ “0.1987***” |  |

*Why est_8 is the main estimate:* main table for field heterogeneity

### E_prod_psych_2024 — In Task_1, T1 versus C1 on O_prod, for Psychology, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 0.795 |  |  |  |  | 161868 | 0.3580*** | 0.358 | regression_coefficient | log points | 0.0196 |  |  | *** |  | researcher | p. 68 ✓ “0.3580***” |  |

*Why est_9 is the main estimate:* main table for field heterogeneity

### E_prod_psych_2025 — In Task_1, T1 versus C1 on O_prod, for Psychology, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 0.795 |  |  |  |  | 161868 | 0.5286*** | 0.5286 | regression_coefficient | log points | 0.0209 |  |  | *** |  | researcher | p. 68 ✓ “0.5286***” | p. 35 ✓ “By 2025, the transformed coefficients are approximately 69% in Economics, 70% in Psychology, and 72% in the Other Social Sciences, so the differences across fields are negligible.” |

*Why est_10 is the main estimate:* main table for field heterogeneity

### E_jp_mean_psych_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 4.416 |  |  |  |  | 161868 | -0.0005 | -0.0005 | regression_coefficient | log points | 0.0065 |  |  |  |  | researcher | p. 68 ✓ “-0.0005” |  |

*Why est_11 is the main estimate:* main table for field heterogeneity

### E_jp_mean_psych_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 4.416 |  |  |  |  | 161868 | -0.0022 | -0.0022 | regression_coefficient | log points | 0.0079 |  |  |  |  | researcher | p. 68 ✓ “-0.0022” |  |

*Why est_12 is the main estimate:* main table for field heterogeneity

### E_jp_mean_psych_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table A9, col Psych., row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 4.416 |  |  |  |  | 161868 | -0.0031 | -0.0031 | regression_coefficient | log points | 0.0087 |  |  |  |  | researcher | p. 68 ✓ “-0.0031” | p. 36 ✓ “The estimate for Psychology is slightly negative, at roughly -0.4%.” |

*Why est_13 is the main estimate:* main table for field heterogeneity

### E_prod_other_2023 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table A9, col Other, row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 0.58 |  |  |  |  | 486955 | 0.1362*** | 0.1362 | regression_coefficient | log points | 0.0123 |  |  | *** |  | researcher | p. 68 ✓ “0.1362***” |  |

*Why est_14 is the main estimate:* main table for field heterogeneity

### E_prod_other_2024 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table A9, col Other, row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 0.58 |  |  |  |  | 486955 | 0.3462*** | 0.3462 | regression_coefficient | log points | 0.0127 |  |  | *** |  | researcher | p. 68 ✓ “0.3462***” |  |

*Why est_15 is the main estimate:* main table for field heterogeneity

### E_prod_other_2025 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table A9, col Other, row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 0.58 |  |  |  |  | 486955 | 0.5446*** | 0.5446 | regression_coefficient | log points | 0.0132 |  |  | *** |  | researcher | p. 68 ✓ “0.5446***” | p. 35 ✓ “By 2025, the transformed coefficients are approximately 69% in Economics, 70% in Psychology, and 72% in the Other Social Sciences, so the differences across fields are negligible.” |

*Why est_16 is the main estimate:* main table for field heterogeneity

### E_jp_mean_other_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table A9, col Other, row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  | 3.745 |  |  |  |  | 486955 | 0.0044 | 0.0044 | regression_coefficient | log points | 0.0041 |  |  |  |  | researcher | p. 68 ✓ “0.0044” |  |

*Why est_17 is the main estimate:* main table for field heterogeneity

### E_jp_mean_other_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table A9, col Other, row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  | 3.745 |  |  |  |  | 486955 | 0.0103** | 0.0103 | regression_coefficient | log points | 0.0052 |  |  | ** |  | researcher | p. 68 ✓ “0.0103**” |  |

*Why est_18 is the main estimate:* main table for field heterogeneity

### E_jp_mean_other_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table A9, col Other, row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  | 3.745 |  |  |  |  | 486955 | 0.0110* | 0.011 | regression_coefficient | log points | 0.0058 |  |  | * |  | researcher | p. 68 ✓ “0.0110*” | p. 36 ✓ “In 2025, average placement increases by nearly 2.4% in Economics and 1.1% in the Other Social Sciences, although both estimates are statistically significant only at the 10% level.” |

*Why est_19 is the main estimate:* main table for field heterogeneity

### E_prod_psych_vs_econ_2023 — In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2023

*No estimate mapped.*

### E_prod_psych_vs_econ_2024 — In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2024

*No estimate mapped.*

### E_prod_psych_vs_econ_2025 — In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Figure 5, panel Panel (d) | PPML event-study difference-in-differences, Psychology vs Economics |  |  |  |  |  |  |  | 0.2 | 0.2 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✓ “For Psychology, (D=0.2) for productivity” |  |

*Why est_20 is the main estimate:* main figure for field heterogeneity

### E_jp_mean_psych_vs_econ_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2023

*No estimate mapped.*

### E_jp_mean_psych_vs_econ_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2024

*No estimate mapped.*

### E_jp_mean_psych_vs_econ_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Figure 5, panel Panel (d) | PPML event-study difference-in-differences, Psychology vs Economics |  |  |  |  |  |  |  | -2.8 | -2.8 | interaction | percentage points |  |  |  | p < 0.10 |  | researcher | p. 34 ✓ “and (D=-2.8) for journal placement.” | p. 36 ✓ “It is therefore about 2.8 percentage points below the Economics estimate, a difference that is statistically significant at the 10% level.” |

*Why est_21 is the main estimate:* main figure for field heterogeneity

### E_prod_other_vs_econ_2023 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2023

*No estimate mapped.*

### E_prod_other_vs_econ_2024 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2024

*No estimate mapped.*

### E_prod_other_vs_econ_2025 — In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Figure 5, panel Panel (d) | PPML event-study difference-in-differences, Other Social Sciences vs Economics |  |  |  |  |  |  |  | 3.0 | 3.0 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✓ “For the Other Social Sciences, (D=3.0) for productivity” |  |

*Why est_22 is the main estimate:* main figure for field heterogeneity

### E_jp_mean_other_vs_econ_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2023

*No estimate mapped.*

### E_jp_mean_other_vs_econ_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2024

*No estimate mapped.*

### E_jp_mean_other_vs_econ_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Figure 5, panel Panel (d) | PPML event-study difference-in-differences, Other Social Sciences vs Economics |  |  |  |  |  |  |  | -1.3 | -1.3 | interaction | percentage points |  |  |  |  |  | researcher | p. 34 ✓ “and (D=-1.3) for journal placement.” |  |

*Why est_23 is the main estimate:* main figure for field heterogeneity

### E_prod_writing_2023 — In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.1465*** | 0.1465 | regression_coefficient | log points | 0.0242 |  |  | *** |  | researcher | p. 67 ✓ “0.1465***” |  |

*Why est_24 is the main estimate:* main table for task orientation heterogeneity

### E_prod_writing_2024 — In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.3306*** | 0.3306 | regression_coefficient | log points | 0.0247 |  |  | *** |  | researcher | p. 67 ✓ “0.3306***” |  |

*Why est_25 is the main estimate:* main table for task orientation heterogeneity

### E_prod_writing_2025 — In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.4828*** | 0.4828 | regression_coefficient | log points | 0.0254 |  |  | *** |  | researcher | p. 67 ✓ “0.4828***” | p. 35 ✓ “By 2025, the transformed estimate is nearly 62% for writing-intensive researchers and 97% for coding-intensive researchers.” |

*Why est_26 is the main estimate:* main table for task orientation heterogeneity

### E_jp_mean_writing_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.0155* | 0.0155 | regression_coefficient | log points | 0.0084 |  |  | * |  | researcher | p. 67 ✓ “0.0155*” | p. 37 ✓ “Among researchers in writing-intensive subfields, average placement increases by approximately 1.6% in 2023, 3.1% in 2024, and 3.4% in 2025.” |

*Why est_27 is the main estimate:* main table for task orientation heterogeneity

### E_jp_mean_writing_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.0304*** | 0.0304 | regression_coefficient | log points | 0.0102 |  |  | *** |  | researcher | p. 67 ✓ “0.0304***” | p. 37 ✓ “Among researchers in writing-intensive subfields, average placement increases by approximately 1.6% in 2023, 3.1% in 2024, and 3.4% in 2025.” |

*Why est_28 is the main estimate:* main table for task orientation heterogeneity

### E_jp_mean_writing_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  |  |  |  |  |  | 124740 | 0.0330*** | 0.033 | regression_coefficient | log points | 0.0117 |  |  | *** |  | researcher | p. 67 ✓ “0.0330***” | p. 37 ✓ “Among researchers in writing-intensive subfields, average placement increases by approximately 1.6% in 2023, 3.1% in 2024, and 3.4% in 2025.” |

*Why est_29 is the main estimate:* main table for task orientation heterogeneity

### E_prod_coding_2023 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 | PPML event-study difference-in-differences |  |  |  |  |  |  | 14854 | 0.1103 | 0.1103 | regression_coefficient | log points | 0.0758 |  |  |  |  | researcher | p. 67 ✓ “0.1103” |  |

*Why est_30 is the main estimate:* main table for task orientation heterogeneity

### E_prod_coding_2024 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 | PPML event-study difference-in-differences |  |  |  |  |  |  | 14854 | 0.3963*** | 0.3963 | regression_coefficient | log points | 0.0764 |  |  | *** |  | researcher | p. 67 ✓ “0.3963***” |  |

*Why est_31 is the main estimate:* main table for task orientation heterogeneity

### E_prod_coding_2025 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 | PPML event-study difference-in-differences |  |  |  |  |  |  | 14854 | 0.6774*** | 0.6774 | regression_coefficient | log points | 0.0791 |  |  | *** |  | researcher | p. 67 ✓ “0.6774***” | p. 35 ✓ “By 2025, the transformed estimate is nearly 62% for writing-intensive researchers and 97% for coding-intensive researchers.” |

*Why est_32 is the main estimate:* main table for task orientation heterogeneity

### E_jp_mean_coding_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2023

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_coding_2023 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 | PPML event-study with researcher and year fixed effects, controlling for coauthors and single-authorship. |  |  |  |  |  |  | 14854 | -0.0021 | -0.0021 | regression_coefficient | log points | 0.0192 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2023 \| 0.1465*** \| 0.1103 \| 0.0155* \| -0.0021” |  |

*Why est_jp_mean_coding_2023 is the main estimate:* Table A8 is the only exhibit printing exact numbers for this subgroup.

### E_jp_mean_coding_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2024

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_coding_2024 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 | PPML event-study with researcher and year fixed effects, controlling for coauthors and single-authorship. |  |  |  |  |  |  | 14854 | -0.0049 | -0.0049 | regression_coefficient | log points | 0.0282 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2024 \| 0.3306*** \| 0.3963*** \| 0.0304*** \| -0.0049” |  |

*Why est_jp_mean_coding_2024 is the main estimate:* Table A8 is the only exhibit printing exact numbers for this subgroup.

### E_jp_mean_coding_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_coding_2025 | main | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 | PPML event-study with researcher and year fixed effects, controlling for coauthors and single-authorship. |  |  |  |  |  |  | 14854 | -0.0258 | -0.0258 | regression_coefficient | log points | 0.0313 |  |  |  |  | researcher | p. 66 ✓ “GenAI_Writeri ×Year 2025 \| 0.4828*** \| 0.6774*** \| 0.0330*** \| -0.0258” | p. 37 ✓ “The estimates for researchers in coding-intensive subfields are statistically insignificant and become negative by 2025.” |

*Why est_jp_mean_coding_2025 is the main estimate:* Table A8 is the only exhibit printing exact numbers for this subgroup.

### E_prod_coding_vs_writing_2023 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2023

*No estimate mapped.*

### E_prod_coding_vs_writing_2024 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2024

*No estimate mapped.*

### E_prod_coding_vs_writing_2025 — In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_coding_vs_writing_2025 | main | Figure 5, panel Panel (e), col Productivity, row D=34.8 pp** | Difference between subgroup effects from the PPML event-study, expressed in percentage points of the transformed proportional effects. |  |  |  |  |  |  |  | 34.8** | 34.8 | interaction | percentage points |  |  |  | ** |  | researcher | p. 34 ✗ “Panel (e) Annotation: D=34.8 pp**” | p. 35 ✓ “By 2025, the transformed estimate is nearly 62% for writing-intensive researchers and 97% for coding-intensive researchers. The difference of around 35 percentage points” |

*Why est_prod_coding_vs_writing_2025 is the main estimate:* Figure 5 is the only exhibit reporting the interaction effect.

### E_jp_mean_coding_vs_writing_2023 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2023

*No estimate mapped.*

### E_jp_mean_coding_vs_writing_2024 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2024

*No estimate mapped.*

### E_jp_mean_coding_vs_writing_2025 — In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2025

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jp_mean_coding_vs_writing_2025 | main | Figure 5, panel Panel (e), col Journal Placement, row D=-5.9 pp* | Difference between subgroup effects from the PPML event-study, expressed in percentage points of the transformed proportional effects. |  |  |  |  |  |  |  | -5.9* | -5.9 | interaction | percentage points |  |  |  | * |  | researcher | p. 34 ✗ “Panel (e) Annotation: D=-5.9 pp*” | p. 37 ✓ “The 2025 coding-minus-writing difference is nearly -5.9 percentage points and statistically significant at the 10% level.” |

*Why est_jp_mean_coding_vs_writing_2025 is the main estimate:* Figure 5 is the only exhibit reporting the interaction effect.

### Estimands without a number

- E_prod_dist_vs_nat_2023: Figure 5 plots the subgroup interaction effects but only prints the numerical difference D for 2025, not 2023, and Table A8 only reports the separate subgroup estimates without their interaction.
- E_prod_dist_vs_nat_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_dist_vs_nat_2023: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_dist_vs_nat_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_prod_early_vs_sen_2023: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_prod_early_vs_sen_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_early_vs_sen_2023: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_early_vs_sen_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_prod_fem_vs_male_2023: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_prod_fem_vs_male_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_fem_vs_male_2023: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_jp_mean_fem_vs_male_2024: Figure 5 reports the differences for 2025 but does not print the numbers for 2023 or 2024 interactions.
- E_prod_psych_vs_econ_2023: The text and figures only report the interaction difference for 2025, not 2023.
- E_prod_psych_vs_econ_2024: The text and figures only report the interaction difference for 2025, not 2024.
- E_jp_mean_psych_vs_econ_2023: The text and figures only report the interaction difference for 2025, not 2023.
- E_jp_mean_psych_vs_econ_2024: The text and figures only report the interaction difference for 2025, not 2024.
- E_prod_other_vs_econ_2023: The text and figures only report the interaction difference for 2025, not 2023.
- E_prod_other_vs_econ_2024: The text and figures only report the interaction difference for 2025, not 2024.
- E_jp_mean_other_vs_econ_2023: The text and figures only report the interaction difference for 2025, not 2023.
- E_jp_mean_other_vs_econ_2024: The text and figures only report the interaction difference for 2025, not 2024.
- E_prod_coding_vs_writing_2023: The interaction difference is only reported for 2025, not for 2023.
- E_prod_coding_vs_writing_2024: The interaction difference is only reported for 2025, not for 2024.
- E_jp_mean_coding_vs_writing_2023: The interaction difference is only reported for 2025, not for 2023.
- E_jp_mean_coding_vs_writing_2024: The interaction difference is only reported for 2025, not for 2024.

### Effect estimates in the exhibits that belong to no estimand

- Table A3, Row GenAI_Writeri ×Year 2019, Column (1): E_prod_full_2019

*Pass c was asked in 4 request(s) of 40, 40, 40, 9 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 3 ✓) |
| identification_strategy | "matching" (p. 17 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["other"] [proposed: bibliographic database] (p. 11 ✓) |
| period_start_year | 2019 (p. 3 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | null |
| sample_size | 107418 (p. 3 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 17 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 49 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses lexical markers to identify researchers adopting GenAI for scientific writing." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Scientific publication" |
| task_label | "writing_editing" (p. 6 ✓) |
| soc_major_group | "19" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Researchers complete and publish peer-reviewed papers in their respective fields." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-writers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "matched comparison authors not classified as GenAI-assisted writers" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 53709 (p. 17 ✓) |
| arm_description | "Did not show post-ChatGPT increase in GenAI-associated linguistic markers" (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI-assisted writers" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "researchers classified as GenAI-assisted writers" (p. 17 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 53709 (p. 17 ✓) |
| arm_description | "GenAI-assisted writing, identified by increased post-ChatGPT use of selected lexical markers" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GenAI" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 13 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 221 result row(s) (105 reference-arm rows, 210 marked main). Quotes found: 363/381.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Scientific productivity | full sample | 2023 | reference | ✓ |  | 0.64 |  |  |  |  | Table A3, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | main | ✓ |  |  |  | 0.1742*** | 0.0096 | *** | Table A3, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | robustness |  |  |  |  | 0.1863*** | 0.0097 | *** | Table A10, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | robustness |  |  |  |  | 0.2219*** | 0.0624 | *** | Table A14, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | robustness |  |  |  |  | 0.1156*** | 0.0116 | *** | Table A15, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | robustness |  |  |  |  | 0.1850*** | 0.0118 | *** | Table A17, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | full sample | 2023 | robustness |  |  |  |  | 0.2268*** | 0.0127 | *** | Table A17, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | full sample | 2024 | reference | ✓ |  | 0.64 |  |  |  |  | Table A3, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | full sample | 2024 | main | ✓ |  |  |  | 0.3513*** | 0.0098 | *** | Table A3, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | full sample | 2025 | reference | ✓ |  | 0.64 |  |  |  |  | Table A3, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | full sample | 2025 | main | ✓ |  |  |  | 0.5413*** | 0.0103 | *** | Table A3, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | full sample | 2023 | reference | ✓ |  | 3.881 |  |  |  |  | Table A3, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | full sample | 2023 | main | ✓ |  |  |  | 0.0025 | 0.0032 |  | Table A3, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | full sample | 2024 | reference | ✓ |  | 3.881 |  |  |  |  | Table A3, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | full sample | 2024 | main | ✓ |  |  |  | 0.0094** | 0.004 | ** | Table A3, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | full sample | 2025 | reference | ✓ |  | 3.881 |  |  |  |  | Table A3, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | full sample | 2025 | main | ✓ |  |  |  | 0.0094** | 0.0045 | ** | Table A3, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Publications outside top-5% journals | full sample | 2023 | reference | ✓ |  |  |  |  |  |  | Table A4, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Publications outside top-5% journals | full sample | 2023 | main | ✓ |  |  |  | 0.1735*** | 0.0102 | *** | Table A4, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Publications outside top-5% journals | full sample | 2024 | reference | ✓ |  |  |  |  |  |  | Table A4, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Publications outside top-5% journals | full sample | 2024 | main | ✓ |  |  |  | 0.3509*** | 0.0104 | *** | Table A4, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Publications outside top-5% journals | full sample | 2025 | reference | ✓ |  |  |  |  |  |  | Table A4, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Publications outside top-5% journals | full sample | 2025 | main | ✓ |  |  |  | 0.5346*** | 0.0109 | *** | Table A4, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Publications in top-5% journals | full sample | 2023 | reference | ✓ |  |  |  |  |  |  | Table A4, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Publications in top-5% journals | full sample | 2023 | main | ✓ |  |  |  | 0.1774*** | 0.0315 | *** | Table A4, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Publications in top-5% journals | full sample | 2024 | reference | ✓ |  |  |  |  |  |  | Table A4, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Publications in top-5% journals | full sample | 2024 | main | ✓ |  |  |  | 0.3520*** | 0.032 | *** | Table A4, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Publications in top-5% journals | full sample | 2025 | reference | ✓ |  |  |  |  |  |  | Table A4, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Publications in top-5% journals | full sample | 2025 | main | ✓ |  |  |  | 0.5910*** | 0.0327 | *** | Table A4, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Maximum journal placement | full sample | 2023 | reference | ✓ |  |  |  |  |  |  | Table A5, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Maximum journal placement | full sample | 2023 | main | ✓ |  |  |  | 0.0214*** | 0.0034 | *** | Table A5, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Maximum journal placement | full sample | 2024 | reference | ✓ |  |  |  |  |  |  | Table A5, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Maximum journal placement | full sample | 2024 | main | ✓ |  |  |  | 0.0391*** | 0.0042 | *** | Table A5, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Maximum journal placement | full sample | 2025 | reference | ✓ |  |  |  |  |  |  | Table A5, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Maximum journal placement | full sample | 2025 | main | ✓ |  |  |  | 0.0490*** | 0.0047 | *** | Table A5, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Minimum journal placement | full sample | 2023 | reference | ✓ |  |  |  |  |  |  | Table A5, col (3), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Minimum journal placement | full sample | 2023 | main | ✓ |  |  |  | -0.0184*** | 0.0036 | *** | Table A5, col (3), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Minimum journal placement | full sample | 2024 | reference | ✓ |  |  |  |  |  |  | Table A5, col (3), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Minimum journal placement | full sample | 2024 | main | ✓ |  |  |  | -0.0230*** | 0.0045 | *** | Table A5, col (3), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Minimum journal placement | full sample | 2025 | reference | ✓ |  |  |  |  |  |  | Table A5, col (3), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Minimum journal placement | full sample | 2025 | main | ✓ |  |  |  | -0.0333*** | 0.005 | *** | Table A5, col (3), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific collaboration | full sample | 2023 | reference | ✓ |  | 4.901 |  |  |  |  | Table A6, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific collaboration | full sample | 2023 | main | ✓ |  |  |  | 0.0695*** | 0.0079 | *** | Table A6, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific collaboration | full sample | 2024 | reference | ✓ |  | 4.901 |  |  |  |  | Table A6, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific collaboration | full sample | 2024 | main | ✓ |  |  |  | 0.1116*** | 0.0093 | *** | Table A6, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific collaboration | full sample | 2025 | reference | ✓ |  | 4.901 |  |  |  |  | Table A6, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific collaboration | full sample | 2025 | main | ✓ |  |  |  | 0.1571*** | 0.0109 | *** | Table A6, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Single-authored output | full sample | 2023 | reference | ✓ |  | 0.124 |  |  |  |  | Table A6, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Single-authored output | full sample | 2023 | main | ✓ |  |  |  | -0.0274 | 0.0426 |  | Table A6, col (2), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Single-authored output | full sample | 2024 | reference | ✓ |  | 0.124 |  |  |  |  | Table A6, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Single-authored output | full sample | 2024 | main | ✓ |  |  |  | 0.1195*** | 0.0445 | *** | Table A6, col (2), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Single-authored output | full sample | 2025 | reference | ✓ |  | 0.124 |  |  |  |  | Table A6, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Single-authored output | full sample | 2025 | main | ✓ |  |  |  | 0.3051*** | 0.0447 | *** | Table A6, col (2), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Textual Lexical Diversity | full sample | 2023 | reference | ✓ |  |  |  |  |  |  | Table A16, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Textual Lexical Diversity | full sample | 2023 | main | ✓ |  |  |  | 0.0146*** | 0.0016 | *** | Table A16, col (1), row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Textual Lexical Diversity | full sample | 2024 | reference | ✓ |  |  |  |  |  |  | Table A16, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Textual Lexical Diversity | full sample | 2024 | main | ✓ |  |  |  | 0.0378*** | 0.002 | *** | Table A16, col (1), row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Textual Lexical Diversity | full sample | 2025 | reference | ✓ |  |  |  |  |  |  | Table A16, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Textual Lexical Diversity | full sample | 2025 | main | ✓ |  |  |  | 0.0941*** | 0.0023 | *** | Table A16, col (1), row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Native | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Native | 2023 | main | ✓ |  |  |  | 0.1862*** | 0.0139 | *** | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Native | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Native | 2024 | main | ✓ |  |  |  | 0.3085*** | 0.0146 | *** | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Native | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Native | 2025 | main | ✓ |  |  |  | 0.4511*** | 0.0153 | *** | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Native | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Native | 2023 | main | ✓ |  |  |  | -0.0041 | 0.0049 |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Native | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Native | 2024 | main | ✓ |  |  |  | -0.0079 | 0.0062 |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Native | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Native | 2025 | main | ✓ |  |  |  | -0.0101 | 0.0068 |  | Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Distant | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Distant | 2023 | main | ✓ |  |  |  | 0.1493*** | 0.0228 | *** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Distant | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Distant | 2024 | main | ✓ |  |  |  | 0.4449*** | 0.0232 | *** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Distant | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Distant | 2025 | main | ✓ |  |  |  | 0.6795*** | 0.0247 | *** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Distant | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Distant | 2023 | main | ✓ |  |  |  | 0.0158** | 0.0069 | ** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Distant | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Distant | 2024 | main | ✓ |  |  |  | 0.0218** | 0.0087 | ** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Distant | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Distant | 2025 | main | ✓ |  |  |  | 0.0227** | 0.01 | ** | Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Distant vs Native | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (a), row Productivity |
| T1 | T1 | C | Scientific productivity | Distant vs Native | 2025 | main | ✓ |  |  |  | 40.3 |  | *** | Figure 5, panel Panel (a), row Productivity |
| T1 | C |  | Average journal placement | Distant vs Native | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (a), row Journal Placement |
| T1 | T1 | C | Average journal placement | Distant vs Native | 2025 | main | ✓ |  |  |  | 3.3 |  | *** | Figure 5, panel Panel (a), row Journal Placement |
| T1 | C |  | Scientific productivity | Early | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Early | 2023 | main | ✓ |  |  |  | 0.1452*** | 0.0143 | *** | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Early | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Early | 2024 | main | ✓ |  |  |  | 0.3785*** | 0.0147 | *** | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Early | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Early | 2025 | main | ✓ |  |  |  | 0.5972*** | 0.0156 | *** | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Early | 2025 | supporting |  |  |  |  | 82 |  |  | text |
| T1 | C |  | Average journal placement | Early | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Early | 2023 | main | ✓ |  |  |  | -2.7×10 -5 | 0.0045 |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Early | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Early | 2024 | main | ✓ |  |  |  | 0.0028 | 0.0057 |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Early | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Early | 2025 | main | ✓ |  |  |  | 0.0040 | 0.0065 |  | Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Senior | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Senior | 2023 | main | ✓ |  |  |  | 0.2006*** | 0.0129 | *** | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Senior | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Senior | 2024 | main | ✓ |  |  |  | 0.3288*** | 0.0132 | *** | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Senior | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Senior | 2025 | main | ✓ |  |  |  | 0.4946*** | 0.0138 | *** | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Senior | 2025 | supporting |  |  |  |  | 64 |  |  | text |
| T1 | C |  | Average journal placement | Senior | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Senior | 2023 | main | ✓ |  |  |  | 0.0050 | 0.0046 |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Senior | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Senior | 2024 | main | ✓ |  |  |  | 0.0157*** | 0.0057 | *** | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Senior | 2024 | supporting |  |  |  |  | 1.6 |  |  | text |
| T1 | C |  | Average journal placement | Senior | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Senior | 2025 | main | ✓ |  |  |  | 0.0149** | 0.0063 | ** | Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Senior | 2025 | supporting |  |  |  |  | 1.5 |  |  | text |
| T1 | C |  | Scientific productivity | Early vs Senior | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (b), row Productivity |
| T1 | T1 | C | Scientific productivity | Early vs Senior | 2025 | main | ✓ |  |  |  | -17.7 |  | *** | Figure 5, panel Panel (b), row Productivity |
| T1 | C |  | Average journal placement | Early vs Senior | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (b), row Journal Placement |
| T1 | T1 | C | Average journal placement | Early vs Senior | 2025 | main | ✓ |  |  |  | 1.1 |  |  | Figure 5, panel Panel (b), row Journal Placement |
| T1 | C |  | Scientific productivity | Female | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Female | 2023 | main | ✓ |  |  |  | 0.1723*** | 0.0137 | *** | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Female | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Female | 2024 | main | ✓ |  |  |  | 0.3418*** | 0.014 | *** | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Female | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Female | 2025 | main | ✓ |  |  |  | 0.5422*** | 0.0147 | *** | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Female | 2025 | supporting |  |  |  |  | 72 |  |  | text |
| T1 | C |  | Average journal placement | Female | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Female | 2023 | main | ✓ |  |  |  | 0.0019 | 0.0046 |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Female | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Female | 2024 | main | ✓ |  |  |  | 0.0086 | 0.0058 |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Female | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Female | 2025 | main | ✓ |  |  |  | 0.0112* | 0.0064 | * | Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Male | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Male | 2023 | main | ✓ |  |  |  | 0.1761*** | 0.0134 | *** | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Male | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Male | 2024 | main | ✓ |  |  |  | 0.3604*** | 0.0138 | *** | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Male | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Male | 2025 | main | ✓ |  |  |  | 0.5402*** | 0.0145 | *** | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Male | 2025 | supporting |  |  |  |  | 72 |  |  | text |
| T1 | C |  | Average journal placement | Male | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Male | 2023 | main | ✓ |  |  |  | 0.0031 | 0.0045 |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Male | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Male | 2024 | main | ✓ |  |  |  | 0.0100* | 0.0056 | * | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Male | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Male | 2025 | main | ✓ |  |  |  | 0.0076 | 0.0063 |  | Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Female vs Male | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (c), row Productivity |
| T1 | T1 | C | Scientific productivity | Female vs Male | 2025 | main | ✓ |  |  |  | -0.3 |  |  | Figure 5, panel Panel (c), row Productivity |
| T1 | C |  | Average journal placement | Female vs Male | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (c) |
| T1 | T1 | C | Average journal placement | Female vs Male | 2025 | main | ✓ |  |  |  | -0.4 |  |  | Figure 5, panel Panel (c) |
| T1 | C |  | Scientific productivity | Economics | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Economics | 2023 | main | ✓ |  |  |  | 0.2715*** | 0.0257 | *** | Table A9, col Econ., row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Economics | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Economics | 2024 | main | ✓ |  |  |  | 0.3335*** | 0.0252 | *** | Table A9, col Econ., row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Economics | 2025 | main | ✓ |  |  |  | 0.5272*** | 0.0259 | *** | Table A9, col Econ., row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Economics | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Economics | 2023 | main | ✓ |  |  |  | -0.0006 | 0.0089 |  | Table A9, col Econ., row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Economics | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Economics | 2024 | main | ✓ |  |  |  | 0.0255** | 0.0111 | ** | Table A9, col Econ., row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Econ., row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Economics | 2025 | main | ✓ |  |  |  | 0.0242* | 0.0124 | * | Table A9, col Econ., row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Psychology | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Psychology | 2023 | main | ✓ |  |  |  | 0.1987*** | 0.0186 | *** | Table A9, col Psych., row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Psychology | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Psychology | 2024 | main | ✓ |  |  |  | 0.3580*** | 0.0196 | *** | Table A9, col Psych., row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Psychology | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Psychology | 2025 | main | ✓ |  |  |  | 0.5286*** | 0.0209 | *** | Table A9, col Psych., row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Psychology | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Psychology | 2023 | main | ✓ |  |  |  | -0.0005 | 0.0065 |  | Table A9, col Psych., row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Psychology | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Psychology | 2024 | main | ✓ |  |  |  | -0.0022 | 0.0079 |  | Table A9, col Psych., row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Psychology | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Psych., row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Psychology | 2025 | main | ✓ |  |  |  | -0.0031 | 0.0087 |  | Table A9, col Psych., row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Other Social Sciences | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Other Social Sciences | 2023 | main | ✓ |  |  |  | 0.1362*** | 0.0123 | *** | Table A9, col Other, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Other Social Sciences | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Other Social Sciences | 2024 | main | ✓ |  |  |  | 0.3462*** | 0.0127 | *** | Table A9, col Other, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Other Social Sciences | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Other Social Sciences | 2025 | main | ✓ |  |  |  | 0.5446*** | 0.0132 | *** | Table A9, col Other, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Other Social Sciences | 2023 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Other Social Sciences | 2023 | main | ✓ |  |  |  | 0.0044 | 0.0041 |  | Table A9, col Other, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Other Social Sciences | 2024 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Other Social Sciences | 2024 | main | ✓ |  |  |  | 0.0103** | 0.0052 | ** | Table A9, col Other, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Other Social Sciences | 2025 | reference | ✓ |  |  |  |  |  |  | Table A9, col Other, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Other Social Sciences | 2025 | main | ✓ |  |  |  | 0.0110* | 0.0058 | * | Table A9, col Other, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Psychology vs Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (d) |
| T1 | T1 | C | Scientific productivity | Psychology vs Economics | 2025 | main | ✓ |  |  |  | 0.2 |  |  | Figure 5, panel Panel (d) |
| T1 | C |  | Average journal placement | Psychology vs Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (d) |
| T1 | T1 | C | Average journal placement | Psychology vs Economics | 2025 | main | ✓ |  |  |  | -2.8 |  | p < 0.10 | Figure 5, panel Panel (d) |
| T1 | C |  | Scientific productivity | Other Social Sciences vs Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (d) |
| T1 | T1 | C | Scientific productivity | Other Social Sciences vs Economics | 2025 | main | ✓ |  |  |  | 3.0 |  |  | Figure 5, panel Panel (d) |
| T1 | C |  | Average journal placement | Other Social Sciences vs Economics | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (d) |
| T1 | T1 | C | Average journal placement | Other Social Sciences vs Economics | 2025 | main | ✓ |  |  |  | -1.3 |  |  | Figure 5, panel Panel (d) |
| T1 | C |  | Scientific productivity | Writing-intensive | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Writing-intensive | 2023 | main | ✓ |  |  |  | 0.1465*** | 0.0242 | *** | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Writing-intensive | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Writing-intensive | 2024 | main | ✓ |  |  |  | 0.3306*** | 0.0247 | *** | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Writing-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Writing-intensive | 2025 | main | ✓ |  |  |  | 0.4828*** | 0.0254 | *** | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Writing-intensive | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Writing-intensive | 2023 | main | ✓ |  |  |  | 0.0155* | 0.0084 | * | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Writing-intensive | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Writing-intensive | 2024 | main | ✓ |  |  |  | 0.0304*** | 0.0102 | *** | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Writing-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Writing-intensive | 2025 | main | ✓ |  |  |  | 0.0330*** | 0.0117 | *** | Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Coding-intensive | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Scientific productivity | Coding-intensive | 2023 | main | ✓ |  |  |  | 0.1103 | 0.0758 |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Scientific productivity | Coding-intensive | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Scientific productivity | Coding-intensive | 2024 | main | ✓ |  |  |  | 0.3963*** | 0.0764 | *** | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Scientific productivity | Coding-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Scientific productivity | Coding-intensive | 2025 | main | ✓ |  |  |  | 0.6774*** | 0.0791 | *** | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Average journal placement | Coding-intensive | 2023 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 |
| T1 | T1 | C | Average journal placement | Coding-intensive | 2023 | main | ✓ |  |  |  | -0.0021 | 0.0192 |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023 |
| T1 | C |  | Average journal placement | Coding-intensive | 2024 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 |
| T1 | T1 | C | Average journal placement | Coding-intensive | 2024 | main | ✓ |  |  |  | -0.0049 | 0.0282 |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024 |
| T1 | C |  | Average journal placement | Coding-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 |
| T1 | T1 | C | Average journal placement | Coding-intensive | 2025 | main | ✓ |  |  |  | -0.0258 | 0.0313 |  | Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025 |
| T1 | C |  | Scientific productivity | Coding-intensive vs Writing-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (e), col Productivity, row D=34.8 pp** |
| T1 | T1 | C | Scientific productivity | Coding-intensive vs Writing-intensive | 2025 | main | ✓ |  |  |  | 34.8** |  | ** | Figure 5, panel Panel (e), col Productivity, row D=34.8 pp** |
| T1 | C |  | Average journal placement | Coding-intensive vs Writing-intensive | 2025 | reference | ✓ |  |  |  |  |  |  | Figure 5, panel Panel (e), col Journal Placement, row D=-5.9 pp* |
| T1 | T1 | C | Average journal placement | Coding-intensive vs Writing-intensive | 2025 | main | ✓ |  |  |  | -5.9* |  | * | Figure 5, panel Panel (e), col Journal Placement, row D=-5.9 pp* |

### Checks: 124 failing, 418 warnings

- **fail** `tasks[0].results[84].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp*** | The difference of roughly 40 percentage points is statistically significa"
- **fail** `tasks[0].results[84].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp*** | The difference of roughly 40 percentage points is statistically significa"
- **fail** `tasks[0].results[116].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (b) Annotation: D=-17.7 pp*** | The approximately 18-percentage-point difference is statistically signif"
- **fail** `tasks[0].results[118].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (b) Annotation: D=1.1 pp"
- **fail** `tasks[0].results[118].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (b) Annotation: D=1.1 pp"
- **fail** `tasks[0].results[146].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (c) Annotation: D=-0.3 pp"
- **fail** `tasks[0].results[146].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (c) Annotation: D=-0.3 pp"
- **fail** `tasks[0].results[148].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (c) Annotation: D=-0.4 pp"
- **fail** `tasks[0].results[148].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (c) Annotation: D=-0.4 pp"
- **fail** `tasks[0].results[186].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[186].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[188].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[188].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[190].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[190].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[192].stats` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[192].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (a) Annotation: D=40.3 pp***; Panel (a) Annotation: D=3.3 pp***; Panel (b) Annotation: D=-17.7 pp***; Pa"
- **fail** `tasks[0].results[218].effect` quote_not_found: quote not found in the PDF text (p. 34): "Figure 5: Panel (e) Annotation: D=34.8 pp** | By 2025, the transformed estimate is nearly 62% for writing-intensive rese"
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.2268 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.0127 does not appear in its quote
- **fail** `tasks[0].results[95].effect:effect_value` number_not_in_quote: effect_value = -2.7e-05 does not appear in its quote
- **fail** `tasks[0].results[186].effect:effect_value` number_not_in_quote: effect_value = 0.2 does not appear in its quote
- **fail** `tasks[0].results[190].effect:effect_value` number_not_in_quote: effect_value = 3.0 does not appear in its quote
- **fail** `tasks[0].results[192].effect:effect_value` number_not_in_quote: effect_value = -1.3 does not appear in its quote
- **fail** `estimates[est_jp_mean_native_2023_main]` source_cell_mismatch: effect -0.0041 is not printed in the cited cell “0.1862***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Native”)
- **fail** `estimates[est_jp_mean_native_2024_main]` source_cell_mismatch: effect -0.0079 is not printed in the cited cell “0.3085***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Native”)
- **fail** `estimates[est_jp_mean_native_2025_main]` source_cell_mismatch: effect -0.0101 is not printed in the cited cell “0.4511***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Native”)
- **fail** `estimates[est_jp_mean_distant_2023_main]` source_cell_mismatch: effect 0.0158 is not printed in the cited cell “0.1493***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Distant”)
- **fail** `estimates[est_jp_mean_distant_2024_main]` source_cell_mismatch: effect 0.0218 is not printed in the cited cell “0.4449***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Distant”)
- **fail** `estimates[est_jp_mean_distant_2025_main]` source_cell_mismatch: effect 0.0227 is not printed in the cited cell “0.6795***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Distant”)
- **fail** `estimates[est_jp_mean_early_2023]` source_cell_mismatch: effect -2.7e-05 is not printed in the cited cell “0.1452***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Early”)
- **fail** `estimates[est_jp_mean_early_2024]` source_cell_mismatch: effect 0.0028 is not printed in the cited cell “0.3785***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Early”)
- **fail** `estimates[est_jp_mean_early_2025]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “0.5972***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Early”)
- **fail** `estimates[est_jp_mean_senior_2023]` source_cell_mismatch: effect 0.005 is not printed in the cited cell “0.2006***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Senior”)
- **fail** `estimates[est_jp_mean_senior_2024]` source_cell_mismatch: effect 0.0157 is not printed in the cited cell “0.3288***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Senior”)
- **fail** `estimates[est_jp_mean_senior_2025]` source_cell_mismatch: effect 0.0149 is not printed in the cited cell “0.4946***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Senior”)
- **fail** `estimates[est_jp_mean_female_2023]` source_cell_mismatch: effect 0.0019 is not printed in the cited cell “0.1723***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Female”)
- **fail** `estimates[est_jp_mean_female_2024]` source_cell_mismatch: effect 0.0086 is not printed in the cited cell “0.3418***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Female”)
- **fail** `estimates[est_jp_mean_female_2025]` source_cell_mismatch: effect 0.0112 is not printed in the cited cell “0.5422***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Female”)
- **fail** `estimates[est_jp_mean_male_2023]` source_cell_mismatch: effect 0.0031 is not printed in the cited cell “0.1761***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Male”)
- **fail** `estimates[est_jp_mean_male_2024]` source_cell_mismatch: effect 0.01 is not printed in the cited cell “0.3604***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Male”)
- **fail** `estimates[est_jp_mean_male_2025]` source_cell_mismatch: effect 0.0076 is not printed in the cited cell “0.5402***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Male”)
- **fail** `estimates[est_5]` source_cell_mismatch: effect -0.0006 is not printed in the cited cell “0.2715***” (Table A9, row “GenAI_Writeri ×Year 2023”, column “Econ.”)
- **fail** `estimates[est_6]` source_cell_mismatch: effect 0.0255 is not printed in the cited cell “0.3335***” (Table A9, row “GenAI_Writeri ×Year 2024”, column “Econ.”)
- **fail** `estimates[est_7]` source_cell_mismatch: effect 0.0242 is not printed in the cited cell “0.5272***” (Table A9, row “GenAI_Writeri ×Year 2025”, column “Econ.”)
- **fail** `estimates[est_11]` source_cell_mismatch: effect -0.0005 is not printed in the cited cell “0.1987***” (Table A9, row “GenAI_Writeri ×Year 2023”, column “Psych.”)
- **fail** `estimates[est_12]` source_cell_mismatch: effect -0.0022 is not printed in the cited cell “0.3580***” (Table A9, row “GenAI_Writeri ×Year 2024”, column “Psych.”)
- **fail** `estimates[est_13]` source_cell_mismatch: effect -0.0031 is not printed in the cited cell “0.5286***” (Table A9, row “GenAI_Writeri ×Year 2025”, column “Psych.”)
- **fail** `estimates[est_17]` source_cell_mismatch: effect 0.0044 is not printed in the cited cell “0.1362***” (Table A9, row “GenAI_Writeri ×Year 2023”, column “Other”)
- **fail** `estimates[est_18]` source_cell_mismatch: effect 0.0103 is not printed in the cited cell “0.3462***” (Table A9, row “GenAI_Writeri ×Year 2024”, column “Other”)
- **fail** `estimates[est_19]` source_cell_mismatch: effect 0.011 is not printed in the cited cell “0.5446***” (Table A9, row “GenAI_Writeri ×Year 2025”, column “Other”)
- **fail** `estimates[est_27]` source_cell_mismatch: effect 0.0155 is not printed in the cited cell “0.1465***” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Writing”)
- **fail** `estimates[est_28]` source_cell_mismatch: effect 0.0304 is not printed in the cited cell “0.3306***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Writing”)
- **fail** `estimates[est_29]` source_cell_mismatch: effect 0.033 is not printed in the cited cell “0.4828***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Writing”)
- **fail** `estimates[est_jp_mean_coding_2023]` source_cell_mismatch: effect -0.0021 is not printed in the cited cell “0.1103” (Table A8, row “GenAI_Writeri ×Year 2023”, column “Coding”)
- **fail** `estimates[est_jp_mean_coding_2024]` source_cell_mismatch: effect -0.0049 is not printed in the cited cell “0.3963***” (Table A8, row “GenAI_Writeri ×Year 2024”, column “Coding”)
- **fail** `estimates[est_jp_mean_coding_2025]` source_cell_mismatch: effect -0.0258 is not printed in the cited cell “0.6774***” (Table A8, row “GenAI_Writeri ×Year 2025”, column “Coding”)
- **fail** `estimates[est_prod_native_2023_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 1): est_prod_native_2023_main, est_jp_mean_native_2023_main
- **fail** `estimates[est_prod_native_2024_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 1): est_prod_native_2024_main, est_jp_mean_native_2024_main
- **fail** `estimates[est_prod_native_2025_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 1): est_prod_native_2025_main, est_jp_mean_native_2025_main
- **fail** `estimates[est_prod_distant_2023_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 2): est_prod_distant_2023_main, est_jp_mean_distant_2023_main
- **fail** `estimates[est_prod_distant_2024_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 2): est_prod_distant_2024_main, est_jp_mean_distant_2024_main
- **fail** `estimates[est_prod_distant_2025_main]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 2): est_prod_distant_2025_main, est_jp_mean_distant_2025_main
- **fail** `estimates[est_prod_early_2023]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 1): est_prod_early_2023, est_jp_mean_early_2023
- **fail** `estimates[est_prod_early_2024]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 1): est_prod_early_2024, est_jp_mean_early_2024
- **fail** `estimates[est_prod_early_2025]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 1): est_prod_early_2025, est_jp_mean_early_2025
- **fail** `estimates[est_prod_senior_2023]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 2): est_prod_senior_2023, est_jp_mean_senior_2023
- **fail** `estimates[est_prod_senior_2024]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 2): est_prod_senior_2024, est_jp_mean_senior_2024
- **fail** `estimates[est_prod_senior_2025]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 2): est_prod_senior_2025, est_jp_mean_senior_2025
- **fail** `estimates[est_prod_female_2023]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 1): est_prod_female_2023, est_jp_mean_female_2023
- **fail** `estimates[est_prod_female_2024]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 1): est_prod_female_2024, est_jp_mean_female_2024
- **fail** `estimates[est_prod_female_2025]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 1): est_prod_female_2025, est_jp_mean_female_2025
- **fail** `estimates[est_prod_male_2023]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 2): est_prod_male_2023, est_jp_mean_male_2023
- **fail** `estimates[est_prod_male_2024]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 2): est_prod_male_2024, est_jp_mean_male_2024
- **fail** `estimates[est_prod_male_2025]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 2): est_prod_male_2025, est_jp_mean_male_2025
- **fail** `estimates[est_2]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 6, column 1): est_2, est_5
- **fail** `estimates[est_3]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 8, column 1): est_3, est_6
- **fail** `estimates[est_4]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 10, column 1): est_4, est_7
- **fail** `estimates[est_8]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 6, column 2): est_8, est_11
- **fail** `estimates[est_9]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 8, column 2): est_9, est_12
- **fail** `estimates[est_10]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 10, column 2): est_10, est_13
- **fail** `estimates[est_14]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 6, column 3): est_14, est_17
- **fail** `estimates[est_15]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 8, column 3): est_15, est_18
- **fail** `estimates[est_16]` duplicate_source_cell: 2 estimates cite the same cell (Table A9, row 10, column 3): est_16, est_19
- **fail** `estimates[est_24]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 1): est_24, est_27
- **fail** `estimates[est_25]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 1): est_25, est_28
- **fail** `estimates[est_26]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 1): est_26, est_29
- **fail** `estimates[est_30]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 6, column 2): est_30, est_jp_mean_coding_2023
- **fail** `estimates[est_31]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 8, column 2): est_31, est_jp_mean_coding_2024
- **fail** `estimates[est_32]` duplicate_source_cell: 2 estimates cite the same cell (Table A8, row 10, column 2): est_32, est_jp_mean_coding_2025
- **fail** `estimates[est_jp_mean_native_2023_main]` se_differs_from_table: se 0.0049 but the table prints “(0.0139)”
- **fail** `estimates[est_jp_mean_native_2024_main]` se_differs_from_table: se 0.0062 but the table prints “(0.0146)”
- **fail** `estimates[est_jp_mean_native_2025_main]` se_differs_from_table: se 0.0068 but the table prints “(0.0153)”
- **fail** `estimates[est_jp_mean_distant_2023_main]` se_differs_from_table: se 0.0069 but the table prints “(0.0228)”
- **fail** `estimates[est_jp_mean_distant_2024_main]` se_differs_from_table: se 0.0087 but the table prints “(0.0232)”
- **fail** `estimates[est_jp_mean_distant_2025_main]` se_differs_from_table: se 0.01 but the table prints “(0.0247)”
- **fail** `estimates[est_jp_mean_early_2023]` effect_reported_mismatch: effect_value -2.7e-05 is not in effect_reported “-2.7×10 -5”
- **fail** `estimates[est_jp_mean_early_2023]` se_differs_from_table: se 0.0045 but the table prints “(0.0143)”
- **fail** `estimates[est_jp_mean_early_2024]` se_differs_from_table: se 0.0057 but the table prints “(0.0147)”
- **fail** `estimates[est_jp_mean_early_2025]` se_differs_from_table: se 0.0065 but the table prints “(0.0156)”
- **fail** `estimates[est_jp_mean_senior_2023]` se_differs_from_table: se 0.0046 but the table prints “(0.0129)”
- **fail** `estimates[est_jp_mean_senior_2024]` se_differs_from_table: se 0.0057 but the table prints “(0.0132)”
- **fail** `estimates[est_jp_mean_senior_2025]` se_differs_from_table: se 0.0063 but the table prints “(0.0138)”
- **fail** `estimates[est_jp_mean_female_2023]` se_differs_from_table: se 0.0046 but the table prints “(0.0137)”
- **fail** `estimates[est_jp_mean_female_2024]` se_differs_from_table: se 0.0058 but the table prints “(0.0140)”
- **fail** `estimates[est_jp_mean_female_2025]` se_differs_from_table: se 0.0064 but the table prints “(0.0147)”
- **fail** `estimates[est_jp_mean_male_2023]` se_differs_from_table: se 0.0045 but the table prints “(0.0134)”
- **fail** `estimates[est_jp_mean_male_2024]` se_differs_from_table: se 0.0056 but the table prints “(0.0138)”
- **fail** `estimates[est_jp_mean_male_2025]` se_differs_from_table: se 0.0063 but the table prints “(0.0145)”
- **fail** `estimates[est_5]` se_differs_from_table: se 0.0089 but the table prints “(0.0257)”
- **fail** `estimates[est_6]` se_differs_from_table: se 0.0111 but the table prints “(0.0252)”
- **fail** `estimates[est_7]` se_differs_from_table: se 0.0124 but the table prints “(0.0259)”
- **fail** `estimates[est_11]` se_differs_from_table: se 0.0065 but the table prints “(0.0186)”
- **fail** `estimates[est_12]` se_differs_from_table: se 0.0079 but the table prints “(0.0196)”
- **fail** `estimates[est_13]` se_differs_from_table: se 0.0087 but the table prints “(0.0209)”
- **fail** `estimates[est_17]` se_differs_from_table: se 0.0041 but the table prints “(0.0123)”
- **fail** `estimates[est_18]` se_differs_from_table: se 0.0052 but the table prints “(0.0127)”
- **fail** `estimates[est_19]` se_differs_from_table: se 0.0058 but the table prints “(0.0132)”
- **fail** `estimates[est_27]` se_differs_from_table: se 0.0084 but the table prints “(0.0242)”
- **fail** `estimates[est_28]` se_differs_from_table: se 0.0102 but the table prints “(0.0247)”
- **fail** `estimates[est_29]` se_differs_from_table: se 0.0117 but the table prints “(0.0254)”
- **fail** `estimates[est_jp_mean_coding_2023]` se_differs_from_table: se 0.0192 but the table prints “(0.0758)”
- **fail** `estimates[est_jp_mean_coding_2024]` se_differs_from_table: se 0.0282 but the table prints “(0.0764)”
- **fail** `estimates[est_jp_mean_coding_2025]` se_differs_from_table: se 0.0313 but the table prints “(0.0791)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0096 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0097 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 21112 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0624 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 496342 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 592452 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0118 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 543536 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0098 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0103 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0032 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0102 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.0104 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0109 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.0315 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.0327 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0034 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0042 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0047 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.0036 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.0079 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.0093 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.0109 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.0426 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.0445 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.0447 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.0016 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:n_obs` number_on_page_not_in_quote: n_obs = 751926 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 9 of 9
- estimands: 129 in both runs, 0 only here, 0 only in r2
- estimates: 116 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 29 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'difference_in_differences' by 2 of 3 readings; also matching (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[1].ai_measure`: 'observed_usage' by 2 of 3 readings; also adoption (1)
