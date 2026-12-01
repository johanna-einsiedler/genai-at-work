# Split extraction, a trial — ChatGPT Decreases Idea Diversity in Brainstorming (c4bdd4aa4c5a)

Four passes run 2026-11-30 23:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 26,352 input and 21,834 output tokens, about $0.31. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 | Brainstorming uses for paper clips, water bottles, and paper bags. | Participants in Experiment 1 | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted % Unique Ideas (T=.80) 96% 74% RD = -0.224 Z=-4.926” |
| T2 | Experiment 2a | Repurposing an old tennis racket and garden hose. | Participants in Experiment 2a | p. 5 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.80) 91% 70% RD = -0.218 Z = -3.809” |
| T3 | Experiment 2b | Creating a toy for a 7-year-old child using a paper bag, a leftover construction brick, and an unused fan. | Participants in Experiment 2b | p. 6 ✓ “2b Create a toy for a 7-year-old child using a paper bag, a leftover construction brick and an unused fan” |
| T4 | Experiment 3 | Generating a creative design for a dining table. | Participants in Experiment 3 | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted % Unique Ideas (T=.80) 100% 88% RD = -0.116 Z = -3.486” |
| T5 | Experiment 4 | Generating a creative gift for a teenage girl under low or high constraints. | Participants in Experiment 4 | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) % Unique Ideas (T=.80) 100% 94% RD = -0.064” |
| T6 | Experiment 5 | Repurposing an old flashlight and a can of hair spray under base or high empathy instructions. | Participants in Experiment 5 | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.80) 98% 59% RD = -0.387” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Websearch-assisted | Web search access | Participants in Experiment 1 web-search condition |  |  | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted Similarity 0.639 0.648 B = -0.0094 t(231) = -0.363” |
| T1 | T1 |  |  | ChatGPT-assisted | ChatGPT assistance | Participants in Experiment 1 ChatGPT condition |  |  | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted Pairwise Similarity 0.412 0.425 B = -0.0129 t(231) = -0.766” |
| C2 | T2 | yes | placebo_tool | Websearch-assisted | Web search access | Participants in Experiment 2a web-search condition |  |  | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.75) 75% 53.1% RD = 0.219” |
| C3 | T2 | yes | no_ai_concurrent | Human-only | No AI or web assistance | Participants in Experiment 2a human-only condition |  |  | p. 6 ✓ “Human-only % Unique Ideas 92% 70% RD = -0.212 Z = -3.754 (T=.80) 95% Cl [-0.081, -0” |
| T2 | T2 |  |  | ChatGPT-assisted | ChatGPT assistance | Participants in Experiment 2a ChatGPT condition |  |  | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted Similarity 0.637 0.7 B = -0.0630 t(288) = -2.406” |
| C4 | T3 | yes | no_ai_concurrent | Human-only | No AI assistance | Participants in Experiment 2b human-only condition |  |  | p. 6 ✓ “Human-only % Unique Ideas (T=.80) 100% 41.2% RD = -0.588 z= -9.075 p < 0.001” |
| C5 | T3 | yes | ai_alone | ChatGPT-Only | ChatGPT generating ideas without human | AI alone |  |  | p. 6 ✓ “GPT-only % Unique Ideas 6% 41.2% RD = 0.352 z=5.873 (T=.80) 95% Cl (0.222, 0” |
| T3 | T3 |  |  | ChatGPT-Human | ChatGPT assistance with human | Participants in Experiment 2b ChatGPT-Human condition |  |  | p. 6 ✓ “GPT-only % Unique Ideas (T=.75) 4% 16.7% RD = 0.127 z=2.949 p = 0.010” |
| C6 | T4 | yes | placebo_tool | Websearch-assisted | Web search access | Participants in Experiment 3 web-search condition |  |  | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted % Unique Ideas (T=.75) 100% 76.8% RD = -0.232” |
| T4 | T4 |  |  | ChatGPT-assisted | ChatGPT assistance | Participants in Experiment 3 ChatGPT condition |  |  | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted Similarity 0.608 0.645 B = -0.0373 t(192) = -2.096” |
| C7 | T5 | yes | placebo_tool | Websearch (low) | Web search access with low constraints | Participants in Experiment 4 low constraint condition |  |  | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) % Unique Ideas (T=.75)” |
| T5 | T5 |  |  | ChatGPT (low) | ChatGPT assistance with low constraints | Participants in Experiment 4 low constraint ChatGPT condition |  |  | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) Similarity 0.447 0.524” |
| C8 | T5 | yes | placebo_tool | Websearch (high) | Web search access with high constraints | Participants in Experiment 4 high constraint condition |  |  | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) % Unique Ideas (T=.80) 99% 93% RD = -0.059” |
| T6 | T5 |  |  | ChatGPT (high) | ChatGPT assistance with high constraints | Participants in Experiment 4 high constraint ChatGPT condition |  |  | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) % Unique Ideas (T=.75) 96.5% 88.6% RD = -0.079” |
| C9 | T6 | yes | placebo_tool | Websearch (base empathy) | Web search access with base empathy | Participants in Experiment 5 base empathy condition |  |  | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.75)” |
| T7 | T6 |  |  | ChatGPT (base empathy) | ChatGPT assistance with base empathy | Participants in Experiment 5 base empathy ChatGPT condition |  |  | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.85)” |
| C10 | T6 | yes | placebo_tool | Websearch (high empathy) | Web search access with high empathy | Participants in Experiment 5 high empathy condition |  |  | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) % Unique Ideas (T=.80) 98% 63% RD = -0.346” |
| T8 | T6 |  |  | ChatGPT (high empathy) | ChatGPT assistance with high empathy | Participants in Experiment 5 high empathy ChatGPT condition |  |  | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) % Unique Ideas (T=.75) 91.4% 50% RD = -0.414” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | % Unique Ideas (T=.80) | % | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | percentage of unique, non-overlapping idea concepts for each set | p. 2 ✓ “Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].” |
| o2 | % Unique Ideas (T=.75) | % | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | percentage of unique, non-overlapping idea concepts using threshold 0.75 | p. 2 ✓ “To ensure that our conclusions do not depend on the use of this specific diversity operationalization, we report supplementary analyses using different thresholds (0.75 and 0.85)” |
| o3 | % Unique Ideas (T=.85) | % | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | percentage of unique, non-overlapping idea concepts using threshold 0.85 | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted % Unique Ideas (T=.85) 98.5% 93.2% RD = -0.053” |
| o4 | Similarity | score | down | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | cosine similarity between the idea’s embedding and the average embedding of all other ideas | p. 5 ✓ “Following Doshi and Hauser [4], we compute the similarity of each idea and all other ideas in the set by calculating the cosine similarity” |
| o5 | Pairwise Similarity | score | down | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | pairwise comparison of the idea’s embedding against all other embeddings | p. 5 ✓ “we perform a pairwise comparison of the idea’s embedding against all other embeddings and then average the resulting similarity scores.” |
| o6 | MST Distance | score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | mean edge distance (weight) in Minimum Spanning Tree | p. 5 ✓ “We constructed a Minimum Spanning Tree (MST) that maps the relative distances of ideas in the embedding space.” |
| o7 | Ideas including the word 'sprinkler' | ideas | neutral | performance | output_count | productivity_time (from the kind; the model said other) | output | count of ideas including the word sprinkler | p. 1 ✓ “20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80) | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted % Unique Ideas (T=.80) 96% 74% RD = -0.224 Z=-4.926” |
| e2 | T1 | T1 vs C | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75) | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted % Unique Ideas (T=.75) 76.9% 57.3% RD = -0.196 z= -3.198” |
| e3 | T1 | T1 vs C | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85) | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted % Unique Ideas (T=.85) 98.5% 93.2% RD = -0.053 Z = -2.068” |
| e4 | T1 | T1 vs C | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on Similarity | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted Similarity 0.639 0.648 B = -0.0094 t(231) = -0.363” |
| e5 | T1 | T1 vs C | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted Pairwise Similarity 0.412 0.425 B = -0.0129 t(231) = -0.766” |
| e6 | T1 | T1 vs C | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 1, ChatGPT-assisted versus Websearch-assisted on MST Distance | p. 5 ✓ “1 Use of paper clips, water bottles, and paper bags Web-search-assisted MST Distance 0.3126 0.3041 Difference = -0.0084” |
| e7 | T2 | T2 vs C2 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80) | p. 5 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.80) 91% 70% RD = -0.218 Z = -3.809” |
| e8 | T2 | T2 vs C2 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75) | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.75) 75% 53.1% RD = 0.219 z= 3.195” |
| e9 | T2 | T2 vs C2 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85) | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.85) 97% 77.1% RD = 0.199 z=4.178” |
| e10 | T2 | T2 vs C2 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Similarity | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted Similarity 0.637 0.7 B = -0.0630 t(288) = -2.406” |
| e11 | T2 | T2 vs C2 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted Pairwise Similarity 0.411 0.495 B = -0.0838 t(288) = -4.780” |
| e12 | T2 | T2 vs C2 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on MST Distance | p. 6 ✗ “2a Repurpose old tennis racket and garden hose Web-search-assisted MST Distance 0.3272 0.2474 Difference = -0.0798” |
| e13 | T2 | T2 vs C3 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.80) | p. 6 ✓ “Human-only % Unique Ideas 92% 70% RD = -0.212 Z = -3.754 (T=.80) 95% Cl [-0.081, -0” |
| e14 | T2 | T2 vs C3 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.75) | p. 6 ✓ “Human-only % Unique Ideas (T=.75) 72.6% 53.1% RD = -0.195 Z = -2.789” |
| e15 | T2 | T2 vs C3 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.85) | p. 6 ✓ “Human-only % Unique Ideas (T=.85) 97.9% 77.1% RD = -0.208 z= -4.339” |
| e16 | T2 | T2 vs C3 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on Similarity | p. 6 ✓ “Human-only Similarity 0.671 0.7 B = -0.0290 t(288) = -1.092” |
| e17 | T2 | T2 vs C3 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on Pairwise Similarity | p. 6 ✓ “Human-only Pairwise Similarity 0.455 0.495 B = -0.0394 t(288) = -2.216” |
| e18 | T2 | T2 vs C3 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2a, ChatGPT-assisted versus Human-only on MST Distance | p. 6 ✓ “Human-only MST Distance 0.3129 0.2474 Difference = -0.0655” |
| e19 | T2 | T2 vs C2 | o7 | full sample |  | ai_vs_no_ai |  |  | In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Ideas including the word 'sprinkler' | p. 1 ✓ “20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” |
| e20 | T2 | T2 vs C3 | o7 | full sample |  | ai_vs_no_ai |  |  | In Experiment 2a, ChatGPT-assisted versus Human-only on Ideas including the word 'sprinkler' | p. 1 ✓ “20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” |
| e21 | T3 | T3 vs C4 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.80) | p. 6 ✓ “Human-only % Unique Ideas (T=.80) 100% 41.2% RD = -0.588 z= -9.075 p < 0.001” |
| e22 | T3 | T3 vs C4 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.75) | p. 6 ✓ “Human-only % Unique Ideas (T=.75) 88.8% 16.7% RD = -0.721 z= -10.204 p < 0.001” |
| e23 | T3 | T3 vs C4 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.85) | p. 6 ✓ “Human-only % Unique Ideas (T=.85) 100% 71.6% RD = -0.284 z= -5.709” |
| e24 | T3 | T3 vs C4 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus Human-only on Similarity | p. 6 ✓ “and an unused Similarity 0.660 0.796 B = -0.1356 t(297) = -11.500” |
| e25 | T3 | T3 vs C4 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus Human-only on Pairwise Similarity | p. 6 ✓ “[-0.159, -0.112], p< 0.001 Pairwise Similarity 0.442 0.637 B = -0.1956 t(297) = -23.045” |
| e26 | T3 | T3 vs C4 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus Human-only on MST Distance | p. 6 ✓ “Human-only MST Distance 0.3484 0.1761 Difference = -0.1723” |
| e27 | T3 | T3 vs C5 | o1 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1, Figure 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.80) | p. 6 ✓ “GPT-only % Unique Ideas 6% 41.2% RD = 0.352 z=5.873 (T=.80) 95% Cl (0.222, 0” |
| e28 | T3 | T3 vs C5 | o2 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.75) | p. 6 ✓ “GPT-only % Unique Ideas (T=.75) 4% 16.7% RD = 0.127 z=2.949 p = 0.010” |
| e29 | T3 | T3 vs C5 | o3 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.85) | p. 6 ✓ “GPT-only % Unique Ideas (T=.85) 24% 71.6% RD = 0.476 Z=6.766” |
| e30 | T3 | T3 vs C5 | o4 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on Similarity | p. 6 ✓ “p< 0,001 Similarity 0.869 0.796 B = 0.0725 (297) = 6.179” |
| e31 | T3 | T3 vs C5 | o5 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on Pairwise Similarity | p. 6 ✓ “p< 0.001 Pairwise Similarity 0.757 0.637 B = 0.1196 (297) = 14.171” |
| e32 | T3 | T3 vs C5 | o6 | full sample |  | human_ai_vs_ai |  | Supplementary Table 1 | In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on MST Distance | p. 6 ✓ “p< 0.001 MST Distance 0.1193 0.1761 Difference = 0.0568” |
| e33 | T4 | T4 vs C6 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80) | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted % Unique Ideas (T=.80) 100% 88% RD = -0.116 Z = -3.486” |
| e34 | T4 | T4 vs C6 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75) | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted % Unique Ideas (T=.75) 100% 76.8% RD = -0.232” |
| e35 | T4 | T4 vs C6 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85) | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted % Unique Ideas (T=.85) 100% 95.8% RD = -0.042 Z = -2.063” |
| e36 | T4 | T4 vs C6 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on Similarity | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted Similarity 0.608 0.645 B = -0.0373 t(192) = -2.096” |
| e37 | T4 | T4 vs C6 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted Pairwise Similarity 0.376 0.422 B = -0.0466 t(192) = -4.152” |
| e38 | T4 | T4 vs C6 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 3, ChatGPT-assisted versus Websearch-assisted on MST Distance | p. 7 ✓ “3 Creative design for a dining table Web-search-assisted MST Distance 0.4019 0.3319 Difference = -0.0700” |
| e39 | T5 | T5 vs C7 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.80) | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) % Unique Ideas (T=.80) 100% 94% RD = -0.064” |
| e40 | T5 | T5 vs C7 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.75) | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) % Unique Ideas (T=.75)” |
| e41 | T5 | T5 vs C7 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.85) | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) % Unique Ideas (T=.85) 100% 97.3% RD = -0.027” |
| e42 | T5 | T5 vs C7 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on Similarity | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) Similarity 0.447 0.524” |
| e43 | T5 | T5 vs C7 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on Pairwise Similarity | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) Pairwise Similarity 0.208 0.281” |
| e44 | T5 | T5 vs C7 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (low) versus Websearch (low) on MST Distance | p. 7 ✓ “4 Creative gift for a teenage girl Web-search-assisted (low) compared with GPT (low) MST Distance 0.5014 0.4059 Difference = -0.0954” |
| e45 | T5 | T6 vs C8 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.80) | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) % Unique Ideas (T=.80) 99% 93% RD = -0.059” |
| e46 | T5 | T6 vs C8 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.75) | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) % Unique Ideas (T=.75) 96.5% 88.6% RD = -0.079” |
| e47 | T5 | T6 vs C8 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.85) | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) % Unique Ideas (T=.85) 99.1% 97.7% RD = -0.014 Z = -0.813” |
| e48 | T5 | T6 vs C8 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on Similarity | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) Similarity 0.464 0.526 B = -0.0625 t(396) = -2.816” |
| e49 | T5 | T6 vs C8 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on Pairwise Similarity | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) Pairwise Similarity 0.221 0.284 B = -0.0629 t(396) = -5.628” |
| e50 | T5 | T6 vs C8 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 4, ChatGPT (high) versus Websearch (high) on MST Distance | p. 7 ✓ “Web-search-assisted (high) compared with GPT (high) MST Distance 0.4856 0.4155 Difference = -0.0701 p = 0.007” |
| e51 | T6 | T7 vs C9 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.80) | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.80) 98% 59% RD = -0.387” |
| e52 | T6 | T7 vs C9 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.75) | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.75)” |
| e53 | T6 | T7 vs C9 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.85) | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) % Unique Ideas (T=.85)” |
| e54 | T6 | T7 vs C9 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on Similarity | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) Similarity 0.576 0.730 B = -0.1546 t(379) = -6.207” |
| e55 | T6 | T7 vs C9 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on Pairwise Similarity | p. 7 ✓ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) Pairwise Similarity 0.338 0.537 B = -0.1991 t(379) = -11.938” |
| e56 | T6 | T7 vs C9 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on MST Distance | p. 8 ✗ “5 Repurpose an old flashlight and a can of [??] hair spray (base empathy) compared with GPT (base empathy) MST Distance 0.3878 0.245 Difference = -0.1428” |
| e57 | T6 | T8 vs C10 | o1 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1, Figure 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.80) | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) % Unique Ideas (T=.80) 98% 63% RD = -0.346” |
| e58 | T6 | T8 vs C10 | o2 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.75) | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) % Unique Ideas (T=.75) 91.4% 50% RD = -0.414” |
| e59 | T6 | T8 vs C10 | o3 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.85) | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) % Unique Ideas (T=.85) 97.5% 83.3% RD = -0.142 Z=-3.140” |
| e60 | T6 | T8 vs C10 | o4 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on Similarity | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) Similarity 0.620 0.705 B = -0.0852 t(379) = -3.351” |
| e61 | T6 | T8 vs C10 | o5 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on Pairwise Similarity | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) Pairwise Similarity 0.391 0.502 B = -0.1102 t(379) = -6.478” |
| e62 | T6 | T8 vs C10 | o6 | full sample |  | ai_vs_no_ai |  | Supplementary Table 1 | In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on MST Distance | p. 8 ✓ “Web-search-assisted (high empathy) compared with GPT (high empathy) MST Distance 0.3648 0.2526 Difference = -0.1121” |

