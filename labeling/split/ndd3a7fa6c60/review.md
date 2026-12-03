# Split extraction, a trial — Who Thinks First? Designing Productive Friction with Engage-to-Unlock GenAI (ndd3a7fa6c60)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,492 input and 88,378 output tokens, about $1.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Argumentative Writing | Participants wrote an argumentative essay using four source summaries. After completing this, they evaluated AI-generated passages without AI assistance, which serves as a later unaided post-test and is excluded from outcomes. | 398 participants recruited via Prolific | p. 5 ✓ “Participants first wrote an argumentative essay using shared source materials, then evaluated passages based on those sources.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Only | Completed the writing task without access to the generative AI assistant. | Prolific participants | 99 | p. 6 ✓ “The final analysis included Human-Only (𝑛= 99)” | p. 6 ✓ “Participants in the Human-Only condition completed the task without access to the assistant.” |
| C2 | T1 | yes | other_ai | Standard Chatbot | Had immediate access to the generative Tell-me assistant mode throughout the entire writing task. | Prolific participants | 98 | p. 6 ✓ “Standard Chatbot (𝑛= 98)” | p. 6 ✓ “Participants in the Standard Chatbot condition had access to Tell-me throughout the writing task.” |
| C3 | T1 | yes | other_ai | Time-Matched Unlock | Began with the Teach-me mode, and the generative Tell-me mode became available after an elapsed time matched to an Engage-to-Unlock participant. | Prolific participants | 94 | p. 6 ✓ “Time-Matched Unlock (𝑛=94)” | p. 6 ✓ “Time-Matched Unlock participants began with Teach-me, and Tell-me was scheduled to become available after the same elapsed writing time as for their matched participant” |
| T1 | T1 |  |  | Engage-to-Unlock | Generative assistance (Tell-me) became available only after the essay reached a contribution threshold of containing a position and supporting argument. | Prolific participants | 107 | p. 6 ✓ “Engage-to-Unlock (𝑛=107)” | p. 6 ✓ “Tell-me became available when the essay contained both (1) a position and (2) at least one distinct argumentative development linked to that position.” |
| C4 | T1 | yes | ai_alone | AI-only reference | Essays generated entirely by the Gemini model with no human contribution. | AI model | 100 | p. 8 ✓ “We generated 100 independent essays using gemini-3.1-pro-preview” | p. 8 ✓ “Each essay was generated in an independent, single-turn context using the identical Task 1 instructions and the four source reading materials” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Homogenization Index | percentage | neutral | performance | dispersion | performance_dispersion | output | Relative to the Human-Only baseline, calculated from mean squared Euclidean distance of essay embeddings to their condition centroid. | p. 14 ✓ “The Homogenization Index is defined relative to the Human-Only baseline, where positive values reflect semantic compression.” |
| O2 | Global Semantic Variation (PC1) | Principal Component 1 score | neutral | performance | other | other | output | Essay embeddings were analyzed using joint PCA without condition labels. | p. 13 ✓ “Principal Component 1 (17.91% variance explained) shows separation across the five observed corpora in an exploratory, unadjusted omnibus test” |
| O3 | Secondary Semantic Structure (PC3) | Principal Component 3 score | neutral | performance | other | other | output | Essay embeddings were analyzed using joint PCA without condition labels. | p. 13 ✓ “Principal Component 3 (3.61% variance explained; exploratory, unadjusted omnibus) shows an additional difference across the five corpora” |
| O4 | Total discourse elements | count | neutral | performance | other | productivity_quality | output | Derived using an LLM-based discourse classifier applied to the final essay. | p. 8 ✓ “used the discourse classifier described above to derive the total number of discourse elements” |
| O5 | Counterclaims count | count | neutral | performance | other | productivity_quality | output | Derived using an LLM-based discourse classifier. | p. 15 ✓ “For counterclaims, Engage-to-Unlock yielded significantly fewer counterclaims than Standard Chatbot, but no significant difference from Time-Matched Unlock.” |
| O6 | AI Response Usage Coverage | percentage | neutral | behaviour |  | adoption_usage | output | Evaluates borrowing from chatbot responses via editor paste telemetry and sequence matching. | p. 16 ✓ “AI Response Usage evaluates borrowing from chatbot responses via editor paste telemetry and sequence matching” |
| O7 | Prompt count | count | neutral | behaviour |  | adoption_usage | worker | Number of user prompts submitted to the AI assistant. | p. 11 ✓ “To characterize how writers engaged with conversational AI, we analyzed 1,660 user prompts across the three AI-assisted conditions” |
| O8 | Task 1 duration | minutes | down | performance | duration | productivity_time | worker | Reconstructed from logged events for the essay writing task. | p. 11 ✓ “We reconstructed Task 1 and Task 2 durations and their combined task time from logged events.” |
| O9 | Required effort | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported item adapted from NASA-TLX, rated from 1 to 7. | p. 10 ✓ “Four items adapted from NASA-TLX Hart (1988) assessed mental demand, temporal demand, effort, and frustration, each rated from 1 (Very low) to 7 (Very high).” |
| O10 | Mental demand | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported item adapted from NASA-TLX. | p. 10 ✓ “Four items adapted from NASA-TLX Hart (1988) assessed mental demand, temporal demand, effort, and frustration, each rated from 1 (Very low) to 7 (Very high).” |
| O11 | Temporal demand | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported item adapted from NASA-TLX. | p. 10 ✓ “Four items adapted from NASA-TLX Hart (1988) assessed mental demand, temporal demand, effort, and frustration, each rated from 1 (Very low) to 7 (Very high).” |
| O12 | Frustration | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported item adapted from NASA-TLX. | p. 10 ✓ “Four items adapted from NASA-TLX Hart (1988) assessed mental demand, temporal demand, effort, and frustration, each rated from 1 (Very low) to 7 (Very high).” |
| O13 | Process Control | 1-7 scale | up | subjective |  | secondary_outcome | worker | Participants rated the statement 'I felt in control during the writing process' from 1 to 7. | p. 10 ✓ “Three single-item measures adapted from Siddiqui et al. (2025) assessed Process Control, Outcome Satisfaction, and Document Ownership.” |
| O14 | Outcome Satisfaction | 1-7 scale | up | subjective |  | secondary_outcome | worker | Participants rated the statement 'I feel content with the writing I produced' from 1 to 7. | p. 10 ✓ “Three single-item measures adapted from Siddiqui et al. (2025) assessed Process Control, Outcome Satisfaction, and Document Ownership.” |
| O15 | Document Ownership | 1-7 scale | up | subjective |  | secondary_outcome | worker | Participants rated the statement 'I would feel comfortable publishing this essay under my name' from 1 to 7. | p. 10 ✓ “Three single-item measures adapted from Siddiqui et al. (2025) assessed Process Control, Outcome Satisfaction, and Document Ownership.” |
| O16 | Workflow disruption | 1-7 scale | down | subjective |  | secondary_outcome | worker | Rated on a seven-point scale regarding whether AI support disrupted the flow of writing. | p. 10 ✓ “Participants in the AI-assisted conditions also rated workflow disruption on a seven-point scale” |
| O17 | Essay length | words | neutral | performance | output_count | productivity_time | output | Total essay words measured at submission. | p. 8 ✓ “We measured final-essay word count and used the discourse classifier described above to derive the total number of discourse elements” |
| O18 | Source Document Usage Coverage | percentage | neutral | behaviour |  | other | output | Proportion of essay words matching the corresponding source, evaluated via verbatim borrowing. | p. 16 ✓ “Source Document Usage evaluates verbatim borrowing from source reading materials using an 𝑛≥ 8 sliding window.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Argumentative Writing, Engage-to-Unlock versus Human-Only on Homogenization Index. | p. 13 ✓ “= 0.187), Standard Chatbot(𝐷𝑐 = 0.188), and Time-Matched Unlock (𝐷𝑐 = 0.188) each had slightly higher point estimates than Human-Only” |
| E2 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Argumentative Writing, Standard Chatbot versus Human-Only on Homogenization Index. | p. 13 ✓ “Standard Chatbot (𝐷𝑐 = 0.188), and Time-Matched Unlock (𝐷𝑐 = 0.188) each had slightly higher point estimates than Human-Only” |
| E3 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Argumentative Writing, Time-Matched Unlock versus Human-Only on Homogenization Index. | p. 13 ✓ “Time-Matched Unlock (𝐷𝑐 = 0.188) each had slightly higher point estimates than Human-Only” |
| E4 | T1 | C4 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Argumentative Writing, AI-only reference versus Human-Only on Homogenization Index. | p. 13 ✓ “The AI-only corpus had substantially lower estimated dispersion, corresponding to 63.6% lower dispersion than Human-Only.” |
| E5 | T1 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Figure 2 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Global Semantic Variation (PC1). | p. 14 ✓ “component) showed that Engage-to-Unlock differed significantly from Standard Chatbot along PC1” |
| E6 | T1 | T1 vs C3 | O2 | full sample |  | ai_variant |  | Figure 2 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Global Semantic Variation (PC1). | p. 14 ✓ “the contrast between Engage-to-Unlock and Time-Matched Unlock was not statistically significant.” |
| E7 | T1 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Figure 2 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Secondary Semantic Structure (PC3). | p. 14 ✓ “Contrasts along the remaining components did not detect significant differences between Engage-to-Unlock and either comparison condition.” |
| E8 | T1 | T1 vs C3 | O3 | full sample |  | ai_variant |  | Figure 2 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Secondary Semantic Structure (PC3). | p. 14 ✓ “Contrasts along the remaining components did not detect significant differences between Engage-to-Unlock and either comparison condition.” |
| E9 | T1 | T1 vs C2 | O4 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Total discourse elements. | p. 15 ✓ “For the remaining outcomes, contrasts between Engage-to-Unlock and the two control conditions were not statistically significant.” |
| E10 | T1 | T1 vs C3 | O4 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Total discourse elements. | p. 15 ✓ “For the remaining outcomes, contrasts between Engage-to-Unlock and the two control conditions were not statistically significant.” |
| E11 | T1 | T1 vs C2 | O5 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Counterclaims count. | p. 15 ✓ “Engage-to-Unlock yielded significantly fewer counterclaims than Standard Chatbot, but no significant difference from Time-Matched Unlock.” |
| E12 | T1 | T1 vs C3 | O5 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Counterclaims count. | p. 15 ✓ “Engage-to-Unlock yielded significantly fewer counterclaims than Standard Chatbot, but no significant difference from Time-Matched Unlock.” |
| E13 | T1 | T1 vs C2 | O6 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on AI Response Usage Coverage. | p. 13 ✓ “Planned Welch contrasts with Holm correction confirmed significantly lower AI text coverage under Engage-to-Unlock than Standard Chatbot” |
| E14 | T1 | T1 vs C3 | O6 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on AI Response Usage Coverage. | p. 13 ✓ “while Engage-to-Unlock and Time-Matched Unlock did not significantly differ (24.51%; 𝑝Holm =.617, 𝑑=0.07).” |
| E15 | T1 | T1 vs C2 | O7 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Prompt count. | p. 12 ✓ “Engage-to-Unlock participants also submitted more prompts than those in Standard Chatbot” |
| E16 | T1 | T1 vs C3 | O7 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Prompt count. | p. 12 ✓ “Participants in Engage-to-Unlock submitted more prompts than those in Standard Chatbot and Time” |
| E17 | T1 | T1 vs C2 | O8 | full sample |  | ai_variant |  | Figure 5, Figure 6 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Task 1 duration. | p. 17 ✓ “Engage-to-Unlock took significantly longer than Standard Chatbot, but did not differ from Time-Matched Unlock.” |
| E18 | T1 | T1 vs C3 | O8 | full sample |  | ai_variant |  | Figure 5, Figure 6 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Task 1 duration. | p. 17 ✓ “Engage-to-Unlock took significantly longer than Standard Chatbot, but did not differ from Time-Matched Unlock.” |
| E19 | T1 | T1 vs C2 | O9 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Required effort. | p. 18 ✓ “participants in Engage-to-Unlock reported significantly greater effort than those in Standard Chatbot” |
| E20 | T1 | T1 vs C3 | O9 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Required effort. | p. 18 ✓ “no significant difference in reported effort was detected between Engage-to-Unlock and Time-Matched Unlock” |
| E21 | T1 | T1 vs C2 | O10 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Mental demand. | p. 18 ✓ “no significant omnibus differences emerged for mental demand (𝐹( 3, 217.61)= 1.35, 𝑝= 0.259), temporal demand (𝐹” |
| E22 | T1 | T1 vs C3 | O10 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Mental demand. | p. 18 ✓ “no significant omnibus differences emerged for mental demand (𝐹( 3, 217.61)= 1.35, 𝑝= 0.259), temporal demand (𝐹” |
| E23 | T1 | T1 vs C2 | O11 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Temporal demand. | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration or temporal demand.” |
| E24 | T1 | T1 vs C3 | O11 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Temporal demand. | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration or temporal demand.” |
| E25 | T1 | T1 vs C2 | O12 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Frustration. | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration or temporal demand.” |
| E26 | T1 | T1 vs C3 | O12 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Frustration. | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration or temporal demand.” |
| E27 | T1 | T1 vs C2 | O13 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Process Control. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E28 | T1 | T1 vs C3 | O13 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Process Control. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E29 | T1 | T1 vs C2 | O14 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Outcome Satisfaction. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E30 | T1 | T1 vs C3 | O14 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Outcome Satisfaction. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E31 | T1 | T1 vs C2 | O15 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Document Ownership. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E32 | T1 | T1 vs C3 | O15 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Document Ownership. | p. 18 ✓ “The two planned contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock revealed no significant differences in process control, outcome satisfaction, or document ownership” |
| E33 | T1 | T1 vs C2 | O16 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Workflow disruption. | p. 19 ✓ “Friction with Engage-to-Unlock GenAI Unlock disrupted participants’ writing flow more than the other AI access conditions” |
| E34 | T1 | T1 vs C3 | O16 | full sample |  | ai_variant |  |  | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Workflow disruption. | p. 19 ✓ “Friction with Engage-to-Unlock GenAI Unlock disrupted participants’ writing flow more than the other AI access conditions” |
| E35 | T1 | T1 vs C2 | O17 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Essay length. | p. 8 ✓ “The two planned pairwise contrasts compare Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock using Welch's t-tests” |
| E36 | T1 | T1 vs C3 | O17 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Essay length. | p. 8 ✓ “The two planned pairwise contrasts compare Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock using Welch's t-tests” |
| E37 | T1 | T1 vs C2 | O18 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Source Document Usage Coverage. | p. 8 ✓ “The two planned pairwise contrasts compare Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock using Welch's t-tests” |
| E38 | T1 | T1 vs C3 | O18 | full sample |  | ai_variant |  | Table 2 | In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Source Document Usage Coverage. | p. 8 ✓ “The two planned pairwise contrasts compare Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock using Welch's t-tests” |

## b. The exhibits as printed

### Table 1 (p. 14) — Table 1| Semantic dispersion (𝐷𝑐) and homogenization index (𝐻 𝐼𝑐) across human writing conditions and the AI-only reference corpus. Centroid dispersion (𝐷𝑐) measures the mean squared Euclidean distance of essay embeddings to their condition centroid, with brackets reporting 95% percentile bootstrap confidence intervals (5,000 resamples). The Homogenization Index is defined relative to the Human-Only baseline (𝐻 𝐼𝑐 = 1 −𝐷 𝑐/𝐷human), where positive values reflect semantic compression. The AI-only corpus has lower estimated dispersion (𝐻 𝐼𝑐 =+ 63.6%); participant-condition estimates are descriptively similar. These intervals do not establish between-condition equivalence.

Cells found on the page: 15/15 (table_cells).

| Condition | 𝑛 | Mean Semantic Dispersion (𝐷𝑐) [95% Bootstrap CI] | Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only) |
|---|---|---|---|
| Human-Only | 99 | 0.179 [0.167, 0.188] | 0.000(baseline) |
| Engage-to-Unlock | 107 | 0.187 [0.178, 0.193] | -0.045(-4.5%) |
| Time-Matched Unlock | 94 | 0.188 [0.177, 0.195] | -0.048(-4.8%) |
| Standard Chatbot | 98 | 0.188 [0.178, 0.194] | -0.050(-5.0%) |
| AI-only reference | 100 | 0.065 [0.061, 0.068] | +0.636(+63.6%) |

### Table 2 (p. 16) — Table 2| Verbatim text overlap metrics across all groups. Length is the total essay words (𝑀±𝑆𝐷 ). Source Document Usageevaluates verbatim borrowing from source reading materials using an𝑛≥ 8 sliding window.AI Response Usageevaluates borrowing from chatbot responses via editor paste telemetry and sequence matching (𝑛= 299).Coverageis the proportion of essay words matching the corresponding source (𝑀±𝑆𝐷 ).Match %is the percentage of essays containing at least one verbatim 𝑛≥ 8sequence match.Paste %is the percentage of participants who performed at least one logged clipboard paste from the source or chatbot into the essay editor, regardless of whether the pasted text remained in the final essay.

Cells found on the page: 28/28 (table_cells).

| Condition | Length | Source Document Usage Coverage | Source Document Usage Match | Source Document Usage Paste | AI Response Usage Coverage | AI Response Usage Match | AI Response Usage Paste |
|---|---|---|---|---|---|---|---|
| Time-Matched Unlock | 285.6±96.7 | 5.39%±11.01% | 52.1% | 11.7% | 24.51%±39.70% | 38.3% | 25.5% |
| Engage-to-Unlock | 299.2±101.3 | 4.46%±8.01% | 47.7% | 12.1% | 27.32%±39.81% | 46.7% | 29.9% |
| Standard Chatbot | 308.3±138.9 | 2.94%±4.93% | 39.8% | 8.2% | 47.16%±43.84% | 71.4% | 40.8% |
| Human-Only | 277.1±102.7 | 4.88%±10.43% | 46.5% | 15.2% | — | — | — |
| AI-only reference | 495.5±38.3 | 2.03%±1.59% | 74.0% | — | — | — | — |

*Notes:* †Essays in the AI-only corpus were generated entirely by the model and have no interaction telemetry; Human-Only participants had no AI access (—).

### Table 3 (p. 27) — Table 3| Participant Demographic Characteristics across Experimental Conditions.Values are counts and within-condition percentages unless otherwise noted (𝑁= 398). No statistically significant differences in demographic characteristics were detected across conditions (all𝑝 > . 30; one-way ANOVA for age and Pearson𝜒2 tests for categorical measures).

Cells found on the page: 60/60 (table_cells).

| Demographic Characteristic | Engage-to-Unlock (107) | Standard Chatbot (98) | Human-Only (99) | Time-Matched Unlock (94) | Total (398) |
|---|---|---|---|---|---|
| Sample Size | 107 (26.9%) | 98 (24.6%) | 99 (24.9%) | 94 (23.6%) | 398 (100.0%) |
| Age (years), Mean±SD | 36.0±10.2 | 36.9±12.9 | 35.7±11.8 | 34.0±11.1 | 35.7±11.5 |

**Panel Gender / Sex,𝑛(%)**

**Gender / Sex,𝑛(%)**
| Demographic Characteristic | Engage-to-Unlock (107) | Standard Chatbot (98) | Human-Only (99) | Time-Matched Unlock (94) | Total (398) |
|---|---|---|---|---|---|
| Female | 61 (57.0%) | 49 (50.0%) | 46 (46.5%) | 48 (51.1%) | 204 (51.3%) |
| Male | 42 (39.3%) | 46 (46.9%) | 51 (51.5%) | 45 (47.9%) | 184 (46.2%) |
| Non-binary / Other / Unspecified | 4 (3.7%) | 3 (3.1%) | 2 (2.0%) | 1 (1.1%) | 10 (2.5%) |

**Panel Geographic Cohort / Country,𝑛(%)**

**Geographic Cohort / Country,𝑛(%)**
| Demographic Characteristic | Engage-to-Unlock (107) | Standard Chatbot (98) | Human-Only (99) | Time-Matched Unlock (94) | Total (398) |
|---|---|---|---|---|---|
| Canada (CA) | 21 (19.6%) | 17 (17.3%) | 17 (17.2%) | 16 (17.0%) | 71 (17.8%) |
| India (IN) | 8 (7.5%) | 8 (8.2%) | 8 (8.1%) | 13 (13.8%) | 37 (9.3%) |
| South Africa (SA) | 15 (14.0%) | 15 (15.3%) | 13 (13.1%) | 14 (14.9%) | 57 (14.3%) |
| United Kingdom (UK) | 18 (16.8%) | 20 (20.4%) | 18 (18.2%) | 18 (19.1%) | 74 (18.6%) |
| United States (US) | 45 (42.1%) | 38 (38.8%) | 43 (43.4%) | 33 (35.1%) | 159 (39.9%) |

**Panel Employment Status,𝑛(%)**

**Employment Status,𝑛(%)**
| Demographic Characteristic | Engage-to-Unlock (107) | Standard Chatbot (98) | Human-Only (99) | Time-Matched Unlock (94) | Total (398) |
|---|---|---|---|---|---|
| Full-Time | 54 (50.5%) | 47 (48.0%) | 50 (50.5%) | 49 (52.1%) | 200 (50.3%) |
| Part-Time | 16 (15.0%) | 16 (16.3%) | 18 (18.2%) | 21 (22.3%) | 71 (17.8%) |
| Unemployed (job seeking) | 13 (12.1%) | 9 (9.2%) | 17 (17.2%) | 11 (11.7%) | 50 (12.6%) |
| Not in paid work | 10 (9.3%) | 5 (5.1%) | 3 (3.0%) | 4 (4.3%) | 22 (5.5%) |
| Other / Job starting soon | 6 (5.6%) | 9 (9.2%) | 6 (6.1%) | 4 (4.3%) | 25 (6.3%) |
| Unknown / Unspecified | 8 (7.5%) | 12 (12.2%) | 5 (5.1%) | 5 (5.3%) | 30 (7.5%) |

**Panel Education Level,𝑛(%)**

**Education Level,𝑛(%)**
| Demographic Characteristic | Engage-to-Unlock (107) | Standard Chatbot (98) | Human-Only (99) | Time-Matched Unlock (94) | Total (398) |
|---|---|---|---|---|---|
| Undergraduate degree (BA/BSc/other) | 104 (97.2%) | 95 (96.9%) | 97 (98.0%) | 92 (97.9%) | 388 (97.5%) |
| Graduate degree (MA/MSc/PhD) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (1.1%) | 1 (0.3%) |
| Unknown / Unspecified | 3 (2.8%) | 3 (3.1%) | 2 (2.0%) | 1 (1.1%) | 9 (2.3%) |

*Notes:* Values are counts and within-condition percentages unless otherwise noted (𝑁= 398).

### Figure 1 (p. 5) — Figure 1 | Study procedure and interfaces.Top:Introduction and pre-task survey (∼5 min), argumentative writing (∼20 min), post-writing survey (∼5 min), passage evaluation (∼20 min), and final survey (∼10 min). Task durations were suggested, not enforced. Both tasks used the same four source summaries; passage evaluation was completed without AI assistance.Bottom left:The Engage-to-Unlock and Time-Matched Unlock Access writing interface, with source materials, the conversational assistant and access indicators, and the essay editor. The circular progress indicator reflected the writer’s own draft development in Engage-to-Unlock and replayed the matched Engage-to-Unlock participant’s progress on the same timeline in Time-Matched Unlock.Bottom right:The passage-evaluation interface, showing a passage, soundness judgment, error classification, 7-point judgment confidence, and an excerpt quotation field. The shared source-material panel remained available but is omitted from this screenshot.

Flowchart showing durations

### Figure 2 (p. 13) — Figure 2 | Global and local semantic representation of Task 1 essays for all conditions and the AI-only reference corpus, embedded via Gemini Embedding 2,𝐿2-normalized. Individual points denote individual essay submissions, shaded dashed contours represent 95% bivariate normal confidence ellipses, and large black-outlined diamonds indicate condition centroids.(A) PC1 vs. PC2 (Global Variation):Principal Component 1 (17.91% variance explained) shows separation across the five observed corpora in an exploratory, unadjusted omnibus test (𝐹( 4, 493)= 255.62, 𝑝 < . 001), with the AI-only centroid at𝜇=+ 0.291and participant-condition centroids at 𝜇∈ [− 0.122,− 0.014]. PC2 (4.44% variance explained) shows no significant condition separation (𝐹( 4, 493)= 0.56, 𝑝= .693).(B) PC1 vs. PC3 (Secondary Structure):Principal Component 3 (3.61% variance explained; exploratory, unadjusted omnibus𝐹( 4, 493)= 13.59, 𝑝 < . 001) shows an additional difference across the five corpora; the reported AI-only centroid is𝜇=− 0.049. Standard Chatbot has a PC1 centroid (𝜇=− 0.014) between Human-Only (𝜇=− 0.122) and the AI-only centroid.(C)t-SNELocalManifold Geometry:Two-dimensional non-linear projection (perplexity = 30, seed = 42, initialized from the top 50 PCs). AI-only essays form a dense, isolated cluster in the lower-right quadrant (10-NN condition purity = 98.0%). In contrast, all four participant conditions span a wide, overlapping manifold, with some Standard Chatbot essays positioned near the AI-only cluster in the projection.

Scatterplots of semantic representation

### Figure 3 (p. 17) — Figure 3 | Distribution of flawed passage evaluation outcomes (1,592 trials across 398 participants), segmented intoMissed detection(gray),Detected but wrong diagnosis(orange), andDetected and correct diagnosis(teal). While overall passage evaluation accuracy ranged across conditions (61.6%–66.4%), Engage-to-Unlockachieved markedly higher diagnostic accuracy once a flaw was identified (90.4% vs.78.1%in Standard Chatbot;𝑝 Holm =.003).

Stacked bar chart of passage evaluation outcomes

| label | value |
|---|---|
| Human-only Missed detection | 55.3% |
| Human-only Detected but wrong diagnosis | 9.6% |
| Human-only Detected and correct diagnosis | 35.1% |
| Standard Chatbot Missed detection | 51.0% |
| Standard Chatbot Detected but wrong diagnosis | 10.7% |
| Standard Chatbot Detected and correct diagnosis | 38.3% |
| Engage-to-Unlock Missed detection | 51.2% |
| Engage-to-Unlock Detected but wrong diagnosis | 4.7% |
| Engage-to-Unlock Detected and correct diagnosis | 44.2% |
| Time-Matched Unlock Missed detection | 46.5% |
| Time-Matched Unlock Detected but wrong diagnosis | 8.8% |
| Time-Matched Unlock Detected and correct diagnosis | 44.7% |

Numbers found on the page: 12/12.

### Figure 4 (p. 18) — Figure 4 | Task 2 evaluation efficiency across experimental conditions. Panels show condition means with 95% confidence intervals for (A) passage evaluation efficiency, (B) conditional error classification efficiency, and (C) complete diagnosis efficiency. All panels report % accuracy per minute of Task 2 duration. Panels A and C use fixed accuracy denominators of eight passages and four flawed passages, respectively, so their values are constant rescalings of correctly judged passages or complete diagnoses per minute. Panel B uses each participant’s number of detected flaws as the accuracy denominator; it is not a constant rescaling of correctly classified flaws per minute. Upper-left boxes show omnibus Welch one-way ANOVAs across the four conditions. Brackets indicate planned pairwise contrasts comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock (∗ 𝑝 < . 05, ∗∗ 𝑝 < . 01, ∗∗∗ 𝑝 < .001.

Bar charts displaying evaluation efficiency rates by condition

| label | value |
|---|---|
| Human-Only Passage Evaluation Efficiency | 3.80%/m |
| Engage-to-Unlock Passage Evaluation Efficiency | 4.81%/m |
| Time-Matched Unlock Passage Evaluation Efficiency | 4.31%/m |
| Standard Chatbot Passage Evaluation Efficiency | 3.42%/m |
| Human-Only Error Classification Efficiency | 4.84%/m |
| Engage-to-Unlock Error Classification Efficiency | 6.59%/m |
| Time-Matched Unlock Error Classification Efficiency | 4.71%/m |
| Standard Chatbot Error Classification Efficiency | 3.91%/m |
| Human-Only Complete Diagnosis Efficiency | 2.03%/m |
| Engage-to-Unlock Complete Diagnosis Efficiency | 3.14%/m |
| Time-Matched Unlock Complete Diagnosis Efficiency | 2.54%/m |
| Standard Chatbot Complete Diagnosis Efficiency | 1.87%/m |

Numbers found on the page: 12/12.

### Figure 5 (p. 19) — Figure 5 | Mean task durations with 95% confidence intervals across essay writing and passage evaluation for Human-Only (◦, dotted), Standard Chatbot (■), Time-Matched Unlock (▲), and Engage-to-Unlock (•). A repeated-measures mixed model revealed a significant Condition× Task interaction( 𝐹( 3, 394)= 7.85, 𝑝 < . 001, 𝜂2 𝑝 =. 056). InTask2, Engage-to-Unlockcompletedevaluations significantly faster than Standard Chatbot and Time-Matched Unlock (Holm correction,𝑚=2).

Line graph of task durations showing interaction effect

| label | value |
|---|---|
| Engage-to-Unlock vs. Standard Chatbot Task Duration Change | ΔΔ = −9.57 min, p < .001 |
| Engage-to-Unlock vs. Time-Matched Unlock Task Duration Change | ΔΔ = −3.27 min, p = . 165 |

Numbers found on the page: 2/2.

### Figure 6 (p. 28) — Figure 6 | Task-duration distributions for (A) essay writing, (B) passage evaluation, and (C) combined task time. Violins show kernel densities, dots show individual participants, boxplots show medians and interquartile ranges, and red diamonds show means. Significant pairwise annotations in panels A and B report Welch tests comparing Engage-to-Unlock with Standard Chatbot and Time-Matched Unlock, with Holm correction across two comparisons per task. No significant condition difference was detected in combined task time.

Violin plots for task durations across conditions

| label | value |
|---|---|
| Panel A Welch's F | F(3, 217.3) = 4.69, p = 0.0034, ω2 = 0.026 |
| Panel B Welch's F | F(3, 214.3) = 4.87, p = 0.0027, ω2 = 0.023 |
| Panel C Welch's F | F(3, 216.9) = 1.02, p = 0.3831, ω2 = 0.000 |

Numbers found on the page: 3/3.

### Figure 7 (p. 29) — Figure 7| Mean normalized frequencies (occurrences per 1,000 words) of the 85 most frequent content words in Human-Only, ordered by descending Human-Only frequency. Points show condition means across essays and shaded bands indicate±1SEM. Single-character tokens and closed-class stopwords were excluded. Each token’s count was divided by the essay’s total word count and multiplied by 1,000 before averaging across essays.

Line graph of token frequencies

### Numbers stated in the text

- p. 2 ✓ “To investigate our mechanism, we conducted a controlled experiment with 398 participants across four access conditions.” — Total sample size
- p. 6 ✓ “Against these reference annotations, the classifier achieved a micro-averaged𝐹 1 of 91.5% and a macro-averaged𝐹1 of 83.6%.” — Classifier performance
- p. 6 ✓ “Of 445 respondents who completed the session, 398 passed two embedded attention checks and were included in the final analysis (204 women, 184 men, and 10 participants in the combined non-binary, other, or unspecified category).” — Analytic sample size and demographics
- p. 6 ✓ “Participants’ mean age was 35.7 years (𝑆𝐷=11.5,𝑀𝑑𝑛=33.0, range 19–76); 40.7% were aged 25–34, and 97.5% held an undergraduate degree.” — Sample demographics
- p. 6 ✓ “The final analysis included Human-Only (𝑛= 99), Standard Chatbot (𝑛= 98), Engage-to-Unlock (𝑛=107), and Time-Matched Unlock (𝑛=94).” — Sample size per arm
- p. 11 ✓ “In Engage-to-Unlock, 98 of 107 participants (91.6%) unlockedTell-me, while 9 (8.4%) did not reach the contribution criterion.” — Arm compliance
- p. 11 ✓ “Of the 94 Time-Matched Unlock participants, 60 received the unlock before submitting their essays.” — Arm compliance
- p. 11 ✓ “Among the 60 Time-Matched Unlock participants who received an unlock, only 22 (36.7%) had met the discourse criteria used by Engage-to-Unlock whenTell-mebecame available.” — Arm compliance comparison
- p. 12 ✓ “Participants in Engage-to-Unlock submitted more prompts (𝑀= 7.70, 𝑆𝐷= 6.46) than those in Time-Matched Unlock (𝑀= 5.40, 𝑆𝐷= 5.12), a difference of 2.30 prompts (Welch’s𝑡( 196.9)= 2.81, 𝑝Holm =. 005, 𝑑= 0.39).” — Effect on prompt submission
- p. 12 ✓ “Engage-to-Unlock participants also submitted more prompts than those in Standard Chatbot (𝑀= 3.35, 𝑆𝐷=2.98), a difference of 4.35 prompts (𝑡(152.0)=6.28,𝑝 Holm < .001,𝑑=0.85).” — Effect on prompt submission
- p. 12 ✓ “Teach-meaccounted for most prompts in both Engage-to-Unlock (80.8%) and Time-Matched Unlock (76.2%).” — Interaction modality outcome
- p. 12 ✓ “Among participants who unlocked it, 46 of 98 in Engage-to-Unlock (46.9%) and 33 of 60 in Time-Matched Unlock (55.0%) subsequently submitted aTell-meprompt.” — Interaction modality usage
- p. 13 ✓ “Participants submitted an average of 7.70 prompts under Engage-to-Unlock and 5.40 under Time-Matched Unlock, compared with 3.35 under Standard Chatbot, while final-essay coverage averaged 27.32%, 24.51%, and 47.16%, respectively (Table 2).” — Interaction and text integration outcomes
- p. 13 ✓ “Planned Welch contrasts with Holm correction confirmed significantly lower AI text coverage under Engage-to-Unlock (27.32%) than Standard Chatbot (47.16%;𝑝Holm =. 002, 𝑑= −0.47), while Engage-to-Unlock and Time-Matched Unlock did not significantly differ (24.51%; 𝑝Holm =.617, 𝑑=0.07).” — Effect on text integration
- p. 14 ✓ “An analysis of essay length revealed that participants wrote an average of 277.11 words in the Human-Only (𝑀𝑑𝑛= 248.0, 𝑆𝐷= 102.70), 285.60 words in the Time-Matched Unlock (𝑀𝑑𝑛= 239.5, 𝑆𝐷= 96.67), 299.21 words in the Engage-to-Unlock (𝑀𝑑𝑛= 267.0, 𝑆𝐷= 101.27), and 308.32 words in the Standard Chatbot (𝑀𝑑𝑛= 253.5, 𝑆𝐷= 138.92).” — Effect on essay length
- p. 15 ✓ “A Welch’s one-way ANOVA indicated no statistically significant differences in essay word count across experimental conditions, 𝐹( 3, 216.55)= 1.43, 𝑝=. 234, with a negligible omnibus effect size (𝜔2 =. 004, 𝜂2 = .012).” — Essay length comparison
- p. 15 ✓ “Mean counts were 8.30 for Human-Only, 9.71 for Standard Chatbot, 9.66 for Engage-to-Unlock, and 9.16 for Time-Matched Unlock.” — Discourse elements outcome
- p. 15 ✓ “Across all flawed passages, the proportion both detected and correctly classified was 44.16% under Engage-to-Unlock, 38.27% under Standard Chatbot, and 44.68% under Time-Matched Unlock; neither planned contrast was significant.” — Passage evaluation outcome
- p. 15 ✓ “Overall judgment accuracy likewise ranged from 61.61% to 66.36%, with no significant differences between conditions.” — Judgment accuracy outcome
- p. 16 ✓ “Participants in Engage-to-Unlock classified detected errors more accurately than those in Standard Chatbot (90.43% versus 78.12%).” — Error classification accuracy
- p. 16 ✓ “Classification accuracy was also a bit higher than in Time-Matched Unlock (83.58%), although this contrast did not reach statistical significance (𝑝Holm =. 051).” — Error classification accuracy comparison
- p. 16 ✓ “Engage-to-Unlock participants completed passage evaluation in 17.41 minutes on average, compared with 22.21 minutes under Standard Chatbot and 20.29 minutes under Time-Matched Unlock.” — Passage evaluation completion time
- p. 16 ✓ “Planned contrasts showed shorter completion times relative to Standard Chatbot (Δ𝑀=− 4.80min, 𝑝Holm =. 002, 𝑑=− 0.48) and Time-Matched Unlock (Δ𝑀=−2.88min,𝑝 Holm =.039,𝑑=−0.30).” — Passage evaluation completion time difference
- p. 16 ✗ “Mean total duration was43 .63 min (𝑆𝐷= 14.77) for Human-Only,45 .46min ( 𝑆𝐷= 16.51) for Standard Chatbot,45 .43min (𝑆𝐷= 16.77) for Engage-to-Unlock, and47.92min ( 𝑆𝐷= 18.91) for Time-Matched Unlock.” — Total task duration
- p. 17 ✓ “Engage-to-Unlock (𝑀= 28.02min, 𝑆𝐷= 13.52) and Time-Matched Unlock (𝑀= 27.64min, 𝑆𝐷= 14.56) showed longer mean durations than Standard Chatbot (𝑀= 23.26min, 𝑆𝐷= 12.85) and Human-Only (𝑀= 22.63min, 𝑆𝐷= 11.88).” — Writing task duration
- p. 17 ✓ “Planned pairwise comparisons using Welch’s𝑡-tests with Holm correction (𝑚= 2) confirmed that Engage-to-Unlock took significantly longer than Standard Chatbot (+4.77 min, 𝑝Holm =. 021), but did not differ from Time-Matched Unlock (+0.39min,𝑝 Holm =.846).” — Writing task duration comparison
- p. 17 ✓ “Engage-to-Unlock had the shortest mean evaluation time (𝑀= 17.41min, 𝑆𝐷= 8.36), compared with Time-Matched Unlock (𝑀= 20.29min, 𝑆𝐷= 10.94), Human-Only (𝑀= 20.99min, 𝑆𝐷= 9.97), and Standard Chatbot (𝑀= 22.21min, 𝑆𝐷= 11.46).” — Evaluation task duration
- p. 17 ✓ “Planned pairwise comparisons (Holm-corrected,𝑚= 2) revealed that Engage-to-Unlock completed downstream evaluations significantly faster than both Standard Chatbot (−4.80 min, 𝑝Holm =. 002) and Time-Matched Unlock (−2.88min,𝑝Holm =.039).” — Evaluation task duration comparison
- p. 17 ✓ “Adaptive participants spent 4.77 min longer on Task 1 but 4.80 min less on Task 2, yielding a significant cross-task difference-in-differences of −9.57min ( 𝑝Holm < . 001).” — Time allocation difference between tasks
- p. 18 ✓ “In contrast, Engage-to-Unlock and Time-Matched Unlock showed a smaller difference-in-differences of−3.27min, which was not significant (𝑝Holm =. 165).” — Time allocation difference between tasks comparison
- p. 18 ✓ “Planned contrasts with Holm correction showed that participants in Engage-to-Unlock reported significantly greater effort than those in Standard Chatbot (𝑀= 5.15 ± 1.14vs. 𝑀= 4.47 ± 1.48; 𝑝Holm < 0.001).” — Reported effort outcome
- p. 18 ✓ “Mean ratings on the seven-point scale were close: Engage-to-Unlock (𝑀= 3.17, 𝑆𝐷= 1.66), Standard Chatbot (𝑀= 3.09, 𝑆𝐷= 1.75), and Time-Matched Unlock (𝑀= 3.12, 𝑆𝐷= 1.81).” — Perceived workflow disruption

## c. The estimates mapped to the estimands

### E1 — In Argumentative Writing, Engage-to-Unlock versus Human-Only on Homogenization Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T1_1 | main | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Engage-to-Unlock | Raw index relative to Human-Only baseline | 99 | 0.0 |  | 107 | -0.045 |  | 206 | -0.045(-4.5%) | -0.045 | other | index points |  |  |  |  |  |  | p. 13 ✓ “-0.045(-4.5%)” |  |

*Why E1_T1_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E2 — In Argumentative Writing, Standard Chatbot versus Human-Only on Homogenization Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T1_1 | main | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Standard Chatbot | Raw index relative to Human-Only baseline | 99 | 0.0 |  | 98 | -0.05 |  | 197 | -0.050(-5.0%) | -0.05 | other | index points |  |  |  |  |  |  | p. 13 ✓ “-0.050(-5.0%)” |  |

*Why E2_T1_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E3 — In Argumentative Writing, Time-Matched Unlock versus Human-Only on Homogenization Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T1_1 | main | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Time-Matched Unlock | Raw index relative to Human-Only baseline | 99 | 0.0 |  | 94 | -0.048 |  | 193 | -0.048(-4.8%) | -0.048 | other | index points |  |  |  |  |  |  | p. 13 ✓ “-0.048(-4.8%)” |  |

*Why E3_T1_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E4 — In Argumentative Writing, AI-only reference versus Human-Only on Homogenization Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T1_1 | main | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row AI-only reference | Raw index relative to Human-Only baseline | 99 | 0.0 |  | 100 | 0.636 |  | 199 | +0.636(+63.6%) | 0.636 | other | index points |  |  |  |  |  |  | p. 13 ✓ “+0.636(+63.6%)” |  |

*Why E4_T1_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E5 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Global Semantic Variation (PC1).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_text_1 | main | text | Pairwise contrast on PC1 centroid locations |  | -0.014 |  |  | -0.09 |  |  |  |  | mean_difference | PC1 score |  |  |  | < .001 |  |  | p. 14 ✓ “Planned pairwise contrasts (Holm correction, 𝑚 = 2 per component) showed that Engage-to-Unlock differed significantly from Standard Chatbot along PC1 (𝑝Holm < . 001)” |  |

*Why E5_text_1 is the main estimate:* The only estimate for this contrast reported in the text.

### E6 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Global Semantic Variation (PC1).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_text_1 | main | text | Pairwise contrast on PC1 centroid locations |  | -0.065 |  |  | -0.09 |  |  |  |  | mean_difference | PC1 score |  |  | 0.104 |  |  |  | p. 14 ✓ “whereas the contrast between Engage-to-Unlock and Time-Matched Unlock was not statistically significant (𝑝Holm = . 104).” |  |

*Why E6_text_1 is the main estimate:* The only estimate for this contrast reported in the text.

### E7 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Secondary Semantic Structure (PC3).

*No estimate mapped.*

### E8 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Secondary Semantic Structure (PC3).

*No estimate mapped.*

### E9 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Total discourse elements.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_text_1 | main | text | Descriptive means of discourse elements |  | 9.71 |  |  | 9.66 |  |  |  |  | mean_difference | elements |  |  |  |  |  |  | p. 15 ✓ “Mean counts were 8.30 for Human-Only, 9.71 for Standard Chatbot, 9.66 for Engage-to-Unlock, and 9.16 for Time-Matched Unlock.” |  |

*Why E9_text_1 is the main estimate:* Descriptive means are provided in the text.

### E10 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Total discourse elements.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_text_1 | main | text | Descriptive means of discourse elements |  | 9.16 |  |  | 9.66 |  |  |  |  | mean_difference | elements |  |  |  |  |  |  | p. 15 ✓ “Mean counts were 8.30 for Human-Only, 9.71 for Standard Chatbot, 9.66 for Engage-to-Unlock, and 9.16 for Time-Matched Unlock.” |  |

*Why E10_text_1 is the main estimate:* Descriptive means are provided in the text.

### E11 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Counterclaims count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_text_1 | main | text | Welch pairwise contrast on counterclaims count |  |  |  |  |  |  |  |  |  | mean_difference | counterclaims |  |  | 0.031 |  |  |  | p. 15 ✓ “For counterclaims, Engage-to-Unlock yielded significantly fewer counterclaims than Standard Chatbot (𝑝Holm = . 031)” |  |

*Why E11_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E12 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Counterclaims count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_text_1 | main | text | Welch pairwise contrast on counterclaims count |  |  |  |  |  |  |  |  |  | mean_difference | counterclaims |  |  | 0.532 |  |  |  | p. 15 ✓ “but no significant difference from Time-Matched Unlock (𝑝Holm = . 532).” |  |

*Why E12_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E13 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on AI Response Usage Coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T2_1 | supporting | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock | Group descriptive statistics |  | 47.16 | 43.84 |  | 27.32 | 39.81 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 15 ✓ “27.32%±39.81%” |  |
| E13_text_2 | main | text | Welch contrast with Holm correction |  | 47.16 |  |  | 27.32 |  |  | -0.47 | -0.47 | standardized_difference | SDs |  |  | 0.002 |  |  |  | p. 13 ✓ “Planned Welch contrasts with Holm correction confirmed significantly lower AI text coverage under Engage-to-Unlock (27.32%) than Standard Chatbot (47.16%; 𝑝Holm = . 002, 𝑑= −0.47)” |  |

*Why E13_text_2 is the main estimate:* The text reports the standardized difference and full statistical test.

### E14 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on AI Response Usage Coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_T2_1 | supporting | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock | Group descriptive statistics |  | 24.51 | 39.7 |  | 27.32 | 39.81 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 15 ✓ “27.32%±39.81%” |  |
| E14_text_2 | main | text | Welch contrast with Holm correction |  | 24.51 |  |  | 27.32 |  |  | 0.07 | 0.07 | standardized_difference | SDs |  |  | 0.617 |  |  |  | p. 13 ✓ “while Engage-to-Unlock and Time-Matched Unlock did not significantly differ (24.51%; 𝑝Holm = . 617, 𝑑= 0.07).” |  |

*Why E14_text_2 is the main estimate:* The text reports the standardized difference and full statistical test.

### E15 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Prompt count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_text_1 | main | text | Welch contrast with Holm correction |  | 3.35 | 2.98 |  | 7.7 | 6.46 |  | 4.35 | 4.35 | mean_difference | prompts |  |  |  | < .001 | t(152.0)=6.28 |  | p. 12 ✓ “Engage-to-Unlock participants also submitted more prompts than those in Standard Chatbot (𝑀= 3.35, 𝑆𝐷=2.98), a difference of 4.35 prompts (𝑡(152.0)=6.28,𝑝 Holm < .001,𝑑=0.85).” |  |
| E15_text_2 | robustness | text | Standardized difference |  | 3.35 |  |  | 7.7 |  |  | 0.85 | 0.85 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Engage-to-Unlock participants also submitted more prompts than those in Standard Chatbot (𝑀= 3.35, 𝑆𝐷=2.98), a difference of 4.35 prompts (𝑡(152.0)=6.28,𝑝 Holm < .001,𝑑=0.85).” |  |

*Why E15_text_1 is the main estimate:* The text reports the raw difference.

### E16 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Prompt count.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_text_1 | main | text | Welch contrast with Holm correction |  | 5.4 | 5.12 |  | 7.7 | 6.46 |  | 2.30 | 2.3 | mean_difference | prompts |  |  | 0.005 |  | t(196.9) = 2.81 |  | p. 12 ✓ “Participants in Engage-to-Unlock submitted more prompts (𝑀= 7.70, 𝑆𝐷= 6.46) than those in Time-Matched Unlock (𝑀= 5.40, 𝑆𝐷= 5.12), a difference of 2.30 prompts (Welch’s 𝑡( 196.9)= 2.81, 𝑝Holm =. 005, 𝑑= 0.39).” |  |
| E16_text_2 | robustness | text | Standardized difference |  | 5.4 |  |  | 7.7 |  |  | 0.39 | 0.39 | standardized_difference | SDs |  |  |  |  |  |  | p. 12 ✓ “Participants in Engage-to-Unlock submitted more prompts (𝑀= 7.70, 𝑆𝐷= 6.46) than those in Time-Matched Unlock (𝑀= 5.40, 𝑆𝐷= 5.12), a difference of 2.30 prompts (Welch’s 𝑡( 196.9)= 2.81, 𝑝Holm =. 005, 𝑑= 0.39).” |  |

*Why E16_text_1 is the main estimate:* The text reports the raw difference.

### E17 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Task 1 duration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_text_1 | main | text | Welch pairwise comparison with Holm correction |  | 23.26 | 12.85 |  | 28.02 | 13.52 |  | +4.77 | 4.77 | mean_difference | minutes |  |  | 0.021 |  |  |  | p. 17 ✓ “confirmed that Engage-to-Unlock took significantly longer than Standard Chatbot (+4.77 min, 𝑝Holm =. 021)” |  |

*Why E17_text_1 is the main estimate:* The text states the mean difference explicitly.

### E18 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Task 1 duration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_text_1 | main | text | Welch pairwise comparison with Holm correction |  | 27.64 | 14.56 |  | 28.02 | 13.52 |  | +0.39 | 0.39 | mean_difference | minutes |  |  | 0.846 |  |  |  | p. 17 ✓ “but did not differ from Time-Matched Unlock (+0.39min,𝑝 Holm =.846).” |  |

*Why E18_text_1 is the main estimate:* The text states the mean difference explicitly.

### E19 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Required effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_text_1 | main | text | Planned contrasts with Holm correction |  | 4.47 | 1.48 |  | 5.15 | 1.14 |  |  |  | mean_difference | scale points |  |  |  | < 0.001 |  |  | p. 18 ✓ “Planned contrasts with Holm correction showed that participants in Engage-to-Unlock reported significantly greater effort than those in Standard Chatbot (𝑀= 5.15 ± 1.14vs. 𝑀= 4.47 ± 1.48; 𝑝Holm < 0.001).” |  |

*Why E19_text_1 is the main estimate:* The text reports the raw means and test.

### E20 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Required effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_text_1 | main | text | Planned contrasts with Holm correction |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 0.585 |  |  |  | p. 18 ✓ “However, no significant difference in reported effort was detected between Engage-to-Unlock and Time-Matched Unlock (𝑝Holm = 0.585).” |  |

*Why E20_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E21 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Mental demand.

*No estimate mapped.*

### E22 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Mental demand.

*No estimate mapped.*

### E23 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Temporal demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_text_1 | main | text | Planned contrasts with Holm correction |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 1.0 |  |  |  | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration (𝑝Holm = .358) or temporal demand (𝑝Holm = 1.000).” |  |

*Why E23_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E24 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Temporal demand.

*No estimate mapped.*

### E25 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_text_1 | main | text | Planned contrasts with Holm correction |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 0.358 |  |  |  | p. 18 ✓ “while no statistically significant differences between these conditions were detected in frustration (𝑝Holm = .358)” |  |

*Why E25_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E26 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Frustration.

*No estimate mapped.*

### E27 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Process Control.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_text_1 | main | text | Planned contrasts with Holm correction |  |  |  |  |  |  |  |  |  | mean_difference | scale points |  |  | 0.085 |  |  |  | p. 18 ✓ “For process control, the contrast between Engage-to-Unlock and Standard Chatbot was positive but not statistically significant (𝑝Holm = .085).” |  |

*Why E27_text_1 is the main estimate:* The only p-value test reported for this outcome comparison.

### E28 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Process Control.

*No estimate mapped.*

### E29 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Outcome Satisfaction.

*No estimate mapped.*

### E30 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Outcome Satisfaction.

*No estimate mapped.*

### E31 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Document Ownership.

*No estimate mapped.*

### E32 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Document Ownership.

*No estimate mapped.*

### E33 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Workflow disruption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_text_1 | main | text | Descriptive means |  | 3.09 | 1.75 |  | 3.17 | 1.66 |  |  |  | mean_difference | scale points |  |  |  |  |  |  | p. 18 ✓ “Mean ratings on the seven-point scale were close: Engage-to-Unlock (𝑀= 3.17, 𝑆𝐷= 1.66), Standard Chatbot (𝑀= 3.09, 𝑆𝐷= 1.75), and Time-Matched Unlock (𝑀= 3.12, 𝑆𝐷= 1.81).” |  |

*Why E33_text_1 is the main estimate:* Descriptive means are provided in the text.

### E34 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Workflow disruption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_text_1 | main | text | Descriptive means |  | 3.12 | 1.81 |  | 3.17 | 1.66 |  |  |  | mean_difference | scale points |  |  |  |  |  |  | p. 18 ✓ “Mean ratings on the seven-point scale were close: Engage-to-Unlock (𝑀= 3.17, 𝑆𝐷= 1.66), Standard Chatbot (𝑀= 3.09, 𝑆𝐷= 1.75), and Time-Matched Unlock (𝑀= 3.12, 𝑆𝐷= 1.81).” |  |

*Why E34_text_1 is the main estimate:* Descriptive means are provided in the text.

### E35 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Essay length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_T2_1 | main | Table 2, col Length, row Engage-to-Unlock | Group descriptive statistics |  | 308.3 | 138.9 |  | 299.2 | 101.3 |  |  |  | mean_difference | words |  |  |  |  |  |  | p. 15 ✓ “299.2±101.3” |  |

*Why E35_T2_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E36 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Essay length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_T2_1 | main | Table 2, col Length, row Engage-to-Unlock | Group descriptive statistics |  | 285.6 | 96.7 |  | 299.2 | 101.3 |  |  |  | mean_difference | words |  |  |  |  |  |  | p. 15 ✓ “299.2±101.3” |  |

*Why E36_T2_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E37 — In Argumentative Writing, Engage-to-Unlock versus Standard Chatbot on Source Document Usage Coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_T2_1 | main | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock | Group descriptive statistics |  | 2.94 | 4.93 |  | 4.46 | 8.01 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 15 ✓ “4.46%±8.01%” |  |

*Why E37_T2_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### E38 — In Argumentative Writing, Engage-to-Unlock versus Time-Matched Unlock on Source Document Usage Coverage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_T2_1 | main | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock | Group descriptive statistics |  | 5.39 | 11.01 |  | 4.46 | 8.01 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 15 ✓ “4.46%±8.01%” |  |

*Why E38_T2_1 is the main estimate:* Primary specification reported in the main table for this outcome.

### Estimands without a number

- E7: The text states the contrast was not statistically significant but prints no effect size or mean.
- E8: The text states the contrast was not statistically significant but prints no effect size or mean.
- E21: The text states no significant omnibus differences emerged but prints no pairwise test or means.
- E22: The text states no significant omnibus differences emerged but prints no pairwise test or means.
- E24: The text does not report the p-value or means for the comparison with Time-Matched Unlock on this outcome.
- E26: The text does not report the p-value or means for the comparison with Time-Matched Unlock on this outcome.
- E28: The text states no significant differences but prints no p-value or means for the comparison with Time-Matched Unlock.
- E29: The text states no significant differences but prints no p-value or means.
- E30: The text states no significant differences but prints no p-value or means.
- E31: The text states no significant differences but prints no p-value or means.
- E32: The text states no significant differences but prints no p-value or means.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, columns Source Document Usage Match, Source Document Usage Paste, AI Response Usage Match, AI Response Usage Paste: Differences in verbatim match and paste behaviors between conditions
- Figure 3, all cells and labels: Distribution of flawed passage evaluation outcomes
- Figure 4, all panels: Task 2 evaluation efficiency outcomes
- Figure 5 text, difference-in-differences of -9.57min: Difference in time allocation across tasks between Engage-to-Unlock and Standard Chatbot
- Figure 5, line graph for Task 2 evaluation: Task 2 evaluation duration
- Figure 6, Panels B and C: Task 2 duration and combined task time

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 398 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Phase 1 participants were randomized, while Phase 2 (Time-Matched Unlock) was matched to phase 1 timings." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Argumentative Writing" |
| task_label | "writing_editing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "A secondary evaluation task (Task 2) was done subsequently without AI assistance, but the primary task measured with AI was Task 1 (writing)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Canada", "India", "South Africa", "United Kingdom", "United States"] (p. 6 ✓) |
| n_arm | 99 (p. 6 ✓) |
| arm_description | "Completed the writing task without access to the generative AI assistant." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Standard Chatbot" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Canada", "India", "South Africa", "United Kingdom", "United States"] (p. 6 ✓) |
| n_arm | 98 (p. 6 ✓) |
| arm_description | "Had immediate access to the generative Tell-me assistant mode throughout the entire writing task." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "gemini-3.1-pro-preview" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Time-Matched Unlock" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Canada", "India", "South Africa", "United Kingdom", "United States"] (p. 6 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Began with the Teach-me mode, and the generative Tell-me mode became available after an elapsed time matched to an Engage-to-Unlock participant." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "gemini-3.1-pro-preview" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Engage-to-Unlock" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Prolific participants" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Canada", "India", "South Africa", "United Kingdom", "United States"] (p. 6 ✓) |
| n_arm | 107 (p. 6 ✓) |
| arm_description | "Generative assistance (Tell-me) became available only after the essay reached a contribution threshold of containing a position and supporting argument." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "gemini-3.1-pro-preview" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "AI-only reference" |
| is_baseline | true |
| control_type | "ai_alone" (p. 8 ✓) |
| sample_population | "gemini-3.1-pro-preview" (p. 8 ✓) |
| sample_population_type | "ai_alone" (p. 8 ✓) |
| sample_expertise | "not_applicable" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "Essays generated entirely by the Gemini model with no human contribution." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "gemini-3.1-pro-preview" (p. 8 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "required" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 55 result row(s) (24 reference-arm rows, 49 marked main). Quotes found: 165/165.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Homogenization Index | full sample |  | reference | ✓ | 99 | 0.0 |  |  |  |  | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Engage-to-Unlock |
| T1 | T1 | C | Homogenization Index | full sample |  | main | ✓ | 107 | -0.045 |  | -0.045(-4.5%) |  |  | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Engage-to-Unlock |
| T1 | C2 | C | Homogenization Index | full sample |  | main | ✓ | 98 | -0.05 |  | -0.050(-5.0%) |  |  | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Standard Chatbot |
| T1 | C3 | C | Homogenization Index | full sample |  | main | ✓ | 94 | -0.048 |  | -0.048(-4.8%) |  |  | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row Time-Matched Unlock |
| T1 | C4 | C | Homogenization Index | full sample |  | main | ✓ | 100 | 0.636 |  | +0.636(+63.6%) |  |  | Table 1, col Homogenization Index (𝐻 𝐼𝑐 vs. Human-Only), row AI-only reference |
| T1 | C2 |  | Global Semantic Variation (PC1) | full sample |  | reference | ✓ |  | -0.014 |  |  |  |  | text |
| T1 | T1 | C2 | Global Semantic Variation (PC1) | full sample |  | main | ✓ |  | -0.09 |  |  |  | < .001 | text |
| T1 | C3 |  | Global Semantic Variation (PC1) | full sample |  | reference | ✓ |  | -0.065 |  |  |  |  | text |
| T1 | T1 | C3 | Global Semantic Variation (PC1) | full sample |  | main | ✓ |  | -0.09 |  |  |  | 0.104 | text |
| T1 | C2 |  | Total discourse elements | full sample |  | reference | ✓ |  | 9.71 |  |  |  |  | text |
| T1 | T1 | C2 | Total discourse elements | full sample |  | main | ✓ |  | 9.66 |  |  |  |  | text |
| T1 | C3 |  | Total discourse elements | full sample |  | reference | ✓ |  | 9.16 |  |  |  |  | text |
| T1 | T1 | C3 | Total discourse elements | full sample |  | main | ✓ |  | 9.66 |  |  |  |  | text |
| T1 | C2 |  | Counterclaims count | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Counterclaims count | full sample |  | main | ✓ |  |  |  |  |  | 0.031 | text |
| T1 | C3 |  | Counterclaims count | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Counterclaims count | full sample |  | main | ✓ |  |  |  |  |  | 0.532 | text |
| T1 | C2 |  | AI Response Usage Coverage | full sample |  | reference |  |  | 47.16 | 43.84 |  |  |  | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C2 | AI Response Usage Coverage | full sample |  | supporting |  |  | 27.32 | 39.81 |  |  |  | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C2 | AI Response Usage Coverage | full sample |  | main | ✓ |  | 27.32 |  | -0.47 |  | 0.002 | text |
| T1 | C3 |  | AI Response Usage Coverage | full sample |  | reference |  |  | 24.51 | 39.7 |  |  |  | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C3 | AI Response Usage Coverage | full sample |  | supporting |  |  | 27.32 | 39.81 |  |  |  | Table 2, col AI Response Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C3 | AI Response Usage Coverage | full sample |  | main | ✓ |  | 27.32 |  | 0.07 |  | 0.617 | text |
| T1 | C2 |  | Prompt count | full sample |  | reference | ✓ |  | 3.35 | 2.98 |  |  |  | text |
| T1 | T1 | C2 | Prompt count | full sample |  | main | ✓ |  | 7.7 | 6.46 | 4.35 |  | < .001 | text |
| T1 | T1 | C2 | Prompt count | full sample |  | robustness |  |  | 7.7 |  | 0.85 |  |  | text |
| T1 | C3 |  | Prompt count | full sample |  | reference | ✓ |  | 5.4 | 5.12 |  |  |  | text |
| T1 | T1 | C3 | Prompt count | full sample |  | main | ✓ |  | 7.7 | 6.46 | 2.30 |  | 0.005 | text |
| T1 | T1 | C3 | Prompt count | full sample |  | robustness |  |  | 7.7 |  | 0.39 |  |  | text |
| T1 | C2 |  | Task 1 duration | full sample |  | reference | ✓ |  | 23.26 | 12.85 |  |  |  | text |
| T1 | T1 | C2 | Task 1 duration | full sample |  | main | ✓ |  | 28.02 | 13.52 | +4.77 |  | 0.021 | text |
| T1 | C3 |  | Task 1 duration | full sample |  | reference | ✓ |  | 27.64 | 14.56 |  |  |  | text |
| T1 | T1 | C3 | Task 1 duration | full sample |  | main | ✓ |  | 28.02 | 13.52 | +0.39 |  | 0.846 | text |
| T1 | C2 |  | Required effort | full sample |  | reference | ✓ |  | 4.47 | 1.48 |  |  |  | text |
| T1 | T1 | C2 | Required effort | full sample |  | main | ✓ |  | 5.15 | 1.14 |  |  | < 0.001 | text |
| T1 | C3 |  | Required effort | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Required effort | full sample |  | main | ✓ |  |  |  |  |  | 0.585 | text |
| T1 | C2 |  | Temporal demand | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Temporal demand | full sample |  | main | ✓ |  |  |  |  |  | 1.0 | text |
| T1 | C2 |  | Frustration | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Frustration | full sample |  | main | ✓ |  |  |  |  |  | 0.358 | text |
| T1 | C2 |  | Process Control | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Process Control | full sample |  | main | ✓ |  |  |  |  |  | 0.085 | text |
| T1 | C2 |  | Workflow disruption | full sample |  | reference | ✓ |  | 3.09 | 1.75 |  |  |  | text |
| T1 | T1 | C2 | Workflow disruption | full sample |  | main | ✓ |  | 3.17 | 1.66 |  |  |  | text |
| T1 | C3 |  | Workflow disruption | full sample |  | reference | ✓ |  | 3.12 | 1.81 |  |  |  | text |
| T1 | T1 | C3 | Workflow disruption | full sample |  | main | ✓ |  | 3.17 | 1.66 |  |  |  | text |
| T1 | C2 |  | Essay length | full sample |  | reference | ✓ |  | 308.3 | 138.9 |  |  |  | Table 2, col Length, row Engage-to-Unlock |
| T1 | T1 | C2 | Essay length | full sample |  | main | ✓ |  | 299.2 | 101.3 |  |  |  | Table 2, col Length, row Engage-to-Unlock |
| T1 | C3 |  | Essay length | full sample |  | reference | ✓ |  | 285.6 | 96.7 |  |  |  | Table 2, col Length, row Engage-to-Unlock |
| T1 | T1 | C3 | Essay length | full sample |  | main | ✓ |  | 299.2 | 101.3 |  |  |  | Table 2, col Length, row Engage-to-Unlock |
| T1 | C2 |  | Source Document Usage Coverage | full sample |  | reference | ✓ |  | 2.94 | 4.93 |  |  |  | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C2 | Source Document Usage Coverage | full sample |  | main | ✓ |  | 4.46 | 8.01 |  |  |  | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock |
| T1 | C3 |  | Source Document Usage Coverage | full sample |  | reference | ✓ |  | 5.39 | 11.01 |  |  |  | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock |
| T1 | T1 | C3 | Source Document Usage Coverage | full sample |  | main | ✓ |  | 4.46 | 8.01 |  |  |  | Table 2, col Source Document Usage Coverage, row Engage-to-Unlock |

### Checks: 26 failing, 82 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = -0.014 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = -0.09 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = -0.065 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = -0.09 does not appear in its quote
- **fail** `tasks[0].results[8].effect:p_value` number_not_in_quote: p_value = 0.104 does not appear in its quote
- **fail** `tasks[0].results[14].effect:p_value` number_not_in_quote: p_value = 0.031 does not appear in its quote
- **fail** `tasks[0].results[16].effect:p_value` number_not_in_quote: p_value = 0.532 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 27.32 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 7.7 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 6.46 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 7.7 does not appear in its quote
- **fail** `tasks[0].results[27].effect:p_value` number_not_in_quote: p_value = 0.005 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 23.26 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 12.85 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 28.02 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 13.52 does not appear in its quote
- **fail** `tasks[0].results[30].effect:p_value` number_not_in_quote: p_value = 0.021 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 27.64 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 14.56 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 28.02 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 13.52 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 498 exceeds sample_size 398
- **fail** `estimates[E13_T2_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 5): E13_T2_1, E14_T2_1
- **fail** `estimates[E35_T2_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 1): E35_T2_1, E36_T2_1
- **fail** `estimates[E37_T2_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 2): E37_T2_1, E38_T2_1
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 99 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 206 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 98 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 197 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 193 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 100 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 199 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.617 is on the cited page but not in the quote
- **warn** `estimates[E1_T1_1]` number_not_in_source_row: mean_ref = 0.0 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E2_T1_1]` number_not_in_source_row: mean_ref = 0.0 is not in the cited row “Standard Chatbot” nor its SE row
- **warn** `estimates[E3_T1_1]` number_not_in_source_row: mean_ref = 0.0 is not in the cited row “Time-Matched Unlock” nor its SE row
- **warn** `estimates[E4_T1_1]` number_not_in_source_row: mean_ref = 0.0 is not in the cited row “AI-only reference” nor its SE row
- **warn** `estimates[E13_T2_1]` number_not_in_source_row: mean_ref = 47.16 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E13_T2_1]` number_not_in_source_row: sd_ref = 43.84 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E14_T2_1]` number_not_in_source_row: mean_ref = 24.51 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E14_T2_1]` number_not_in_source_row: sd_ref = 39.7 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E35_T2_1]` number_not_in_source_row: mean_ref = 308.3 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E35_T2_1]` number_not_in_source_row: sd_ref = 138.9 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E36_T2_1]` number_not_in_source_row: mean_ref = 285.6 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E36_T2_1]` number_not_in_source_row: sd_ref = 96.7 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E37_T2_1]` number_not_in_source_row: mean_ref = 2.94 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E37_T2_1]` number_not_in_source_row: sd_ref = 4.93 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E38_T2_1]` number_not_in_source_row: mean_ref = 5.39 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `estimates[E38_T2_1]` number_not_in_source_row: sd_ref = 11.01 is not in the cited row “Engage-to-Unlock” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Human-Only” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “𝑛” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Mean Semantic Dispersion (𝐷𝑐) [95% Bootstrap CI]” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Time-Matched Unlock” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Standard Chatbot” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[3]` exhibit_row_unreferenced: row “Human-Only” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “AI-only reference” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Source Document Usage Match” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Source Document Usage Paste” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “AI Response Usage Match” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[7]` exhibit_column_unreferenced: column “AI Response Usage Paste” of Table 2 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O3
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 18 of 18
- estimands: 38 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 40/40
- design cells over 0 runs and the primary: 56 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