## b. The exhibits as printed

### Supplementary Table 1 (p. 5) — Supplementary Table 1 shows the results for all four different metrics across all five experiments.

Cells found on the page: 60/60 (table_cells).

| Study | Domain | Comparison Group | Metric | Comparison Group Diversity | GPT-aided Diversity | Effect Size | Statistics |
|---|---|---|---|---|---|---|---|
| 1 | Use of paper clips, water bottles, and paper bags | Web-search-assisted | % Unique Ideas (T=.80) | 96% | 74% | RD = -0.224 | Z=-4.926 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.315, -0.133] | p<0.001 |
|  |  |  | % Unique Ideas (T=.75) | 76.9% | 57.3% | RD = -0.196 | z= -3.198 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.316, -0.077] | p= 0,001 |
|  |  |  | % Unique Ideas (T=.85) | 98.5% | 93.2% | RD = -0.053 | Z = -2,068 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.106, 0.000] | p = 0.039 |
|  |  |  | Similarity | 0.639 | 0.648 | B = -0.0094 | t(231) = -0.363 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.061, 0.042] | p=0.717 |
|  |  |  | Pairwise Similarity | 0.412 | 0.425 | B = -0.0129 | t(231) = -0.766 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.046, 0.020] | p= 0.445 |
|  |  |  | MST Distance | 0.3126 | 0.3041 | Difference = -0.0084 | p=0.681 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.0533, 0.0193] |  |
| 2a | Repurpose old tennis racket and garden hose | Web-search-assisted | % Unique Ideas (T=.80) | 91% | 70% | RD = -0.218 | Z = -3.809 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.349, -0.087] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 75% | 53.1% | RD = 0.219 | z= 3,195 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [0.059, 0.379] | p = 0.004 |
|  |  |  | % Unique Ideas (T=.85) | 97% | 77.1% | RD = 0.199 | z=4.178 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [0.089, 0.310] | p< 0.001 |
|  |  |  | Similarity | 0.637 | 07 | B = -0.0630 | 1(288) = -2.406 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.115, -0.011] | p=0.017 |
|  |  |  | Pairwise Similarity | 0.411 | 0.495 | B = -0.0838 | t(288) = -4.780 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.118, -0.049] | p< 0.001 |
|  |  |  | MST Distance | 0.3272 | 0.2474 | Difference = -0.0798 | p<0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.0395, -0.1225] |  |
|  |  | Human-only | % Unique Ideas (T=.80) | 92% | 70% | RD = -0.212 | Z = -3.754 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.081, -0.344] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 72.6% | 53.1% | RD = -0.195 | Z = -2.789 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.359, -0.031] | p=0.016 |
|  |  |  | % Unique Ideas (T=.85) | 97.9% | 77.1% | RD = -0.208 | z= -4.339 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.317, -0.100] | p<0.001 |
|  |  |  | Similarity | 0.671 | 0.7 | B = -0.0290 | t(288) = -1.092 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.081, 0.023] | p=0.276 |
|  |  |  | Pairwise Similarity | 0.455 | 0.495 | B = -0.0394 | t(288) = -2.216 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.074, -0.004] | p= 0.027 |
|  |  |  | MST Distance | 0.3129 | 0.2474 | Difference = -0.0655 | p< 0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1033, -0.0270] |  |
| 2b | Create a toy for a 7-year-old child using a paper bag, a leftover construction brick and an unused fan | Human-only | % Unique Ideas (T=.80) | 100% | 41.2% | RD = -0.588 | z= -9.075 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.705, -0.472] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 88.8% | 16.7% | RD = -0.721 | z= -10.204 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.838, -0.604] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.85) | 100% | 71.6% | RD = -0.284 | z= -5.709 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.391, -0.177] | p< 0.001 |
|  |  |  | Similarity | 0.660 | 0.796 | B = -0.1356 | t(297) = -11.500 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.159, -0.112] | p< 0.001 |
|  |  |  | Pairwise Similarity | 0.442 | 0.637 | B = -0.1956 | t(297) = -23.045 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.212, -0.179] | p< 0.001 |
|  |  |  | MST Distance | 0.3484 | 0.1761 | Difference = -0.1723 | p<0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.2064, -0.1372] |  |
|  |  | GPT-only | % Unique Ideas (T=.80) | 6% | 41.2% | RD = 0.352 | z=5.873 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [0.222, 0.482] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 4% | 16.7% | RD = 0.127 | Z=2.949 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [0.027, 0.227] | p =0.010 |
|  |  |  | % Unique Ideas (T=.85) | 24% | 71.6% | RD = 0.476 | Z=6.766 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [0.328, 0.624] | p< 0,001 |
|  |  |  | Similarity | 0.869 | 0.796 | B = 0.0725 | t(297) = 6.179 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [0.049, 0.096] | p< 0.001 |
|  |  |  | Pairwise Similarity | 0.757 | 0.637 | B = 0.1196 | t(297) = 14.171 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [0.103, 0.136] | p< 0.001 |
|  |  |  | MST Distance | 0.1193 | 0.1761 | Difference = 0.0568 | p< 0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [0.0386, 0.0757] |  |
| 3 | Creative design for a dining table | Web-search-assisted | % Unique Ideas (T=.80) | 100% | 88% | RD = -0.116 | Z = -3.486 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.180, -0.051] | p<0.001 |
|  |  |  | % Unique Ideas (T=.75) | 100% | 76.8% | RD = -0.232 | z= -5.085 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.316, -0.147] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.85) | 100% | 95.8% | RD = -0.042 | Z = -2.063 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.082, -0.002] | p = 0.039 |
|  |  |  | Similarity | 0.608 | 0.645 | B = -0.0373 | t(192) = -2.096 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.072, -0.002] | p = 0.037 |
|  |  |  | Pairwise Similarity | 0.376 | 0.422 | B = -0.0466 | t(192) = -4.152 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.069, -0.024] | p< 0.001 |
|  |  |  | MST Distance | 0.4019 | 0.3319 | Difference = -0.0700 | p<0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1101, -0.0335] |  |
| 4 | Creative gift for a teenage girl | Web-search-assisted (low) compared with GPT (low) | % Unique Ideas (T=.80) | 100% | 94% | RD = -0.064 | Z=-2,409 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.125, -0.002] | p = 0.096 |
|  |  |  | % Unique Ideas (T=.75) | 95.5% | 88.2% | RD = -0.073 | z=-1.815 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.173, 0.027] | p=0.417 |
|  |  |  | % Unique Ideas (T=.85) | 100% | 97.3% | RD = -0.027 | z=-1.561 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.068, 0.014] | p=0.711 |
|  |  |  | Similarity | 0.447 | 0.524 | B = -0.0768 | t(396) = -2.816 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.121, -0.033] | p = 0.005 |
|  |  |  | Pairwise Similarity | 0.208 | 0.281 | B = -0.0597 | t(396) = -3.433 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.080, -0.039] | p= 0.001 |
|  |  |  | MST Distance | 0.5014 | 0.4059 | Difference = -0.0954 | p<0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1309, -0.0362] |  |
|  |  | Web-search-assisted (high) compared with GPT (high) | % Unique Ideas (T=.80) | 99% | 93% | RD = -0.059 | Z = -2.289 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl --0.134, 0.015] | p=0.132 |
|  |  |  | % Unique Ideas (T=.75) | 96.5% | 88.6% | RD = -0.079 | Z = -2.180 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.179, 0.022] | p=0.176 |
|  |  |  | % Unique Ideas (T=.85) | 99.1% | 97.7% | RD = -0.014 | Z = -0,.813 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.062, 0.034] | p= 1.000 |
|  |  |  | Similarity | 0.464 | 0.526 | B = -0.0625 | t(396) = -2.816 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.106, -0.019] | p = 0.005 |
|  |  |  | Pairwise Similarity | 0.221 | 0.284 | B = -0.0629 | t(396) = -5.628 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.085, -0.041] | p< 0.001 |
|  |  |  | MST Distance | 0.4856 | 0.4155 | Difference = -0.0701 | p = 0.007 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1280, -0.0383] |  |
| 5 | Repurpose an old flashlight and a can of [??] hair spray | Web-search-assisted (base empathy) compared with GPT (base empathy) | % Unique Ideas (T=.80) | 98% | 59% | RD = -0.387 | Z = -6.364 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl -0.520, -0.254], | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 94.4% | 39% | RD = -0.553 | Z = -8.022 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.694, -0.412] | p<0,001 |
|  |  |  | % Unique Ideas (T=.85) | 100% | 77.1% | RD = -0.229 | z=-4.818 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.337, -0.120] | p< 0,001 |
|  |  |  | Similarity | 0.576 | 0.730 | B = -0.1546 | t(379) = -6.207 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.204, -0.106] | p< 0.001 |
|  |  |  | Pairwise Similarity | 0.338 | 0.537 | B = -0.1991 | t(379) = -11.938 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.232, -0.166] | p<0.001 |
|  |  |  | MST Distance | 0.3878 | 0.245 | Difference = -0.1428 | p< 0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1832, -0.0917] |  |
|  |  | Web-search-assisted (high empathy) compared with GPT (high empathy) | % Unique Ideas (T=.80) | 98% | 63% | RD = -0.346 | z=-5.657 |
|  |  |  | % Unique Ideas (T=.80) (SE) |  |  | 95% Cl [-0.476, -0.215] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.75) | 91.4% | 50% | RD = -0.414 | Z=-6.018 |
|  |  |  | % Unique Ideas (T=.75) (SE) |  |  | 95% Cl [-0.565, -0.262] | p< 0.001 |
|  |  |  | % Unique Ideas (T=.85) | 97.5% | 83.3% | RD = -0.142 | Z=-3.140 |
|  |  |  | % Unique Ideas (T=.85) (SE) |  |  | 95% Cl [-0.247, -0.037] | p=0.010 |
|  |  |  | Similarity | 0.620 | 0.705 | B = -0.0852 | t(379) = -3.351 |
|  |  |  | Similarity (SE) |  |  | 95% Cl [-0.135, -0.035] | p= 0.001 |
|  |  |  | Pairwise Similarity | 0.391 | 0.502 | B = -0.1102 | t(379) = -6.478 |
|  |  |  | Pairwise Similarity (SE) |  |  | 95% Cl [-0.144, -0.077] | p< 0.001 |
|  |  |  | MST Distance | 0.3648 | 0.2526 | Difference = -0.1121 | p<0.001 |
|  |  |  | MST Distance (SE) |  |  | 95% Cl [-0.1446, -0.0599] |  |

### Figure 1 (p. 3) — Figure 1: Comparison of diversity of ideas from all experiments using the percentage of unique ideas (threshold 0.8)

Bar charts displaying the proportion of unique ideas across six sub-experiments for different groups.

### Numbers stated in the text

- p. 1 ✓ “Each participant submitted one idea, which external evaluators rated on multiple creativity dimensions, including innovativeness and usefulness.” — Number of ideas submitted per participant
- p. 1 ✓ “Indeed, in Lee and Chung’s experiment 2A, 20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” — Frequency of the word sprinkler in ideas by condition
- p. 2 ✓ “For illustration, set 1 in the example above has 100% unique idea concepts, whereas set 2 has only 33% unique idea concepts (one concept, sprinklers, divided by three ideas).” — Percentage of unique concepts in hypothetical idea sets
- p. 2 ✓ “These scores range from -1 to 1, where 1 indicates perfect similarity, 0 indicates no relationship, and -1 indicates perfect opposition (in practice, negative scores are rare).” — Range of cosine similarity scores
- p. 2 ✓ “Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].” — Similarity threshold for overlapping ideas
- p. 2 ✓ “To ensure that our conclusions do not depend on the use of this specific diversity operationalization, we report supplementary analyses using different thresholds (0.75 and 0.85), as well as alternative metrics, namely aggregated comparisons of similarity scores, pairwise comparisons of similarity scores, and mean edge distance in minimum spanning trees (MST) [10, 11] (see supplemental materials).” — Alternative similarity thresholds for robustness
- p. 2 ✓ “In our primary analysis using the percentage of unique idea concepts, Al-aided idea sets are less diverse than non-Al aided idea sets in all five experiments, and the difference is statistically significant in four out of five comparisons (the non-significant result, in experiment 4, is likely due to ceiling effects).” — Proportion of experiments with significant diversity differences
- p. 2 ✓ “Likewise, our analyses using alternative diversity metrics find that the diversity of GPT-aided idea sets is lower than the diversity of the comparison sets using all metrics across experiments, where 37 out of the 45 comparisons yield statistically significant effects (see Supplementary Table 1 for more details).” — Proportion of significant comparisons using alternative metrics
- p. 2 ✓ “In the extreme case of study 2b (suggesting a toy for a 7-year-old child using a brick and a fan) only 6% of the Al-generated ideas (ChatGPT-only) were unique compared to 100% of human ideas.” — Percentage of unique ideas in study 2b
- p. 2 ✓ “That is, almost all Al-generated ideas overlap with other ideas (nine of them even have the same name, “Build-a-Breeze Castle”).” — Number of identical idea names in study 2b
- p. 5 ✓ “We replicated our main findings using three additional established measures of idea diversity:” — Number of additional metrics used
- p. 5 ✓ “A mean edge distance (weight) closer to 1 suggests high diversity, while a distance near 0 implies high similarity [10, 11].” — Meaning of MST distance bounds

## c. The estimates mapped to the estimands

### e1 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1 | main | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 96 |  |  | 74 |  |  | -0.224 | -0.224 | mean_difference | percentage_points |  | [-0.315, -0.133] |  | <0.001 | Z=-4.926 |  | p. 5 ✓ “\| 1 \| Use of paper clips, water bottles, and paper bags \| Web-search-assisted \| % Unique Ideas (T=.80) \| 96% \| 74% \| RD = -0.224 \| Z=-4.926 \|” |  |

*Why est_e1 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e2 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2 | main | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 76.9 |  |  | 57.3 |  |  | -0.196 | -0.196 | mean_difference | percentage_points |  | [-0.316, -0.077] | 0.001 |  | z= -3.198 |  | p. 5 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 76.9% \| 57.3% \| RD = -0.196 \| z= -3.198 \|” |  |

*Why est_e2 is the main estimate:* Supplementary analyses using different thresholds

### e3 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3 | main | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 98.5 |  |  | 93.2 |  |  | -0.053 | -0.053 | mean_difference | percentage_points |  | [-0.106, 0.0] | 0.039 |  | Z = -2,068 |  | p. 5 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 98.5% \| 93.2% \| RD = -0.053 \| Z = -2,068 \|” |  |

*Why est_e3 is the main estimate:* Supplementary analyses using different thresholds

### e4 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4 | main | Supplementary Table 1, panel 1, col Effect Size, row Similarity | Regression coefficient |  | 0.639 |  |  | 0.648 |  |  | -0.0094 | -0.0094 | regression_coefficient | score |  | [-0.061, 0.042] | 0.717 |  | t(231) = -0.363 |  | p. 5 ✓ “\|  \|  \|  \| Similarity \| 0.639 \| 0.648 \| B = -0.0094 \| t(231) = -0.363 \|” |  |

*Why est_e4 is the main estimate:* Alternative metrics

### e5 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5 | main | Supplementary Table 1, panel 1, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.412 |  |  | 0.425 |  |  | -0.0129 | -0.0129 | regression_coefficient | score |  | [-0.046, 0.02] | 0.445 |  | t(231) = -0.766 |  | p. 5 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.412 \| 0.425 \| B = -0.0129 \| t(231) = -0.766 \|” |  |

*Why est_e5 is the main estimate:* Alternative metrics

### e6 — In Experiment 1, ChatGPT-assisted versus Websearch-assisted on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6 | main | Supplementary Table 1, panel 1, col Effect Size, row MST Distance | Raw difference |  | 0.3126 |  |  | 0.3041 |  |  | -0.0084 | -0.0084 | mean_difference | distance |  | [-0.0533, 0.0193] | 0.681 |  |  |  | p. 5 ✓ “\|  \|  \|  \| MST Distance \| 0.3126 \| 0.3041 \| Difference = -0.0084 \| p=0.681 \|” |  |

*Why est_e6 is the main estimate:* Alternative metrics

### e7 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 91.0 |  |  | 70.0 |  |  | -0.218 | -0.218 | mean_difference | percentage_points |  | [-0.349, -0.087] |  | < 0.001 | Z = -3.809 |  | p. 5 ✗ “\| 2a \| Repurpose old tennis racket and garden hose \| Web-search-assisted \| % Unique Ideas (T=.80) \| 91% \| 70% \| RD = -0.218 \| Z = -3.809 \|” |  |

*Why est_e7 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e8 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 75.0 |  |  | 53.1 |  |  | 0.219 | 0.219 | mean_difference | percentage_points |  | [0.059, 0.379] | 0.004 |  | z= 3,195 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 75% \| 53.1% \| RD = 0.219 \| z= 3,195 \|” |  |

*Why est_e8 is the main estimate:* Supplementary analyses using different thresholds

### e9 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 97.0 |  |  | 77.1 |  |  | 0.199 | 0.199 | mean_difference | percentage_points |  | [0.089, 0.31] |  | < 0.001 | z=4.178 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 97% \| 77.1% \| RD = 0.199 \| z=4.178 \|” |  |

*Why est_e9 is the main estimate:* Supplementary analyses using different thresholds

### e10 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10 | main | Supplementary Table 1, panel 2a, col Effect Size, row Similarity | Regression coefficient |  | 0.637 |  |  | 7.0 |  |  | -0.0630 | -0.063 | regression_coefficient | score |  | [-0.115, -0.011] | 0.017 |  | 1(288) = -2.406 |  | p. 6 ✓ “\|  \|  \|  \| Similarity \| 0.637 \| 07 \| B = -0.0630 \| 1(288) = -2.406 \|” |  |

*Why est_e10 is the main estimate:* Alternative metrics

### e11 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11 | main | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.411 |  |  | 0.495 |  |  | -0.0838 | -0.0838 | regression_coefficient | score |  | [-0.118, -0.049] |  | < 0.001 | t(288) = -4.780 |  | p. 6 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.411 \| 0.495 \| B = -0.0838 \| t(288) = -4.780 \|” |  |

*Why est_e11 is the main estimate:* Alternative metrics

### e12 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12 | main | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance | Raw difference |  | 0.3272 |  |  | 0.2474 |  |  | -0.0798 | -0.0798 | mean_difference | distance |  | [-0.0395, -0.1225] |  | <0.001 |  |  | p. 6 ✓ “\|  \|  \|  \| MST Distance \| 0.3272 \| 0.2474 \| Difference = -0.0798 \| p<0.001 \|” |  |

*Why est_e12 is the main estimate:* Alternative metrics

### e13 — In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 92.0 |  |  | 70.0 |  |  | -0.212 | -0.212 | mean_difference | percentage_points |  | [-0.081, -0.344] |  | < 0.001 | Z = -3.754 |  | p. 6 ✓ “\|  \|  \| Human-only \| % Unique Ideas (T=.80) \| 92% \| 70% \| RD = -0.212 \| Z = -3.754 \|” |  |

*Why est_e13 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e14 — In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 72.6 |  |  | 53.1 |  |  | -0.195 | -0.195 | mean_difference | percentage_points |  | [-0.359, -0.031] | 0.016 |  | Z = -2.789 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 72.6% \| 53.1% \| RD = -0.195 \| Z = -2.789 \|” |  |

*Why est_e14 is the main estimate:* Supplementary analyses using different thresholds

### e15 — In Experiment 2a, ChatGPT-assisted versus Human-only on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15 | main | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 97.9 |  |  | 77.1 |  |  | -0.208 | -0.208 | mean_difference | percentage_points |  | [-0.317, -0.1] |  | <0.001 | z= -4.339 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 97.9% \| 77.1% \| RD = -0.208 \| z= -4.339 \|” |  |

*Why est_e15 is the main estimate:* Supplementary analyses using different thresholds

### e16 — In Experiment 2a, ChatGPT-assisted versus Human-only on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16 | main | Supplementary Table 1, panel 2a, col Effect Size, row Similarity | Regression coefficient |  | 0.671 |  |  | 0.7 |  |  | -0.0290 | -0.029 | regression_coefficient | score |  | [-0.081, 0.023] | 0.276 |  | t(288) = -1.092 |  | p. 6 ✓ “\|  \|  \|  \| Similarity \| 0.671 \| 0.7 \| B = -0.0290 \| t(288) = -1.092 \|” |  |

*Why est_e16 is the main estimate:* Alternative metrics

### e17 — In Experiment 2a, ChatGPT-assisted versus Human-only on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17 | main | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.455 |  |  | 0.495 |  |  | -0.0394 | -0.0394 | regression_coefficient | score |  | [-0.074, -0.004] | 0.027 |  | t(288) = -2.216 |  | p. 6 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.455 \| 0.495 \| B = -0.0394 \| t(288) = -2.216 \|” |  |

*Why est_e17 is the main estimate:* Alternative metrics

### e18 — In Experiment 2a, ChatGPT-assisted versus Human-only on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e18 | main | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance | Raw difference |  | 0.3129 |  |  | 0.2474 |  |  | -0.0655 | -0.0655 | mean_difference | distance |  | [-0.1033, -0.027] |  | < 0.001 |  |  | p. 6 ✓ “\|  \|  \|  \| MST Distance \| 0.3129 \| 0.2474 \| Difference = -0.0655 \| p< 0.001 \|” |  |

*Why est_e18 is the main estimate:* Alternative metrics

### e19 — In Experiment 2a, ChatGPT-assisted versus Websearch-assisted on Ideas including the word 'sprinkler'

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19 | main | text | Descriptive comparison |  | 7.0 |  | 96 | 20.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 1 ✓ “Indeed, in Lee and Chung’s experiment 2A, 20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” |  |

*Why est_e19 is the main estimate:* Only estimate of this estimand.

### e20 — In Experiment 2a, ChatGPT-assisted versus Human-only on Ideas including the word 'sprinkler'

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20 | main | text | Descriptive comparison |  | 12.0 |  | 96 | 20.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 1 ✓ “Indeed, in Lee and Chung’s experiment 2A, 20 out of 96 ChatGPT-aided ideas included the word sprinkler, as opposed to only seven in the web-search-aided condition and 12 in the human-only condition.” |  |

*Why est_e20 is the main estimate:* Only estimate of this estimand.

### e21 — In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 41.2 |  |  | -0.588 | -0.588 | mean_difference | percentage_points |  | [-0.705, -0.472] |  | < 0.001 | z= -9.075 |  | p. 6 ✓ “\| 2b \| Create a toy for a 7-year-old child using a paper bag, a leftover construction brick and an unused fan \| Human-only \| % Unique Ideas (T=.80) \| 100% \| 41.2% \| RD = -0.588 \| z= -9.075 \|” |  |

*Why est_e21 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e22 — In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 88.8 |  |  | 16.7 |  |  | -0.721 | -0.721 | mean_difference | percentage_points |  | [-0.838, -0.604] |  | < 0.001 | z= -10.204 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 88.8% \| 16.7% \| RD = -0.721 \| z= -10.204 \|” |  |

*Why est_e22 is the main estimate:* Supplementary analyses using different thresholds

### e23 — In Experiment 2b, ChatGPT-Human versus Human-only on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 71.6 |  |  | -0.284 | -0.284 | mean_difference | percentage_points |  | [-0.391, -0.177] |  | < 0.001 | z= -5.709 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 100% \| 71.6% \| RD = -0.284 \| z= -5.709 \|” |  |

*Why est_e23 is the main estimate:* Supplementary analyses using different thresholds

### e24 — In Experiment 2b, ChatGPT-Human versus Human-only on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24 | main | Supplementary Table 1, panel 2b, col Effect Size, row Similarity | Regression coefficient |  | 0.66 |  |  | 0.796 |  |  | -0.1356 | -0.1356 | regression_coefficient | score |  | [-0.159, -0.112] |  | < 0.001 | t(297) = -11.500 |  | p. 6 ✓ “\|  \|  \|  \| Similarity \| 0.660 \| 0.796 \| B = -0.1356 \| t(297) = -11.500 \|” |  |

*Why est_e24 is the main estimate:* Alternative metrics

### e25 — In Experiment 2b, ChatGPT-Human versus Human-only on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25 | main | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.442 |  |  | 0.637 |  |  | -0.1956 | -0.1956 | regression_coefficient | score |  | [-0.212, -0.179] |  | < 0.001 | t(297) = -23.045 |  | p. 6 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.442 \| 0.637 \| B = -0.1956 \| t(297) = -23.045 \|” |  |

*Why est_e25 is the main estimate:* Alternative metrics

### e26 — In Experiment 2b, ChatGPT-Human versus Human-only on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e26 | main | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance | Raw difference |  | 0.3484 |  |  | 0.1761 |  |  | -0.1723 | -0.1723 | mean_difference | distance |  | [-0.2064, -0.1372] |  | <0.001 |  |  | p. 6 ✓ “\|  \|  \|  \| MST Distance \| 0.3484 \| 0.1761 \| Difference = -0.1723 \| p<0.001 \|” |  |

*Why est_e26 is the main estimate:* Alternative metrics

### e27 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 6.0 |  |  | 41.2 |  |  | 0.352 | 0.352 | mean_difference | percentage_points |  | [0.222, 0.482] |  | < 0.001 | z=5.873 |  | p. 6 ✓ “\|  \|  \| GPT-only \| % Unique Ideas (T=.80) \| 6% \| 41.2% \| RD = 0.352 \| z=5.873 \|” |  |

*Why est_e27 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e28 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 4.0 |  |  | 16.7 |  |  | 0.127 | 0.127 | mean_difference | percentage_points |  | [0.027, 0.227] | 0.01 |  | Z=2.949 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 4% \| 16.7% \| RD = 0.127 \| Z=2.949 \|” |  |

*Why est_e28 is the main estimate:* Supplementary analyses using different thresholds

### e29 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29 | main | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 24.0 |  |  | 71.6 |  |  | 0.476 | 0.476 | mean_difference | percentage_points |  | [0.328, 0.624] |  | < 0,001 | Z=6.766 |  | p. 6 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 24% \| 71.6% \| RD = 0.476 \| Z=6.766 \|” |  |

*Why est_e29 is the main estimate:* Supplementary analyses using different thresholds

### e30 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30 | main | Supplementary Table 1, panel 2b, col Effect Size, row Similarity | Regression coefficient |  | 0.869 |  |  | 0.796 |  |  | 0.0725 | 0.0725 | regression_coefficient | score |  | [0.049, 0.096] |  | < 0.001 | t(297) = 6.179 |  | p. 6 ✓ “\|  \|  \|  \| Similarity \| 0.869 \| 0.796 \| B = 0.0725 \| t(297) = 6.179 \|” |  |

*Why est_e30 is the main estimate:* Alternative metrics

### e31 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31 | main | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.757 |  |  | 0.637 |  |  | 0.1196 | 0.1196 | regression_coefficient | score |  | [0.103, 0.136] |  | < 0.001 | t(297) = 14.171 |  | p. 6 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.757 \| 0.637 \| B = 0.1196 \| t(297) = 14.171 \|” |  |

*Why est_e31 is the main estimate:* Alternative metrics

### e32 — In Experiment 2b, ChatGPT-Human versus ChatGPT-Only on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32 | main | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance | Raw difference |  | 0.1193 |  |  | 0.1761 |  |  | 0.0568 | 0.0568 | mean_difference | distance |  | [0.0386, 0.0757] |  | < 0.001 |  |  | p. 6 ✓ “\|  \|  \|  \| MST Distance \| 0.1193 \| 0.1761 \| Difference = 0.0568 \| p< 0.001 \|” |  |

*Why est_e32 is the main estimate:* Alternative metrics

### e33 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33 | main | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 88.0 |  |  | -0.116 | -0.116 | mean_difference | percentage_points |  | [-0.18, -0.051] |  | <0.001 | Z = -3.486 |  | p. 7 ✓ “\| 3 \| Creative design for a dining table \| Web-search-assisted \| % Unique Ideas (T=.80) \| 100% \| 88% \| RD = -0.116 \| Z = -3.486 \|” |  |

*Why est_e33 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e34 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34 | main | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 76.8 |  |  | -0.232 | -0.232 | mean_difference | percentage_points |  | [-0.316, -0.147] |  | < 0.001 | z= -5.085 |  | p. 7 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 100% \| 76.8% \| RD = -0.232 \| z= -5.085 \|” |  |

*Why est_e34 is the main estimate:* Supplementary analyses using different thresholds

### e35 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35 | main | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.85) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 95.8 |  |  | -0.042 | -0.042 | mean_difference | percentage_points |  | [-0.082, -0.002] | 0.039 |  | Z = -2.063 |  | p. 7 ✓ “\|  \|  \|  \| % Unique Ideas (T=.85) \| 100% \| 95.8% \| RD = -0.042 \| Z = -2.063 \|” |  |

*Why est_e35 is the main estimate:* Supplementary analyses using different thresholds

### e36 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e36 | main | Supplementary Table 1, panel 3, col Effect Size, row Similarity | Regression coefficient |  | 0.608 |  |  | 0.645 |  |  | -0.0373 | -0.0373 | regression_coefficient | score |  | [-0.072, -0.002] | 0.037 |  | t(192) = -2.096 |  | p. 7 ✓ “\|  \|  \|  \| Similarity \| 0.608 \| 0.645 \| B = -0.0373 \| t(192) = -2.096 \|” |  |

*Why est_e36 is the main estimate:* Alternative metrics

### e37 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37 | main | Supplementary Table 1, panel 3, col Effect Size, row Pairwise Similarity | Regression coefficient |  | 0.376 |  |  | 0.422 |  |  | -0.0466 | -0.0466 | regression_coefficient | score |  | [-0.069, -0.024] |  | < 0.001 | t(192) = -4.152 |  | p. 7 ✓ “\|  \|  \|  \| Pairwise Similarity \| 0.376 \| 0.422 \| B = -0.0466 \| t(192) = -4.152 \|” |  |

*Why est_e37 is the main estimate:* Alternative metrics

### e38 — In Experiment 3, ChatGPT-assisted versus Websearch-assisted on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38 | main | Supplementary Table 1, panel 3, col Effect Size, row MST Distance | Raw difference |  | 0.4019 |  |  | 0.3319 |  |  | -0.0700 | -0.07 | mean_difference | distance |  | [-0.1101, -0.0335] |  | <0.001 |  |  | p. 7 ✓ “\|  \|  \|  \| MST Distance \| 0.4019 \| 0.3319 \| Difference = -0.0700 \| p<0.001 \|” |  |

*Why est_e38 is the main estimate:* Alternative metrics

### e39 — In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) | Raw difference (means in percent, effect as proportion) |  | 100.0 |  |  | 94.0 |  |  | -0.064 | -0.064 | mean_difference | percentage_points |  | [-0.125, -0.002] | 0.096 |  | Z=-2,409 |  | p. 7 ✓ “\| 4 \| Creative gift for a teenage girl \| Web-search-assisted (low) compared with GPT (low) \| % Unique Ideas (T=.80) \| 100% \| 94% \| RD = -0.064 \| Z=-2,409 \|” |  |

*Why est_e39 is the main estimate:* Our main analysis defines two ideas as overlapping when their pairwise cosine similarity exceeds the threshold of 0.8 [2, 8].

### e40 — In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) | Raw difference (means in percent, effect as proportion) |  | 95.5 |  |  | 88.2 |  |  | -0.073 | -0.073 | mean_difference | percentage_points |  | [-0.173, 0.027] | 0.417 |  | z=-1.815 |  | p. 7 ✓ “\|  \|  \|  \| % Unique Ideas (T=.75) \| 95.5% \| 88.2% \| RD = -0.073 \| z=-1.815 \|” |  |

*Why est_e40 is the main estimate:* Supplementary analyses using different thresholds

### e41 — In Experiment 4, ChatGPT (low) versus Websearch (low) on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e41_1 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 100 |  |  | 97.3 |  |  | RD = -0.027 | -0.027 | mean_difference | proportion |  | [-0.068, 0.014] | 0.711 |  | z=-1.561 |  | p. 7 ✓ “Unique Ideas 100% 97.3% RD = -0.027 z=-1.561 (T=.85) 95% Cl [-0.068, 0.014] p=0.711” |  |

*Why e41_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e42 — In Experiment 4, ChatGPT (low) versus Websearch (low) on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e42_1 | main | Supplementary Table 1, panel 4, col Effect Size, row Similarity | Difference or coefficient on similarity score. |  | 0.447 |  |  | 0.524 |  |  | B = -0.0768 | -0.0768 | regression_coefficient | score |  | [-0.121, -0.033] | 0.005 |  | t(396) = -2.816 |  | p. 7 ✓ “Similarity 0.447 0.524 B = -0.0768 t(396) = -2.816 95% C\| [-0.121, -0.033] p = 0.005” |  |

*Why e42_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e43 — In Experiment 4, ChatGPT (low) versus Websearch (low) on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e43_1 | main | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity | Difference or coefficient on pairwise similarity score. |  | 0.208 |  |  | 0.281 |  |  | B = -0.0597 | -0.0597 | regression_coefficient | score |  | [-0.08, -0.039] | 0.001 |  | t(396) = -3.433 |  | p. 7 ✓ “Pairwise Similarity 0.208 0.281 B = -0.0597 t(396) = -3.433 95% Cl [-0.080, -0.039] p= 0.001” |  |

*Why e43_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e44 — In Experiment 4, ChatGPT (low) versus Websearch (low) on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e44_1 | main | Supplementary Table 1, panel 4, col Effect Size, row MST Distance | Difference of means on MST Distance. |  | 0.5014 |  |  | 0.4059 |  |  | Difference = -0.0954 | -0.0954 | mean_difference | score |  | [-0.1309, -0.0362] |  | p<0.001 |  |  | p. 7 ✓ “MST Distance 0.5014 0.4059 Difference = -0.0954 p<0.001 95% Cl [-0.1309, -0.0362” |  |

*Why e44_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e45 — In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e45_1 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 99 |  |  | 93 |  |  | RD = -0.059 | -0.059 | mean_difference | proportion |  | [-0.134, 0.015] | 0.132 |  | Z = -2.289 |  | p. 7 ✓ “Unique Ideas 99% 93% RD = -0.059 Z = -2.289 assisted (T=.80) 95% Cl --0.134, 0.015] p=0.132” |  |

*Why e45_1 is the main estimate:* The primary analysis uses the percentage of unique idea concepts with threshold 0.8.

### e46 — In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e46_1 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 96.5 |  |  | 88.6 |  |  | RD = -0.079 | -0.079 | mean_difference | proportion |  | [-0.179, 0.022] | 0.176 |  | Z = -2.180 |  | p. 7 ✓ “Unique Ideas 96.5% 88.6% RD = -0.079 Z = -2.180 with GPT (T=.75) 95% Cl [-0.179, 0.022] p=0.176” |  |

*Why e46_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e47 — In Experiment 4, ChatGPT (high) versus Websearch (high) on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e47_1 | main | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 99.1 |  |  | 97.7 |  |  | RD = -0.014 | -0.014 | mean_difference | proportion |  | [-0.062, 0.034] | 1.0 |  | Z = -0,.813 |  | p. 7 ✓ “Unique Ideas 99.1% 97.7% RD = -0.014 Z = -0,.813 (T=.85) 95% Cl [-0.062, 0.034] p= 1.000” |  |

*Why e47_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e48 — In Experiment 4, ChatGPT (high) versus Websearch (high) on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e48_1 | main | Supplementary Table 1, panel 4, col Effect Size, row Similarity | Difference or coefficient on similarity score. |  | 0.464 |  |  | 0.526 |  |  | B = -0.0625 | -0.0625 | regression_coefficient | score |  | [-0.106, -0.019] | 0.005 |  | t(396) = -2.816 |  | p. 7 ✓ “Similarity 0.464 0.526 B = -0.0625 (396) = -2.816 95% Cl [-0.106, -0.019], p = 0.005” |  |

*Why e48_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e49 — In Experiment 4, ChatGPT (high) versus Websearch (high) on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e49_1 | main | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity | Difference or coefficient on pairwise similarity score. |  | 0.221 |  |  | 0.284 |  |  | B = -0.0629 | -0.0629 | regression_coefficient | score |  | [-0.085, -0.041] |  | p< 0.001 | t(396) = -5.628 |  | p. 7 ✓ “Pairwise Similarity 0.221 0.284 B = -0.0629 t(396) = -5.628 95% Cl [-0.085, -0.041] p< 0.001” |  |

*Why e49_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e50 — In Experiment 4, ChatGPT (high) versus Websearch (high) on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e50_1 | main | Supplementary Table 1, panel 4, col Effect Size, row MST Distance | Difference of means on MST Distance. |  | 0.4856 |  |  | 0.4155 |  |  | Difference = -0.0701 | -0.0701 | mean_difference | score |  | [-0.128, -0.0383] | 0.007 |  |  |  | p. 7 ✓ “MST Distance 0.4856 0.4155 Difference = -0.0701 p = 0.007 95% Cl [-0.1280, -0.0383” |  |

*Why e50_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e51 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e51_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 98 |  |  | 59 |  |  | RD = -0.387 | -0.387 | mean_difference | proportion |  | [-0.52, -0.254] |  | p< 0.001 | Z = -6.364 |  | p. 7 ✓ “Unique Ideas 98% 59% RD = -0.387 Z = -6.364 an old assisted (T=.80) 95% Cl -0.520, -0.254], p< 0.001” |  |

*Why e51_1 is the main estimate:* The primary analysis uses the percentage of unique idea concepts with threshold 0.8.

### e52 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e52_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 94.4 |  |  | 39 |  |  | RD = -0.553 | -0.553 | mean_difference | proportion |  | [-0.694, -0.412] |  | p<0,001 | Z = -8.022 |  | p. 7 ✓ “Unique Ideas 94.4% 39% RD = -0.553 Z = -8.022 of [??] hair \| compared (T=.75) 95% Cl [-0.694, -0.412] p<0,001” |  |

*Why e52_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e53 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e53_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 100 |  |  | 77.1 |  |  | RD = -0.229 | -0.229 | mean_difference | proportion |  | [-0.337, -0.12] |  | p< 0,001 | z=-4.818 |  | p. 7 ✓ “Unique Ideas 100% 77.1% RD = -0.229 z=-4.818 empathy) (T=.85) 95% Cl [-0.337, -0.120] p< 0,001” |  |

*Why e53_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e54 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e54_1 | main | Supplementary Table 1, panel 5, col Effect Size, row Similarity | Difference or coefficient on similarity score. |  | 0.576 |  |  | 0.73 |  |  | B = -0.1546 | -0.1546 | regression_coefficient | score |  | [-0.204, -0.106] |  | p< 0.001 | t(379) = -6.207 |  | p. 7 ✓ “Similarity 0.576 0.730 B = -0.1546 (379) = -6.207 95% Cl [-0.204, -0.106] p< 0.001” |  |

*Why e54_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e55 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e55_1 | main | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity | Difference or coefficient on pairwise similarity score. |  | 0.338 |  |  | 0.537 |  |  | B = -0.1991 | -0.1991 | regression_coefficient | score |  | [-0.232, -0.166] |  | p<0.001 | t(379) = -11.938 |  | p. 7 ✓ “Pairwise Similarity 0.338 0.537 B = -0.1991 t(379) = -11.938 95% Cl [-0.232, -0.166] p<0.001” |  |

*Why e55_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e56 — In Experiment 5, ChatGPT (base empathy) versus Websearch (base empathy) on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e56_1 | main | Supplementary Table 1, panel 5, col Effect Size, row MST Distance | Difference of means on MST Distance. |  | 0.3878 |  |  | 0.245 |  |  | Difference = -0.1428 | -0.1428 | mean_difference | score |  | [-0.1832, -0.0917] |  | p< 0.001 |  |  | p. 8 ✓ “MST Distance 0.3878 0.245 Difference = -0.1428 p< 0.001 95% Cl [-0.1832, -0.0917” |  |

*Why e56_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e57 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.80)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e57_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 98 |  |  | 63 |  |  | RD = -0.346 | -0.346 | mean_difference | proportion |  | [-0.476, -0.215] |  | p< 0.001 | z=-5.657 |  | p. 8 ✓ “Unique Ideas 98% 63% RD = -0.346 z=-5.657 assisted (T=.80) 95% Cl [-0.476, -0.215] p< 0.001” |  |

*Why e57_1 is the main estimate:* The primary analysis uses the percentage of unique idea concepts with threshold 0.8.

### e58 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.75)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e58_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 91.4 |  |  | 50 |  |  | RD = -0.414 | -0.414 | mean_difference | proportion |  | [-0.565, -0.262] |  | p< 0.001 | Z=-6.018 |  | p. 8 ✓ “Unique Ideas 91.4% 50% RD = -0.414 Z=-6.018 compared (T=.75) 95% Cl [-0.565, -0.262] p< 0.001” |  |

*Why e58_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e59 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on % Unique Ideas (T=.85)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e59_1 | main | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) | Raw difference in proportions. Means are printed in percent, effect in proportions. |  | 97.5 |  |  | 83.3 |  |  | RD = -0.142 | -0.142 | mean_difference | proportion |  | [-0.247, -0.037] | 0.01 |  | Z=-3.140 |  | p. 8 ✓ “Unique Ideas 97.5% 83.3% RD = -0.142 Z=-3.140 empathy) (T=.85) 95% Cl [-0.247, -0.037] p=0.010” |  |

*Why e59_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e60 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e60_1 | main | Supplementary Table 1, panel 5, col Effect Size, row Similarity | Difference or coefficient on similarity score. |  | 0.62 |  |  | 0.705 |  |  | B = -0.0852 | -0.0852 | regression_coefficient | score |  | [-0.135, -0.035] | 0.001 |  | t(379) = -3.351 |  | p. 8 ✓ “Similarity 0.620 0.705 B = -0.0852 t(379) = -3.351 95% Cl [-0.135, -0.035] p= 0.001” |  |

*Why e60_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e61 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on Pairwise Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e61_1 | main | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity | Difference or coefficient on pairwise similarity score. |  | 0.391 |  |  | 0.502 |  |  | B = -0.1102 | -0.1102 | regression_coefficient | score |  | [-0.144, -0.077] |  | p< 0.001 | t(379) = -6.478 |  | p. 8 ✓ “Pairwise Similarity 0.391 0.502 B = -0.1102 t(379) = -6.478 95% Cl [-0.144, -0.077] p< 0.001” |  |

*Why e61_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

### e62 — In Experiment 5, ChatGPT (high empathy) versus Websearch (high empathy) on MST Distance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e62_1 | main | Supplementary Table 1, panel 5, col Effect Size, row MST Distance | Difference of means on MST Distance. |  | 0.3648 |  |  | 0.2526 |  |  | Difference = -0.1121 | -0.1121 | mean_difference | score |  | [-0.1446, -0.0599] |  | p<0.001 |  |  | p. 8 ✓ “MST Distance 0.3648 0.2526 Difference = -0.1121 p<0.001 95% Cl [-0.1446, -0.0599” |  |

*Why e62_1 is the main estimate:* Alternative metric to the main T=.80 threshold.

*Pass c was asked in 2 request(s) of 40, 22 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "other" [proposed: RCT] (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 1 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| preregistration_id | null |
| also_reported_in | "An empirical investigation of the impact of ChatGPT on creativity" (p. 4 ✓) |
| incentivized | "not_stated" (p. 1 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper re-analyzes data from an earlier experiment (Lee and Chung 2024). Overall sample size is not stated as a single total, only implicit via degrees of freedom in tables." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Experiment 1 — Brainstorming uses for paper clips, water bottles, and paper bags." |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✗) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Websearch-assisted" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Web search access" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT-assisted" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "ChatGPT assistance" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Experiment 2a — Repurposing an old tennis racket and garden hose." |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Websearch-assisted" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 6 ✗) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 6 ✗) |
| arm_description | "Web search access" (p. 6 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human-only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "No AI or web assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT-assisted" |
| is_baseline | false |
| control_type | null (p. 6 ✗) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 6 ✗) |
| arm_description | "ChatGPT assistance" (p. 6 ✗) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Experiment 2b — Creating a toy for a 7-year-old child using a paper bag, a leftover construction brick, and an unused fan." |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Human-only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "No AI assistance" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "ChatGPT-Only" |
| is_baseline | true |
| control_type | "ai_alone" (p. 6 ✓) |
| sample_population | "AI-generated ideas (ChatGPT-only)" (p. 2 ✓) |
| sample_population_type | "ai_alone" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "ChatGPT generating ideas without human" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "ai_only" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT-Human" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "ChatGPT assistance with human" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Experiment 3 — Generating a creative design for a dining table." |
| task_label | "thinking_creatively" (p. 7 ✗) |
| soc_major_group | "not_applicable" (p. 7 ✗) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Websearch-assisted" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Web search access" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT-assisted" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "ChatGPT assistance" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Experiment 4 — Generating a creative gift for a teenage girl under low or high constraints." |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✗) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Websearch (low)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Web search access with low constraints" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ChatGPT (low)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "ChatGPT assistance with low constraints" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Websearch (high)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Web search access with high constraints" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "ChatGPT (high)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "ChatGPT assistance with high constraints" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Experiment 5 — Repurposing an old flashlight and a can of hair spray under base or high empathy instructions." |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✗) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Websearch (base empathy)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Web search access with base empathy" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "ChatGPT (base empathy)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "ChatGPT assistance with base empathy" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 7 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Websearch (high empathy)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 8 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Web search access with high empathy" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "ChatGPT (high empathy)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "participants" (p. 1 ✓) |
| sample_population_type | "general_population" (p. 1 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "ChatGPT assistance with high empathy" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 8 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "required" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

6 task(s), 18 arm(s), 124 result row(s) (62 reference-arm rows, 124 marked main). Quotes found: 415/444.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 96 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.80) |
| T1 | T1 | C | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 74 |  | -0.224 |  | <0.001 | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.80) |
| T1 | C |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 76.9 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.75) |
| T1 | T1 | C | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 57.3 |  | -0.196 |  | 0.001 | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.75) |
| T1 | C |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 98.5 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.85) |
| T1 | T1 | C | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 93.2 |  | -0.053 |  | 0.039 | Supplementary Table 1, panel 1, col Effect Size, row % Unique Ideas (T=.85) |
| T1 | C |  | Similarity | full sample |  | reference | ✓ |  | 0.639 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row Similarity |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  | 0.648 |  | -0.0094 |  | 0.717 | Supplementary Table 1, panel 1, col Effect Size, row Similarity |
| T1 | C |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.412 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row Pairwise Similarity |
| T1 | T1 | C | Pairwise Similarity | full sample |  | main | ✓ |  | 0.425 |  | -0.0129 |  | 0.445 | Supplementary Table 1, panel 1, col Effect Size, row Pairwise Similarity |
| T1 | C |  | MST Distance | full sample |  | reference | ✓ |  | 0.3126 |  |  |  |  | Supplementary Table 1, panel 1, col Effect Size, row MST Distance |
| T1 | T1 | C | MST Distance | full sample |  | main | ✓ |  | 0.3041 |  | -0.0084 |  | 0.681 | Supplementary Table 1, panel 1, col Effect Size, row MST Distance |
| T2 | C2 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 91.0 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) |
| T2 | T2 | C2 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 70.0 |  | -0.218 |  | < 0.001 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) |
| T2 | C2 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 75.0 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) |
| T2 | T2 | C2 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 53.1 |  | 0.219 |  | 0.004 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) |
| T2 | C2 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 97.0 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) |
| T2 | T2 | C2 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 77.1 |  | 0.199 |  | < 0.001 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) |
| T2 | C2 |  | Similarity | full sample |  | reference | ✓ |  | 0.637 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row Similarity |
| T2 | T2 | C2 | Similarity | full sample |  | main | ✓ |  | 7.0 |  | -0.0630 |  | 0.017 | Supplementary Table 1, panel 2a, col Effect Size, row Similarity |
| T2 | C2 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.411 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity |
| T2 | T2 | C2 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.495 |  | -0.0838 |  | < 0.001 | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity |
| T2 | C2 |  | MST Distance | full sample |  | reference | ✓ |  | 0.3272 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance |
| T2 | T2 | C2 | MST Distance | full sample |  | main | ✓ |  | 0.2474 |  | -0.0798 |  | <0.001 | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance |
| T2 | C3 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 92.0 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) |
| T2 | T2 | C3 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 70.0 |  | -0.212 |  | < 0.001 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.80) |
| T2 | C3 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 72.6 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) |
| T2 | T2 | C3 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 53.1 |  | -0.195 |  | 0.016 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.75) |
| T2 | C3 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 97.9 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) |
| T2 | T2 | C3 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 77.1 |  | -0.208 |  | <0.001 | Supplementary Table 1, panel 2a, col Effect Size, row % Unique Ideas (T=.85) |
| T2 | C3 |  | Similarity | full sample |  | reference | ✓ |  | 0.671 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row Similarity |
| T2 | T2 | C3 | Similarity | full sample |  | main | ✓ |  | 0.7 |  | -0.0290 |  | 0.276 | Supplementary Table 1, panel 2a, col Effect Size, row Similarity |
| T2 | C3 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.455 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity |
| T2 | T2 | C3 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.495 |  | -0.0394 |  | 0.027 | Supplementary Table 1, panel 2a, col Effect Size, row Pairwise Similarity |
| T2 | C3 |  | MST Distance | full sample |  | reference | ✓ |  | 0.3129 |  |  |  |  | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance |
| T2 | T2 | C3 | MST Distance | full sample |  | main | ✓ |  | 0.2474 |  | -0.0655 |  | < 0.001 | Supplementary Table 1, panel 2a, col Effect Size, row MST Distance |
| T2 | C2 |  | Ideas including the word 'sprinkler' | full sample |  | reference | ✓ |  | 7.0 |  |  |  |  | text |
| T2 | T2 | C2 | Ideas including the word 'sprinkler' | full sample |  | main | ✓ | 96 | 20.0 |  |  |  |  | text |
| T2 | C3 |  | Ideas including the word 'sprinkler' | full sample |  | reference | ✓ |  | 12.0 |  |  |  |  | text |
| T2 | T2 | C3 | Ideas including the word 'sprinkler' | full sample |  | main | ✓ | 96 | 20.0 |  |  |  |  | text |
| T3 | C4 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) |
| T3 | T3 | C4 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 41.2 |  | -0.588 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) |
| T3 | C4 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 88.8 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) |
| T3 | T3 | C4 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 16.7 |  | -0.721 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) |
| T3 | C4 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) |
| T3 | T3 | C4 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 71.6 |  | -0.284 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) |
| T3 | C4 |  | Similarity | full sample |  | reference | ✓ |  | 0.66 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row Similarity |
| T3 | T3 | C4 | Similarity | full sample |  | main | ✓ |  | 0.796 |  | -0.1356 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row Similarity |
| T3 | C4 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.442 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity |
| T3 | T3 | C4 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.637 |  | -0.1956 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity |
| T3 | C4 |  | MST Distance | full sample |  | reference | ✓ |  | 0.3484 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance |
| T3 | T3 | C4 | MST Distance | full sample |  | main | ✓ |  | 0.1761 |  | -0.1723 |  | <0.001 | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance |
| T3 | C5 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 6.0 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) |
| T3 | T3 | C5 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 41.2 |  | 0.352 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.80) |
| T3 | C5 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 4.0 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) |
| T3 | T3 | C5 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 16.7 |  | 0.127 |  | 0.01 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.75) |
| T3 | C5 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 24.0 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) |
| T3 | T3 | C5 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 71.6 |  | 0.476 |  | < 0,001 | Supplementary Table 1, panel 2b, col Effect Size, row % Unique Ideas (T=.85) |
| T3 | C5 |  | Similarity | full sample |  | reference | ✓ |  | 0.869 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row Similarity |
| T3 | T3 | C5 | Similarity | full sample |  | main | ✓ |  | 0.796 |  | 0.0725 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row Similarity |
| T3 | C5 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.757 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity |
| T3 | T3 | C5 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.637 |  | 0.1196 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row Pairwise Similarity |
| T3 | C5 |  | MST Distance | full sample |  | reference | ✓ |  | 0.1193 |  |  |  |  | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance |
| T3 | T3 | C5 | MST Distance | full sample |  | main | ✓ |  | 0.1761 |  | 0.0568 |  | < 0.001 | Supplementary Table 1, panel 2b, col Effect Size, row MST Distance |
| T4 | C6 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.80) |
| T4 | T4 | C6 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 88.0 |  | -0.116 |  | <0.001 | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.80) |
| T4 | C6 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.75) |
| T4 | T4 | C6 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 76.8 |  | -0.232 |  | < 0.001 | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.75) |
| T4 | C6 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.85) |
| T4 | T4 | C6 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 95.8 |  | -0.042 |  | 0.039 | Supplementary Table 1, panel 3, col Effect Size, row % Unique Ideas (T=.85) |
| T4 | C6 |  | Similarity | full sample |  | reference | ✓ |  | 0.608 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row Similarity |
| T4 | T4 | C6 | Similarity | full sample |  | main | ✓ |  | 0.645 |  | -0.0373 |  | 0.037 | Supplementary Table 1, panel 3, col Effect Size, row Similarity |
| T4 | C6 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.376 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row Pairwise Similarity |
| T4 | T4 | C6 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.422 |  | -0.0466 |  | < 0.001 | Supplementary Table 1, panel 3, col Effect Size, row Pairwise Similarity |
| T4 | C6 |  | MST Distance | full sample |  | reference | ✓ |  | 0.4019 |  |  |  |  | Supplementary Table 1, panel 3, col Effect Size, row MST Distance |
| T4 | T4 | C6 | MST Distance | full sample |  | main | ✓ |  | 0.3319 |  | -0.0700 |  | <0.001 | Supplementary Table 1, panel 3, col Effect Size, row MST Distance |
| T5 | C7 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 100.0 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) |
| T5 | T5 | C7 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 94.0 |  | -0.064 |  | 0.096 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) |
| T5 | C7 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 95.5 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) |
| T5 | T5 | C7 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 88.2 |  | -0.073 |  | 0.417 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) |
| T5 | C7 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 100 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) |
| T5 | T5 | C7 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 97.3 |  | RD = -0.027 |  | 0.711 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) |
| T5 | C7 |  | Similarity | full sample |  | reference | ✓ |  | 0.447 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row Similarity |
| T5 | T5 | C7 | Similarity | full sample |  | main | ✓ |  | 0.524 |  | B = -0.0768 |  | 0.005 | Supplementary Table 1, panel 4, col Effect Size, row Similarity |
| T5 | C7 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.208 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity |
| T5 | T5 | C7 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.281 |  | B = -0.0597 |  | 0.001 | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity |
| T5 | C7 |  | MST Distance | full sample |  | reference | ✓ |  | 0.5014 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row MST Distance |
| T5 | T5 | C7 | MST Distance | full sample |  | main | ✓ |  | 0.4059 |  | Difference = -0.0954 |  | p<0.001 | Supplementary Table 1, panel 4, col Effect Size, row MST Distance |
| T5 | C8 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 99 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) |
| T5 | T6 | C8 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 93 |  | RD = -0.059 |  | 0.132 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.80) |
| T5 | C8 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 96.5 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) |
| T5 | T6 | C8 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 88.6 |  | RD = -0.079 |  | 0.176 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.75) |
| T5 | C8 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 99.1 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) |
| T5 | T6 | C8 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 97.7 |  | RD = -0.014 |  | 1.0 | Supplementary Table 1, panel 4, col Effect Size, row % Unique Ideas (T=.85) |
| T5 | C8 |  | Similarity | full sample |  | reference | ✓ |  | 0.464 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row Similarity |
| T5 | T6 | C8 | Similarity | full sample |  | main | ✓ |  | 0.526 |  | B = -0.0625 |  | 0.005 | Supplementary Table 1, panel 4, col Effect Size, row Similarity |
| T5 | C8 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.221 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity |
| T5 | T6 | C8 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.284 |  | B = -0.0629 |  | p< 0.001 | Supplementary Table 1, panel 4, col Effect Size, row Pairwise Similarity |
| T5 | C8 |  | MST Distance | full sample |  | reference | ✓ |  | 0.4856 |  |  |  |  | Supplementary Table 1, panel 4, col Effect Size, row MST Distance |
| T5 | T6 | C8 | MST Distance | full sample |  | main | ✓ |  | 0.4155 |  | Difference = -0.0701 |  | 0.007 | Supplementary Table 1, panel 4, col Effect Size, row MST Distance |
| T6 | C9 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 98 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) |
| T6 | T7 | C9 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 59 |  | RD = -0.387 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) |
| T6 | C9 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 94.4 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) |
| T6 | T7 | C9 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 39 |  | RD = -0.553 |  | p<0,001 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) |
| T6 | C9 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 100 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) |
| T6 | T7 | C9 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 77.1 |  | RD = -0.229 |  | p< 0,001 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) |
| T6 | C9 |  | Similarity | full sample |  | reference | ✓ |  | 0.576 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row Similarity |
| T6 | T7 | C9 | Similarity | full sample |  | main | ✓ |  | 0.73 |  | B = -0.1546 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row Similarity |
| T6 | C9 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.338 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity |
| T6 | T7 | C9 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.537 |  | B = -0.1991 |  | p<0.001 | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity |
| T6 | C9 |  | MST Distance | full sample |  | reference | ✓ |  | 0.3878 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row MST Distance |
| T6 | T7 | C9 | MST Distance | full sample |  | main | ✓ |  | 0.245 |  | Difference = -0.1428 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row MST Distance |
| T6 | C10 |  | % Unique Ideas (T=.80) | full sample |  | reference | ✓ |  | 98 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) |
| T6 | T8 | C10 | % Unique Ideas (T=.80) | full sample |  | main | ✓ |  | 63 |  | RD = -0.346 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.80) |
| T6 | C10 |  | % Unique Ideas (T=.75) | full sample |  | reference | ✓ |  | 91.4 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) |
| T6 | T8 | C10 | % Unique Ideas (T=.75) | full sample |  | main | ✓ |  | 50 |  | RD = -0.414 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.75) |
| T6 | C10 |  | % Unique Ideas (T=.85) | full sample |  | reference | ✓ |  | 97.5 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) |
| T6 | T8 | C10 | % Unique Ideas (T=.85) | full sample |  | main | ✓ |  | 83.3 |  | RD = -0.142 |  | 0.01 | Supplementary Table 1, panel 5, col Effect Size, row % Unique Ideas (T=.85) |
| T6 | C10 |  | Similarity | full sample |  | reference | ✓ |  | 0.62 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row Similarity |
| T6 | T8 | C10 | Similarity | full sample |  | main | ✓ |  | 0.705 |  | B = -0.0852 |  | 0.001 | Supplementary Table 1, panel 5, col Effect Size, row Similarity |
| T6 | C10 |  | Pairwise Similarity | full sample |  | reference | ✓ |  | 0.391 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity |
| T6 | T8 | C10 | Pairwise Similarity | full sample |  | main | ✓ |  | 0.502 |  | B = -0.1102 |  | p< 0.001 | Supplementary Table 1, panel 5, col Effect Size, row Pairwise Similarity |
| T6 | C10 |  | MST Distance | full sample |  | reference | ✓ |  | 0.3648 |  |  |  |  | Supplementary Table 1, panel 5, col Effect Size, row MST Distance |
| T6 | T8 | C10 | MST Distance | full sample |  | main | ✓ |  | 0.2526 |  | Difference = -0.1121 |  | p<0.001 | Supplementary Table 1, panel 5, col Effect Size, row MST Distance |

### Checks: 38 failing, 235 warnings

- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "Use of paper clips, water bottles, and paper bags"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "Use of paper clips, water bottles, and paper bags"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 5): "Use of paper clips, water bottles, and paper bags"
- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.75) 75% 53.1% RD = 0.219"
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.75) 75% 53.1% RD = 0.219"
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted % Unique Ideas (T=.75) 75% 53.1% RD = 0.219"
- **fail** `tasks[1].arms[2].control_type` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted Similarity 0.637 0.7 B = -0.0630 t(288) = -2.406"
- **fail** `tasks[1].arms[2].n_arm` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted Similarity 0.637 0.7 B = -0.0630 t(288) = -2.406"
- **fail** `tasks[1].arms[2].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "2a Repurpose old tennis racket and garden hose Web-search-assisted Similarity 0.637 0.7 B = -0.0630 t(288) = -2.406"
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[3].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 7): "Creative design for a dining table"
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Creative gift for a teenage girl"
- **fail** `tasks[4].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "Creative gift for a teenage girl"
- **fail** `tasks[4].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Creative gift for a teenage girl"
- **fail** `tasks[4].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "Creative gift for a teenage girl"
- **fail** `tasks[5].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Repurpose an old flashlight and a can of hair spray"
- **fail** `tasks[5].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "Repurpose an old flashlight and a can of hair spray"
- **fail** `tasks[5].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Repurpose an old flashlight and a can of hair spray"
- **fail** `tasks[5].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "Repurpose an old flashlight and a can of hair spray"
- **fail** `tasks[5].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 7): "ChatGPT (base empathy)"
- **fail** `tasks[5].arms[3].ai_model` quote_not_found: quote not found in the PDF text (p. 8): "ChatGPT (high empathy)"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 5): "| 2a | Repurpose old tennis racket and garden hose | Web-search-assisted | % Unique Ideas (T=.80) | 91% | 70% | RD = -0."
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 5): "| 2a | Repurpose old tennis racket and garden hose | Web-search-assisted | % Unique Ideas (T=.80) | 91% | 70% | RD = -0."
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 5): "| 2a | Repurpose old tennis racket and garden hose | Web-search-assisted | % Unique Ideas (T=.80) | 91% | 70% | RD = -0."
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 7.0 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 7.0 does not appear in its quote
- **fail** `tasks[1].results[11]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[1].results[11]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[13]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[1].results[13]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[1].results[3]` sign_disagrees: effect_value 0.219 has the opposite sign of mean difference -21.9
- **fail** `tasks[1].results[5]` sign_disagrees: effect_value 0.199 has the opposite sign of mean difference -19.9
- **warn** `tasks[0].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.315 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.133 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.316 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.106 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.042 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.717 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.445 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.0533 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.0193 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.349 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.087 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.059 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.379 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.004 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.089 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.31 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.115 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.011 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.017 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.118 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.049 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.0395 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.1225 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.081 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.344 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.359 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.031 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:p_value` number_on_page_not_in_quote: p_value = 0.016 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.317 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.1 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.081 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.023 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.276 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.074 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.004 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.027 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.1033 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.027 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.705 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.472 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.838 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.604 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.391 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.177 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.159 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.112 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.212 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.179 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.2064 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.1372 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.222 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.482 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.027 is on the cited page but not in the quote
- …
